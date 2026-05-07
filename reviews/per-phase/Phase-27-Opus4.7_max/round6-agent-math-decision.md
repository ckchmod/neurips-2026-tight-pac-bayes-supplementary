# Round 6 Agent Math — Decision on Options A / B / C

**Agent:** Claude Opus 4.7 (1M context) — round 6 math decision maker
**Date:** 2026-04-16
**Task:** Decide between GPT-5.4 Pro's three "clean" protocol-hardening options (A/B/C) for the S_1-side family-selection concern in Phase 27 `solveall-proof-post.tex`.
**Mode:** ANALYSIS ONLY — no manuscript edits. This document proposes a manuscript change; it does not execute one.

---

## Executive summary

**DECISION: Option B** — union-bound PAC-Bayes coverage over the full Λ_80 sweep, keeping total PAC-Bayes budget at the current 0.125, δ_pb = 0.125/80 ≈ 1.5625×10⁻³ per config. The five witnesses remain a data-dependent selection from a pre-covered pool.

**Key numeric result:** Option B shifts each displayed B_cert upward by 0.002-0.0024, a uniform penalty of about 2-3 thousandths. All five witnesses remain strictly non-vacuous (max B_cert = 0.773) and all pairwise separations change by less than 3×10⁻⁴, so the Kendall-τ audit conclusion τ_a ≥ 0.8 is unaffected. Familywise confidence remains exactly 0.70, identical to Phase 27. No empirical rerun is required — the PAC-Bayes inequality covers all 80 configurations simultaneously regardless of which subset we subsequently display.

Option A cannot be stated honestly given the actual Phase 27 selection rule ("best plug-in per family over Λ_80 + ResNet-18 legacy"), which inherently uses S_1 via the plug-in B_kl^Ma values. Option C is mathematically clean but requires a full empirical rerun on a halved S_1 split, inflates ε_pb^cert by 1.92×, and offers no substantive advantage over Option B.

---

## Reference artifacts consulted

- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (Phase 27 revised proof note, lines 40-1096)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/external review/Phase-27-Opus4.7_max/round5-gpt54pro-response-after-phase27-fixes.md`
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/external review/Phase-27-Opus4.7_max/round3-opus-final-convergence.md` (self-correction SC1, plug-in-selection rule)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/figures/extended_experiment_results.json` (Λ_80 plug-in values, all 80 configs stored)

Phase 27 baseline numbers (current state):
- n_1 = 15,000 (stated in App. A concrete protocol)
- δ_pb = δ_mc = 0.025 per config, δ_num = 0, α = 0.05
- Total PAC-Bayes budget on displayed 5-config witness = 5 × 0.025 = 0.125
- Familywise confidence = 1 - (5×0.025 + 5×0.025 + 0.05) = 1 - 0.30 = 0.70
- C(n_1=15000, δ_pb=0.025) = ln(2·√15000/0.025) = 9.1899 (verified)
- ε_pb^cert = 9.1899/15000 = 6.1266×10⁻⁴ (verified; paper states ≈ 6.13×10⁻⁴)
- Displayed B_cert: 0.620, 0.630, 0.672, 0.709, 0.771

---

## Option A analysis — Freeze the 5 architectures independently of S_1

### What Option A requires

GPT-5.4 Pro's own framing: *"the five architectures were in fact frozen independently of the present S_1."* For Option A to be mathematically adequate, the selection of Λ^(5) must be a function of quantities that do not depend on S_1 — e.g., a prior architectural commitment, a pre-registered rule fixed on different data, or a literal list written down before S_1 was drawn.

### The factual obstruction

The Round 3 self-correction SC1 established the **accurate** Phase 27 selection rule:

> *"Best plug-in B_kl^Ma per architecture family over the full 80-configuration sweep Λ_80, plus ResNet-18 as a legacy Classic-CNN depth comparison."*

Step (i) of that rule — "best plug-in B_kl^Ma per architecture family" — requires computing B_kl^Ma(λ) = klinv(hat_L_{S_1}(Q_λ), ε_{Ma,λ}) for every λ ∈ Λ_80 and ranking within each family. These plug-in values use hat_L_{S_1} as the empirical risk estimate. So step (i) is a function of S_1 (and S_0, U). Step (ii) ("ResNet-18 legacy") is a pre-data architectural choice, but it only fixes 1 of 5 entries.

If we try to restate the rule in an S_1-independent form, we cannot reproduce the displayed set:
- "Largest ConvNeXt" → ConvNeXt-Large ✓
- "Largest ViT" → ViT-L/16 ✓
- "Only Swin" → Swin-Tiny ✓ (only Swin in the sweep)
- "Largest Classic CNN" → ResNet-50 (degenerate) or, dropping degenerates, ResNet-18 ✗ (but EfficientNet-B0 is also selected as Classic CNN)
- "Smallest Classic CNN" → MobileNetV2 ✗

No pre-data architectural predicate reproduces the specific pair {EfficientNet-B0, ResNet-18} among Classic CNNs without referencing the plug-in B_kl^Ma ranking (which depends on hat_L_{S_1}).

### Could we retroactively reframe?

One could imagine asserting: "the authors committed to these exact 5 architectures before drawing S_1." This is a **factual claim** about author workflow. It is not verifiable from the manuscript and, per the Phase 27 record and the simulation JSON layout, is not even accurately describable: the repo's `extended_experiment_results.json` contains B_kl^Ma plug-in values for all 80 configs, i.e. the selection pool was the full sweep, not a pre-data shortlist. Writing "frozen independently of S_1" in the manuscript would therefore amount to a post-hoc historical claim that contradicts the stored evidence.

### Option A verdict

Option A is mathematically sufficient **if and only if** the factual claim is true. It is not. Choosing A would require either (a) a dishonest assertion, or (b) rewriting the selection rule to something deliberately coarser (e.g. "one representative per family, tie-broken by parameter count") that we do not actually use and that does not in fact reproduce the Phase 27 choice.

**Not acceptable.** Violates user memory directive *"Solved-status claims must match the family where all criteria actually hold"* (feedback_criterion3_family_scope.md) and the honesty norm.

---

## Option B analysis — Simultaneously certificate-cover the full Λ_80 pool

### The mathematical argument

Theorem 3 (the cited Rivasplata-Maurer PAC-Bayes-kl inequality) applies to every measurable posterior kernel Q with a prior P independent of S_1. By union bound over the 80 posterior kernels {Q_λ : λ ∈ Λ_80} with individual failure budgets δ_{pb,λ}, the simultaneous event
$$
\bigcap_{\lambda \in \Lambda_{80}} E_{pb,\lambda}
$$
has failure probability at most Σ_λ δ_{pb,λ}. On this event, every posterior Q_λ in the sweep satisfies its kl-certificate bound simultaneously — including the 5 displayed witnesses.

Crucially, on the union-bound event, **any rule that selects a subset of Λ_80 as a function of (S_0, S_1, U)** yields a family whose certificates are all valid simultaneously, because the covering event was fixed before selection. The family-selection rule can therefore depend on S_1 through hat_L_{S_1} (plug-in B_kl^Ma) without adaptivity violation, because all 80 events are simultaneously guaranteed.

This is the standard "data-dependent selection from a uniformly-covered pool" pattern — exactly analogous to how one can select a best-test-set-performer from a union-bounded CV grid, or apply selective-inference-adjusted p-values.

### Exact Bonferroni arithmetic

**Keep total PAC-Bayes budget = 0.125** (matching the Phase 27 displayed total). Allocate uniformly over 80 configurations:

$$
\delta_{pb}^{(80)} = \frac{0.125}{80} = 1.5625 \times 10^{-3}
$$

Maurer constant:
$$
C(n_1, \delta_{pb}^{(80)}) = \ln\!\left(\frac{2\sqrt{15000}}{1.5625 \times 10^{-3}}\right) = 11.9625
$$
(Previous value 9.1899; Δ = +2.7726.)

PAC-Bayes slack at KL = 0 (no-fine-tune witness regime):
$$
\varepsilon_{pb}^{\mathrm{cert}} = \frac{C(n_1, \delta_{pb}^{(80)})}{n_1} = \frac{11.9625}{15000} = 7.9750 \times 10^{-4}
$$
(Previous value 6.1266×10⁻⁴; Δ = +1.8484×10⁻⁴.)

### B_cert shift on displayed witnesses

Using the numerical klinv routine (binary-search bisection, tol = 10⁻¹²), recovered p_cert values from the current B_cert entries, then recomputed at the new ε:

| Architecture       | p_cert  | B_cert (current) | B_cert (Option B) | ΔB       |
|--------------------|---------|------------------|-------------------|----------|
| ConvNeXt-Large     | 0.6030  | 0.6200           | 0.6224            | +0.0024  |
| ViT-L/16           | 0.6130  | 0.6300           | 0.6324            | +0.0024  |
| Swin-Tiny          | 0.6555  | 0.6720           | 0.6743            | +0.0023  |
| EfficientNet-B0    | 0.6930  | 0.7090           | 0.7112            | +0.0022  |
| ResNet-18          | 0.7562  | 0.7710           | 0.7731            | +0.0021  |

The Remark~\ref{rem:formal-witness} EfficientNet-B0 anchor (p_cert = 0.693, paper value 0.709) recomputes to 0.7112 under Option B, matching ΔB = 0.0022. The rule-of-thumb approximation klinv(p, ε) ≈ p + √(2p(1-p)ε) gives:
- p = 0.693: √(2·0.693·0.307·7.975e-4) - √(2·0.693·0.307·6.127e-4) ≈ 0.0186 - 0.0163 = 0.0023, consistent with the exact 0.0022.

So GPT-5.4 Pro's "~0.002 per config" forecast is confirmed exactly.

### Familywise confidence

For the **displayed 5**, we still need per-config MC budgets δ_mc,λ = 0.025 and audit budget α = 0.05, but the PAC-Bayes piece now aggregates over 80 configurations:

$$
1 - \Delta = 1 - \left[\sum_{\lambda \in \Lambda_{80}} \delta_{pb,\lambda} + \sum_{\lambda \in \Lambda^{(5)}} \delta_{mc,\lambda} + \alpha\right] = 1 - (80 \cdot 1.5625{\times}10^{-3} + 5 \cdot 0.025 + 0.05)
$$
$$
= 1 - (0.125 + 0.125 + 0.05) = 1 - 0.30 = 0.70
$$

**Identical** to Phase 27 familywise confidence. (Only the allocation structure changes; the total is unchanged.)

Note: Monte Carlo budgets need only be paid on the displayed 5 because ε_mc tolerances are computed from the MC draws only for the configurations for which we report B_cert. The other 75 configs have their PAC-Bayes event covered but never have their hat_L_{S_1}^{(m)} computed under the formal Monte Carlo budget.

### Audit separation check

Pairwise separations in B_cert, current vs Option B:

| Pair                         | Current Δ | Option B Δ |
|------------------------------|-----------|------------|
| ConvNeXt-Large / ViT-L/16    | +0.0100   | +0.0100    |
| ConvNeXt-Large / Swin-Tiny   | +0.0520   | +0.0519    |
| ConvNeXt-Large / EffNet-B0   | +0.0890   | +0.0888    |
| ConvNeXt-Large / ResNet-18   | +0.1510   | +0.1507    |
| ViT-L/16 / Swin-Tiny         | +0.0420   | +0.0419    |
| ViT-L/16 / EffNet-B0         | +0.0790   | +0.0789    |
| ViT-L/16 / ResNet-18         | +0.1410   | +0.1407    |
| Swin-Tiny / EffNet-B0        | +0.0370   | +0.0369    |
| Swin-Tiny / ResNet-18        | +0.0990   | +0.0987    |
| EffNet-B0 / ResNet-18        | +0.0620   | +0.0618    |

All separations shift by at most 3×10⁻⁴. The minimum separation (ConvNeXt-Large / ViT-L/16 = 0.0100) is preserved. Since the audit half-width is t ≈ 0.01329 and the nine counted pairs already have B_cert separation well above 2t except for the ConvNeXt-Large / ViT-L/16 pair (which is the single observed overlap pair the paper already counts as discordant), the Kendall-τ audit argument is unaffected. The C = 9 count and τ_a ≥ 0.8 conclusion survive verbatim.

### Non-vacuity check

All five B_cert values remain strictly below 1: max = 0.7731 (ResNet-18). No witness config exceeds 1.

### No empirical rerun required

A key practical feature: because the PAC-Bayes-kl bound is a **probabilistic guarantee** over simultaneous posterior-data events, the union bound **does not require** B_cert to be computed for all 80 configurations. The 5 displayed B_cert values are numerical outputs of the certificate computation on the corresponding posteriors; extending the union bound to all 80 is a purely theoretical statement. We simply redefine δ_pb = 0.125/80, rerun the klinv routine at the new ε on the stored Monte Carlo realizations of the 5 displayed configs, and report the shifted B_cert values. The existing extended_experiment_results.json already contains plug-in B_kl^Ma values for all 80 configs; no new experiment is needed.

### Does Option B close the S_1-side selection concern?

**Yes, cleanly.** The family-selection rule "best plug-in B_kl^Ma per architecture family over Λ_80, plus ResNet-18 legacy" is a measurable function of (S_0, S_1, U) that selects a subset of a pre-covered pool. By the union bound, every selection event has its certificate valid simultaneously; hence the selection being S_1-dependent does **not** invalidate the PAC-Bayes guarantee. GPT-5.4 Pro's adaptive-selection concern is resolved by paying a fixed (Bonferroni) price — 0.002 per displayed B_cert — rather than by a factual claim or by empirical re-splitting.

This is the cleanest of the three options.

---

## Option C analysis — Disjoint split S_1 = S_1^sel ⊔ S_1^cert

### The mathematical setup

Split S_1 (size 15,000) into two disjoint halves:
- S_1^sel (e.g., 7,500 samples): used to compute plug-in B_kl^Ma for the architecture-family selection step.
- S_1^cert (remaining 7,500 samples): used in the PAC-Bayes certificate.

Family selection depends only on (S_0, S_1^sel, U); the certificate PAC-Bayes bound is applied with n_1^cert = 7,500. By independence of S_1^cert from the selection event, the PAC-Bayes hypothesis (prior independent of evaluation sample) is satisfied verbatim for the selected family.

### Cost to certificate tightness

At n_1 = 7,500, δ_pb = 0.025:
$$
C(7500, 0.025) = \ln\!\left(\frac{2\sqrt{7500}}{0.025}\right) = 8.8434
$$
$$
\varepsilon_{pb}^{\mathrm{cert}} = \frac{8.8434}{7500} = 1.1791 \times 10^{-3}
$$

Ratio vs current: ε_C / ε_cur = 1.9245× (roughly doubles the slack, because ε ∝ C/n and halving n outweighs the log-factor change in C).

### B_cert shift

Using the same klinv procedure at the new ε = 1.1791×10⁻³:

| Architecture       | B_cert (current) | B_cert (Option C) | ΔB       |
|--------------------|------------------|-------------------|----------|
| ConvNeXt-Large     | 0.6200           | 0.6265            | +0.0065  |
| ViT-L/16           | 0.6300           | 0.6365            | +0.0065  |
| Swin-Tiny          | 0.6720           | 0.6783            | +0.0063  |
| EfficientNet-B0    | 0.7090           | 0.7151            | +0.0061  |
| ResNet-18          | 0.7710           | 0.7766            | +0.0056  |

Option C's B_cert shifts are **2-3× larger** than Option B's (0.0056-0.0065 vs 0.0021-0.0024), and the max B_cert rises to 0.7766 vs Option B's 0.7731. Still below 1, still non-vacuous, but objectively looser.

### Infrastructure cost

Option C is invasive in ways Option B is not:

1. **p_cert changes.** Unlike Option B, the new setup recomputes hat_L_{S_1^cert}^{(m)}(Q_λ) on a different (disjoint) 7,500-sample subset. The empirical risk values shift by O(1/√7500) ≈ 0.012, which is comparable to — possibly larger than — the certificate tightness change. The paper's concrete anchor (EfficientNet-B0, p_cert = 0.693) would need to be rerun from stored seed-123 data.
2. **Monte Carlo realizations need recomputation.** The stored hat_L_{S_1}^{(m)}(Q_λ) values in the archive (seed 123) are computed on the full 15,000-sample S_1. Option C requires recomputing these on the 7,500-sample certificate half, which is an empirical rerun.
3. **The concrete-protocol text at App. A needs a new split convention.** The current "|S_0| = 20,000, |S_1| = 15,000, |T| = 15,000" becomes "|S_0| = 20,000, |S_1^sel| = 7,500, |S_1^cert| = 7,500, |T| = 15,000" — an extra split.
4. **All published B_cert values change by ~0.006, not ~0.002.** The discussion, remarks, appendix anchor, and table values all need to be rewritten.

### Does Option C have hidden issues?

One subtle issue: if the selection rule tries to pick the five architectures with best plug-in B_kl^Ma based on S_1^sel, the plug-in rank ordering on S_1^sel may **differ** from the ordering on the full original S_1, because of sampling noise at n = 7,500. The current five witnesses were identified from full-S_1 plug-in rankings. Under Option C, the formal story says "we selected the best per-family on S_1^sel"; if a different architecture wins a family on the halved split, the displayed family would change.

To avoid this, one would need to either: (a) accept that the displayed family is whatever wins on S_1^sel and report that (possibly different) family; or (b) pre-register the 5 architectures independently (which is just Option A in disguise and runs into the same factual obstruction).

This is not a hidden mathematical flaw, but it **does** mean Option C's narrative advantage over Option B erodes: in either case, the selection-rule output depends on the data used to rank, and the best honest statement is that selection is measurable w.r.t. (S_0, S_1, U) — which Option B already concedes explicitly.

### Option C verdict

Mathematically clean. Infrastructure-invasive. Inflates B_cert by 2-3× what Option B does. Requires a rerun of stored MC realizations on the half-split. Offers no advantage over Option B — both use an S_1-dependent selection from a covered pool; the only difference is whether the pool is covered by splitting (C) or by union bound (B).

---

## Comparison table

| Criterion                                    | Option A                          | Option B                          | Option C                          |
|----------------------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|
| **Mathematical validity**                    | Yes if factually true             | Yes, standard union bound         | Yes, independence by splitting    |
| **Factual honesty**                          | ✗ requires claim we can't verify  | ✓ pure math restructuring         | ✓ pure math restructuring         |
| **Manuscript impact**                        | ~5 lines (narrative only)         | ~40 lines (rule + budget para)    | ~80 lines (split + all B_cert)    |
| **Empirical rerun required**                 | No                                | No                                | Yes (MC realizations on S_1^cert) |
| **ΔB_cert per witness**                      | 0 (no change)                     | +0.0021 to +0.0024                | +0.0056 to +0.0065                |
| **Max B_cert after change**                  | 0.771                             | 0.7731                            | 0.7766                            |
| **Any B_cert > 1 after change?**             | No                                | No                                | No                                |
| **Familywise confidence**                    | 0.70                              | 0.70 (unchanged)                  | 0.70 (unchanged)                  |
| **Audit-side Kendall τ_a ≥ 0.8 preserved?**  | Yes                               | Yes (separations shift by ≤3×10⁻⁴)| Yes (separations shift by ≤1×10⁻³)|
| **Closes S_1-side selection concern?**       | Yes, but not honestly             | Yes, cleanly                      | Yes, at higher cost               |
| **Novel-issue risk**                         | Dishonesty if challenged          | None (standard union bound)       | Low (MC rerun correctness)        |
| **User-memory compliance**                   | ✗ violates honesty directive      | ✓                                 | ✓                                 |

---

## Decision and justification

**Option B.**

Option B passes every decision criterion strictly:

1. **Mathematical validity.** The union bound over 80 posteriors is standard and directly resolves GPT-5.4 Pro's "adaptive-selection" concern via the "data-dependent selection from a uniformly-covered pool" pattern. Selection may be any measurable function of (S_0, S_1, U); the certificate event was fixed before selection.

2. **Factual honesty.** Option B matches the actual Phase 27 selection workflow. The author computed plug-in B_kl^Ma values for all 80 configs (stored in extended_experiment_results.json), ranked by architecture family, and selected the best per family plus ResNet-18. The union-bound framing honestly describes this: the plug-in values used hat_L_{S_1}, the selection was therefore S_1-measurable, and the union bound costs 0.002 per config to legalize that dependence.

3. **Manuscript impact.** Moderate: the family-selection protocol paragraph and the probability-accounting paragraph need rewriting; the five displayed B_cert values shift by 0.0022-0.0024; the Remark-7.2 anchor updates from 0.709 to 0.711; Appendix A's certificate-side parameters paragraph gets a new δ_pb line. Estimated ~40 lines of TeX diff. No empirical recomputation.

4. **Numerical impact.** ΔB_cert ≤ +0.0024 per config. All B_cert remain strictly below 1 (max = 0.7731). All pairwise separations shift by at most 3×10⁻⁴, so the Kendall-τ conclusion τ_a ≥ 0.8 survives verbatim and the C = 9 concordant-pair count is unchanged.

5. **Novel-issue risk.** None identified. The union bound is the most standard tool in multi-test statistics. It preserves the existing proof structure — indeed Remark~\ref{rem:tighter} already anticipates familywise reallocation. MC and audit budgets remain on the displayed 5 only, matching the current structure.

Option A is blocked by factual honesty (SC1 / feedback_criterion3_family_scope). Option C offers no advantage — it also uses S_1-dependent selection (now on S_1^sel) and produces larger B_cert shifts (0.006 vs 0.002) while requiring an empirical rerun.

**Secondary observation.** Option B is what the Phase 27 statement of Master Theorem actually permits — look at Remark~\ref{rem:tighter} (Familywise confidence allocation): *"it suffices to choose budgets satisfying Σ_λ (δ_{pb,λ} + δ_{mc,λ} + δ_{num,λ}) + α ≤ Δ_target."* The union-bound allocation over Λ_80 is a direct instantiation of this remark with Λ = Λ_80 for the PAC-Bayes piece and Λ = Λ^(5) for the MC and audit pieces. Adopting Option B is not new machinery; it is applying the existing remark consistently with the family-selection rule.

---

## Recommended manuscript change (proposal — do NOT edit files)

**Target file:** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex`

