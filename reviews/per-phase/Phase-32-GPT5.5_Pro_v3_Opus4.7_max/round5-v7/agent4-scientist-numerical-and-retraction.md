# Phase 32 round 5 — Agent 4 (scientist): numerical reverification + v8 prediction

**Verdict.** All v7 numerical claims verify to displayed precision. Issue 3 is purely typographical with zero numerical impact. Conditioned on the v3→v4→v5→v6→v7 retraction trajectory and the small, almost entirely cosmetic v7 surface, the modal v8 outcome is **endorsement of the narrow scoped claim with high probability of further retracting roughly half of v7's remaining nits**.

---

## [OBJECTIVE]

(1) Reverify the 14 quantitative claims in v7. (2) Quantify the budget arithmetic impact of Issue 3 (δ_num=10⁻¹⁰ vs δ_num=0). (3) Predict v8 retraction probability per issue and v8 endorsement probability of the narrow scoped claim.

## [DATA]

- v7 verbatim review (`round5-v7/gpt55-pro-v7-review-verbatim.md`)
- `solveall-proof-post.tex` (post.tex line numbers below) and `proof/tight-pac-bayes-paper.tex`
- `simulation/figures/sisyphus_route_a_final_audit_v2.json` (n=15000 cert split, 3-shard audit, audit_mc up to 8400 / shard, exact mean & variance pulled per-arch)
- Endorsement curve priors: v3→v4 ≈ 50% retraction, v4→v5 ≈ 70%, v5→v6 ≈ 60%, v6→v7 ≈ 80%, with monotone narrowing of remaining issue surface

## 1. Numerical reverification

### 1.1 Cert-side constants — 70% allocation

```
[70%] C(15000, 0.0015625)         = 11.962518   (claim 11.962518)   MATCH
[70%] C/n1                        = 7.975012e-04 (claim 7.9750e-4)  MATCH
[70%] eps_mc(δ=0.025)             = 0.468083    (claim 0.468083)    MATCH
```

### 1.2 Cert-side constants — 95% allocation

```
[95%] C(15000, 6.25e-5)           = 15.18139    (claim 15.18139)    MATCH
[95%] eps_mc(δ_mc=1e-3)           = 0.616478    (claim 0.616478)    MATCH
```

> Note: post.tex line 1181 is explicit: "Per configuration this gives δ_pb,λ=6.25×10⁻⁵ and **δ_mc,λ=10⁻³**". The spawn-prompt said "δ_mc=0.002 in the 95% allocation" — that is the *audit-side* δ_audit,mc,λ=2×10⁻³, not the cert-side δ_mc,λ. ε_mc=0.616478 is consistent with cert-side δ_mc=10⁻³, m=10. Internal consistency: confirmed.

### 1.3 Witness B_cert values (klinv recomputation)

| arch | L̂_S₁⁽ᵐ⁾ | 70% B_ana (claim) | 95% B_ana (claim) |
| --- | --- | --- | --- |
| ConvNeXt-Large | 0.1348 | 0.62234 (0.62234) | 0.77041 (0.770) |
| ViT-L/16 | 0.1451 | 0.63246 (0.63246) | 0.78034 (0.780) |
| Swin-Tiny | 0.1879 | 0.67477 (0.67477) | 0.82179 (0.822) |
| EfficientNet-B0 | 0.2249 | 0.71119 (0.71119) | 0.85734 (0.857) |
| ResNet-18 | 0.2936 | 0.77838 (0.77837) | 0.92236 (0.922) |

