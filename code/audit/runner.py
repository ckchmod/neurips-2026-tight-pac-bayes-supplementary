#!/usr/bin/env python3

"""Sisyphus Route-A final-audit v2 runner (local single-GPU or ARC triple-H100).

This is the PROOF-CORRECT runner that closes the Phase-28 Lambda^(5) audit
gap. Differences from ``audit_pipeline_crc_h100_triple``:

1. Bonferroni budget split respects the proof:
       alpha = 0.05,
       alpha_H = 0.025 (Hoeffding on the n_2 audit samples),
       delta_audit_mc_per_witness = 0.005 for each of M=5 witnesses
         (sum 0.025)
     so alpha_H + sum_lambda delta_audit,mc,lambda = 0.025 + 0.025 = 0.05 <= alpha.
   The previous script used alpha_H = alpha = 0.05 AND delta=0.025 per witness,
   which exceeded the claimed budget by a factor ~3.5.

2. Per-witness m_a targets, sized from the 100-draw pilot's observed
   ``audit_draw_variance`` under Audibert-Munos-Szepesvari empirical Bernstein at
   delta=0.005, with a 1.2x headroom factor. The bottleneck (Swin-Tiny vs
   EfficientNet-B0) uses eps ~= 0.0029 per side, giving m_a ~= 7k-8k.

3. The authoritative certification uses the Audibert-Munos-Szepesvari empirical Bernstein
   interval (variance-aware). Hoeffding's interval is still reported for
   comparison but is ~50x looser on this low-variance posterior and is not the
   proof witness.

4. Wall-clock friendly: shard workers write a partial JSON every
   ``--checkpoint-every`` draws, the main runner writes a top-level
   ``progress.json`` after each witness completes, and shard heartbeats print
   running mean / std / ETA every ``--progress-every`` draws.

Mode selection: pass ``--gpu-ids 0`` for local single-GPU, or
``--gpu-ids 0 1 2`` for ARC triple-H100. The shard worker is the same either
way; we just run one shard locally vs three in parallel.
"""

from __future__ import annotations

import argparse
import gc
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from typing import Any, cast

import numpy as np
import torch

# Make sibling subdirs (mnist/, imagenet/) importable when run as `python audit/runner.py`.
_CODE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _CODE_ROOT not in sys.path:
    sys.path.insert(0, _CODE_ROOT)

from imagenet.plugin_sweep import DEVICE, compute_certificate, load_imagenet_val, maurer_constant
from audit.pipeline import (
    DELTA_CERT_MC,
    ETA_NUM,
    N_S0,
    N_S1,
    SIGMA,
    build_split_indices,
    evaluate_deterministic,
    evaluate_stochastic_with_draws,
    load_witness_model_and_dataset,
    stable_sha256_int_list,
)

# Phase-28 Bonferroni-over-Lambda_80 allocation: simultaneous PAC-Bayes
# coverage over all 80 configs in the selection pool, so the displayed
# 5 witnesses (an (S_0,S_1,U)-measurable deterministic restriction of
# that pool) inherit coverage without S_1-side selection bias. See
# solveall-proof-post.tex S_1-side hardening paragraph (Section 11).
# NOTE: deliberately NOT using audit_pipeline.DELTA_PB
# (= 0.025, the Phase-27 five-split allocation) because it does not match
# the Phase-28 proof text's C(n_1, delta_pb) ~= 11.96 / B_cert numbers.
DELTA_PB_POOL_SIZE = 80
DELTA_PB_POOL_BUDGET = 0.125
DELTA_PB_PER_CONFIG = DELTA_PB_POOL_BUDGET / DELTA_PB_POOL_SIZE  # 1.5625e-3


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SHARD_WORKER = os.path.join(SCRIPT_DIR, "shard_worker.py")
SUPP_ROOT = os.path.dirname(_CODE_ROOT)  # supplementary root (one level above code/)