### Change 1: Family-selection protocol paragraph (around line 766-767)

Current text ends:
> *"Thus the family indices {λ_1,…,λ_5} and hence the certificates B_{cert}(λ) are measurable with respect to (S_0, S_1, U) (absorbed into the auxiliary non-audit randomness U of Theorem~\ref{thm:kendall}) and independent of the audit sample T; Theorem~\ref{thm:kendall}'s ``fixed finite family'' clause is to be read conditional on (S_0, S_1, U), under which Λ_{Img}^{(5)} is deterministic."*

Append a new sentence and paragraph:

> *"Because step~(i) depends on S_1 via the plug-in B_{kl}^{Ma} values, we discharge the S_1-side adaptive-selection concern by applying the PAC-Bayes-kl inequality (Theorem~\ref{thm:pac-bayes-kl}) simultaneously over the full 80-configuration pool Λ_80 with a uniform per-configuration budget δ_{pb,λ}^{(80)} := (total PAC-Bayes budget)/80. Specifically, for the displayed allocation we take a total PAC-Bayes budget of 0.125 over Λ_80, giving δ_{pb,λ}^{(80)} = 1.5625×10⁻³ per configuration. By the union bound, with probability at least 1 - 0.125 the PAC-Bayes event holds simultaneously for every λ ∈ Λ_80; any (S_0, S_1, U)-measurable selection of a subset Λ^{(5)} ⊂ Λ_80 therefore inherits the simultaneous guarantee without additional probability cost. The family-selection rule may accordingly depend on S_1 through the plug-in B_{kl}^{Ma} ranking."*

