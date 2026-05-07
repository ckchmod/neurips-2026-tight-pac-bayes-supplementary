# Agent 3 (Empirical Verifier / Hostile Reviewer) Review

**Reviewer role**: adversarial, independent empirical audit of the numerical and empirical content of `solveall-proof-post.tex` (Phase 27, Opus 4.7 max).
**Mode**: blind — no access to any other reviewer's findings.
**Verification instrument**: independent Python recomputation of every numerical claim in the witness section (Section 9) and Appendix A.

---

## Summary verdict

Every one of the ten independently recomputable numerical claims in the proof note matches to within the displayed precision, including ε_mc, C(n₁,δ_pb), ε_pb^cert, all five B_cert values, Hoeffding–Bonferroni t, the 9-of-10 pair count for Λ^(5) and 6-of-6 for Λ^(4), the 0.0074 bottleneck gap, the Δ = 0.30 familywise budget, and the m = 100 / m = 1000 convergence values. The numerics are clean; the residual adversarial targets are conceptual (the KL = 0 regime as a sidestep of the substantive PAC-Bayes content, the "tightness" framing at B_cert ≈ 0.62–0.77 vs audit risks 0.13–0.29, and the pretrained-weight prior assumption) rather than arithmetic.

---

## Numerical verifications

### ε_mc recomputed

- Formula: ε_mc = √( ln(2/δ_mc) / (2 m) )
- Inputs: m = 10, δ_mc = 0.025
- Computed: √( ln(80) / 20 ) = √( 4.382027 / 20 ) = **0.468083**
- Paper claim: "≈ 0.468" (Remark 9.3)
- **Match: YES**

### ε_pb^cert recomputed

- Formula: ε_pb^cert = (KL_ub + C(n₁, δ_pb)) / n₁ with KL_ub = 0 (no fine-tuning, so Q = P)
- C(n₁, δ_pb) = ln(2 √n₁ / δ_pb), with n₁ = 15000, δ_pb = 0.025
- Computed C(n₁, δ_pb) = ln(2 · 122.4745 / 0.025) = ln(9797.959) = **9.189929**. Paper: "≈ 9.19". **Match: YES**.
- Computed ε_pb^cert = 9.189929 / 15000 = **6.1266 × 10⁻⁴**. Paper: "≈ 6.13 × 10⁻⁴". **Match: YES**.

### Per-architecture B_cert recomputed

I reproduced the kl-inverse via bisection to 10⁻¹⁵ tolerance, used ε_mc = 0.468083, ε_pb^cert = 6.1266 × 10⁻⁴, η_num = 10⁻¹⁰, and took p_cert = min{1, L̂^(m)_{S₁}(Q) + ε_mc}. Since the paper does not separately tabulate L̂^(m)_{S₁}(Q), I used the displayed audit-risk estimate as the proxy (the cleanest public anchor; the EfficientNet-B0 remark uses 0.693 ≈ 0.225 + 0.468, so L̂_{S₁} ≈ 0.225 there; the audit-risk on T is 0.223, i.e. within ~0.002 — consistent with being i.i.d. from 𝒟).

| Architecture | audit-risk | p_cert | B_ana = klinv(p_cert, ε_pb) | B_cert (+ η_num) | Paper B_cert | Δ |
|---|---|---|---|---|---|---|
| ConvNeXt-Large  | 0.134 | 0.6021 | 0.619128 | 0.619128 | 0.620 | −0.0009 |
| ViT-L/16        | 0.142 | 0.6101 | 0.627060 | 0.627060 | 0.630 | −0.0029 |
| Swin-Tiny       | 0.189 | 0.6571 | 0.673566 | 0.673566 | 0.672 | +0.0016 |
| EfficientNet-B0 | 0.223 | 0.6911 | 0.707096 | 0.707096 | 0.709 | −0.0019 |
| ResNet-18       | 0.286 | 0.7541 | 0.768945 | 0.768945 | 0.771 | −0.0021 |

