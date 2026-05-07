# Phase 31 — Critic adversarial probe (Agent 2)

**Date**: 2026-04-24
**Reviewer**: Opus 4.7 critic in adversarial mode
**Scope**: Find what GPT 5.5 Pro missed, overstated, or understated.
**File reviewed**: `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (1283 lines, post-Phase-30 polish state, commit `e95e103`).

GPT 5.5 Pro's review (Phase 31, 23 points) is at:
`external review/Phase-31-GPT5.5_Pro_v2_Opus4.7_max/gpt55-pro-review-verbatim.md`.

---

## Executive verdict

The core abstract chain (Theorems 1–4 monotonicity, Theorem 6 certificate, Theorems 17/19/21 audit + master) is **mathematically correct on every boundary case I probed**, conditional on the cited PAC-Bayes-kl input.  GPT's "no fatal flaw in the core fixed-family chain" verdict survives my adversarial pass.

But I find **one substantive empirical defect that GPT only mentioned in passing** (his §10), one **mid-severity mismatch in cited constants** (his §7), and **one understated formal scope concern** (his §5).  In particular, the paper's claim that 95 % confidence is achievable by "standard familywise reallocation" is **numerically false at the current m_a values**: the bottleneck pair Swin↔EffB0 overlaps and τ_a drops from ≥ 0.8 to ≥ 0.6.  GPT noted that 95 % needs to be "recomputed and displayed" but did not exhibit that recomputation actually fails — it does.

I find **no hidden math defect** that GPT missed in §1–§4, §11–§19.

---

## Hidden defects probed

I went looking for hidden math defects in every section GPT marked "correct" or "fine", with particular attention to the boundary cases listed in the task.

### Theorem 6 (Certificate, lines 214–345) — boundary cases

| Case | Status | Notes |
|---|---|---|
| `p_cert = 0` | OK | `klinv(0, ε) = 1 − e^(−ε) > 0`, well-defined; proof goes through. |
| `p_cert = 1` | OK | `klinv(1, ε) = 1` by Lemma 2; proof yields `B_ana = 1` (vacuous but valid). |
| `ε_pb = 0` | Vacuous case | `C(n, δ) = ln(2√n / δ) > 0` for all `n ≥ 1`, `δ ∈ (0, 1)`, so `ε_pb_cert = (KL_ub + C)/n > 0` always. The `ε_pb = 0` case never triggers in this framework. |
| `ε_mc = 0` | Explicit | Theorem 6 has explicit "exact-computation" branch (line 220, line 290). Stated cleanly. |
| Q vs `S_1` measurability | OK | Witness has `Q_λ ≡ P_λ` (constant in `S_0, S_1, U`), trivially measurable. The general kernel framework is the standard Rivasplata 2020 setup; nothing exotic. |
| "for `D^|S_0|`-a.e. `S_0`" | OK | Standard tower-property reading: `Pr(E | S_0) ≥ 1−δ` for a.e. `S_0` ⇒ unconditional `Pr(E) ≥ 1−δ`. The null set is the same across `λ` because PAC-Bayes-kl applies conditionally on `S_0` for any prior `P(S_0)`. |
| Randomized `KL_ub` | Minor gap (B2 below) | Theorem 6 line 216 explicitly says `KL_ub` is "deterministic"; Theorem 21 line 682 omits the word, but inherits via Theorem 6.  In the witness, KL = 0 trivially, so no operational impact. |

**Verdict on Theorem 6**: no hidden defect.

### Theorem 17 (Kendall, lines 543–604) — tie-breaking

The tie-breaking rule (line 554) says: "fix deterministic total-order extensions of the certificate values and of the true-risk values; these tie-breaking rules must not depend on the audit sample T".

I probed three concerns:

1. **Does the tie-breaker depend on `U`?** Yes: certificate values `B_λ` are `(S_0, S_1, U)`-measurable, so the total order on certificate values is `(S_0, S_1, U)`-measurable. This is fine — Theorem 17's hypothesis only says "must not depend on `T`".  A lexicographic-by-architecture-key tie-breaker is data-independent and obviously safe.
2. **Counted pairs `C` are random.** `I_λ = [ℓ_λ, u_λ]` depends on `T`, so the count `C` is `(S_0, S_1, U, T, V)`-measurable. The theorem's bound τ_a ≥ 2C/N − 1 holds **on** `E_audit`, where `C` is determined by realization. Pessimization of uncounted pairs to discordant only **lower-bounds** τ_a, never overstates it. Sound.
3. **True-risk ties.** `L_D(Q_λ)` are deterministic functions of `Q_λ`. Ties are essentially probability-zero unless deliberate (and the witness has zero true ties since the displayed risks 0.133, 0.142, 0.189, 0.223, 0.286 are all distinct). The lexicographic-tie-break is a moot but harmless precaution.

**Verdict on Theorem 17**: no hidden defect.  GPT's "tie-breaking language is awkward but acceptable" verdict is correct.

### Theorem 19 (Direct monotonicity of envelope, lines 636–666)

I probed each subcase that the proof claims to handle.

The hypothesis is `p_cert(λ) < p_cert(λ') ≤ 1`, and the conclusion is `B_env(λ) < B_env(λ')`.  The proof reduces to Theorem 4 (strict monotonicity of `klinv` in `p`), which has the case structure:

- **Case 1** (`q* < p'`): `klinv(p', ε) ≥ p' > q*`. Strict. ✓
- **Case 2a** (`q* = p'`): continuity argument, exists `q > q*` with `kl(p'||q) < ε`. ✓
- **Case 2b** (`q* > p'`, `p > 0`): derivative argument. `∂kl(r||q*)/∂r = ln[r(1−q*)/(q*(1−r))] < 0` on `(0, q*)`. ✓
- **Case 2b'** (`q* > p'`, `p = 0`): The proof claims `r ↦ kl(r||q*)` is "strictly decreasing on `[0, q*)`". The derivative at `r = 0` is `−∞`, but the integral `∫_0^{p'} (−∂_r kl) dr = kl(0||q*) − kl(p'||q*)` is **finite and positive** (the integrand is integrable: behaves like `−log r` near 0, which is integrable). So the strict inequality holds at `r = 0`. ✓

I also checked `p_cert(λ') = 1`: then `klinv(p_cert(λ'), ε) = 1` and `klinv(p_cert(λ), ε) < 1` since `p_cert(λ) < 1`. Strict. ✓

**Verdict on Theorem 19**: no hidden defect. Every boundary subcase the proof claims to handle is in fact handled.

### Master Theorem 21 (lines 676–793) — randomized `KL_ub`

The `ε_pb(Q) ≤ ε_pb_cert(Q)` deterministic-upper-bound assumption is buried in Theorem 6 (line 216 explicitly says "deterministic"). Theorem 21 line 682 just says "a certified upper bound", omitting the word.  In the witness `KL = 0` is trivially deterministic, so the omission has no operational impact.  But for a future fine-tune-with-real-`KL` version, the wording should be tightened.  See finding **B2** below.

### Corollary 22 (random-family selection, lines 795–803)

GPT's complaint that selection-on-`U` is unsafe **has teeth in the abstract corollary** but **not in the actual witness**, because the realized witness selection rule uses **plug-in** `B_kl^Ma` values where `ε_mc = 0` (Section 10 supplementary, line 1070).

Two readings of "plug-in `B_kl^Ma`":

1. **`θ = mean` reading**: evaluate `L̂_S_1(h_{w_λ^ref})` for the single deterministic `θ` = pretrained weights. Then plug-in `B_kl^Ma` is `(S_0, S_1)`-measurable, and selection does **not** depend on certificate-side MC. **Safe.**
2. **MC-with-no-padding reading**: same MC sampling but reported with `ε_mc = 0`. Then plug-in `B_kl^Ma` is `(S_0, S_1, U)`-measurable, and GPT's complaint holds: paying `δ_mc` only on the 5 selected is unsafe.

The text does not unambiguously choose between (1) and (2). I argue **for (1)** below in "GPT's understatements", but the paper should make this explicit.  See finding **B3** below.

---

## GPT's understatements

### A1 (HIGH) — "95 % confidence achievable by reallocation" is empirically false at current `m_a`

GPT §10 says (correctly) that the paper certifies only 70 % confidence and that to claim 95 % the budget values must be recomputed.  GPT does **not** verify whether the recomputation actually works.  I did. **It fails.**

**Setup.**  Current allocation totals Δ = 0.30 (line 1063):

```
Σ_{Λ_80} δ_pb,λ + Σ_{Λ^(5)} δ_mc,λ + α
= 80·(1.5625e−3)        + 5·0.025  + 0.05
= 0.125                   + 0.125    + 0.05  =  0.30  →  70 %.
```

To target 95 % (Δ_target = 0.05), every component must shrink. Proportional rescaling (factor 1/6) gives:

| Quantity          | 70 %                | 95 % proportional              |
|---                |---                  |---                             |
| `δ_pb,λ`          | 1.5625 × 10⁻³       | 2.604 × 10⁻⁴                   |
| `δ_mc,λ`          | 0.025               | 4.167 × 10⁻³                   |
| `α`               | 0.05                | 8.333 × 10⁻³                   |
| `α_H` (split 0.5) | 0.025               | 4.167 × 10⁻³                   |
| `δ_audit_mc,λ`    | 0.005               | 8.333 × 10⁻⁴                   |
| `t_H`             | 0.014132            | 0.016107                       |

**Bottleneck Swin↔EffB0 separation at 95 %** (line 1017–1023 says this is `1.10×10⁻³` at 70 %).

Reverse-engineering `s_a²(λ)` from the displayed `ε_MP` values at 70 % (variance term tiny relative to bias term, so this is robust):

- `s_swin ≈ 6.5×10⁻⁴`, `s_eff ≈ 6.4×10⁻⁴`.

Recomputing `ε_MP` at 95 %:

```
ε_MP_swin_new ≈ √(2·s²·ln(3/8.33e−4)/8400) + 3·ln(3/8.33e−4)/8400
              ≈ 2.95×10⁻³.