### Change 2: Certificate parameters table and anchor (around line 769 and Remark~\ref{rem:formal-witness}, line 978)

Replace δ_{pb} = 0.025 in the paragraph "For these five witnesses, the displayed certificate parameters are..." with:
> *"δ_{pb,λ}^{(80)} = 1.5625×10⁻³ (uniform Bonferroni over Λ_80), δ_{mc,λ} = 0.025 (per displayed configuration)."*

Update the Remark~\ref{rem:formal-witness} EfficientNet-B0 anchor:
- Old: C(n_1,δ_{pb}) ≈ 9.19, ε_{pb}^{cert} ≈ 6.13×10⁻⁴, B_{cert} ≈ 0.709
- New: C(n_1,δ_{pb}^{(80)}) ≈ 11.96, ε_{pb}^{cert} ≈ 7.98×10⁻⁴, B_{cert} ≈ 0.711

### Change 3: Displayed B_cert table (line 787-801)

Update to:

| Architecture | Family | B_cert | Audit-risk estimate |
|---|---|---|---|
| ConvNeXt-Large | Modern CNN | 0.622 | 0.134 |
| ViT-L/16 | Vision Transformer | 0.632 | 0.142 |
| Swin-Tiny | Swin | 0.674 | 0.189 |
| EfficientNet-B0 | Classic CNN | 0.711 | 0.223 |
| ResNet-18 | Classic CNN | 0.773 | 0.286 |