def resolve_cluster_profile(cluster: str) -> dict[str, Any]:
    """Pick the DataLoader / batch-size profile for the target cluster."""
    if cluster == "h100":
        from audit.hardware_config import (
            CRC_H100_NUM_WORKERS,
            CRC_H100_PERSISTENT_WORKERS,
            CRC_H100_PIN_MEMORY,
            CRC_H100_PREFETCH_FACTOR,
            get_crc_h100_witnesses,
        )
        return {
            "witnesses": get_crc_h100_witnesses(),
            "num_workers": CRC_H100_NUM_WORKERS,
            "pin_memory": CRC_H100_PIN_MEMORY,
            "persistent_workers": CRC_H100_PERSISTENT_WORKERS,
            "prefetch_factor": CRC_H100_PREFETCH_FACTOR,
        }
    if cluster == "local":
        from audit.pipeline import WITNESSES as BASE_WITNESSES
        return {
            "witnesses": BASE_WITNESSES,
            "num_workers": 4,
            "pin_memory": True,
            "persistent_workers": False,
            "prefetch_factor": 2,
        }
    raise ValueError(f"Unknown cluster profile: {cluster}")


ALPHA_FAMILYWISE = 0.05
ALPHA_H = 0.025
DELTA_AUDIT_MC_PER_WITNESS = 0.005


PER_WITNESS_AUDIT_DRAWS = {
    "ConvNeXt-Large": 1625,
    "ViT-L/16": 2380,
    "Swin-Tiny": 8400,
    "EfficientNet-B0": 7820,
    "ResNet-18": 1400,
}


def make_loader(dataset: torch.utils.data.Dataset, batch_size: int, profile: dict[str, Any]) -> torch.utils.data.DataLoader:
    return torch.utils.data.DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=profile["num_workers"],
        pin_memory=profile["pin_memory"],
        persistent_workers=profile["persistent_workers"],
        prefetch_factor=profile["prefetch_factor"],
    )


def hoeffding_half_width_m_events(m_events: int, alpha: float, n: int) -> float:
    return math.sqrt(math.log(2.0 * m_events / alpha) / (2.0 * n))


def hoeffding_mc_half_width(delta: float, m: int) -> float:
    return math.sqrt(math.log(2.0 / delta) / (2.0 * m))


def empirical_bernstein_half_width(draws: list[float], delta: float) -> float:
    sample_size = len(draws)
    if sample_size <= 1:
        return 1.0
    sample_variance = float(np.var(draws, ddof=1))
    log_term = math.log(3.0 / delta)
    return math.sqrt((2.0 * sample_variance * log_term) / sample_size) + (3.0 * log_term / sample_size)


def stable_shard_seed(base_seed: int, witness_name: str, shard_index: int) -> int:
    payload = f"{base_seed}|{witness_name}|{shard_index}".encode("utf-8")
    return int(hashlib.sha256(payload).hexdigest()[:8], 16)


def split_draw_budget(total_draws: int, num_shards: int) -> list[int]:
    base = total_draws // num_shards
    remainder = total_draws % num_shards
    return [base + (1 if idx < remainder else 0) for idx in range(num_shards)]


def certify_interval_pairs(results: list[dict[str, Any]], interval_field: str) -> dict[str, Any]:
    sorted_results = sorted(results, key=lambda r: float(r["certificate_value"]))
    certified_pairs = []
    uncertified_pairs = []
    for i in range(len(sorted_results)):
        for j in range(i + 1, len(sorted_results)):
            left = sorted_results[i]
            right = sorted_results[j]
            left_interval = left[interval_field]
            right_interval = right[interval_field]
            separated = left_interval[1] < right_interval[0]
            pair = {
                "left": left["display_name"],
                "right": right["display_name"],
                "left_B_cert": left["certificate_value"],
                "right_B_cert": right["certificate_value"],
                "left_interval": left_interval,
                "right_interval": right_interval,
                "separated": separated,
            }
            (certified_pairs if separated else uncertified_pairs).append(pair)
    total_pairs = len(sorted_results) * (len(sorted_results) - 1) // 2
    tau_lower_bound = (2.0 * len(certified_pairs) / total_pairs) - 1.0 if total_pairs else None
    return {
        "sorted_by_certificate": [r["display_name"] for r in sorted_results],
        "certified_pair_count": len(certified_pairs),
        "total_pairs": total_pairs,
        "tau_a_lower_bound": tau_lower_bound,
        "certified_pairs": certified_pairs,
        "uncertified_pairs": uncertified_pairs,
    }


