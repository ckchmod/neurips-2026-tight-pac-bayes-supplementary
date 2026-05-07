#!/usr/bin/env python3

"""Sisyphus Route-A final-audit v2 shard worker.

Differences from `audit_shard_worker.py`:

- Writes an incremental JSON checkpoint after every `--checkpoint-every`
  draws (default 10), so a killed job loses at most that many draws.
- Prints a heartbeat with elapsed-time and ETA every `--progress-every` draws.
- Includes a `partial=True/False` flag in the JSON so the parent runner can
  distinguish mid-run checkpoints from the final shard output.

The underlying Gibbs evaluation is unchanged: per draw it samples
``theta_j ~ Q_lambda = N(w_ref, sigma^2 I)`` and evaluates the empirical
audit loss on the full n_2 = 15000 audit subset. This preserves the
theorem's i.i.d. Monte Carlo structure.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import time
from typing import Any

import sys

import numpy as np
import torch

# Make sibling subdirs importable when run as a subprocess from audit/runner.py.
_CODE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _CODE_ROOT not in sys.path:
    sys.path.insert(0, _CODE_ROOT)

from imagenet.plugin_sweep import DEVICE, load_imagenet_val
from audit.pipeline import (
    SIGMA,
    build_split_indices,
    load_witness_model_and_dataset,
)


def resolve_cluster_profile(cluster: str) -> dict[str, Any]:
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


def set_all_seeds(seed: int) -> None:
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def write_shard_payload(
    path: str,
    args: argparse.Namespace,
    witness: dict[str, Any],
    parameter_count: int,
    draw_losses: list[float],
    runtime_sec: float,
    partial: bool,
) -> None:
    mean = float(np.mean(draw_losses)) if draw_losses else float("nan")
    payload: dict[str, Any] = {
        "created_by": "Sisyphus Route-A final-audit v2",
        "script": os.path.basename(__file__),
        "purpose": "incremental shard output for Route-A Lambda^(5) audit rerun",
        "partial": partial,
        "seed": args.seed,
        "gpu_id": args.gpu_id,
        "shard_index": args.shard_index,
        "witness_index": args.witness_index,
        "display_name": witness["display_name"],
        "arch_key": witness["arch_key"],
        "batch_size": witness["batch_size"],
        "parameter_count": parameter_count,
        "audit_mc_draws_target": args.audit_mc_draws,
        "audit_mc_draws_completed": len(draw_losses),
        "audit_loss_mean": mean,
        "audit_loss_draws": draw_losses,
        "audit_runtime_sec": runtime_sec,
    }
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2)
    os.replace(tmp_path, path)


def format_eta(remaining_sec: float) -> str:
    if not math.isfinite(remaining_sec) or remaining_sec < 0:
        return "n/a"
    hours = int(remaining_sec // 3600)
    minutes = int((remaining_sec % 3600) // 60)
    return f"{hours:d}h{minutes:02d}m"


def load_existing_draws(output_path: str) -> list[float]:
    """Return the list of already-completed draws from a prior partial shard,
    or [] if no usable checkpoint exists.

    Used to resume a walltime-killed shard worker without recomputing draws
    already on disk. Determinism is guaranteed by per-draw independent seeding
    in ``evaluate_audit_with_checkpoints`` — the seed at draw ``k`` is a pure
    function of ``(base_seed, witness_index, shard_index, k)``, so draws beyond
    ``len(returned list)`` are bit-identical to a full clean run's same indices.
    """
    if not os.path.exists(output_path):
        return []
    try:
        with open(output_path, "r", encoding="utf-8") as file:
            payload = json.load(file)
    except (OSError, json.JSONDecodeError):
        return []
    draws = payload.get("audit_loss_draws", [])
    if not isinstance(draws, list):
        return []
    return [float(x) for x in draws]


def stable_draw_seed(
    base_seed: int, witness_index: int, shard_index: int, draw_index: int
) -> int:
    """Deterministic 32-bit seed for one draw, independent across draw indices.

    Per-draw reseeding is how we achieve resume-determinism in the face of
    DataLoader iteration consuming RNG: by reseeding at the top of each draw
    from a pure function of indices, the remainder of the global RNG stream
    is irrelevant and resume is exact.
    """
    payload = f"{base_seed}|{witness_index}|{shard_index}|{draw_index}".encode("utf-8")
    return int(hashlib.sha256(payload).hexdigest()[:8], 16)


def evaluate_audit_with_checkpoints(
    model: torch.nn.Module,
    data_loader: torch.utils.data.DataLoader,
    sigma_post: float,
    n_samples: int,
    progress_every: int,
    checkpoint_every: int,
    witness: dict[str, Any],
    parameter_count: int,
    args: argparse.Namespace,
    output_path: str,
    initial_draws: list[float] | None = None,
) -> tuple[float, list[float], float]:
    model.eval()
    original_params = {name: p.detach().clone() for name, p in model.named_parameters()}
    draw_losses: list[float] = list(initial_draws) if initial_draws else []

    start_time = time.time()
    last_heartbeat = start_time

    for draw_idx in range(len(draw_losses), n_samples):
        # Per-draw independent seed. Pure function of (base_seed, witness_index,
        # shard_index, draw_idx) so resume at any draw produces byte-identical
        # results to the same draw index in a fresh clean run.
        per_draw_seed = stable_draw_seed(
            args.seed, args.witness_index, args.shard_index, draw_idx
        )
        torch.manual_seed(per_draw_seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(per_draw_seed)

        with torch.no_grad():
            for name, p in model.named_parameters():
                noise = torch.randn_like(p) * sigma_post
                p.copy_(original_params[name] + noise)

        correct = 0
        count = 0
        with torch.no_grad():
            for inputs, targets in data_loader:
                inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
                outputs = model(inputs)
                _, predicted = outputs.max(1)
                correct += predicted.eq(targets).sum().item()
                count += targets.size(0)

        draw_losses.append(1.0 - (correct / count))
        completed = draw_idx + 1

        if completed % progress_every == 0 or completed == n_samples:
            now = time.time()
            elapsed = now - start_time
            sec_per_draw = elapsed / completed if completed else float("nan")
            remaining = sec_per_draw * (n_samples - completed)
            running_mean = float(np.mean(draw_losses))
            running_std = float(np.std(draw_losses, ddof=1)) if completed > 1 else 0.0
            print(
                f"[gpu={args.gpu_id} shard={args.shard_index}] "
                f"{witness['display_name']} draw {completed}/{n_samples} "
                f"mean={running_mean:.6f} std={running_std:.2e} "
                f"elapsed={elapsed/60:.1f}m sec/draw={sec_per_draw:.1f} "
                f"eta={format_eta(remaining)}",
                flush=True,
            )
            last_heartbeat = now

        if completed % checkpoint_every == 0 and completed < n_samples:
            write_shard_payload(
                path=output_path,
                args=args,
                witness=witness,
                parameter_count=parameter_count,
                draw_losses=draw_losses,
                runtime_sec=time.time() - start_time,
                partial=True,
            )

    with torch.no_grad():
        for name, p in model.named_parameters():
            p.copy_(original_params[name])

    total_runtime = time.time() - start_time
    mean = float(np.mean(draw_losses)) if draw_losses else float("nan")
    return mean, draw_losses, total_runtime


def main() -> None:
    parser = argparse.ArgumentParser(description="Sisyphus Route-A final-audit v2 shard worker")
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--split-seed", type=int, required=True)
    parser.add_argument("--witness-index", type=int, required=True)
    parser.add_argument("--audit-mc-draws", type=int, required=True)
    parser.add_argument("--gpu-id", type=int, required=True)
    parser.add_argument("--shard-index", type=int, required=True)
    parser.add_argument("--progress-every", type=int, default=25)
    parser.add_argument("--checkpoint-every", type=int, default=10)
    parser.add_argument("--cluster", choices=["local", "h100"], default="h100")
    parser.add_argument("--output", type=str, required=True)
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    set_all_seeds(args.seed)

    profile = resolve_cluster_profile(args.cluster)
    witnesses = profile["witnesses"]
    witness = witnesses[args.witness_index]
    raw_dataset = load_imagenet_val()
    split_indices = build_split_indices(len(raw_dataset), args.split_seed)
    model, parameter_count, _, audit_ds = load_witness_model_and_dataset(raw_dataset, witness, split_indices)
    audit_loader = make_loader(audit_ds, int(witness["batch_size"]), profile)

    existing_draws = load_existing_draws(args.output)
    if len(existing_draws) >= args.audit_mc_draws:
        # Prior run already finished this shard. Fast-path: nothing to do.
        print("=" * 80, flush=True)
        print(
            f"[RESUME] shard already complete "
            f"({len(existing_draws)} >= {args.audit_mc_draws} draws); exiting.",
            flush=True,
        )
        return

    print("=" * 80, flush=True)
    print("SISYPHUS ROUTE-A FINAL-AUDIT V2 SHARD WORKER", flush=True)
    print("=" * 80, flush=True)
    print(f"visible_gpu = {args.gpu_id}", flush=True)
    print(f"witness = {witness['display_name']}  (arch_key={witness['arch_key']})", flush=True)
    print(f"shard_index = {args.shard_index}", flush=True)
    print(f"audit_mc_draws (this shard) = {args.audit_mc_draws}", flush=True)
    print(f"seed = {args.seed}  split_seed = {args.split_seed}", flush=True)
    print(f"progress_every = {args.progress_every}  checkpoint_every = {args.checkpoint_every}", flush=True)
    if existing_draws:
        print(
            f"[RESUME] found {len(existing_draws)} existing draws at {args.output}; "
            f"continuing from draw index {len(existing_draws)} via per-draw seeds "
            f"(byte-identical to a clean run at these indices).",
            flush=True,
        )
    else:
        # Fresh run: publish an empty partial payload so observers see the file.
        # Skipping this on resume preserves the existing draw_losses on disk.
        write_shard_payload(
            path=args.output,
            args=args,
            witness=witness,
            parameter_count=parameter_count,
            draw_losses=[],
            runtime_sec=0.0,
            partial=True,
        )

    audit_mean, audit_draws, runtime_sec = evaluate_audit_with_checkpoints(
        model=model,
        data_loader=audit_loader,
        sigma_post=SIGMA,
        n_samples=args.audit_mc_draws,
        progress_every=args.progress_every,
        checkpoint_every=args.checkpoint_every,
        witness=witness,
        parameter_count=parameter_count,
        args=args,
        output_path=args.output,
        initial_draws=existing_draws,
    )

    write_shard_payload(
        path=args.output,
        args=args,
        witness=witness,
        parameter_count=parameter_count,
        draw_losses=audit_draws,
        runtime_sec=runtime_sec,
        partial=False,
    )

    del model
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    print(
        f"saved final shard artifact: {args.output}  "
        f"(mean={audit_mean:.6f}, draws={len(audit_draws)}, runtime={runtime_sec/60:.1f}m)",
        flush=True,
    )


if __name__ == "__main__":
    main()
