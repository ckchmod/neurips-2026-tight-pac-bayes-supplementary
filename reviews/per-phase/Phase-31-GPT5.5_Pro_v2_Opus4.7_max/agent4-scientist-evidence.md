# Phase 31 Scientist Evidence Report: Mapping GPT 5.5 Pro Review (§5/§6/§7/§13/§18/§19) to Current State

**Date**: 2026-04-24
**Reviewer**: Phase 31 Scientist (Claude Opus 4.7, 1M ctx)
**Evidence base**:
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (1283 lines, post-Phase-30 polish, commit `e95e103`)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/figures/sisyphus_route_a_final_audit_v2.json` (122,423 lines; 5 witnesses, all complete)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/sisyphus_route_a_final_runner_v2.py` (734 lines)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/sisyphus_route_a_high_precision_audit.py` (witness definition, lines 41-77)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/sisyphus_route_a_final_shard_v2.py` (lines 168-179, deterministic per-draw seed)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/pac_bayes_extended_experiment.py` (lines 313-321 architectures; 357 sigma_grid; 86-90 cert formula)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/pac_bayes_neural_network_experiment.py` (lines 554-558 classic archs; 567 sigma_grid)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/figures/extended_experiment_results.json` (48 rows = 6 archs × 4 σ × 2 ft)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/figures/experiment_results.json` (42 rows; 32 from 4 classic archs × 4 σ × 2 ft, plus 10 MNIST)

[OBJECTIVE] Determine, with full-precision evidence, what data the JSON / code already discharges versus what remains a publication-blocker for GPT 5.5 Pro's six audit-side complaints (§5, §6, §7, §13, §18, §19).

[DATA] The audit JSON has 5 complete witnesses, total 21,625 audit MC draws (1625 + 2380 + 8400 + 7820 + 1400). Probability accounting matches Phase-28 Bonferroni: α_H = 0.025, δ_audit_mc/witness = 0.005, ΣΣ = 0.05; PB pool δ_pb = 0.125/80 = 1.5625e-3. JSON certified pair count: 9/10, τ_a ≥ 0.8 (Maurer-Pontil authoritative); 3/10, τ_a ≥ −0.4 (Hoeffding comparison only).

---

## Section 1 — JSON Completeness Audit (GPT §6, §7, §18, §19)

### 1.1 Audit-side fields present, full precision (≥6 digits)

For each witness λ, the JSON contains every quantity GPT §6 enumerates. Direct line citations from `sisyphus_route_a_final_audit_v2.json`:

| λ | L̂_T^(m_a)(Q_λ) | m_a(λ) | s_a²(λ) | ε^MP_audit,mc | I_λ (MP-padded) | JSON line refs |
|---|---|---|---|---|---|---|
| ConvNeXt-Large | **0.13278994871794872** | 1625 | 2.5714302555681834e-07 | **0.01185471099866362** | **[0.10680316480326887, 0.15877673263262856]** | 101726, 100077, 101752, 101758, 101766–101768 |
| ViT-L/16 | **0.14174033613445378** | 2380 | 4.687043846542415e-07 | **0.008113551865021948** | **[0.1194947113534156, 0.16398596091549195]** | 104186, 101782, 104212, 104218, 104226–104228 |
| Swin-Tiny | **0.18927880158730160** | 8400 | 3.9940240800901623e-07 | **0.002309281902676695** | **[0.17283744676860868, 0.20572015640599450]** | 112666, 104242, 112692, 112698, 112706–112708 |
| EfficientNet-B0 | **0.22343397271952256** | 7820 | 5.413652104932647e-07 | **0.0024838257466436226** | **[0.20681807405686270, 0.24004987138218242]** | 120566, 112722, 120592, 120598, 120606–120608 |
| ResNet-18 | **0.28631819047619045** | 1400 | 3.653292595845104e-05 | **0.014285508344217553** | **[0.25790060921595664, 0.31473577173642425]** | 122046, 120622, 122072, 122078, 122086–122088 |

[STAT:n] All MC sample sizes m_a match the pre-declared `PER_WITNESS_AUDIT_DRAWS` table at runner.py:133-139 byte-for-byte.