def enrich_result(result: dict[str, Any], audit_statistical_half_width: float) -> dict[str, Any]:
    audit_draws = cast(list[float], result["audit_loss_draws"])
    audit_draw_variance = float(np.var(audit_draws, ddof=1)) if len(audit_draws) > 1 else 0.0
    audit_draw_std = math.sqrt(audit_draw_variance)
    delta = DELTA_AUDIT_MC_PER_WITNESS

    audit_mc_hoeffding = hoeffding_mc_half_width(delta, int(result["audit_mc_draws"]))
    audit_mc_empirical_bernstein = empirical_bernstein_half_width(audit_draws, delta)

    t_H = audit_statistical_half_width
    audit_total_hoeffding = t_H + audit_mc_hoeffding
    audit_total_empirical_bernstein = t_H + audit_mc_empirical_bernstein
    audit_mean = float(result["audit_loss_mean"])

    result["audit_draw_variance"] = audit_draw_variance
    result["audit_draw_std"] = audit_draw_std
    result["delta_audit_mc"] = delta
    result["alpha_H"] = ALPHA_H
    result["t_H"] = t_H
    result["audit_mc_half_width_hoeffding"] = audit_mc_hoeffding
    result["audit_mc_half_width_empirical_bernstein"] = audit_mc_empirical_bernstein
    result["audit_statistical_half_width"] = t_H
    result["audit_total_half_width_hoeffding"] = audit_total_hoeffding
    result["audit_total_half_width_empirical_bernstein"] = audit_total_empirical_bernstein
    result["audit_interval_hoeffding"] = [
        max(0.0, audit_mean - audit_total_hoeffding),
        min(1.0, audit_mean + audit_total_hoeffding),
    ]
    result["audit_interval_empirical_bernstein"] = [
        max(0.0, audit_mean - audit_total_empirical_bernstein),
        min(1.0, audit_mean + audit_total_empirical_bernstein),
    ]
    return result


