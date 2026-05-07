# Phase 22: Section 5 (Certificate Correctness) Cross-Validation Report

**Date**: 2026-03-27
**Section reviewed**: Section 5 / Appendix B — Certificate Correctness (Certified kl-inverse bound)
**Files**: `solveall-proof-post.tex` (lines 165-232), `proof/tight-pac-bayes-paper.tex` (lines 180-197 main body, 843-893 appendix proof)
**Method**: Section-by-section external review with 4 LLMs (given Section 5 only, WITHOUT notation/setup context), cross-validated by Claude Opus 4.6 ultrathink (independent) + 3 Opus 4.6 agents (mathematician, proof-auditor, hostile-reviewer)

---

## External Reviewers

| Reviewer | Model | Issues Found | Top-line Verdict |
|----------|-------|:------------:|------------------|
| Gemini 3.1 Pro Preview | gemini-3.1-pro-preview | 3 | Rigorous; missing definitions + one-sided Hoeffding |
| Gemini 3.1 Pro | gemini-3.1-pro | 3 + minor | Sound logic; undefined variables in theorem |
| Claude Opus 4.6 Extended | claude-opus-4-6 | 8 (5 main + 3 minor) | Correct in substance; missing declarations + structural concerns |
| Kimi K2.5 Thinking | kimi-k2.5-thinking | 0 errors, 4 caveats | "Correct and rigorous" |

---

## Root Cause: Missing Notational Context

The reviewers were given ONLY Section 5 (Certificate Correctness) without the preceding "Setup and Notation" section. The paper's "Certificate parameters" paragraph (paper lines 148-157, short note lines 95-103) explicitly defines every variable the reviewers complained about:

- `delta = delta_pb + delta_mc + delta_num` — paper line 157 / short note line 103
- `C(n, delta) := ln(2*sqrt(n)/delta)` — paper line 156 / short note line 102 ("the Maurer constant")
- `eta_num >= 0` — paper line 154 / short note line 101 ("bisection bracket tolerance")
- `KL_ub(Q) >= KL(Q||P)` — paper line 151 / short note line 98
- `hat{L}^{(m)}_{S_1}(Q)` with theta_j iid ~ Q — paper line 152 / short note line 99
- `varepsilon_mc >= 0` with Hoeffding requirement — paper line 153 / short note line 100
- `S_0` (sample splitting) — paper line 133 / short note line 80
- Bounded 0-1 loss — paper line 133 / short note line 80

This accounts for 5 of the 10 issues raised (Issues 1-4 and 9), all of which are false positives.

---

## Issues Raised & Adjudication

### Issue 1: delta = delta_pb + delta_mc + delta_num "never stated" (All 3 non-Kimi)

**Adjudication**: **FALSE POSITIVE (context).** Explicitly defined at paper line 157 / short note line 103. **4/4 adjudicators agree. No fix needed.**

### Issue 2: C(n_1, delta_pb) "undefined" (All 3 non-Kimi)

**Adjudication**: **FALSE POSITIVE (context).** C(n, delta) := ln(2*sqrt(n)/delta) defined at paper line 156 / short note line 102. **4/4 agree. No fix needed.**

### Issue 3: eta_num >= 0 "never stated" (Opus 4.6)

**Adjudication**: **FALSE POSITIVE (context).** Defined at paper line 154 / short note line 101. **4/4 agree. No fix needed.**

### Issue 4: S_0 "never introduced" (Gemini Pro)

**Adjudication**: **FALSE POSITIVE (context).** Introduced at paper line 133 / short note line 80: "S = S_0 union S_1... prior and posterior constructed from S_0." **4/4 agree. No fix needed.**

### Issue 5: "Fix a posterior Q" misleading — should say Q can be data-dependent (All 3 non-Kimi)

**Adjudication**: **FALSE POSITIVE.** The theorem says "conditional on S_0" (line 192). Q is sigma(S_0)-measurable (line 381). The PAC-Bayes-kl bound (Thm 3.1) holds with "forall Q" inside the probability event — "fixing Q" is standard instantiation of the universal quantifier. This is exactly how Catoni (2007), Maurer (2004), and Alquier (2024) phrase it. **4/4 agree. No fix needed.**

### Issue 6: E_num conflates assumption with computational guarantee (Opus 4.6)

**Adjudication**: **FALSE POSITIVE (deliberate design).** The proof explicitly discloses at line 860: "E_num holds with probability 1... delta_num is included for modularity and may be set to 0." The setup section repeats this at line 157. This is a forward-compatible modularity choice that accommodates future stochastic numerical routines. **4/4 agree: not a defect. No fix needed.**