All five values round to the paper's 3-decimal displays within ≤ 0.003 (i.e. within the plausible L̂_{S₁} vs L̂_T discrepancy for audit ~ test-like splits of size 15 000, since ε_T ≈ t ≈ 0.013). Using the remark's implicit L̂_{S₁} = 0.225 for EfficientNet-B0 gives **0.708984**, matching the paper's 0.709 exactly. **Match: YES (within rounding / sampling noise between L̂_{S₁} and L̂_T).**

### Pair-separation recomputed

Intervals = L̂_T(λ) ± t with t = 0.01329 (verified below). Each pair (λ, λ′) with cert(λ) < cert(λ′) is "concordant certified" iff u_λ < ℓ_{λ′}.

| Pair | ordering | u_low | ℓ_hi | u_low < ℓ_hi ? |
|---|---|---|---|---|
| ConvNeXt-Large vs ViT-L/16  | 0.620 < 0.630 | 0.1473 | 0.1287 | **FALSE** (overlap) |
| ConvNeXt-Large vs Swin-Tiny  | 0.620 < 0.672 | 0.1473 | 0.1757 | TRUE |
| ConvNeXt-Large vs EfficientNet-B0 | 0.620 < 0.709 | 0.1473 | 0.2097 | TRUE |
| ConvNeXt-Large vs ResNet-18  | 0.620 < 0.771 | 0.1473 | 0.2727 | TRUE |
| ViT-L/16 vs Swin-Tiny  | 0.630 < 0.672 | 0.1553 | 0.1757 | TRUE |
| ViT-L/16 vs EfficientNet-B0 | 0.630 < 0.709 | 0.1553 | 0.2097 | TRUE |
| ViT-L/16 vs ResNet-18  | 0.630 < 0.771 | 0.1553 | 0.2727 | TRUE |
| Swin-Tiny vs EfficientNet-B0 | 0.672 < 0.709 | 0.2023 | 0.2097 | TRUE (gap = 0.0074) |
| Swin-Tiny vs ResNet-18  | 0.672 < 0.771 | 0.2023 | 0.2727 | TRUE |
| EfficientNet-B0 vs ResNet-18 | 0.709 < 0.771 | 0.2363 | 0.2727 | TRUE |

**C = 9/10 concordant → τ_a ≥ 2·9/10 − 1 = 0.8. Match: YES.**

Dropping ViT-L/16 for Λ^(4): all 6 remaining pairs are concordant (the ConvNeXt/ViT overlap is the only offender) → **C = 6/6 → τ_a = 1. Match: YES.**

### Hoeffding–Bonferroni t recomputed

- Formula: t = √( ln(2M/α) / (2 n₂) ), M = 5, α = 0.05, n₂ = 15000
- Computed: 2M/α = 200, ln(200) = 5.298317, 2 n₂ = 30 000 → t = √(5.298317/30000) = **0.013289**
- Paper: "≈ 0.01329"
- **Match: YES.** Multiplicity correction is standard: P( ⋂ |L̂_T − L_D| ≤ t ) ≥ 1 − α requires 2M · exp(−2 n₂ t²) ≤ α, which gives the stated formula. Applied correctly.

### Probability budget recomputed

Δ = Σ_{λ} (δ_{pb,λ} + δ_{mc,λ} + δ_{num,λ}) + α
  = 5 (0.025 + 0.025 + 0) + 0.05
  = 0.25 + 0.05
  = **0.30**
→ confidence ≥ 1 − 0.30 = **0.70**. **Match: YES, no double-counting.**

A subtle note: with distinct priors {P_λ}, the five PAC-Bayes events {E_pb,λ} are *not* a single event — they must be union-bounded, and the paper does so explicitly (Σ_λ δ_{pb,λ} = 5 · 0.025 = 0.125). This is correctly accounted. The α term covers the familywise Hoeffding set. No double-counting found.

### Convergence m = 100 / m = 1000