def make_payload(
    results: list[dict[str, Any]],
    split_indices: dict[str, list[int]],
    dataset_size: int,
    audit_size: int,
    args: argparse.Namespace,
    audit_statistical_half_width: float,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "created_by": "Sisyphus Route-A final-audit v2",
        "script": os.path.basename(__file__),
        "purpose": "Proof-correct Route-A Lambda^(5) audit closure with Audibert-Munos-Szepesvari Bernstein",
        "mode": args.mode,
        "completed_witnesses": len(results),
        "requested_witnesses": len(WITNESSES),
        "probability_accounting": {
            "alpha_familywise": ALPHA_FAMILYWISE,
            "alpha_H": ALPHA_H,
            "delta_audit_mc_per_witness": DELTA_AUDIT_MC_PER_WITNESS,
            "M_witnesses": len(WITNESSES),
            "sum_check": ALPHA_H + len(WITNESSES) * DELTA_AUDIT_MC_PER_WITNESS,
            "concentration_tool_authoritative": "Audibert-Munos-Szepesvari empirical Bernstein (2009, Theorem 1, eq. 7)",
            "concentration_tool_comparison": "Hoeffding (reported but not authoritative)",
            "pb_pool_bonferroni": {
                "pool_size": DELTA_PB_POOL_SIZE,
                "pool_total_budget": DELTA_PB_POOL_BUDGET,
                "delta_pb_per_config": DELTA_PB_PER_CONFIG,
                "note": (
                    "Phase-28 allocation: simultaneous PAC-Bayes coverage over "
                    "Lambda_80 via Bonferroni union bound. The displayed 5 "
                    "witnesses are an (S_0,S_1,U)-measurable restriction of the "
                    "pool (solveall-proof-post.tex Section 11, S_1-side hardening)."
                ),
            },
        },
        "parameters": {
            "seed": args.seed,
            "cert_mc_draws": args.cert_mc_draws,
            "per_witness_audit_mc_draws": PER_WITNESS_AUDIT_DRAWS,
            "delta_pb": DELTA_PB_PER_CONFIG,
            "delta_cert_mc": DELTA_CERT_MC,
            "eta_num": ETA_NUM,
            "sigma_post": SIGMA,
            "gpu_ids": list(args.gpu_ids),
            "checkpoint_every": args.checkpoint_every,
            "progress_every": args.progress_every,
        },
        "split": {
            "n_total": dataset_size,
            "n_s0": N_S0,
            "n_s1": N_S1,
            "n_audit": audit_size,
            "seed": args.seed,
            "permutation_sha256": stable_sha256_int_list(split_indices["full_permutation"]),
            "s0_sha256": stable_sha256_int_list(split_indices["s0_indices"]),
            "s1_sha256": stable_sha256_int_list(split_indices["s1_indices"]),
            "audit_sha256": stable_sha256_int_list(split_indices["audit_indices"]),
            "full_permutation": split_indices["full_permutation"],
            "s0_indices": split_indices["s0_indices"],
            "s1_indices": split_indices["s1_indices"],
            "audit_indices": split_indices["audit_indices"],
        },
        "audit_statistical_half_width_t_H": audit_statistical_half_width,
        "results": results,
    }
    if len(results) == len(WITNESSES):
        payload["certification_empirical_bernstein_authoritative"] = certify_interval_pairs(
            results, "audit_interval_empirical_bernstein"
        )
        payload["certification_hoeffding_comparison"] = certify_interval_pairs(
            results, "audit_interval_hoeffding"
        )
    return payload


def write_payload(payload: dict[str, Any], output_path: str) -> None:
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2)
    os.replace(tmp_path, output_path)


def load_completed_witness_results(
    output_path: str, per_witness_draws: dict[str, int]
) -> dict[str, dict[str, Any]]:
    """Read an existing top-level audit JSON and return results for witnesses
    whose audit draws already meet the per-witness target.

    Returns a mapping display_name -> result dict, empty if the output file
    doesn't exist or is unreadable. Partial-witness results (draws below the
    target) are ignored here: the runner still re-enters that witness and the
    shard worker handles per-shard resume at the JSON-file level.
    """
    if not os.path.exists(output_path):
        return {}
    try:
        with open(output_path, "r", encoding="utf-8") as file:
            existing = json.load(file)
    except (OSError, json.JSONDecodeError):
        return {}
    completed: dict[str, dict[str, Any]] = {}
    for result in existing.get("results", []):
        name = result.get("display_name")
        if not isinstance(name, str):
            continue
        target = per_witness_draws.get(name, 0)
        draws_completed = int(result.get("audit_mc_draws", 0))
        if target and draws_completed >= target:
            completed[name] = result
    return completed


def write_progress_snapshot(path: str, args: argparse.Namespace, results: list[dict[str, Any]], wall_start: float) -> None:
    total_target = sum(PER_WITNESS_AUDIT_DRAWS.get(w["display_name"], 0) for w in WITNESSES)
    completed_draws = sum(int(r.get("audit_mc_draws", 0)) for r in results)
    elapsed = time.time() - wall_start
    snapshot = {
        "completed_witnesses": len(results),
        "requested_witnesses": len(WITNESSES),
        "total_audit_draws_target": total_target,
        "audit_draws_completed": completed_draws,
        "elapsed_sec": elapsed,
        "elapsed_hr": elapsed / 3600,
        "witnesses": [
            {
                "name": r["display_name"],
                "audit_mean": r["audit_loss_mean"],
                "audit_draws": int(r["audit_mc_draws"]),
                "audit_runtime_sec": r.get("audit_runtime_sec"),
                "certificate_value": r["certificate_value"],
            }
            for r in results
        ],
    }
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as file:
        json.dump(snapshot, file, indent=2)
    os.replace(tmp_path, path)


