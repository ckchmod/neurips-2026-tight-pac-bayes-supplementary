# Phase 17 — Codex Audit Cross-Validation (2026-03-23)

## Methodology

Three independent assessment tracks were launched to verify the Phase 17 Codex rigorous audit summary:

1. **Track 1 (Lead):** Independent max-effort analysis by Claude Opus 4.6, reading all cited source locations and assessing each issue against the actual text.
2. **Track 2 (OMC Agents):** Three independent background agents (critic, architect, analyst) — **failed** (hallucinated without reading files; results discarded entirely).
3. **Track 3 (Native Team):** Three Opus 4.6 agents with inter-agent communication (agent-a: MAJOR 1–2, agent-b: MAJOR 3, agent-c: MINOR 4–7). All read the source files, quoted exact text, and delivered structured verdicts.

Cross-validation is between Track 1 and Track 3 (the two tracks that produced valid results).

---

## Reviewed Materials

- `proof/tight-pac-bayes-paper.tex` (full paper with appendices)
- `solveall-proof-post.tex` (self-contained 10-theorem proof post)
- `tight-pac-bayes-bounds-deep-networks.md` (original open problem statement)
- `external review/phase17-codex-rigorous-audit-summary-2026-03-23.md` (the audit under review)

---

## Executive Summary

The Codex audit is a competent, factually accurate review that found **zero mathematical errors** in the core theorem chain. However, 6 of its 7 issues are concerns the paper **already prominently discloses** in its own text. The audit confirms the paper's self-assessment rather than discovering hidden problems. One genuine minor expositional issue (MINOR 5) was identified. The audit also undersells Theorem 3.7 (Direct Monotonicity) and contains incorrect line references for MINOR 7.

---

## Verdict Matrix

| Issue | Track 1 (Lead) | Track 3 (Native Team) | Consensus Verdict | Action Needed? |
|-------|----------------|----------------------|-------------------|----------------|
| **MAJOR 1** — Plug-in certificates | PARTIALLY VALID | PARTIALLY VALID (agent-a) | **PARTIALLY VALID** | No — disclosed in 4 locations |
| **MAJOR 2** — τ theorem vacuous | PARTIALLY VALID | PARTIALLY VALID (agent-a) | **PARTIALLY VALID** | No — disclosed in 3 locations |
| **MAJOR 3** — Framing overstates | PARTIALLY VALID → FP | PARTIALLY VALID, low (agent-b) | **PARTIALLY VALID (low)** | No — standard existence-theorem framing |
| **MINOR 4** — Estimated risk proxy | PARTIALLY VALID, trivial | PARTIALLY VALID (agent-c) | **PARTIALLY VALID** | Optional editorial polish only |
| **MINOR 5** — δ\_num awkward | PARTIALLY VALID | VALID (agent-c) | **VALID (minor)** | One-line remark would help |
| **MINOR 6** — Poly-time assumptions | FALSE POSITIVE | FALSE POSITIVE (agent-c) | **FALSE POSITIVE** | No |
| **MINOR 7** — Continuous-Λ sketch | FALSE POSITIVE | VALID but disclosed (agent-c) | **FALSE POSITIVE** | No — paper says "omitted" |

---

## Detailed Issue-by-Issue Analysis

### MAJOR 1 — "90/90 non-vacuous certificates" are plug-in values, not formal certificates

**Audit claim:** The empirical sweep sets ε\_mc=0, η\_num=0 (plug-in convention). Only one explicit formal witness with nonzero error budgets. Headline "90/90 certificates" overstates formal certification status.

**Source evidence (paper already discloses in 4 locations):**

1. **paper.tex:383–392** — "Following standard practice in the PAC-Bayes empirical literature [Dziugaite2017, Zhou2019], we treat the Monte Carlo estimate as exact (i.e., ε\_mc = 0, η\_num = 0)... Since ε\_mc = 0 is a **plug-in convention (not a formal elimination of Monte Carlo randomness)**, the reported bounds are **approximations** to the formal certificates of Theorem 3.4." Provides formal witness: EfficientNet-B0 with m=10, δ\_pb=δ\_mc=0.025, η\_num=10⁻¹⁰ → B\_cert ≈ 0.709 < 1. Convergence series: m=100 → 0.390, m=1000 → 0.287.

2. **paper.tex:361–363** (Remark after Master Theorem) — "the ε\_mc = 0 convention used in Section [empirical] is a standard plug-in approximation, not a rigorous elimination of Monte Carlo randomness."

3. **proof-post.tex:509** — "the reported bounds are therefore plug-in approximations to the formal certificates of Theorem [certificate]."

4. **proof-post.tex:554–557** — Dedicated remark titled "Formal non-vacuity witness with tracked error tolerances" reproducing the same witness.