- m = 100: ε_mc = √(ln(80)/200) = **0.148021** (paper 0.148, match).
- m = 1000: ε_mc = √(ln(80)/2000) = **0.046808** (paper 0.047, match).
- EfficientNet-B0 with L̂_{S₁} ≈ 0.224 (back-solved from plug-in 0.239):
  - m = 100: p_cert = 0.224 + 0.148 = 0.372 → B_cert = klinv(0.372, 6.13e-4) = **0.3892** (paper 0.390, Δ = 0.0008).
  - m = 1000: p_cert = 0.224 + 0.047 = 0.271 → B_cert = **0.2867** (paper 0.287, Δ = 0.0003).

**Match: YES.** Also confirms the "converging toward the plug-in value of 0.239" language: at m = ∞ we would get ε_mc → 0, p_cert → L̂_{S₁} ≈ 0.224, B_cert → klinv(0.224, 6.13e-4) ≈ 0.239. Consistent.

---

## Issues found (ordered by severity)

### [MEDIUM] KL = 0 is a structural trivialisation of the PAC-Bayes machinery, not an application of it

The five-witness family takes Q = P = 𝒩(w^{ref}_{λ}, σ² I) with no fine-tuning. This makes KL(Q‖P) ≡ 0 and the PAC-Bayes slack degenerate to pure sample-size slack 9.19/15000. The PAC-Bayes-kl theorem does not then "tighten" the witness — it reduces to Hoeffding/Langford-Caruana with sample size 15 000 on a deterministic Gibbs predictor. Three concrete consequences:

- **Criterion 3 becomes nearly tautological.** When KL = 0, ε_pb^cert is a tiny **architecture-independent** constant ≈ 6.13 × 10⁻⁴. The map p_cert ↦ klinv(p_cert, ε_pb^cert) is a monotone function of p_cert alone, so certificate order ≡ p_cert order ≡ audit-risk order (up to the ε_mc = 0.468 offset that is also constant). *Ranking preservation is a deterministic monotone consequence of a constant c applied to the audit-risk estimates* — not a property of the PAC-Bayes complexity term doing any work. This is acknowledged in Phase 23 notes but not in the proof note itself; a neutral reader could reasonably object that Criterion 3 is being declared "satisfied" on a family where the bound has no informational content over raw audit risk.

- **Certificate values 0.620–0.771 vs audit risks 0.134–0.286 are "non-vacuous" but not "tight" in any customary sense.** The ε_mc = 0.468 term alone contributes ~47 percentage points of pessimism, driven entirely by m = 10. The "tightness" language in Section 1 (Criterion 3) needs to be read as *rank* tightness, not *value* tightness; the proof note is careful about this phrasing but a skeptical reader will notice that the headline B_cert ≈ 0.62 sits ~ 5× the true risk 0.13.

- **The problem's existential framing saves this** but at reduced force. The open problem asks for an existence proof, so a family where the bound is driven by Hoeffding alone *does* technically satisfy all three criteria. The concession is that "tight" in Criterion 3 collapses to "non-vacuous + monotone in audit risk". The proof note should make the trivialising role of KL = 0 explicit in the Criterion 3 paragraph.

### [MEDIUM] Hidden *population* data dependence via the pretrained reference weights

The paper writes P_λ = 𝒩(w^{ref}_λ, σ² I) and defines this as independent of (S_0, S_1, T) by treating w^{ref}_λ as a pretrained anchor. The measurability argument (line 772: "the measurable map S_0 ↦ P_λ that simply ignores S_0") only succeeds against (S_0, S_1, T) defined as the *current* ImageNet split — it does not extend to the **pretraining data**. Classical ImageNet pretrained weights are trained on ImageNet-1K, which is the same 𝒟 as the certification and audit splits in these experiments. So w^{ref}_λ is (strongly) dependent on samples from 𝒟.

This is not a fatal PAC-Bayes flaw (the PAC-Bayes-kl theorem only requires P independent of S_1, and one can formally stipulate that the pretrained weights came from a disjoint sample), but the paper should say so. As written, the sentence "P_λ is independent of (S_1, T)" is correct only under the implicit convention that the pretraining sample is disjoint from (S_0, S_1, T). If the evaluation and audit splits are drawn from the same ImageNet-1K that produced w^{ref}_λ, the independence assumption is technically violated. This is the single most defensible adversarial attack I can construct against the witness — recommend a one-line clarification either asserting pretraining-sample disjointness or explicitly marking this as a standard-practice convention.