def run_audit_shards(
    witness_index: int,
    witness: dict[str, Any],
    total_draws: int,
    gpu_ids: list[int],
    shard_dir: str,
    progress_every: int,
    checkpoint_every: int,
    base_seed: int,
    cluster: str,
) -> list[dict[str, Any]]:
    shard_draw_budgets = split_draw_budget(total_draws, len(gpu_ids))
    shard_paths: list[str] = []
    processes: list[subprocess.Popen[str]] = []

    visible_gpu_tokens = os.environ.get("CUDA_VISIBLE_DEVICES")
    if visible_gpu_tokens:
        allocated_tokens = [t.strip() for t in visible_gpu_tokens.split(",") if t.strip()]
        resolved_tokens = [allocated_tokens[g] for g in gpu_ids]
    else:
        resolved_tokens = [str(g) for g in gpu_ids]

    for shard_index, (gpu_id, shard_draws, resolved_token) in enumerate(
        zip(gpu_ids, shard_draw_budgets, resolved_tokens)
    ):
        shard_path = os.path.join(
            shard_dir,
            f"witness_{witness_index:02d}_{witness['arch_key']}_shard_{shard_index:02d}.json",
        )
        shard_seed = stable_shard_seed(base_seed, str(witness["display_name"]), shard_index)
        command = [
            sys.executable,
            SHARD_WORKER,
            "--seed",
            str(shard_seed),
            "--split-seed",
            str(base_seed),
            "--witness-index",
            str(witness_index),
            "--audit-mc-draws",
            str(shard_draws),
            "--gpu-id",
            str(gpu_id),
            "--shard-index",
            str(shard_index),
            "--progress-every",
            str(progress_every),
            "--checkpoint-every",
            str(checkpoint_every),
            "--cluster",
            cluster,
            "--output",
            shard_path,
        ]
        environment = os.environ.copy()
        environment["CUDA_VISIBLE_DEVICES"] = resolved_token
        environment["PYTHONUNBUFFERED"] = "1"
        processes.append(subprocess.Popen(command, cwd=SCRIPT_DIR, env=environment, text=True))
        shard_paths.append(shard_path)

    for process in processes:
        return_code = process.wait()
        if return_code != 0:
            raise RuntimeError(f"audit shard worker failed with exit code {return_code}")

    shard_payloads: list[dict[str, Any]] = []
    for shard_path in shard_paths:
        with open(shard_path, "r", encoding="utf-8") as file:
            shard_payloads.append(cast(dict[str, Any], json.load(file)))
    shard_payloads.sort(key=lambda p: int(p["shard_index"]))
    return shard_payloads


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase-29 final-audit runner (5-witness audit closure on 3xH100)")
    parser.add_argument("--mode", choices=["local", "arc"], default="local")
    parser.add_argument(
        "--cluster",
        choices=["local", "h100"],
        default=None,
        help="DataLoader / batch-size profile. Defaults: mode=local -> local, mode=arc -> h100.",
    )
    parser.add_argument("--seed", type=int, default=123)
    parser.add_argument("--cert-mc-draws", type=int, default=10)
    parser.add_argument(
        "--gpu-ids",
        type=int,
        nargs="+",
        default=None,
        help="List of visible-GPU indices. Defaults to [0] (local) or [0,1,2] (arc).",
    )
    parser.add_argument("--progress-every", type=int, default=25)
    parser.add_argument("--checkpoint-every", type=int, default=10)
    parser.add_argument(
        "--output",
        type=str,
        default=os.path.join(SUPP_ROOT, "results", "audit", "final_audit.json"),
    )
    parser.add_argument(
        "--shard-dir",
        type=str,
        default=os.path.join(SUPP_ROOT, "results", "audit", "per_shard"),
    )
    parser.add_argument(
        "--progress-path",
        type=str,
        default=os.path.join(SUPP_ROOT, "results", "audit", "progress.json"),
    )
    args = parser.parse_args()

    if args.cluster is None:
        args.cluster = {"local": "local", "arc": "h100"}[args.mode]

    if args.gpu_ids is None:
        default_gpu_ids = {"local": [0], "arc": [0, 1, 2]}
        args.gpu_ids = default_gpu_ids[args.mode]

    profile = resolve_cluster_profile(args.cluster)
    global WITNESSES
    WITNESSES = profile["witnesses"]

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    os.makedirs(args.shard_dir, exist_ok=True)
    os.makedirs(os.path.dirname(args.progress_path), exist_ok=True)

    print("=" * 80, flush=True)
    print(f"SISYPHUS ROUTE-A FINAL-AUDIT V2  (mode={args.mode})", flush=True)
    print("=" * 80, flush=True)
    print(f"Device: {DEVICE}", flush=True)
    if torch.cuda.is_available():
        for g in args.gpu_ids:
            try:
                name = torch.cuda.get_device_name(g)
            except Exception:
                name = "(unresolved — using default device)"
            print(f"  GPU[{g}] = {name}", flush=True)
    print(f"gpu_ids = {args.gpu_ids}", flush=True)
    print(f"cert_mc_draws = {args.cert_mc_draws}", flush=True)
    print(f"progress_every = {args.progress_every}  checkpoint_every = {args.checkpoint_every}", flush=True)
    print("", flush=True)
    print("Probability accounting:", flush=True)
    print(f"  alpha_familywise = {ALPHA_FAMILYWISE}", flush=True)
    print(f"  alpha_H          = {ALPHA_H}", flush=True)
    print(f"  delta_audit_mc/lambda = {DELTA_AUDIT_MC_PER_WITNESS}   (x M=5 = {5*DELTA_AUDIT_MC_PER_WITNESS})", flush=True)
    print(f"  alpha_H + sum_delta  = {ALPHA_H + 5*DELTA_AUDIT_MC_PER_WITNESS} (must be <= {ALPHA_FAMILYWISE})", flush=True)
    print(f"  delta_pb/lambda  = {DELTA_PB_PER_CONFIG}  "
          f"(Bonferroni over Lambda_{DELTA_PB_POOL_SIZE}; total PB sub-budget = {DELTA_PB_POOL_BUDGET})", flush=True)
    print(f"  delta_cert_mc    = {DELTA_CERT_MC}  (per displayed witness, cert-side MC)", flush=True)
    print(f"  eta_num          = {ETA_NUM}", flush=True)
    print("", flush=True)
    print("Per-witness audit MC draw targets (Audibert-Munos-Szepesvari-sized from 100-draw pilot):", flush=True)
    for w in WITNESSES:
        print(f"  {w['display_name']:<20} m_a = {PER_WITNESS_AUDIT_DRAWS[w['display_name']]}", flush=True)

    raw_dataset = load_imagenet_val()
    split_indices = build_split_indices(len(raw_dataset), args.seed)
    audit_size = len(split_indices["audit_indices"])
    audit_statistical_half_width = hoeffding_half_width_m_events(len(WITNESSES), ALPHA_H, audit_size)
    print("", flush=True)
    print(f"audit_size = {audit_size}", flush=True)
    print(f"t_H = sqrt(ln(2M/alpha_H)/(2 n_2)) = {audit_statistical_half_width:.6f}", flush=True)
    print(f"2*t_H = {2*audit_statistical_half_width:.6f}", flush=True)
    print("=" * 80, flush=True)

    # Resume: pick up any already-completed witnesses from a prior partial run.
    # The per-shard worker handles in-flight resume of partial witnesses, so
    # here we only need to carry forward fully-finished ones.
    completed_results = load_completed_witness_results(args.output, PER_WITNESS_AUDIT_DRAWS)
    if completed_results:
        print(
            f"[RESUME] output file has {len(completed_results)} complete "
            f"witnesses: {sorted(completed_results.keys())}; skipping those in the loop.",
            flush=True,
        )

    results: list[dict[str, Any]] = []
    wall_start = time.time()

    for witness_index, witness in enumerate(WITNESSES):
        m_a = PER_WITNESS_AUDIT_DRAWS[witness["display_name"]]
        witness_start = time.time()

        if witness["display_name"] in completed_results:
            cached = completed_results[witness["display_name"]]
            print(
                f"\n[WITNESS {witness_index + 1}/{len(WITNESSES)}] SKIP : "
                f"{witness['display_name']} already has "
                f"{cached.get('audit_mc_draws')} / {m_a} draws; carrying forward.",
                flush=True,
            )
            results.append(cached)
            payload = make_payload(results, split_indices, len(raw_dataset), audit_size, args, audit_statistical_half_width)
            write_payload(payload, args.output)
            write_progress_snapshot(args.progress_path, args, results, wall_start)
            continue

        print(f"\n[WITNESS {witness_index + 1}/{len(WITNESSES)}] BEGIN: {witness['display_name']}  "
              f"(batch_size={witness['batch_size']}, target m_a={m_a})", flush=True)

        model, parameter_count, cert_ds, audit_ds = load_witness_model_and_dataset(raw_dataset, witness, split_indices)
        cert_loader = make_loader(cert_ds, int(witness["batch_size"]), profile)
        audit_loader_tmp = make_loader(audit_ds, int(witness["batch_size"]), profile)

        certificate_start = time.time()
        cert_mean, cert_draws = evaluate_stochastic_with_draws(model, cert_loader, SIGMA, args.cert_mc_draws)
        certificate_runtime_sec = time.time() - certificate_start
        cert_mc_half_width = hoeffding_mc_half_width(DELTA_CERT_MC, args.cert_mc_draws)
        cert_p_cert = min(1.0, cert_mean + cert_mc_half_width)
        certificate_value = cast(
            float,
            compute_certificate(cert_p_cert, 0.0, N_S1, DELTA_PB_PER_CONFIG, maurer_constant),
        ) + ETA_NUM

        deterministic_audit_error = evaluate_deterministic(model, audit_loader_tmp)

        del cert_loader, audit_loader_tmp, cert_ds, audit_ds
        gc.collect()

        del model
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        witness_shard_dir = os.path.join(args.shard_dir, f"witness_{witness_index:02d}_{witness['arch_key']}")
        os.makedirs(witness_shard_dir, exist_ok=True)
        audit_start = time.time()
        shard_payloads = run_audit_shards(
            witness_index=witness_index,
            witness=witness,
            total_draws=m_a,
            gpu_ids=list(args.gpu_ids),
            shard_dir=witness_shard_dir,
            progress_every=args.progress_every,
            checkpoint_every=args.checkpoint_every,
            base_seed=args.seed,
            cluster=args.cluster,
        )
        audit_runtime_sec = time.time() - audit_start

        audit_draws: list[float] = []
        for shard_payload in shard_payloads:
            audit_draws.extend(cast(list[float], shard_payload["audit_loss_draws"]))
        audit_mean = float(np.mean(audit_draws))

        result: dict[str, Any] = {
            "family": witness["family"],
            "display_name": witness["display_name"],
            "arch_key": witness["arch_key"],
            "loader": witness["loader"],
            "batch_size": witness["batch_size"],
            "sigma_post": SIGMA,
            "finetune": False,
            "kl_value": 0.0,
            "parameter_count": parameter_count,
            "certificate_mc_draws": args.cert_mc_draws,
            "audit_mc_draws": len(audit_draws),
            "audit_mc_draws_target": m_a,
            "delta_pb": DELTA_PB_PER_CONFIG,
            "delta_cert_mc": DELTA_CERT_MC,
            "eta_num": ETA_NUM,
            "cert_empirical_risk_mean": cert_mean,
            "cert_empirical_risk_draws": cert_draws,
            "cert_mc_half_width": cert_mc_half_width,
            "cert_p_cert": cert_p_cert,
            "certificate_value": certificate_value,
            "deterministic_audit_error": deterministic_audit_error,
            "audit_loss_draws": audit_draws,
            "audit_loss_mean": audit_mean,
            "certificate_runtime_sec": certificate_runtime_sec,
            "audit_runtime_sec": audit_runtime_sec,
            "audit_shards": [
                {
                    "gpu_id": p["gpu_id"],
                    "shard_index": p["shard_index"],
                    "seed": p["seed"],
                    "audit_mc_draws": p["audit_mc_draws_completed"],
                    "audit_runtime_sec": p["audit_runtime_sec"],
                }
                for p in shard_payloads
            ],
        }
        result = enrich_result(result, audit_statistical_half_width)
        results.append(result)

        payload = make_payload(results, split_indices, len(raw_dataset), audit_size, args, audit_statistical_half_width)
        write_payload(payload, args.output)
        write_progress_snapshot(args.progress_path, args, results, wall_start)

        witness_runtime = time.time() - witness_start
        total_elapsed = time.time() - wall_start
        completed_sofar = sum(r["audit_mc_draws"] for r in results)
        remaining_draws = sum(PER_WITNESS_AUDIT_DRAWS[w["display_name"]] for w in WITNESSES) - completed_sofar
        sec_per_draw_global = total_elapsed / completed_sofar if completed_sofar else 0
        eta_sec = remaining_draws * sec_per_draw_global
        eta_h = eta_sec / 3600
        print(
            f"[WITNESS {witness_index + 1}/{len(WITNESSES)}] END  : {result['display_name']}  "
            f"B_cert={result['certificate_value']:.6f}  audit_mean={result['audit_loss_mean']:.6f}  "
            f"draws={result['audit_mc_draws']}  witness_runtime={witness_runtime/60:.1f}m  "
            f"total_elapsed={total_elapsed/3600:.2f}h  global_eta={eta_h:.1f}h",
            flush=True,
        )

    payload = make_payload(results, split_indices, len(raw_dataset), audit_size, args, audit_statistical_half_width)
    write_payload(payload, args.output)
    write_progress_snapshot(args.progress_path, args, results, wall_start)

    print("=" * 80, flush=True)
    print(f"Saved final-audit v2 artifact: {args.output}", flush=True)
    print(f"Progress snapshot: {args.progress_path}", flush=True)
    if "certification_empirical_bernstein_authoritative" in payload:
        cert = payload["certification_empirical_bernstein_authoritative"]
        print(
            f"Audibert-Munos-Szepesvari (authoritative) certified pairs: "
            f"{cert['certified_pair_count']}/{cert['total_pairs']} | "
            f"tau_a >= {cert['tau_a_lower_bound']:.6f}",
            flush=True,
        )
    if "certification_hoeffding_comparison" in payload:
        cert = payload["certification_hoeffding_comparison"]
        print(
            f"Hoeffding (comparison)      certified pairs: "
            f"{cert['certified_pair_count']}/{cert['total_pairs']} | "
            f"tau_a >= {cert['tau_a_lower_bound']:.6f}",
            flush=True,
        )
    total_wall = time.time() - wall_start
    print(f"Total wall-clock: {total_wall/3600:.2f} hours", flush=True)
    print("=" * 80, flush=True)


if __name__ == "__main__":
    main()