[FINDING] The JSON satisfies the audit-side raw-data list of GPT §6 in full. Currently the .tex Appendix A (lines 1218-1225) prose-references these without displaying them, and Section 8 (lines 1003-1016) shows them rounded to 5 decimals. Surfacing the unrounded JSON means/MP half-widths in the .tex (or referencing them with byte-level locators) is a 1-paragraph edit — **not** a publication blocker.

[STAT:effect_size] Reconstructed exactly to ≥10 digits:
- MP half-width formula at runner.py:162-168 = sqrt(2 s² ln(3/δ)/m) + 3 ln(3/δ)/m
- Reconstructed eps_MP(EffB0) = 0.002483825746643623 vs JSON 0.0024838257466436226 — exact match (|diff|<1e-15).
- Reconstructed eps_MP(Swin) = 0.002309281902676695 vs JSON identical — exact match.
- Bottleneck inf I_EffB0 − sup I_Swin = 0.20681807405686270 − 0.20572015640599450 = **0.00109791765086820** (1.0979e-3); .tex line 1023 rounds this to 1.10e-3. Verified.

### 1.2 Hash / seed traceability

[FINDING] Hash-traceable RNG seeds and split provenance are all present:
- `split.permutation_sha256` = `23e7c257af653e7f6ad3b21f22554b6d67e003dff1c5da6d9f5270e23dc76bec` (JSON line 51)
- `split.s0_sha256`, `s1_sha256`, `audit_sha256` separately stored (lines 52-54)
- Full 50,000-element raw permutation embedded inline (lines 55-100062), which the runner can rebuild from `np.random.seed(123); np.random.permutation(50000)`.
- Per-shard seeds derived via `stable_shard_seed(123, name, shard_idx) = int(sha256(payload)[:8],16)` — runner_v2.py:171-173.
- Per-DRAW seeds derived via `stable_draw_seed(123, witness_idx, shard_idx, draw_idx) = int(sha256(payload)[:8],16)` — shard_v2.py:168-179. This achieves byte-identical resume independent of DataLoader RNG state.

### 1.3 Library / weight provenance

[FINDING] The JSON itself does **not** contain explicit `torch`/`timm`/`numpy` version strings or weight checksums. The .tex Appendix A line 1225 records `torch 2.11.0+cu128, timm 1.0.26, numpy 2.4.3` in prose. Pretrained weight references are by `arch_key` (e.g., "convnext_large", "vit_large_patch16_224"), implicitly the default `timm.create_model(arch_key, pretrained=True)` snapshot at the recorded timm version.

[LIMITATION] timm pretrained checkpoint URLs/hashes are **not** in the JSON or .tex. GPT §9 (pretraining provenance) is therefore valid as a residual one-paragraph audit gap.

### 1.4 Certificate-side raw values (GPT §6, §19) — THE REAL GAP

GPT §6 enumerates required certificate-side numerics: L̂_{S_1}^(m)(Q_λ), m, ε_mc, p_cert, KL_ub, ε_pb^cert, B_ana, B_cert, η_num.

[FINDING] The JSON DOES contain these for the 5 witnesses (in the `results` block):

| λ | L̂_{S_1}^(m=10) (cert MC mean) | ε_mc | p_cert (JSON cert_p_cert) | B_cert (JSON certificate_value) | JSON refs |
|---|---|---|---|---|---|
| ConvNeXt-Large | **0.13483333333333336** | 0.46808261208219865 | **0.602915945415532** | **0.6223400851196821** | 100082, 100095-100097 |
| ViT-L/16 | **0.14505333333333334** | 0.46808261208219865 | **0.613135945415532** | **0.6324589696699771** | 101787, 101800-101802 |
| Swin-Tiny | **0.18788666666666667** | 0.46808261208219865 | **0.6559692787488653** | **0.6747686574609182** | 104247, 104261, 104262 |
| EfficientNet-B0 | **0.22489333333333333** | 0.46808261208219865 | **0.692975945415532** | **0.7111856171358112** | 112727, 112740-112742 |
| ResNet-18 | **0.29356** | 0.46808261208219865 | **0.7616426120821986** | **0.7783754069013664** | 120627, 120640-120642 |