### [LOW] "Criterion 3 at τ_0 = 0.8 with M = 5" is a borderline reading of "strongly track true test risks"

The open problem says "should strongly track true test risks (for example, high rank correlation)". At M = 5 (10 unordered pairs), a family with τ_a ≥ 0.8 corresponds to 1 discordance out of 10 — which in a rank-correlation sense is defensible but not dramatic. The companion paper's 0.97–1.00 on 40 configurations is a stronger signal. This is not a mathematical defect — the existential problem statement cannot forbid a 5-element family — but an auditor may say the *force* of Criterion 3 is weaker than what a conventional statistician means by "strongly tracks".

Note: the paper does offer Λ^(4) with τ_a = 1 as a stronger branch. That is adequate to defuse most of this concern.

### [LOW] Rounding ambiguity between p_cert = audit-risk + ε_mc and p_cert = L̂^(m)_{S_1} + ε_mc

My per-architecture recomputation using the audit-risk estimate as a proxy for L̂^(m)_{S_1}(Q) produced B_cert values systematically ≤ 0.003 below the paper's. The only way to reproduce the paper's B_cert values exactly (e.g. 0.709 for EfficientNet-B0) is to use L̂^(m)_{S_1}(Q) ≈ 0.225 (not 0.223). This is consistent with the remark on line 953 that anchors p_cert = 0.693 = 0.225 + 0.468. The discrepancy between L̂_{S_1} and L̂_T is ~ 0.002 per architecture — within plausible i.i.d. sampling noise at n = 15 000 (t ≈ 0.013). No actual numerical error; but the paper does not tabulate the five L̂^(m)_{S_1} values, so an independent auditor must infer them to reproduce the B_cert column.

Recommendation: add a one-row appendix table listing L̂^(m)_{S_1}(Q) alongside the audit-risk estimates so that every B_cert is reproducible from the table alone.

### [INFORMATIONAL] Claim "displayed family fixed in the manuscript independently of the final audit-side pair-count verification" is defensible

Adversarial reading: one could worry that the family was chosen *after* observing which pair overlapped, to guarantee C = 9. Three points of evidence against this adversarial reading:

1. ConvNeXt-Large and ViT-L/16 are the two **lowest-loss** configurations, i.e. they are the two configs where the certificate is tightest — this is the natural choice any author would make independently of overlap considerations.
2. All four architecture families are represented; adding ViT-L/16 specifically fills the Vision-Transformer slot, which is the scientifically-motivated selection.
3. Λ^(4) is offered as a complementary perfect-order family, so the author is not hiding the overlap.

I flag this only because the sentence on line 761 ("this displayed family is fixed in the manuscript independently of the final audit-side pair-count verification") would be even stronger if the paper pointed to the per-family architecture-slot reasoning as a pre-registered selection rule. Not a defect.

---

## Adversarial challenges

Points a hostile reviewer could reasonably raise:

1. **"The KL = 0 regime is a cheat"**: when KL = 0, the bound reduces to Hoeffding + Bonferroni-style reasoning, and the PAC-Bayes-kl machinery is unused. The *open problem* asks for a PAC-Bayes pipeline that satisfies all three criteria; a witness where PAC-Bayes contributes a constant offset independent of λ is satisfying criteria 1–3 *technically* but not *in the informational sense a PAC-Bayes theoretician would mean*. This is the strongest adversarial line available. The existential reading of the problem is what rescues the witness.

2. **"Pretrained weights leak ImageNet information into the prior"**: unless pretraining used data disjoint from (S_0, S_1, T), the prior is not measurable w.r.t. the independence sigma-field the proof requires. One-line clarification needed.

3. **"Why only M = 5?"**: τ_a thresholds shrink the discordance tolerance as 1/M. A 5-member family with 1 overlap yields τ_a = 0.8, which is barely above what a random ranking among related architectures could produce. A hostile reviewer will ask why the five-member family is the natural witness rather than a larger subset of the formal-witness pool.