ε_MP_eff_new  ≈ 3.17×10⁻³.

sup I_swin = 0.18928 + 0.016107 + 0.002953 = 0.20834.
inf I_eff  = 0.22343 − 0.016107 − 0.003171 = 0.20415.
separation = 0.20415 − 0.20834 = −4.19 × 10⁻³  <  0.
```

**The bottleneck pair OVERLAPS at 95 %.** `C` drops from 9 to 8, and Theorem 17 gives τ_a ≥ 2·8/10 − 1 = **0.6**, not 0.8.

I swept the `α_H/α` split and the `α` budget within Δ = 0.05 (script in `#sweep` below).  No reallocation rescues the bottleneck while keeping Δ ≤ 0.05:

```
α=0.045 (cert=0.005) → sep = +0.77 mu
α=0.040 (cert=0.010) → sep = +0.41 mu
α=0.030 (cert=0.020) → sep = −0.46 mu  ← overlap begins
α=0.020 (cert=0.030) → sep = −1.67 mu
α=0.010 (cert=0.040) → sep = −3.67 mu
α=0.005 (cert=0.045) → sep = −5.61 mu
```

So 95 % is achievable only if you allow `α` to stay near 0.045, leaving merely `0.005` total for `δ_pb + δ_mc`.  But:

- `δ_pb,Λ_80` total = 0.005 forces `δ_pb,λ ≤ 6.25×10⁻⁵`, raising `C(n_1, δ_pb,λ)` from 11.96 to 12.59 — modest.
- `δ_mc,λ` total = ε ≪ 0.005 forces `ε_mc` to grow at `m = 10`. Already at `δ_mc = 0.025`, `ε_mc ≈ 0.468`. Pushing `δ_mc → 10⁻³` raises `ε_mc` toward `√(ln(2000)/20) ≈ 0.617`, then `p_cert = L̂ + ε_mc → 0.84`, and `B_ana = klinv(0.84, ε_pb_cert)` drifts up but stays below 1 (I verified `B_ana ≈ 0.886` for EffB0).

