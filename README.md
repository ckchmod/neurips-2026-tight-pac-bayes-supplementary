# Supplementary Material — Towards Tight PAC-Bayes Bounds for Deep Neural Networks using a Human-in-the-Loop Proof Writing Approach

This package contains the supplementary materials for the NeurIPS 2026 submission
*Towards Tight PAC-Bayes Bounds for Deep Neural Networks using a Human-in-the-Loop Proof Writing Approach*.

The materials are anonymized for double-blind review. Author identifiers,
filesystem usernames, email addresses, and institutional affiliations have been
stripped from all source files and review documents.

## Directory layout

```
.
├── README.md                       # this file
├── ENVIRONMENT.md                  # software / hardware environment
├── proof/
│   ├── proof.pdf                   # 27-page proof note (anonymized)
│   └── proof-diagram.pdf           # standalone proof-construction diagram
├── code/                           # 9 Python sources organized by topic (theory, mnist, imagenet, audit, visualization)
│   ├── README.md                   # per-file index, dependency graph, entry points
│   ├── requirements.txt            # pinned dependencies (pip)
│   ├── theory/                     # theoretical certificate routine
│   ├── mnist/                      # MNIST PAC-Bayes neural-network experiment
│   ├── imagenet/                   # ImageNet plug-in sweep + Lambda* statistical inference
│   ├── audit/                      # Phase-29 5-witness audit-side closure pipeline (4 files)
│   └── visualization/              # figure regeneration
├── results/                        # JSON artifacts produced by the experiments
│   ├── README.md                   # what each JSON is and which script produced it
│   ├── plugin_sweep/               # plug-in PAC-Bayes-kl evaluations
│   │   ├── plugin_classic.json     # 32 ImageNet (4 classic CNNs) + 10 MNIST configs
│   │   └── plugin_extended_80.json # 48 ImageNet configs (ViT-S/B/L, ConvNeXt-T/L, Swin-T)
│   └── audit/
│       ├── final_audit.json        # the certified audit-side closure JSON (referenced by name in proof.pdf)
│       └── per_shard/              # raw per-shard outputs from the 3xH100 run
├── figures/                        # 19 rendered PNG figures (flat directory)
│   ├── README.md                   # figure-by-figure index
│   └── fig*.png
└── reviews/                        # methodology / multi-round review documentation (32 phases)
    ├── README.md                   # phase-by-phase index
    ├── early-debate/               # Phases 1-13 multi-model debate transcripts
    ├── claim-checks/               # per-sub-claim review folders
    └── per-phase/
        ├── phase10–phase23 *.md    # individual review documents
        └── Phase-24 … Phase-32/    # later directory-organized phases
```

## Reproducibility

The single audit JSON `results/audit/final_audit.json` together with the
proof note `proof/proof.pdf` are sufficient to externally re-verify the
audit-side closure (5-witness pairwise concordance C = 9 / 10, Kendall
$\tau_a \ge 0.8$) **without rerunning the GPU pipeline**. The JSON contains
every quantity needed for the Theorem 9.1 lower-bound check: per-witness
draw counts $m_a$, Bessel-corrected sample variances $s_a^2$,
empirical-Bernstein half-widths, realized audit intervals, and the master
seed $b_0 = 123$ documented in the proof note's "Reproducibility envelope"
appendix.

Re-running the experiments end-to-end:

```bash
pip install -r code/requirements.txt

# Theoretical simulation (CPU, seconds):
python code/theory/certificate_simulation.py

# MNIST experiment (CPU or single GPU, minutes):
python code/mnist/neural_network_experiment.py

# ImageNet 80-config plug-in sweep (single GPU, hours):
python code/imagenet/plugin_sweep.py

# Lambda* 40-configuration statistical certification (CPU, seconds):
python code/imagenet/statistical_inference.py

# Phase-29 audit run (3xNVIDIA H100 80GB HBM3, ~38 hours):
python code/audit/runner.py --mode arc --gpu-ids 0 1 2

# Regenerate all combined figures from existing JSON artifacts (CPU, seconds):
python code/visualization/render_figures.py
```

See `code/README.md` for the per-file purpose, dependency graph, and
detailed entry-point usage.

## Software / hardware

See `ENVIRONMENT.md`.

## Methodology documentation

See `reviews/README.md` for a phase-by-phase index of the 32 review rounds
referenced in the methodology section of the main paper. Materials include
external reviewer outputs (verbatim transcripts), per-agent adjudication
panel responses, response/rebuttal documents, and final-consensus reports.