### Issue 7: Step 4 mixes theorem proof with remark concerns (Opus 4.6)

**Adjudication**: **FALSE POSITIVE (standard practice).** Step 4 establishes the tighter chain kl^{-1}(...) <= B_cert^num <= B_cert, which is needed for the Remark (analytic envelope vs. numerical output), the poly-time theorem, and downstream use. Including a stronger intermediate result within a proof is standard mathematical exposition. **4/4 agree. No fix needed.**

### Issue 8: One-sided Hoeffding could save factor of 2 (Gemini Preview)

**Adjudication**: **VALID observation — NEGLIGIBLE impact.** The proof only uses one side of Hoeffding (hat{L} <= hat{L}^{(m)} + varepsilon_mc), but defines E_mc with the two-sided bound. A one-sided bound would save ln(2) ~ 0.69 in the numerator of the m requirement. However:
- The paper uses **varepsilon_mc = 0** in all experiments (exact Gibbs computation), making the distinction moot
- For the formal witness (varepsilon_mc ~ 0.468, m=10), savings are < 1 sample
- The two-sided bound is standard, more conservative, and more general
**4/4 agree: correct observation, zero practical impact. No fix needed.**

### Issue 9: Hoeffding conditional independence not explicitly stated (Opus 4.6)

**Adjudication**: **FALSE POSITIVE (context).** The setup defines "theta_j iid ~ Q" at line 152. The proof says "theta_{1:m} ~ Q^m" at line 847. The tower property sentence at line 892 makes the conditional structure explicit. **4/4 agree. No fix needed.**

### Issue 10: Q must be data-independent; minimizing B_cert over Q requires union bounds (Kimi K2.5)

**Adjudication**: **FALSE POSITIVE — reviewer error.** Kimi misunderstands the PAC-Bayes framework. The PAC-Bayes-kl bound holds with "forall Q" inside the probability event (Thm 3.1, lines 166-170). This means the bound holds simultaneously for ALL posteriors, including data-dependent ones. No union bound over a posterior cover is needed. The paper's sample splitting makes Q sigma(S_0)-measurable, and the theorem conditions on S_0. **4/4 unanimous: this is an error by the reviewer, not the paper.**

---

## Consensus Summary

| # | Issue | Verdict | Severity | Action |
|---|-------|---------|----------|--------|
| 1 | delta decomposition "missing" | FALSE POSITIVE (context) | None | No change |
| 2 | C(n_1, delta_pb) "undefined" | FALSE POSITIVE (context) | None | No change |
| 3 | eta_num >= 0 "missing" | FALSE POSITIVE (context) | None | No change |
| 4 | S_0 "not introduced" | FALSE POSITIVE (context) | None | No change |
| 5 | "Fix a posterior Q" misleading | FALSE POSITIVE | None | No change |
| 6 | E_num conflation | FALSE POSITIVE (design) | None | No change |
| 7 | Step 4 mixes thm/remark | FALSE POSITIVE (standard) | None | No change |
| 8 | One-sided Hoeffding | VALID, NEGLIGIBLE | None | No change |
| 9 | Hoeffding cond. independence | FALSE POSITIVE (context) | None | No change |
| 10 | Q data-independence + union bounds | FALSE POSITIVE (reviewer error) | None | No change |

**Mathematical errors found: 0**
**Fixes applied: 0**
**False positives: 9/10 (90%)**
**Valid but negligible: 1/10 (10%)**

---

## Reviewer Accuracy Scorecard

| Reviewer | Issues Raised | Valid | False Positive | Accuracy |
|----------|:------------:|:-----:|:--------------:|:--------:|
| Gemini 3.1 Pro Preview | 3 | 1 partial (Hoeffding) | 2 | 33% |
| Gemini 3.1 Pro | 3+ | 0 | 3+ | 0% |
| Claude Opus 4.6 Extended | 8 | 0 | 8 | 0% |
| Kimi K2.5 Thinking | 0 errors + caveats | 0 (1 wrong caveat) | 0 | Best top-line verdict |

Kimi K2.5 again gives the best top-line verdict ("correct and rigorous"), though its caveat about Q needing to be data-independent is itself incorrect (misunderstands the forall Q universality in PAC-Bayes).

---

## Lesson Learned

When sending isolated sections for external review, include the notation/setup section or a self-contained preamble. The 90% false positive rate in this round is almost entirely due to missing notational context. Sections that depend heavily on prior definitions (like Certificate Correctness, which references 7+ parameters from the setup) are especially vulnerable to this pattern.