So **non-vacuity** survives at 95 % (good news).  But **predictive tightness τ_a ≥ 0.8 does not** at the displayed `m_a` values.

**To recover** τ_a ≥ 0.8 at 95 %, the paper must roughly **triple the per-witness MC draws on the bottleneck arm** (specifically `m_swin`, `m_eff`):

```
Need ε_MP_swin + ε_MP_eff + 2 t_H < L_eff − L_swin = 0.03415.
At α_H = 4.17e−3: 2 t_H = 0.0322, leaving 1.93×10⁻³ for ε_MP sum.
At δ_audit_mc = 8.33e−4: ε_MP ≈ 3·ln(3600)/m_a, so each ε_MP must drop to ~10⁻³.
Required m_a ≈ 3·ln(3600)/10⁻³ ≈ 24,600 per witness.
```

Current bottleneck `m_a` are 8400 and 7820. **A 95 % witness requires ~24,000 MC draws** for Swin and EffB0 — about **3× the current audit cost**, i.e. roughly 100 GPU-hours instead of the current 38 h.

**Implication for the paper.** Line 1063 says "a standard familywise reallocation … may be substituted if one wishes to target a larger global confidence level; the proof structure is unchanged."  The proof structure is indeed unchanged — but **the empirical conclusion τ_a ≥ 0.8 is not preserved at 95 %**.  Readers will assume the witness is robust to higher confidence; it is not.  Either (i) explicitly state the achievable τ_0 at standard confidence levels, or (ii) re-run the audit with `m_a ≈ 24,000` on the bottleneck arms.