**Verdict: PARTIALLY VALID.** The audit is factually correct — the 90 values are plug-in approximations and only one formal witness is provided. However, the paper explicitly and repeatedly calls these "plug-in approximations" (not formal certificates), provides a formal witness with convergence behavior, and cites this as standard practice following Dziugaite & Roy (2017) and Zhou et al. (2019). The paper's disclosure is more thorough than most PAC-Bayes empirical papers. No editorial change needed.

---

### MAJOR 2 — Predictive-tightness theorem is conditional and practically vacuous

**Audit claim:** The Kendall τ lower bound depends on unknown δ\_L and gap\_max. Paper acknowledges the bound is vacuous at observed scales. Empirical τ values are observations, not theorem consequences.

**Source evidence (paper already discloses in 3 locations):**

1. **paper.tex:474–478** — "The theoretical τ lower bound (Theorem 3.6) **is vacuous at all observed scales** because the minimum pairwise risk separation δ\_L is tiny (configs with similar σ have nearly identical L\_D, giving δ\_L ≈ 10⁻⁵)."

2. **paper.tex:766–768** — "The theoretical rank-consistency guarantee... uses a worst-case analysis... which yields **vacuous lower bounds** when any two configurations have nearly identical true risks."

3. **paper.tex:770–776** — Proposes two specific avenues for future tightening (kl-inversion gap bound, distributional separation).

**Key omission in the audit:** The audit focuses entirely on Theorem 3.6 (Kendall τ, conditional/vacuous) while ignoring the complementary **Theorem 3.7 (Direct Monotonicity)**, which provides a **deterministic, non-vacuous** pairwise certificate-ordering guarantee: if L̂ decreases and KL decreases, then B\_cert strictly decreases. This is a genuine structural result that the audit undersells.

**Verdict: PARTIALLY VALID.** The factual observations use the paper's own language ("vacuous at all observed scales"). The paper explicitly separates the structural theorem (proving the form of a τ guarantee) from empirical evidence (demonstrating practical strength) and never claims the theorem alone delivers practical-scale τ values. No editorial change needed.

---

### MAJOR 3 — Master-theorem / abstract framing overstates unconditional closure

**Audit claim:** Narrative says "resolved" but criteria are conditional/structural: Criterion (I) is a sufficient condition, Criterion (II) is polynomial-time under (A5)–(A6), Criterion (III) has a vacuous τ guarantee.

**Analysis of the original problem (tight-pac-bayes-bounds-deep-networks.md):**

> "**Determine whether there exists** a PAC-Bayes framework (choice of admissible priors/posteriors and bound/estimation procedure) such that..."

This is an **existence question**. The paper answers YES and exhibits the framework. This is how existence theorems work in mathematics — they come with hypotheses.

**Assessment of assumptions (A1)–(A6):**

| Assumption | Assessment |
|---|---|
| **(A1)** Prior independence | **Definitional** — required by ALL PAC-Bayes bounds |
| **(A2)** Finite KL | **Definitional** — without finite KL, no PAC-Bayes bound gives information |
| **(A3)** Monte Carlo access | **Trivial** — sampling from Q is required to compute anything |
| **(A4)** Distinct risks | **Generic** — fails only at measure-zero ties |
| **(A5)** KL computability | **Trivially satisfied** — closed-form for diagonal Gaussians |
| **(A6)** Efficient sampling/evaluation | **Trivially satisfied** — forward passes are O(d) for all standard architectures |

These are the baseline requirements for PAC-Bayes computation to be meaningful, not restrictive conditions that limit generality.

**Paper already qualifies (3 locations):**

1. **Master Theorem (paper.tex:316–346, proof-post.tex:450–486):** Lists all six assumptions explicitly. Criterion (I) is labeled "Non-vacuity **(sufficient condition)**."
2. **Introduction (paper.tex:88):** "polynomial-time computability additionally **requires** that a certified upper bound KL\_ub(Q) ≥ KL(Q||P) be polynomial-time computable."
3. **Discussion (paper.tex:768):** "The proof establishes **existence of a framework** satisfying all three criteria, **not optimality**."

**Verdict: PARTIALLY VALID (low severity).** The factual observations are correct — the results are conditional on (A1)–(A6). But calling this "overstatement" misreads mathematical convention. All six assumptions are natural/definitional. The paper already labels Criterion (I) as a "sufficient condition" and labels (A1)–(A6) explicitly. The words "resolve" and "simultaneously achieved" accurately describe proving existence of a framework under natural assumptions. No editorial change required; at most, an optional parenthetical "(under standard assumptions)" in the abstract.

---

### MINOR 4 — Empirical rank tests use estimated risk, not true population risk

**Audit claim:** Kendall τ computations use test-set estimates as proxies for L\_D(Q). Should be explicitly described as proxy-based.