(Rounded to three decimal places to preserve the existing display precision.)

### Change 4: Probability-accounting paragraph (around line 928-935)

Current: "δ_{pb,λ} = 0.025" gives confidence 0.70. Replace with:

> *"With the allocation δ_{pb,λ}^{(80)} = 1.5625×10⁻³ for all λ ∈ Λ_80 (total PAC-Bayes budget 0.125), δ_{mc,λ} = 0.025 for the five displayed witnesses (total MC budget 0.125), δ_{num,λ} = 0, and α = 0.05, the simultaneous confidence lower bound is 1 - (0.125 + 0.125 + 0.05) = 0.70, identical to the Phase 27 displayed total. The same familywise reallocation remark (Remark~\ref{rem:tighter}) applies if a larger confidence level is targeted."*

### Change 5: Conclusion (around line 1015)

Update the displayed B_cert list:
> "0.622, 0.632, 0.674, 0.711, 0.773."

### Change 6: Appendix A certificate parameters (around line 1071-1082)

Add a line:
> *"δ_{pb,λ}^{(80)} = 1.5625×10⁻³ (Bonferroni over Λ_80), δ_{mc,λ} = 0.025 (displayed configurations)."*

### Change 7 (optional cleanup): Full paper sync

If the full paper `tight-pac-bayes-paper.tex` displays the same B_cert values, apply the same 0.002 shift there.

---

## Closing assessment

Adopting Option B closes the last remaining Phase 27 pressure point — the S_1-side adaptive-selection concern identified by GPT-5.4 Pro in Round 5 — at a cost of ~2 thousandths per displayed B_cert, no empirical rerun, no narrative dishonesty, and no change in familywise confidence. It converts the family-selection rule from "needs to be S_1-independent but isn't" (Option A's obstruction) to "S_1-dependent selection from a union-covered pool" (standard multi-test statistics), which is the intended use of Remark~\ref{rem:tighter} and matches the actual Phase 27 workflow.

Recommendation to the caller: adopt Option B. Execute the seven changes above in a Phase 28 TeX edit (which the caller is responsible for; this document is analysis only).