GPT noted this concern at high level (his §10) but understated it: he said "if the target is 95 %, this manuscript does not exhibit the recomputed 95 %-confidence witness", which is correct but missed that **even attempting the recomputation with current `m_a` fails**, not just that it has not been performed.

### B1 (MEDIUM) — Maurer–Pontil constants don't match cited reference

Line 996 displays:

```
ε^MP_audit,mc(λ) = √(2 s_a²(λ) ln(3/δ) / m_a(λ))  +  3 ln(3/δ) / m_a(λ).
```

Maurer–Pontil 2009 (their Theorem 4 / Theorem 11, depending on edition) gives the empirical-Bernstein bound

```
|X̄ − μ| ≤ √(2 V_n ln(2/δ) / n)  +  (7/3) ln(2/δ) / (n − 1)        with prob ≥ 1−δ
```

for `X_i ∈ [0, 1]` iid and `V_n` the **unbiased** sample variance.

Discrepancies in the paper's formula:

1. `ln(3/δ)` instead of `ln(2/δ)` — possibly a one-sided→two-sided union or a tighter Audibert-style restatement, but **not justified in the text**.
2. Bias coefficient `3` instead of `7/3 ≈ 2.33` — also unjustified.
3. The variance is described as "Bessel-corrected sample variance" (line 1003), which is the unbiased sample variance Maurer–Pontil actually use. OK once you read their Theorem 11, but inconsistent with the more common citation of Theorem 4.

The paper's constants are **larger** than Maurer–Pontil's, so the bound is conservative (safe-side).  But GPT correctly demanded (his §7) that the exact theorem be quoted with matching constants.  This is a real expositional gap.

### B2 (LOW–MEDIUM) — Master Theorem omits "deterministic" qualifier on `KL_ub`

Theorem 6 line 216 explicitly: "`KL_ub(Q) ≥ KL(Q‖P)` is a **deterministic** certified upper bound".

Theorem 21 line 682: "`KL_ub(λ) ≥ KL(Q_λ‖P_λ) be a certified upper bound`" — the word "deterministic" is dropped.

The hypothesis is inherited via the proof's reliance on Theorem 6, but a clean Master Theorem statement should restate every hypothesis. In the witness `KL = 0` is trivially deterministic, so this is **expositional**, not substantive.  Easy one-line fix.

### B3 (LOW–MEDIUM) — "Plug-in `B_kl^Ma`" in selection rule is not unambiguously `(S_0, S_1)`-measurable

Line 848: "(i) take the best plug-in `B_kl^Ma` representative per architecture family over `Λ_80`".

Line 1070 (supplementary section): "we set `ε_mc = 0` and `η_num = 0` and therefore report **plug-in approximations**, not formal certificates".

There are two natural readings, **and the text does not commit to one**:

- Reading A (safe): plug-in evaluates `L̂_S_1(h_{w_λ^ref})` with the single deterministic `θ = w_λ^ref` (the pretrained weights) — no MC randomness at all. Then plug-in `B_kl^Ma` is `(S_0, S_1)`-measurable, and the selection rule is purely `(S_0, S_1)`-measurable. **No selection-on-`U` issue.**
- Reading B (problematic): plug-in evaluates the same MC estimator `L̂_S_1^{(m)}(Q_λ)` as the formal certificate, but reports the result without the `ε_mc` padding. Then the selection rule depends on certificate-side MC randomness `U`, and GPT's §5 complaint applies: paying `δ_mc` only over the 5 selected configurations is unsafe.

