# Software and hardware environment

## MNIST and theoretical-simulation environment (small-scale)

- Python 3.11
- numpy >= 1.26, scipy >= 1.11
- matplotlib >= 3.8 (for figure regeneration only)
- No machine-learning framework required for the theoretical simulations
  (`code/pac_bayes_certificate_simulation.py`,
  `code/criterion3_statistical_inference.py`).

## MNIST neural-network experiment

- Python 3.11
- PyTorch 2.1+ (CPU is sufficient for the 784-600-600-10 network)
- torchvision 0.16+ (auto-downloads MNIST on first run)
- A single workstation-class GPU finishes one full sweep in well under an hour.

## ImageNet plug-in sweep (80-configuration)

- Python 3.10
- PyTorch 2.9.1+cu128
- torchvision 0.20.1
- timm 1.0.20 (architecture/checkpoint loader)
- huggingface-hub (for ImageNet-1K validation snapshot download)
- 1× NVIDIA RTX 3090 (24 GB) or comparable.
- Maximum certificate-evaluation wall-clock observed: 1,347 s per ImageNet
  configuration on RTX 3090.

## Phase-29 audit-side closure run (formal certified result)

- Python 3.10 with the same PyTorch / torchvision / timm versions as above.
- 3× NVIDIA H100 80GB HBM3 GPUs on a SLURM HPC cluster.
- Total wall-clock: 38.24 hours.
- Pre-declared per-witness audit Monte Carlo draw counts:
  m_a ∈ {1,625, 2,380, 8,400, 7,820, 1,400} for
  (ConvNeXt-Large, ViT-L/16, Swin-Tiny, EfficientNet-B0, ResNet-18) respectively.
- Master seed b₀ = 123. Per-shard derived seeds are logged inside
  `figures/final_audit.json` together with the realized audit-MC means and
  empirical-Bernstein half-widths.

## Reproducing the audit closure without GPU resources

The audit-side closure can be re-verified from `figures/final_audit.json`
alone, without rerunning the GPU pipeline. The JSON contains every quantity
that enters the Theorem 9.1 (Kendall lower-bound) check: per-witness sample
mean, Bessel-corrected sample variance, empirical-Bernstein half-width,
audit interval endpoints, and the master seed used to derive per-shard
sub-seeds. A short verification script that consumes `final_audit.json` and
recomputes the C = 9 concordant-pair count and τ_a ≥ 0.8 lower bound can be
written in a few dozen lines using only numpy and the formulas restated in
the proof note's Section 12 ("Audit Monte Carlo certification").