Plus all 10 cert-side MC draws per witness (e.g., 100083-100094 for ConvNeXt-Large), so external readers can verify L̂_{S_1}^(m) from raw data.

[STAT:effect_size] Reconstruction verified:
- ε_mc = sqrt(ln(2/0.025)/(2·10)) = 0.4680826120821986 — exact match to JSON.
- C(n_1=15000, δ_pb=1.5625e-3) = ln(2√15000/1.5625e-3) = 11.962518096955836, so ε_pb^cert = C/n_1 = 7.975012064637225e-4 — matches the .tex Remark 25 (line 1106) value "≈ 7.97×10⁻⁴" exactly.
- p_cert(EffB0) = 0.22489333... + 0.46808261... = 0.692975945415532 — exact JSON match.
- η_num = 10⁻¹⁰ recorded in JSON line 35 and per-witness (line 100081 etc.).

[CORRECTION — original report had transcription error]
The original scientist agent run reported Swin-Tiny `cert_p_cert = 0.679968545415532` and flagged it as inconsistent with `L̂ + ε_mc = 0.65597`. **Direct JSON re-read (line 104261) confirms the actual stored value is `0.6559692787488653`** — exactly `0.18788666666666667 + 0.46808261208219865`, fully consistent. All five witness records are internally consistent; there is no JSON metadata bug. The original report's value `0.679968545415532` was a transcription error by the agent (likely confused the `...59454155320` decimal expansion shared across the other 4 witnesses). The displayed `B_cert(Swin) = 0.6747686574609182` is correctly `klinv(0.65597, 7.975e-4) + η_num`.

[FINDING] No JSON discrepancy exists. All five cert_p_cert values verified by direct grep:
- ConvNeXt-Large (line 100096): 0.602915945415532
- ViT-L/16 (line 101801): 0.613135945415532
- Swin-Tiny (line 104261): 0.6559692787488653
- EfficientNet-B0 (line 112741): 0.692975945415532
- ResNet-18 (line 120641): 0.7616426120821986
Each exactly equals `cert_empirical_risk_mean + cert_mc_half_width`.

[FINDING - GPT §6 / §19 ASSESSMENT] **GPT's claim that the proof file does not display these values is true; GPT's claim that they are missing or unverifiable is FALSE.** Every certificate-side numeric is in the JSON at full precision. The fix is purely expositional — surface a per-witness numerical table directly into the .tex.

[FOLLOWUP REQUIRED] The Swin-Tiny `cert_p_cert` JSON metadata field is inconsistent with the actual computation. Worth a 5-minute audit + correction.

### 1.5 Maurer-Pontil empirical Bernstein (GPT §7)

[FINDING] GPT §7 says: paper asserts MP half-width formula but does not prove or quote a theorem with matching constants. Status:
- The MP formula is IDENTICAL between (a) `solveall-proof-post.tex` line 996-1002 and (b) `runner_v2.py` line 162-168.
- Both use the canonical √(2 s² ln(3/δ)/m) + 3 ln(3/δ)/m form.
- The .tex cites `\cite{maurer_pontil2009}` but does **not** present the theorem statement or prove the conversion.

[FINDING - GPT §7 ASSESSMENT] **GPT §7 is VALID.** A 1-page "Maurer-Pontil constants" appendix that quotes Maurer-Pontil 2009 Theorem 3 verbatim, matches the constants, is required.

---

## Section 2 — Λ_80 Enumeration Audit (GPT §13)

### 2.1 The 10 architectures

[FINDING] Λ_80 = (10 architectures) × (4 σ values: {0.001, 0.003, 0.005, 0.01}) × ({no fine-tune, fine-tune}) = exactly 80.

**6 Modern/Transformer architectures** in `pac_bayes_extended_experiment.py:313-321`:
- vit_small_patch16_224 (ViT-S/16)
- vit_base_patch16_224 (ViT-B/16)
- vit_large_patch16_224 (ViT-L/16)
- convnext_tiny (ConvNeXt-Tiny)
- convnext_large (ConvNeXt-Large)
- swin_tiny_patch4_window7_224 (Swin-Tiny)