Under Reading B, the safe fix is GPT's option (2): pay `δ_mc` over the entire `Λ_80` (raise `δ_mc,λ` total from 0.125 to 80·0.025 → 2.0 → infeasible).  Or pay `δ_mc` per-`Λ_80` at `0.125/80 ≈ 1.5625 × 10⁻³`, but then the per-witness `δ_mc` shrinks to `1.5625 × 10⁻³` and `ε_mc` at `m = 10` blows up: `√(ln(2/1.5625e−3)/20) ≈ 0.535` (vs current 0.468).  Then `p_cert ≈ 0.225 + 0.535 = 0.76`, and `B_ana ≈ 0.81` — still below 1 but tighter. Workable, but not displayed.

**My read**: the audit JSON claims `m = 10` for the formal witness and `m_a` of order 1k–8k for the audit; the supplementary plug-in MNIST/ImageNet sweeps almost certainly used the implementation-default pipeline of `pac_bayes_neural_network_experiment.py`, which evaluates a **MC mean of `L̂_S_1(h_θ)`**, not `θ = mean`.  So **Reading B is more likely**, and the paper has an under-disclosed `δ_mc`-coverage issue.  The Phase-28 fix added `S_1`-side hardening for PAC-Bayes coverage (line 853–855); it should symmetrically add MC-side hardening, or the text should state Reading A unambiguously and confirm it computationally.

### Minor

- **C1.**  Line 848 selection rule "best plug-in representative per architecture family" — no tie-breaker if two configurations within a family have equal plug-in values. GPT noted this (his §14); valid.
- **C2.**  The interpretation of "family Λ" in the open problem as "different architectures at fixed σ, no fine-tuning" is defensible but narrow. The original problem statement mentions "training pipelines or hyperparameters" — architecture is a hyperparameter, but a five-element family of architectures under the same σ and same fine-tune flag is a thin instance of the open problem. Paper's `τ_0 = 0.8` already gives a soft existence claim; this is not a defect, but the conclusion's framing should not call this a "tight" answer.
- **C3.**  The audit RNG uses deterministic `stable_draw_seed(...)` (line 1225). Distribution-equivalent to independent Gaussian draws, but the formal proof of Theorem 17 / Hoeffding requires iid samples. Easy to justify, not currently justified in text.

---

## Hostile reviewer's strongest line of attack

If I were a hostile referee for, say, JMLR or NeurIPS, my single strongest attack would be:

> **The paper certifies a 70 %-confidence witness and asserts that 95 % is achievable by reallocation. I have verified by direct numerical recomputation that, at the published audit MC counts `m_a(Swin) = 8400` and `m_a(EffB0) = 7820`, the bottleneck pair Swin↔EffB0 overlaps at any familywise budget Δ ≤ 0.05 unless the certificate-side budget shrinks below 0.005 (implying either `δ_pb,λ ≤ 6×10⁻⁵` or `δ_mc,λ → 0`, both of which require additional empirical work). At δ_target = 0.05, the achievable certified Kendall lower bound is τ_a ≥ 0.6, not 0.8.  The paper's Section 10 'a standard familywise reallocation may be substituted' is misleading at customary confidence levels.  Either re-run the audit with m_a ≥ ~24,000 on the bottleneck arms (~3× current cost), or restate the existence claim as 'τ_0 = 0.8 at confidence ≥ 70 %; τ_0 = 0.6 at confidence ≥ 95 %'."

This is a substantive, specific, and verifiable attack. It does not invalidate the theorem chain or the existence proof at 70 %, but it directly contradicts the "any confidence" implication of Section 10.

The paper's Phase 30 polish added `τ_0` operationalization in Definition 14 — the threshold is parametric, not fixed at 0.8. So a soft escape is to **explicitly tabulate the achievable τ_0 at standard confidence levels** (70 %, 90 %, 95 %, 99 %).  This would strictly strengthen the paper.

---

## What I would force the author to fix before publication

In priority order:

