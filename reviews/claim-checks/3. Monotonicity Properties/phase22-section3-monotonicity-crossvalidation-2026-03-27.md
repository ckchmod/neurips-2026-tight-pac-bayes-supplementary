# Phase 22: Section 3 (Monotonicity Properties) Cross-Validation Report

**Date**: 2026-03-27
**Section reviewed**: Section 3 / Appendix A — Monotonicity Properties of kl-inverse
**Files**: `solveall-proof-post.tex` (lines 107-148), `proof/tight-pac-bayes-paper.tex` (lines 798-840)
**Method**: Section-by-section external review with 4 LLMs, cross-validated by Claude Opus 4.6 ultrathink (independent) + 3 Opus 4.6 agents (mathematician, proof-auditor, hostile-reviewer)

---

## External Reviewers

| Reviewer | Model | Issues Found | Top-line Verdict |
|----------|-------|:------------:|------------------|
| Gemini 3.1 Pro Preview | gemini-3.1-pro-preview | ~3 (unstructured) | Mostly sound, flagged p=0 boundary |
| Gemini 3.1 Pro | gemini-3.1-pro | 3 structured | Sound with minor gaps |
| Claude Opus 4.6 Extended | claude-opus-4-6 | 5 with severity | Sound, 2 moderate + 3 minor |
| Kimi K2.5 Thinking | kimi-k2.5-thinking | 0 errors, 3 observations | "Rigorous and contains no errors" |

---

## Issues Raised & Adjudication

### Issue 1: Thm 1 derivative=0 at q=p (Opus 4.6 Extended)

**Claim**: The derivative d/dq kl(p||q) = -p/q + (1-p)/(1-q) is 0 at q=p, but the proof claims strict increase on [p,1).

**Adjudication**: **FALSE POSITIVE.** The proof explicitly restricts the derivative to q in (p,1) and separately establishes kl(p|p)=0. Strict increase on [p,1) follows trivially: kl(p|p)=0 < kl(p|q) for all q > p. The p=0 case is handled with the explicit formula kl(0|q)=-ln(1-q). **4/4 adjudicators agree: no fix needed.**

### Issue 2: Thm 2 duplicated sentence (Gemini 3.1 Pro)

**Claim**: The strict monotonicity proof repeats "kl(p||.) is continuous and strictly increasing on [p,1)" in consecutive sentences.

**Adjudication**: **VALID — LOW severity.** Confirmed in both tex files. The second sentence re-states properties already established by the first. Pure editorial redundancy; no mathematical error. **4/4 agree: fix applied.**

**Fix applied**: Merged the two sentences into one in both files.

### Issue 3: Thm 2 sup=max justification (Opus 4.6 Extended)

**Claim**: The proof jumps from "supremum" to "maximum is attained" without explicitly noting q=1 is never feasible.

**Adjudication**: **FALSE POSITIVE.** The proof cites continuity, strict monotonicity, and limit +infinity — the standard ingredients for IVT-based sup attainment. This is a one-step inference expected of the target audience. **3/4 say false positive; 1/4 says optional polish. Consensus: no fix needed.**

### Issue 4: Thm 3 derivative undefined at p=0 (Gemini Preview + Pro + Opus 4.6)

**Claim**: The partial derivative d/dp kl(p||q) = ln[p(1-q)/(q(1-p))] is -infinity at p=0, but the proof applies it for "p < q" without restricting p > 0.

**Adjudication**: **VALID — LOW severity.** The mathematical conclusion is correct (continuity at p=0 plus negative derivative on (0,q) gives strict decrease on [0,q] by standard calculus), but the proof doesn't make this explicit. **4/4 agree: one-sentence clarification warranted.**

**Fix applied**: Added explicit note that the derivative formula applies for p in (0,q) and the p=0 boundary follows by continuity of p -> kl(p|q) at p=0. Applied to both files.

### Issue 5: Thm 3 "interior of feasible set" (Gemini Pro + Opus 4.6)

**Claim**: The phrase "q* lies in the interior of the feasible set" is topologically imprecise and needs an explicit continuity argument.

**Adjudication**: **FALSE POSITIVE.** "Interior of the feasible set" is standard mathematical shorthand: kl(p'|q*) < epsilon strictly means q* is not the boundary of the constraint set, so by continuity of kl(p'|.) there exist feasible q > q*. This is exactly how "interior" is used in optimization and analysis. **3/4 say false positive; 1/4 initially leaned fix but concurred after cross-validation. No fix needed.**

### Issue 6: kl^{-1}(p',epsilon) >= p' "by definition" (Opus 4.6 Extended)

**Claim**: The statement "kl^{-1}(p',epsilon) >= p' by definition" should be justified rather than just cited.

**Adjudication**: **FALSE POSITIVE.** kl(p'|p') = 0 <= epsilon, so p' is always feasible, and max >= p'. This IS immediate from the definition. **4/4 unanimous: no fix needed.**

### Issue 7: Strict monotonicity could extend to epsilon=0 (Kimi K2.5)

**Claim**: kl^{-1}(p,0) = p < p' = kl^{-1}(p',0) when p < p', so strict mono holds even at epsilon=0. The theorem requires epsilon > 0.

**Adjudication**: **FALSE POSITIVE (design choice).** The theorem provides a sufficient condition. The epsilon=0 case is trivial (kl^{-1}(p,0)=p). Every downstream invocation explicitly has epsilon > 0. Including epsilon=0 would add no mathematical content and complicate the statement. **4/4 agree: no fix needed.**

---

## Consensus Summary

| # | Issue | Verdict | Severity | Action |
|---|-------|---------|----------|--------|
| 1 | Thm 1 derivative=0 at q=p | FALSE POSITIVE | None | No change |
| 2 | Thm 2 duplicated sentence | VALID | LOW | **Fixed** |
| 3 | Thm 2 sup=max justification | FALSE POSITIVE | None | No change |
| 4 | Thm 3 derivative at p=0 | VALID | LOW | **Fixed** |
| 5 | Thm 3 "interior of feasible set" | FALSE POSITIVE | None | No change |
| 6 | kl^{-1}(p',eps) >= p' by def | FALSE POSITIVE | None | No change |
| 7 | Strict mono at eps=0 | FALSE POSITIVE | None | No change |

**Mathematical errors found: 0**
**Expositional fixes applied: 2** (both LOW severity)
**False positives: 5/7 (71%)**

---

## Reviewer Accuracy Scorecard

| Reviewer | Issues Raised | Valid | False Positive | Accuracy |
|----------|:------------:|:-----:|:--------------:|:--------:|
| Gemini 3.1 Pro Preview | ~3 | 1 | 2 | 33% |
| Gemini 3.1 Pro | 3 | 2 | 1 | 67% |
| Claude Opus 4.6 Extended | 5 | 2 | 3 | 40% |
| Kimi K2.5 Thinking | 0 errors | 0 FP | 0 FP | Best top-line verdict |

Kimi K2.5 correctly concluded "rigorous and contains no errors" — the most accurate overall assessment.

---

## PDFs Recompiled

- `solveall-proof-post.pdf` — 12 pages
- `proof/tight-pac-bayes-paper.pdf` — 28 pages

Both compile cleanly with zero errors.