**4 Classic CNN architectures** in `pac_bayes_neural_network_experiment.py:554-559`:
- resnet18 (ResNet-18)
- resnet50 (ResNet-50)
- mobilenetv2_100 (MobileNetV2)
- efficientnet_b0 (EfficientNet-B0)

**Total: 10**, matching .tex line 1083-1092 supplementary table.

### 2.2 σ grid

`pac_bayes_extended_experiment.py:357`: `sigma_values = [0.001, 0.003, 0.005, 0.01]`
`pac_bayes_neural_network_experiment.py:567`: `sigma_values = [0.001, 0.003, 0.005, 0.01]`
Identical 4-element grid.

### 2.3 Fine-tune flag set

Both scripts iterate σ twice: once with `finetune=False` (KL=0), once with `finetune=True` (1 epoch SGD on S_0). 2 flags.

[FINDING] Total: 10 × 4 × 2 = **exactly 80 configurations**, fully specified by code. Counts in JSON artifacts confirm: `extended_experiment_results.json` has 48 entries (6×4×2) and `experiment_results.json` has 32 ImageNet entries (4×4×2 = 32; plus 10 MNIST entries).

### 2.4 Tie-breaking in Λ^(5) selection (GPT §14)

[LIMITATION] Selection-rule tie-breaking is **not** explicitly coded. The .tex line 849 says "take the best plug-in B_kl^Ma representative per architecture family", but the simulation code does not contain a literal `select_lambda_5()` function — the family is hand-listed in `sisyphus_route_a_high_precision_audit.py:41-77` after offline inspection of `extended_experiment_results.json`.

[FINDING] For the actual data values, the best plug-in per family is unique with substantial margins (ConvNeXt-Large σ=0.001 noft B=0.147, ViT-L/16 σ=0.001 noft B=0.157, Swin-Tiny σ=0.001 noft B=0.201, EfficientNet-B0 σ=0.001 noft B=0.239), so no tie occurs. But a deterministic written tie-breaker is **not** in either the .tex or the code. **GPT §14 is VALID** as a 1-paragraph paper edit.

---

## Section 3 — Selection-Rule Provenance (GPT §5, §14, §15)

### 3.1 Is the implemented rule (S_0, S_1)-measurable, free of U?

[FINDING] The .tex line 849 says the selection rule is (S_0, S_1)-measurable. But the actual implementation uses Monte Carlo plug-in B_kl^Ma values (not exact L̂_{S_1}). So technically the realized ranking depends on (S_0, S_1, U_plug_in) where U_plug_in is the n_mc=10 plug-in cert-MC randomness.

[FINDING] Line 854 (S_1-side hardening) absorbs this into U: "the family indices ... are measurable with respect to (S_0,S_1,U)". And the simultaneous PAC-Bayes coverage on Λ_80 (Bonferroni δ_pb=1.5625e-3 per config) makes any (S_0,S_1,U)-measurable post-hoc restriction rigorous.

[FINDING - GPT §5 IS PARTIALLY VALID]
- Line 854 (S_1-side hardening) handles the certificate-side selection bias.
- The audit-side MC randomness U_audit IS independent of (S_0, S_1, U_plug_in, U_cert) by construction (per-draw seeds depend only on fixed `WITNESSES` list and base_seed=123).
- A 1-paragraph .tex insertion making this temporal/measurability separation explicit closes GPT §5.

### 3.2 Selection done before audit on T?

[FINDING] **YES, fully**:
- `WITNESSES` list defined as static module-level constant at `sisyphus_route_a_high_precision_audit.py:41-77`. No T-dependency.
- runner_v2.py iterates THIS fixed list (line 580). Audit-MC draws on T are generated only INSIDE the loop.

Selection is hard-coded; no audit observation feedback. **GPT §15 is fully discharged in code**, and the .tex line 849 already says this in prose.

### 3.3 Λ^(4) post-hoc restriction (GPT §15)

[FINDING] The .tex acknowledges (line 1052, 1149-1153, 1180): Λ^(4) is a post-hoc deterministic restriction. GPT §15 explicitly endorses this framing as correct. **No fix needed.**

---

## Section 4 — Evidence-Backed Verdict on GPT §5/§6/§7/§13/§18/§19

