#!/usr/bin/env python3
"""
Sisyphus-created standalone high-precision Route-A five-witness audit.

Purpose:
- Preserve all legacy experiment code and artifacts untouched.
- Re-evaluate only the official Route-A five-witness family.
- Save enough audit metadata for theorem-grade replay: audit split identity,
  per-draw audit losses, explicit audit Monte Carlo half-widths, and the
  resulting interval-based Kendall certification summary.

Created by: Sisyphus / GPT-5.4 xHigh OpenCode workflow
Date: 2026-04-08
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import time
from dataclasses import asdict, dataclass
from typing import Any, cast

import sys

import numpy as np
import torch

# Make sibling subdirs (mnist/, imagenet/) importable when this file is run from
# anywhere in code/ or as `python audit/pipeline.py`.
_CODE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _CODE_ROOT not in sys.path:
    sys.path.insert(0, _CODE_ROOT)

from imagenet.plugin_sweep import (
    DEVICE,
    TransformDataset,
    compute_certificate,
    load_imagenet_val,
    load_pretrained_model,
    maurer_constant,
)
from mnist.neural_network_experiment import load_pretrained_model as load_classic_model


WITNESSES = [
    {
        "family": "Modern CNN",
        "display_name": "ConvNeXt-Large",
        "loader": "extended",
        "arch_key": "convnext_large",
        "batch_size": 16,
    },
    {
        "family": "Vision Transformer",
        "display_name": "ViT-L/16",
        "loader": "extended",
        "arch_key": "vit_large_patch16_224",
        "batch_size": 8,
    },
    {
        "family": "Swin",
        "display_name": "Swin-Tiny",
        "loader": "extended",
        "arch_key": "swin_tiny_patch4_window7_224",
        "batch_size": 64,
    },
    {
        "family": "Classic CNN",
        "display_name": "EfficientNet-B0",
        "loader": "classic",
        "arch_key": "efficientnet_b0",
        "batch_size": 64,
    },
    {
        "family": "Classic CNN",
        "display_name": "ResNet-18",
        "loader": "classic",
        "arch_key": "resnet18",
        "batch_size": 64,
    },
]

SIGMA = 0.001
N_S0 = 20_000
N_S1 = 15_000
# DEPRECATED for Route-A theorem-level use: this is the Phase-27 five-witness
# split (0.125 / 5). The proof-correct Phase-28 allocation is a Bonferroni
# union bound over the full 80-configuration selection pool, giving
# delta_pb,lambda = 0.125 / 80 ≈ 1.5625e-3 per configuration (see
# solveall-proof-post.tex Section 11, S_1-side hardening).
#
# New Route-A scripts should NOT import DELTA_PB from this module.
# audit_runner.py defines DELTA_PB_PER_CONFIG locally
# to avoid silently inheriting the Phase-27 value. Retained here so the
# pre-Phase-28 pilot / crc_h100 / h200 scripts and their frozen JSON
# artifacts remain bit-reproducible.
DELTA_PB = 0.025
DELTA_CERT_MC = 0.025
ETA_NUM = 1e-10
ALPHA_FAMILYWISE = 0.05


@dataclass
class WitnessAuditResult:
    family: str
    display_name: str
    arch_key: str
    loader: str
    batch_size: int
    sigma_post: float
    finetune: bool
    kl_value: float
    certificate_mc_draws: int
    audit_mc_draws: int
    delta_pb: float
    delta_cert_mc: float
    delta_audit_mc: float
    eta_num: float
    parameter_count: int
    cert_empirical_risk_mean: float
    cert_empirical_risk_draws: list[float]
    certificate_value: float
    deterministic_audit_error: float
    audit_loss_draws: list[float]
    audit_loss_mean: float
    audit_mc_half_width: float
    audit_statistical_half_width: float
    audit_total_half_width: float
    audit_interval: list[float]
    certificate_runtime_sec: float
    audit_runtime_sec: float


def hoeffding_half_width(num_events: int, delta: float, sample_size: int) -> float:
    return math.sqrt(math.log((2.0 * num_events) / delta) / (2.0 * sample_size))


def stable_sha256_int_list(values: list[int]) -> str:
    payload = ",".join(str(v) for v in values).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def evaluate_stochastic_with_draws(
    model: torch.nn.Module,
    data_loader: torch.utils.data.DataLoader,
    sigma_post: float,
    n_samples: int,
) -> tuple[float, list[float]]:
    model.eval()
    original_params = {name: p.detach().clone() for name, p in model.named_parameters()}
    draw_losses: list[float] = []

    for _ in range(n_samples):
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

    with torch.no_grad():
        for name, p in model.named_parameters():
            p.copy_(original_params[name])

    return float(np.mean(draw_losses)), draw_losses


def evaluate_deterministic(
    model: torch.nn.Module,
    data_loader: torch.utils.data.DataLoader,
) -> float:
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for inputs, targets in data_loader:
            inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
            outputs = model(inputs)
            _, predicted = outputs.max(1)
            correct += predicted.eq(targets).sum().item()
            total += targets.size(0)
    return 1.0 - (correct / total)


def build_split_indices(n_total: int, seed: int) -> dict[str, list[int]]:
    np.random.seed(seed)
    indices = np.random.permutation(n_total).tolist()
    s0_indices = indices[:N_S0]
    s1_indices = indices[N_S0:N_S0 + N_S1]
    audit_indices = indices[N_S0 + N_S1:]
    return {
        "full_permutation": indices,
        "s0_indices": s0_indices,
        "s1_indices": s1_indices,
        "audit_indices": audit_indices,
    }


def load_classic_transform_dataset(raw_dataset, indices: list[int]):
    transforms = __import__("torchvision.transforms", fromlist=["transforms"]).transforms

    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    return TransformDataset(raw_dataset, transform, indices)


def load_witness_model_and_dataset(raw_dataset, witness: dict[str, Any], split_indices: dict[str, list[int]]):
    if witness["loader"] == "extended":
        model, parameter_count, transform = load_pretrained_model(witness["arch_key"])
        cert_ds = TransformDataset(raw_dataset, transform, split_indices["s1_indices"])
        audit_ds = TransformDataset(raw_dataset, transform, split_indices["audit_indices"])
    else:
        model, parameter_count = load_classic_model(witness["arch_key"])
        cert_ds = load_classic_transform_dataset(raw_dataset, split_indices["s1_indices"])
        audit_ds = load_classic_transform_dataset(raw_dataset, split_indices["audit_indices"])
    return model, parameter_count, cert_ds, audit_ds


def certify_pairs(results: list[WitnessAuditResult]) -> dict[str, Any]:
    sorted_results = sorted(results, key=lambda r: r.certificate_value)
    certified_pairs = []
    uncertified_pairs = []
    for i in range(len(sorted_results)):
        for j in range(i + 1, len(sorted_results)):
            left = sorted_results[i]
            right = sorted_results[j]
            separated = left.audit_interval[1] < right.audit_interval[0]
            pair = {
                "left": left.display_name,
                "right": right.display_name,
                "left_B_cert": left.certificate_value,
                "right_B_cert": right.certificate_value,
                "left_interval": left.audit_interval,
                "right_interval": right.audit_interval,
                "separated": separated,
            }
            if separated:
                certified_pairs.append(pair)
            else:
                uncertified_pairs.append(pair)

    total_pairs = len(sorted_results) * (len(sorted_results) - 1) // 2
    certified_count = len(certified_pairs)
    tau_lower_bound = (2.0 * certified_count / total_pairs) - 1.0
    return {
        "sorted_by_certificate": [r.display_name for r in sorted_results],
        "certified_pair_count": certified_count,
        "total_pairs": total_pairs,
        "tau_a_lower_bound": tau_lower_bound,
        "certified_pairs": certified_pairs,
        "uncertified_pairs": uncertified_pairs,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sisyphus-created high-precision Route-A five-witness audit"
    )
    parser.add_argument("--seed", type=int, default=123)
    parser.add_argument("--audit-mc-draws", type=int, default=2000)
    parser.add_argument("--cert-mc-draws", type=int, default=10)
    parser.add_argument(
        "--output",
        type=str,
        default=os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "figures",
            "audit_pipeline.json",
        ),
    )
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    print("=" * 80)
    print("SISYPHUS ROUTE-A HIGH-PRECISION FIVE-WITNESS AUDIT")
    print("=" * 80)
    print(f"Device: {DEVICE}")
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"audit_mc_draws = {args.audit_mc_draws}")
    print(f"cert_mc_draws = {args.cert_mc_draws}")

    raw_dataset = load_imagenet_val()
    split_indices = build_split_indices(len(raw_dataset), args.seed)
    audit_size = len(split_indices["audit_indices"])
    print(f"audit_size = {audit_size}")

    audit_statistical_half_width = hoeffding_half_width(len(WITNESSES), ALPHA_FAMILYWISE, audit_size)
    audit_mc_half_width_target = 0.0102

    results: list[WitnessAuditResult] = []

    for witness in WITNESSES:
        print("-" * 80)
        print(f"Running witness: {witness['display_name']}")
        model, parameter_count, cert_ds, audit_ds = load_witness_model_and_dataset(raw_dataset, witness, split_indices)
        cert_loader = torch.utils.data.DataLoader(
            cert_ds,
            batch_size=witness["batch_size"],
            shuffle=False,
            num_workers=4,
            pin_memory=True,
        )
        audit_loader = torch.utils.data.DataLoader(
            audit_ds,
            batch_size=witness["batch_size"],
            shuffle=False,
            num_workers=4,
            pin_memory=True,
        )

        cert_start = time.time()
        cert_mean, cert_draws = evaluate_stochastic_with_draws(
            model,
            cert_loader,
            SIGMA,
            args.cert_mc_draws,
        )
        cert_runtime_sec = time.time() - cert_start
        certificate_value = cast(
            float,
            compute_certificate(cert_mean, 0.0, N_S1, DELTA_PB, maurer_constant),
        )

        audit_start = time.time()
        audit_mean, audit_draws = evaluate_stochastic_with_draws(
            model,
            audit_loader,
            SIGMA,
            args.audit_mc_draws,
        )
        audit_runtime_sec = time.time() - audit_start
        deterministic_audit_error = evaluate_deterministic(model, audit_loader)
        audit_mc_half_width = hoeffding_half_width(1, DELTA_CERT_MC, args.audit_mc_draws)
        audit_total_half_width = audit_statistical_half_width + audit_mc_half_width
        audit_interval = [
            max(0.0, audit_mean - audit_total_half_width),
            min(1.0, audit_mean + audit_total_half_width),
        ]

        result = WitnessAuditResult(
            family=witness["family"],
            display_name=witness["display_name"],
            arch_key=witness["arch_key"],
            loader=witness["loader"],
            batch_size=witness["batch_size"],
            sigma_post=SIGMA,
            finetune=False,
            kl_value=0.0,
            certificate_mc_draws=args.cert_mc_draws,
            audit_mc_draws=args.audit_mc_draws,
            delta_pb=DELTA_PB,
            delta_cert_mc=DELTA_CERT_MC,
            delta_audit_mc=DELTA_CERT_MC,
            eta_num=ETA_NUM,
            parameter_count=parameter_count,
            cert_empirical_risk_mean=cert_mean,
            cert_empirical_risk_draws=cert_draws,
            certificate_value=certificate_value,
            deterministic_audit_error=deterministic_audit_error,
            audit_loss_draws=audit_draws,
            audit_loss_mean=audit_mean,
            audit_mc_half_width=audit_mc_half_width,
            audit_statistical_half_width=audit_statistical_half_width,
            audit_total_half_width=audit_total_half_width,
            audit_interval=audit_interval,
            certificate_runtime_sec=cert_runtime_sec,
            audit_runtime_sec=audit_runtime_sec,
        )
        results.append(result)

        print(
            f"B_cert={certificate_value:.6f} audit_mean={audit_mean:.6f} "
            f"audit_mc_half_width={audit_mc_half_width:.6f} "
            f"target_ok={audit_mc_half_width <= audit_mc_half_width_target}"
        )

        del model
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    certification = certify_pairs(results)

    payload = {
        "created_by": "Sisyphus / GPT-5.4 xHigh OpenCode workflow",
        "created_at": "2026-04-08",
        "script": os.path.basename(__file__),
        "purpose": "Standalone high-precision Route-A five-witness audit",
        "split": {
            "seed": args.seed,
            "n_total": len(raw_dataset),
            "n_s0": N_S0,
            "n_s1": N_S1,
            "n_audit": audit_size,
            "permutation_sha256": stable_sha256_int_list(split_indices["full_permutation"]),
            "s0_sha256": stable_sha256_int_list(split_indices["s0_indices"]),
            "s1_sha256": stable_sha256_int_list(split_indices["s1_indices"]),
            "audit_sha256": stable_sha256_int_list(split_indices["audit_indices"]),
            "full_permutation": split_indices["full_permutation"],
            "s0_indices": split_indices["s0_indices"],
            "s1_indices": split_indices["s1_indices"],
            "audit_indices": split_indices["audit_indices"],
        },
        "route_a_targets": {
            "audit_mc_half_width_target_for_C9": 0.0102,
            "audit_mc_half_width_target_for_tau1_subfamily": 0.0037,
            "alpha_familywise": ALPHA_FAMILYWISE,
        },
        "results": [asdict(r) for r in results],
        "certification": certification,
    }

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print("=" * 80)
    print(f"Saved audit artifact: {args.output}")
    print(
        f"Certified pairs: {certification['certified_pair_count']}/"
        f"{certification['total_pairs']} | tau_a >= {certification['tau_a_lower_bound']:.6f}"
    )
    print("=" * 80)


if __name__ == "__main__":
    main()