**Source evidence:** paper.tex:389 says "L\_D(Q): true Gibbs risk **estimated** on held-out test set." proof-post.tex:509 says "True risk is **estimated** from a held-out test set."

**Verdict: PARTIALLY VALID (trivial).** Technically correct — test-set loss is a finite-sample proxy. But both documents already say "estimated." This is universal practice in all PAC-Bayes empirical work. Adding "proxy-based" is purely editorial polish.

---

### MINOR 5 — δ\_num interpretation is conceptually awkward

**Audit claim:** Bisection is deterministic, so probabilistic failure budget for numerical inversion is nonstandard.

**Source evidence:** The certificate B\_cert(Q) := kl⁻¹(p\_cert, ε\_pb) + η\_num uses η\_num as a **deterministic** additive tolerance (paper.tex:190). The probability budget δ = δ\_pb + δ\_mc + δ\_num includes δ\_num (paper.tex:281). The proof-post (lines 229–232) has a remark clarifying B\_cert^num ≤ B\_cert deterministically, but does not explicitly resolve the tension in the probability decomposition.

**Verdict: VALID (minor).** Genuine expositional awkwardness. Bisection cannot "fail" probabilistically — the numerical event holds with probability 1, and δ\_num can be set to 0 without loss. This is not a mathematical error (the bound is valid regardless), but a one-line remark noting that the numerical event is deterministic and δ\_num is included for modularity/generality would improve clarity.

---

### MINOR 6 — Poly-time theorem depends on model-class assumptions

**Audit claim:** Polynomial-time is valid under (A5)–(A6) but not universal across all model classes.

**Source evidence:** paper.tex:211 says "polynomial in... **when** T\_KL and T\_fwd are polynomial in (d, n₁)." proof-post.tex:247 explicitly names "(A5)–(A6) of the Master Theorem." The introduction (paper.tex:88) calls this out immediately.

**Verdict: FALSE POSITIVE.** The conditionality is stated in the theorem itself. The audit is restating what the paper says. No gap or missing disclosure.

---

### MINOR 7 — Continuous-Λ extension is a sketch, not full proof

**Audit claim:** Covering-number extension discussed but not proved in full detail.

**Source evidence:** proof-post.tex:263 says "**A full proof of this extension is omitted**; the main results (Theorems 3.4–3.8) **use only finite grids**."

**Audit line-reference error:** The audit cites paper.tex:760–775 and proof-post.tex:540–552, but these locations are wrong:
- paper.tex:760–775 is about "Tightening the Theoretical τ Analysis" (a different topic)
- proof-post.tex:540–552 is the formal witness remark (also a different topic)
- The actual continuous-Λ content is at paper.tex:212 and proof-post.tex:263

**Verdict: FALSE POSITIVE.** The paper explicitly labels this as an omitted extension and states the main results use finite grids. No misleading claim of a full proof.

---

## Key Findings Across Both Tracks

1. **The audit's mathematical quality is high.** Factually accurate characterizations, no spurious claims, correct severity ordering. The "What Checked Out" section correctly validates the core theorem chain.

2. **The paper's self-disclosure is unusually thorough.** It preemptively addresses 6 of 7 audit concerns in its own text — a credit to 17 prior review phases.

3. **The audit undersells Theorem 3.7 (Direct Monotonicity).** MAJOR 2 focuses entirely on Theorem 3.6 (the vacuous Kendall τ bound) while ignoring the complementary Theorem 3.7, which provides a deterministic, non-vacuous pairwise ordering guarantee. This is a genuine structural contribution to Criterion (III) that the audit does not acknowledge.

4. **"Resolved" framing is standard mathematical convention.** All six assumptions (A1)–(A6) are definitional or trivially satisfied for standard neural networks. The open problem asks "does there exist a framework" and the paper exhibits one under natural conditions. This is how existence theorems are stated throughout mathematics.

5. **The audit contains a line-reference error.** MINOR 7 cites wrong locations in both documents.

---

## Recommended Actions

| Priority | Action | Rationale |
|----------|--------|-----------|
| **Low** | Add one-line remark that δ\_num can be set to 0 since bisection is deterministic | MINOR 5 — only genuine expositional gap |
| **Optional** | Add "(under standard assumptions)" to abstract first sentence | MAJOR 3 — defensive polish, not required |
| **Skip** | Everything else | Already disclosed or false positive |

---

## Bottom Line

**The Phase 17 Codex audit found zero mathematical errors and confirms the paper's own self-assessment of its limitations.** The audit is a useful quality check that validates the paper's existing disclosures. The only actionable item is a one-line clarification about δ\_num. No changes to theorems, proofs, or empirical results are warranted.

---

*Cross-validation performed by Claude Opus 4.6 (lead analyst + 3-agent native team). Date: 2026-03-23.*