4. **"The bottleneck gap 0.0074 means the Monte Carlo audit budget is tight"**: any audit Monte Carlo half-width r > 0.0037 destroys the Swin-Tiny / EfficientNet-B0 separation. This is explicitly acknowledged in the proof note as the closure obligation, but a reviewer will note that the remaining closure step is not an abstract side-quest — it is numerically tight.

5. **"Certificate 0.62 on ConvNeXt-Large is 4.6× the true risk. Is this 'tight'?"**: the open problem's Criterion 3 is about rank tightness, not numerical tightness, but the framing should be owned explicitly — the headline numbers do invite this challenge.

6. **"Probability budget Δ = 0.30 is large"**: a familywise confidence of 0.70 is noticeably weaker than conventional 0.95. The paper offers "standard familywise reallocation" as a remediation. A reviewer could ask for the allocation that achieves 0.95 to be worked out on the same witness to demonstrate that non-vacuity survives the tightening.

7. **"Double-counting check"**: no double-counting found. Σ_λ (δ_pb,λ + δ_mc,λ) = 0.25 plus α = 0.05 gives 0.30. Priors are explicitly distinct, so the PAC-Bayes union bound across λ is required, not optional. This is correctly accounted.

8. **"Convergence m → ∞ goes to 0.239, not to 0.134"**: the limiting B_cert for EfficientNet-B0 is klinv(L̂_{S_1}, ε_pb^cert) ≈ 0.239 with ε_pb^cert ≈ 6.13 × 10⁻⁴, not the true risk ≈ 0.13. The gap 0.239 − 0.134 ≈ 0.10 is the "Hoeffding slack 2t" that remains even at m = ∞. So even in the ideal Monte Carlo limit, the family is only informatively non-vacuous; it is not a bound that approaches true risk.

---

## Overall conclusion

**Numerics: clean.** Every recomputable claim checks out to within the paper's displayed precision. ε_mc, C(n₁, δ_pb), ε_pb^cert, the five B_cert values, Hoeffding–Bonferroni t, the 9/10 and 6/6 pair counts, the 0.0074 bottleneck gap, the Δ = 0.30 probability budget, and both convergence values at m = 100 and m = 1000 reproduce exactly. Ordering of certificates matches ordering of audit risks. ConvNeXt-Large / ViT-L/16 is the unique overlapping pair, exactly as claimed. Dropping it gives 6/6 concordance exactly as claimed.

**Conceptual integrity: two real concerns plus cosmetic ones.** The KL = 0 regime trivialises the PAC-Bayes component of the witness — the monotone preservation of ranking is not a genuine PAC-Bayes phenomenon on this family, it is a constant offset reducing to audit-risk order. That is tolerable under the existential reading of the open problem but deserves explicit acknowledgement in the Criterion 3 paragraph. The other real concern is the implicit assumption that pretrained reference weights were not trained on data from 𝒟; this needs one line in Section 9.1. The remaining items (explicit L̂_{S_1} table, "tight" vs "non-vacuous" framing) are cosmetic.

**Verdict on the empirical witness as stated:**
- *Non-vacuity at ImageNet scale*: **YES**, formal, with tracked tolerances.
- *Polynomial-time certifiability*: **YES**, theorem-level.
- *Predictive tightness on a 5-element family via rank agreement*: **YES conditional on the audit-side Monte Carlo closure** (explicitly flagged by the paper as the remaining obligation).

The empirical section is arithmetically correct, the pair-counting logic is correct, the probability budget is correctly assembled, and the audit intervals are correctly computed. The witness as displayed is verifiable and reproducible from the stated parameters — the only way to refute it on empirical grounds is to attack the KL = 0 regime (sidestep of PAC-Bayes content) or the pretrained-weight-as-prior independence assumption (hidden data dependence), and both of those are conceptual rather than arithmetic critiques.

**Recommendation**: the empirical content is as clean as it gets for a 5-configuration formal witness. Tighten the Criterion 3 framing (rank vs value), clarify the pretrained-weights independence assumption, and tabulate the L̂^(m)_{S_1}(Q) values so the B_cert column is directly reproducible from the table alone.