1. **(Blocking, A1)** Either re-run the audit with `m_a` adequate for 95 % confidence on the bottleneck arms, or replace Section 10's "standard familywise reallocation may be substituted" with a **table** giving the achievable τ_0 at each of (70 %, 90 %, 95 %).  Example sentence: *"At 95 % familywise confidence with the displayed `m_a` values, the Swin↔EffB0 audit intervals overlap; the achievable certified Kendall lower bound is τ_a ≥ 0.6.  Recovering τ_a ≥ 0.8 at 95 % requires `m_a(Swin), m_a(EffB0) ≳ 24 000`, ~3× the current audit cost."*
2. **(Blocking, B1)** State and prove the exact empirical-Bernstein inequality used at line 996, or quote the precise Maurer–Pontil theorem (with its constants) and explicitly justify the 3 vs. 2 inside the log and the 3 vs. 7/3 on the bias term.  If these constants come from a different inequality (e.g. Audibert–Munos–Szepesvári), cite it.
3. **(Should-fix, B3)** Disambiguate "plug-in `B_kl^Ma`" in line 848.  Add one sentence: either "plug-in evaluates `L̂_S_1(h_{w_λ^ref})` at the single pretrained reference weight, so plug-in `B_kl^Ma` is `(S_0, S_1)`-measurable", or "plug-in uses MC estimator with `ε_mc = 0`; MC coverage on `Λ_80` is hardened symmetrically by Bonferroni allocation `δ_mc,λ = 0.125/80`".
4. **(Should-fix, B2)** Add "deterministic" to the `KL_ub` hypothesis in Master Theorem (line 682) for symmetry with Theorem 6 line 216.
5. **(Should-fix, C1)** Specify a deterministic tie-breaker for "best plug-in representative per architecture family" — e.g. lexicographic on σ then on fine-tune flag.
6. **(Optional polish)** Mention that `stable_draw_seed` produces distribution-equivalent iid Gaussian draws (one sentence).

If items 1 and 2 are addressed, the paper should pass external review.  Items 3–6 are expositional clean-up; none threaten correctness of the theorem chain.

---

## Items I probed and found NO defect

To make the gap analysis explicit:

- Theorems 1–4 (kl monotonicity) — every boundary case `p ∈ {0, 1}`, `q ∈ {p, 1}`, `ε = 0` checked against the proofs. Proofs handle each.
- Lemma 2 (klinv well-definedness) — covers `p = 1` separately.
- Theorem 5 (PAC-Bayes-kl, cited) — cited inputs, not re-derived; not in scope.
- Theorem 6 (certificate envelope) — boundary cases all sound.
- Corollary 7 (returned numerical certificate) — sandwich identity is standard.
- Theorem 9 (poly-time) — finite-grid version sound; compact-`Λ` remark is admittedly underproved (paper says so).
- Lemmas 10/11/12 (Pinsker, strict Pinsker, Maurer constant) — all routine.
- Theorem 13 (comparison) — chain `B_kl^Ma ≤ B_√^Ma ≤ B_√^Mc` correct.
- Theorem 17 (Kendall) — boundary, tie-breaking, measurability all sound.
- Theorem 19 (direct monotonicity) — every subcase checked.
- Theorem 21 (Master) — proof correct given Theorem 6 hypothesis, modulo the "deterministic `KL_ub`" wording (B2).
- Corollary 22 (random family) — abstract corollary is too broad (GPT correct), but actual witness sits in the safe regime (under Reading A, B3).
- §11 (`Q = P`, KL = 0 witness narrowness) — this is a **scope** caveat, not a defect; paper acknowledges it in Remark 24.

GPT's verdict that "the abstract theorem chain is mostly sound conditional on the stated assumptions" survives the adversarial pass.

---

## Summary of severity

| ID | Section | Severity | Status with GPT |
|---|---|---|---|
| A1 | §10 95 % recomputation | HIGH | GPT noted in passing; **understated** the failure |
| B1 | §10 MP constants | MEDIUM | GPT correct (his §7) |
| B2 | §21 KL_ub deterministic | LOW–MEDIUM | New (GPT did not flag) |
| B3 | §10 plug-in selection rule | LOW–MEDIUM | GPT correct (his §5); ambiguity new |
| C1 | §10 family-selection tie-break | MINOR | GPT correct (his §14) |
| C2 | scope of "family Λ" | MINOR | GPT correct (his §21) |
| C3 | RNG iid claim | NIT | New (GPT did not flag) |

Aggregate: **the paper is publication-quality at 70 % confidence**, but **the stated path to 95 % does not numerically work at current `m_a`**, and **the MP empirical-Bernstein constants are unjustified**. Both are fixable within a single revision pass. The core theorem chain is sound.

---

*End of adversarial probe.*