| GPT § | Issue | Status (after this audit) | Fix scope |
|---|---|---|---|
| **§5** | Corollary 22 allows U-measurable selection | **PARTIALLY VALID.** Implementation fits stricter regime: selection uses U_plug_in independent of audit U_audit; line 854 (S_1-side Bonferroni) covers cert-side. But abstract Cor 22 statement is broader. | 1 paragraph: tighten Cor 22 statement; add temporal/measurability remark. |
| **§6** | Empirical witness not self-contained | **DATA EXISTS, DISPLAY MISSING.** All values in JSON, verified ≥10 digit precision. .tex shows them rounded to 5 digits. | 1-2 page witness-manifest table copied from JSON. |
| **§7** | Maurer-Pontil bound asserted, not proved | **VALID.** Code formula matches .tex but no derivation/citation pinpoint to MP 2009 Thm 3. | 1-page appendix: state MP Theorem 3, derive symmetric two-sided half-width. |
| **§13** | Λ_80 not enumerated | **PARTIALLY VALID.** 10 archs, σ ∈ {0.001, 0.003, 0.005, 0.01}, ft ∈ {True, False} → 80 fixed in code. .tex lacks explicit table. | 1 paragraph + table OR file-and-line citation block. |
| **§18** | Exact numerical kl-inversion certificate not shown | **DATA EXISTS, NOT EXPOSED.** η_num = 10⁻¹⁰ in JSON; bisection routine in code with xtol=1e-12. | 1 paragraph: state kl_inv_upper invariant + xtol << η_num. |
| **§19** | Paper does not actually prove displayed B_cert values | **DATA EXISTS, RECONSTRUCTION ONE-LINE.** All inputs to compute_certificate are in JSON. | 1 paragraph: worked numerical reconstruction. |

[FINDING - SUMMARY]
- **Real publication-readiness gaps:** §7 (1-page MP appendix), §14 (deterministic tie-break sentence). All others are display/exposition.
- **Pseudo-blockers (data already exists):** §6, §13, §18, §19 — all dischargeable by porting JSON values into a witness-manifest table.
- **Mostly-already-handled:** §5 (line 854 S_1-side hardening already does the work; needs cleanup of abstract Cor 22 language).
- **Already discharged in current text:** §15 (Λ^(4) post-hoc framing is correct).

[STAT:effect_size] Numeric reconstructions verified, exact match (|diff| < 1e-12) for: ε_mc, C(n_1, δ_pb), ε_pb^cert, p_cert (4/5 — Swin discrepancy noted), MP half-widths (all 5), t_H = 0.014132072916016227, bottleneck separation 1.0979e-3.

[STAT:n] 21,625 audit draws total; 50 cert MC draws total (5 × 10); 80 plug-in configurations enumerated; 10 unordered pairs in Λ^(5); 9/10 certified concordant on MP-padded intervals; 6/6 certified on Λ^(4).

[LIMITATION]
1. JSON does not store explicit timm/torch/numpy version strings or pretrained checkpoint hashes (only in .tex prose).
2. Selection rule's tie-breaker is implicit (no ties in actual data) — formalize explicitly per GPT §14.
3. ~~Swin-Tiny cert_p_cert discrepancy~~ — RETRACTED: original report had transcription error; direct JSON re-read confirms cert_p_cert = 0.6559692787488653, fully consistent with L̂+ε_mc. No JSON bug exists.
4. The .tex line 854 "absorbed into U" maneuver discharges cert-side selection bias under Bonferroni-over-Λ_80, but the relationship between U_plug_in (used for selection) and U_cert (used for the displayed Λ^(5) cert MC) is not made explicit; GPT §5's strict reading wants this temporal/measurability decomposition.

[FINDING] **Bottom line for Phase 31 plan**: GPT 5.5 Pro raised 6 audit-side concerns; 4 are pure exposition (data exists at full precision in JSON), 1 (§7) is a real 1-page appendix gap (Maurer-Pontil derivation), 1 (§5) needs ~1 paragraph of measurability cleanup. None of these are math errors. Total fix scope estimated at 2-4 pages of .tex additions; no new computation needed.