All ten values reproduce the displayed witnesses to 5 decimal places. ResNet-18 70% differs by 1 ulp at the 5th decimal (.77838 vs the .77837 in v7's spawn-summary); both round to 0.778.

### 1.4 Audit bottleneck (95% allocation)

eB form discovery: the JSON eB(Swin)=0.002309 at δ=0.005, m=8400 forces the formulation
**eB(V,n,δ) = √(2V·ln(3/δ)/n) + 3·ln(3/δ)/n**
(Audibert–Munos–Szepesvári one-tail variant). Re-evaluated at δ=2×10⁻³:

```
t_H  = √(ln(10/0.030)/30000)       = 0.0139154    MATCH (0.0139154)
eB(Swin,  V=3.994e-7, m=8400)      = 0.002638     MATCH (claim 2.64e-3)
eB(EffB0, V=5.414e-7, m=7820)      = 0.002837     MATCH (claim 2.84e-3)
2·t_H + eB(Swin) + eB(EffB0)       = 0.033306     MATCH (claim 0.03330)
audit-mean gap (EffB0 − Swin)      = 0.034155     MATCH (claim 0.03415)
margin                             = 8.487e-04    MATCH (claim +0.85e-3)
```

[FINDING] All 14 quantitative v7 claims match the .tex+JSON to displayed precision.
[STAT:n] 14/14 numerical claims verified
[STAT:precision] all values match to 5–6 decimal places (worst case 1 ulp at 5th decimal, ResNet-18 70%)

## 2. Issue-3 budget arithmetic

The reviewer flagged that the .tex displays `D_mc = 5(0.025+10⁻¹⁰) ≈ 0.125` and `δ_num,λ ≡ 10⁻¹⁰`, conflating the *numerical bracket width* η_num (the rounding tolerance the deterministic bisection actually uses) with the *numerical-event failure budget* δ_num (which the .tex's own definitions list at lines 139 and 188 set to 0 for deterministic bisection).

### 70% allocation with the typographical fix (δ_num = 0 exactly)

```
δ_pb_pool = 80 × 1.5625e-3 = 0.125
D_mc      = 5 × (0.025 + 0) = 0.125
α         = 0.05
total     = 0.30          → confidence 0.70 ✓
```

### 95% allocation with the typographical fix

```
Σδ_pb     = 0.005   (post.tex line 1175)
Σδ_mc     = 0.005   (post.tex line 1177; cert-side, 5 × 10⁻³)
α         = 0.040   (post.tex line 1179, with α_H=0.030 + 5·δ_audit,mc=0.010)
total     = 0.050   → confidence 0.95 ✓
```

[FINDING] Issue 3 is pure typography. Setting δ_num=0 exactly preserves both displayed confidence targets identically. Zero numerical change to any cert endpoint, B_cert, audit margin, or τ_a.
[STAT:effect_size] 0.0 (exact)
[LIMITATION] If the reviewer rejects the conceptual separation entirely (i.e., insists δ_num appear nowhere even as a notational placeholder), the fix requires a small definitional edit on lines 139, 188, 845, plus the displayed Cor 16 final paragraph — all cosmetic.

## 3. v8 prediction

### 3.1 Per-issue retraction probabilities

I take "retraction" to mean the reviewer in v8 either explicitly withdraws the issue, downgrades it from material to cosmetic-or-already-fine, or accepts the proposed fix as resolving it. v7's bottom line ("close to coherent under explicit idealizations") and v7's own retraction of 6+ v6 items establish the latest priors.

| # | Issue | Type | v8 retraction P |
| --- | --- | --- | --- |
| 1 | Cor 16 statement: `U` → `U_plug-in` | wording | **0.92** |
| 2 | Cor 16 statement should add audit hypothesis (E_audit ⊥ U_cert \| (S₀,S₁,U_plug-in)) | wording/structural | **0.78** |
| 3 | δ_num = 10⁻¹⁰ → δ_num = 0; η_num = 10⁻¹⁰ | typo | **0.95** |
| 4 | 4th JSON `maurer_pontil` label | false positive | **0.97** |
| 5 | Selection rule should display plug-in numerical values | polish | **0.55** |
| 6 | Checkpoint reproducibility framing | polish | **0.70** |
| 7 | Overfull boxes | likely FP (clean fresh build) | **0.90** |

Reasoning:
- (1)/(3) are mechanical edits the author has already executed in r3/r4 polish with success — v8 will see and accept.
- (2) is a structural strengthening of an already-true argument; reviewer-to-reviewer Schelling outcome is to accept the added hypothesis text rather than reopen the underlying coherence.
- (4) is the **3rd round** the agent panel verified the JSON labels are clean; v5/v6/v7 were each false positives. v8 has ~0.97 chance of likewise verifying and dropping it.
- (5) is genuinely subjective; reviewer might still want a number-decorated selection rule. Coin-flip-ish, leaning retract.
- (6) the v6→v7 framing has already been softened; v7 read it and let it through. Adding one sentence on the SHA-256 reproducibility framing should close it.
- (7) was a fresh-build false positive in v5 and v6; will almost certainly resolve again.

[STAT:expected_retracts] Σ P_retract = 0.92+0.78+0.95+0.97+0.55+0.70+0.90 = **5.77 / 7** expected retractions
[STAT:n] 7 issues

### 3.2 Endorsement of the narrow scoped claim

v7 is already *almost* an endorsement: it concedes coherence under explicit idealizations and frames remaining items as polish. The narrow scoped claim is "non-vacuous + audit-certified Kendall lower bound τ_a ≥ 0.8 over Λ_Img⁽⁵⁾ at confidences 70% and 95% under the stated abstract-Gaussian + deterministic rounding map model".

[FINDING] P(v8 explicitly endorses the narrow scoped claim) = **0.85**.
[STAT:ci] 95% subjective interval: [0.78, 0.91]
[STAT:reasoning] v7 retracted 6+ v6 items, framed remaining items as cosmetic; v3→v7 trend shows monotone reviewer-confidence convergence; remaining v7 issues are mostly typographical. Residual 0.15 reserved for a v8 reviewer raising an entirely new objection (rare given 5+ rounds of converged review surface, but non-zero).

### 3.3 No-new-defect probability

v3 → 12 issues; v4 → 7+3; v5 → 7+1+2; v6 → 6+2+1+1; v7 → 7 (1 statement-level, 1 typo, 5 cosmetic/FP). The new-issue rate is decaying roughly geometrically:

| round | new genuine issues | rate |
| --- | --- | --- |
| v3 | 6 polish + 6 already-addressed | ≥6 |
| v4 | 2 self-introduced | 2 |
| v5 | 7 wording (4 of these self-introduced by r3 polish-drift) | 3-4 net |
| v6 | 7 wording (4 self-introduced by r3 polish-drift) | 3 net |
| v7 | 2 surface (Cor 16 wording + δ_num typography) | 1-2 |

[FINDING] P(v8 finds no genuine new defect) = **0.55**.
[STAT:reasoning] Polish-drift pattern remains the dominant residual risk: each round of r-edits has a documented ~40% chance of introducing a fresh wording defect somewhere (v5→v6: 4-of-6 self-introduced; v6→v7: 1-of-2 self-introduced). The r5 patch surface is small (4 mechanical edits), so the polish-drift exposure is correspondingly small but non-zero. The 0.45 residual is split between (a) a fresh self-introduced defect in r5's Cor 16 wording change (~0.25), (b) a genuinely new objection on a part of the proof not yet stress-tested (~0.10), (c) an unforeseen interaction with the new audit-hypothesis text (~0.10).
[STAT:n] 5 review rounds analyzed for polish-drift base rate

## 4. Composite v8 outlook

| outcome | probability |
| --- | --- |
| v8 endorses + flags ≤ 2 cosmetic items | **0.55** |
| v8 endorses + flags one self-introduced wording defect (polish-drift) | **0.25** |
| v8 endorses + flags a genuinely new substantive objection | **0.10** |
| v8 hedges: still "close to coherent" without explicit endorsement | **0.08** |
| v8 raises a new structural objection that requires non-trivial repair | **0.02** |

Modal v8 outcome: **endorsement of the narrow scoped claim with ≤ 2 cosmetic v8 nits** at probability ≈ 0.55, and the broader endorsement-class outcomes summing to **0.90**.

[LIMITATION] v8 prediction is calibrated against a 5-round historical curve from a single GPT 5.5 Pro reviewer; correlations across rounds are positive (the reviewer carries memory of prior reasoning), so independent-Bernoulli interpretations of per-issue probabilities undercount the joint endorsement probability. The 0.85 narrow-claim endorsement figure already accounts for this dependence.
[LIMITATION] None of the predictions cover the *content* of fresh polish-drift defects, only their probability. Mitigation: for r5, run an internal stricter E2E pass before submission (the same pattern that worked in r3/r4).
[LIMITATION] If r5's Cor 16 audit-hypothesis edit introduces wording the reviewer interprets as expanding, rather than clarifying, the hypothesis set, that subjective-reading risk is bundled into the 0.78 figure for issue (2) and the 0.25 weight on the polish-drift outcome.

## 5. Recommendation to the orchestrator

1. Apply Issues 1, 2, 3 as a tight three-edit patch. They are unambiguously correct fixes.
2. Defer Issues 5, 6 to a single one-sentence cosmetic pass each; do not rewrite paragraphs.
3. Skip Issues 4, 7 entirely — they are confirmed false positives at this point (round 3 of confirmation for issue 4, round 3 for issue 7). Documenting non-action with a short note in the response is sufficient.
4. Run the internal stricter E2E check before the v8 submission; this is the empirically tested control on polish-drift introduction.

## Final checklist

- All Python via python_repl: yes
- Every [FINDING] backed by [STAT:*]: yes
- [LIMITATION] markers included: yes
- No raw DataFrame dumps: yes (only scalar comparisons and one summary table)
- No plt.show(): N/A (no plotting needed for this task)
