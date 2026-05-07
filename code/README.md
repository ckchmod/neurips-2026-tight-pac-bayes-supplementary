# Code

This directory contains the 9 Python sources used to produce the results
reported in the main paper, organized into 5 topic-aligned subdirectories.
All identifiers (author names, emails, filesystem usernames, institutional
affiliations) have been stripped.

## Layout

```
code/
├── README.md              # this file
├── requirements.txt       # pinned dependencies (pip)
├── theory/
│   └── certificate_simulation.py    # theoretical klinv routine + plug-in vs certified
├── mnist/
│   └── neural_network_experiment.py # MNIST 10/10 plug-in non-vacuity (proof note Section 12.2 / Remark 8.5)
├── imagenet/
│   ├── plugin_sweep.py              # 80-config plug-in sweep over Lambda_80
│   └── statistical_inference.py     # Lambda* 40-config Hoeffding+Bonferroni / jackknife (Remark 12.3)
├── audit/
│   ├── pipeline.py                  # shared module: WITNESSES, splits, model loaders, eB
│   ├── hardware_config.py           # 3xH100 DataLoader/batch-size profile
│   ├── runner.py                    # Phase-29 audit-run orchestrator
│   └── shard_worker.py              # per-shard Gibbs-sampling worker
└── visualization/
    └── render_figures.py            # regenerates the 19 PNGs from the JSON artifacts
```

## What each script does

| Path | Purpose | Inputs | Outputs |
|------|---------|--------|---------|
| `theory/certificate_simulation.py` | Theoretical-side certificate simulation: kl-inverse routine, Maurer-constant computation, plug-in vs certified comparison on synthetic posteriors. | (none — synthetic) | console output |
| `mnist/neural_network_experiment.py` | Trains a 784-600-600-10 stochastic NN on MNIST and computes plug-in / certified PAC-Bayes-kl bounds. | MNIST (auto-downloaded by torchvision on first run) | `results/plugin_sweep/plugin_classic.json`; `figures/fig5*.png`-`figures/fig7*.png` |
| `imagenet/plugin_sweep.py` | Computes plug-in PAC-Bayes-kl values for all 80 configurations of $\Lambda_{80}$ (10 architectures x 4 sigma x 2 fine-tune). Loads pretrained checkpoints via timm/torchvision. | ImageNet-1K validation split (auto-downloaded from HuggingFace Hub) | `results/plugin_sweep/plugin_extended_80.json` |
| `imagenet/statistical_inference.py` | $\Lambda^\star$ 40-configuration no-fine-tune subset: Hoeffding+Bonferroni simultaneous CIs, jackknife stability of Kendall $\tau$ (Remark 12.3 of the proof note). | `results/plugin_sweep/{plugin_classic,plugin_extended_80}.json` | console output (statistical certification table) |
| `audit/pipeline.py` | Shared module: the `WITNESSES` table (5 architectures x {sigma=0.001, no-fine-tune}), $\sigma$ constant, deterministic split index construction, per-architecture model+dataset loader, audit-side empirical-Bernstein computation. | (imported by audit/* siblings) | (module — no direct outputs) |
| `audit/hardware_config.py` | 3xH100 hardware profile (DataLoader workers, batch sizes, prefetch). Does NOT change witness identities, $\sigma$, split logic, certificate formulas, or audit formulas. | (imported by `audit/runner.py` and `audit/shard_worker.py`) | (module) |
| `audit/runner.py` | Phase-29 audit-run orchestrator. Spawns per-shard workers, aggregates per-shard outputs into a single audit JSON. Implements the proof-correct Bonferroni budget split ($\alpha=0.05$, $\alpha_H=0.025$, $\delta_{\text{audit,mc},\lambda}=0.005$ per witness). | ImageNet-1K validation split | `results/audit/final_audit.json` (canonical), `results/audit/per_shard/*` |
| `audit/shard_worker.py` | Per-shard worker invoked by the runner. Samples $\theta_j \sim Q_\lambda = \mathcal{N}(w^{\text{ref}}_\lambda, \sigma^2 I)$, evaluates the empirical audit Gibbs loss on the full $n_2 = 15{,}000$ audit subset, writes incremental JSON checkpoints. | (subprocess; receives args from `audit/runner.py`) | one JSON per `(witness, shard)` under `results/audit/per_shard/` |
| `visualization/render_figures.py` | Regenerates `figures/fig*.png` from the JSON artifacts. | `results/plugin_sweep/{plugin_classic,plugin_extended_80}.json` | `figures/fig*.png` |

## Module dependency graph

```
audit/runner.py
  -> audit/pipeline.py            (WITNESSES, build_split_indices, load_witness_model_and_dataset, SIGMA, eB helpers)
  -> audit/hardware_config.py     (CRC_H100_* throughput profile; re-exports WITNESSES with per-arch batch sizes)
       -> audit/pipeline.py
  -> imagenet/plugin_sweep.py     (DEVICE, load_imagenet_val, compute_certificate, maurer_constant)
  -> (subprocess) audit/shard_worker.py
                     -> audit/pipeline.py
                     -> audit/hardware_config.py
                     -> imagenet/plugin_sweep.py

audit/pipeline.py
  -> imagenet/plugin_sweep.py     (DEVICE, load_imagenet_val, compute_certificate, maurer_constant, load_pretrained_model, TransformDataset)
  -> mnist/neural_network_experiment.py  (load_pretrained_model as load_classic_model)

imagenet/statistical_inference.py
  -> reads results/plugin_sweep/plugin_classic.json
  -> reads results/plugin_sweep/plugin_extended_80.json

visualization/render_figures.py
  -> reads results/plugin_sweep/plugin_classic.json
  -> reads results/plugin_sweep/plugin_extended_80.json
  -> writes figures/fig*.png

theory/certificate_simulation.py
  -> standalone (numpy/scipy/matplotlib)
```

Cross-subdir imports use a small `sys.path` insertion at the top of each
cross-importing file (`audit/*` and `audit/pipeline.py`); no Python package
or `pip install` is required to run individual scripts. The shipped
`requirements.txt` lists pinned dependencies for the GPU experiments.

## Entry points

```bash
# From the supplementary root (one level above code/):
pip install -r code/requirements.txt

# Theoretical simulation (CPU, seconds):
python code/theory/certificate_simulation.py

# MNIST experiment (CPU or single GPU, minutes):
python code/mnist/neural_network_experiment.py

# ImageNet 80-config plug-in sweep (single GPU, hours):
python code/imagenet/plugin_sweep.py

# Lambda* 40-configuration statistical certification (CPU, seconds — reads plug-in JSONs):
python code/imagenet/statistical_inference.py

# Phase-29 audit run (3xH100 cluster, ~38 hours):
python code/audit/runner.py --mode arc --gpu-ids 0 1 2
# OR locally for smoke-testing on a single GPU:
python code/audit/runner.py --mode local

# Regenerate all figures from existing JSON artifacts (CPU, seconds):
python code/visualization/render_figures.py
```

## Reproducibility note

The single audit JSON `results/audit/final_audit.json` plus the proof note
`proof/proof.pdf` are sufficient to externally re-verify the audit-side
closure (C = 9 of 10 concordant pairs, Kendall $\tau_a \ge 0.8$) **without
rerunning the GPU pipeline**. The JSON logs the master seed $b_0 = 123$, the
per-shard derived seeds, and every quantity that enters the Theorem 9.1
lower bound. End-to-end re-running of `audit/runner.py` requires GPU
resources comparable to the original Phase-29 run (3xNVIDIA H100 80GB HBM3,
≈38 hours wall-clock).
