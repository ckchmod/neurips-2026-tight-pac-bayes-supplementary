# Results — JSON artifacts produced by the experiments

All numerical outputs of the experiments live here. Rendered figures are in
`../figures/`; the source scripts that produced these JSONs are in `../code/`.

## Layout

```
results/
├── README.md                              # this file
├── plugin_sweep/                          # plug-in PAC-Bayes-kl evaluations
│   ├── plugin_classic.json                # 32 ImageNet (4 classic CNN archs x 4 sigma x 2 ft) + 10 MNIST configs
│   └── plugin_extended_80.json            # 48 ImageNet configs covering ViT-S/B/L, ConvNeXt-T/L, Swin-T (combined with plugin_classic = full 80-config Lambda_80)
└── audit/                                 # Phase-29 5-witness audit run
    ├── final_audit.json                   # canonical certified audit-side closure JSON (the artifact referenced by name in the proof note)
    └── per_shard/                         # raw per-shard outputs from the 3xH100 run
        ├── witness_00_convnext_large/
        │   ├── witness_00_convnext_large_shard_00.json
        │   ├── witness_00_convnext_large_shard_01.json
        │   └── witness_00_convnext_large_shard_02.json
        ├── witness_01_vit_large_patch16_224/
        ├── witness_02_swin_tiny_patch4_window7_224/
        ├── witness_03_efficientnet_b0/
        └── witness_04_resnet18/
```

## Provenance

| File | Produced by | Consumed by |
|------|-------------|-------------|
| `plugin_sweep/plugin_classic.json` | `code/mnist/neural_network_experiment.py` | `code/imagenet/statistical_inference.py`, `code/visualization/render_figures.py` |
| `plugin_sweep/plugin_extended_80.json` | `code/imagenet/plugin_sweep.py` | `code/imagenet/statistical_inference.py`, `code/visualization/render_figures.py` |
| `audit/final_audit.json` | `code/audit/runner.py` (aggregates `audit/per_shard/*`) | (terminal artifact — referenced by the proof note's "Reproducibility envelope" appendix) |
| `audit/per_shard/witness_*/witness_*_shard_*.json` | `code/audit/shard_worker.py` (one per (witness, shard) tuple) | `code/audit/runner.py` (aggregator) |

## Verifying the audit-side closure from `final_audit.json` alone

`final_audit.json` contains every quantity needed to externally re-verify
the audit-side closure $\tau_a(B_{\text{cert}}, L_{\mathcal{D}}) \ge 0.8$
without rerunning the GPU pipeline:

- per-witness sample mean $\hat L_T^{(m_a)}(Q_\lambda)$
- per-witness Bessel-corrected sample variance $s_a^2(\lambda)$
- per-witness empirical-Bernstein half-width $\varepsilon^{\mathrm{eB}}_{\mathrm{audit,mc}}(\lambda)$
- realized audit interval $I_\lambda$
- master seed $b_0 = 123$ and per-shard derived integer seeds
- realized pairwise concordance count $C = 9$

The verification can be done in a few dozen lines using only `numpy` and
the formulas restated in Section 12 of the proof note (`../proof/proof.pdf`).
