# Final Adjudication of External Reviews

Date: 2026-03-17  
Scope: adjudication of
- `external review/Gemini 3.1 (high) - review_report.md`
- `external review/copilot-referee-report-2026-03-17.md`
- `external review/copilot-proposed-fixes-2026-03-17.md`

Primary targets reviewed:
- `solveall-proof-post.tex`
- `proof/pac-bayes-ai-assisted-proof-updated-3-12-2026.tex`

## Executive Summary

The Gemini review identifies four real issues, and all four appear in both `.tex` files. However, that review is incomplete: it misses several broader structural concerns about the claimed scope of the main results.

The Copilot review is directionally correct overall, but one point should be phrased more carefully: the Zhou/ImageNet non-vacuity transfer is best described as a **missing bridge that needs explicit justification**, rather than something that is automatically false in every interpretation.

## Final Verdict

### What is clearly correct in both reviews

The following issues are genuine and should be treated as real defects in the current writeup:

1. `p_{\mathrm{cert}}` can exceed `1`, making `\klinv(p,\varepsilon)` ill-defined as stated.
2. The probability statements for the certification/ranking events are written as probabilities over `S_1` alone, even though the certificate also depends on Monte Carlo and possibly numerical randomness.
3. The continuous-`\Lambda` polynomial-time extension is under-justified because the needed global regularity of `\klinv` is not established.
4. The numerical implementation and the idealized certificate are conflated in a way that matters for strict monotonicity claims about computed outputs.

### What Gemini missed but should still be counted

The following additional issues remain important:

5. The paper does not currently provide an explicit bridge from Zhou et al.'s ImageNet witness to the present split-sample PAC-Bayes-kl framework.
6. The paper overstates universality on the one hand and polynomial-time computability on the other; finite KL does not by itself imply polynomial-time computable KL certification.
7. The predictive-tightness criterion is presented more strongly than the theorems actually establish, since the Kendall-`\tau` theorem depends on unknown population quantities.

## Adjudication of Gemini's Four Issues

## Issue A: Lipschitz continuity of `\klinv` / Theorem 6

**Gemini claim:** the continuous-`\Lambda` extension assumes a uniform Lipschitz bound in `p` that fails as `p \to 0`.

**Adjudication:** **True in substance.**

The extension to compact continuous `\Lambda` asserts a global Lipschitz certificate map with constant
`L_B = L_p L_L + L_\varepsilon L_K/n_1`,
but no proof establishes bounded derivative constants for `\klinv`. A blow-up in sensitivity near boundary regimes is a real concern. The `p \to 0` analysis given by Gemini is a valid warning sign and is sufficient to show that the current statement is too strong.

**Refinement:** This is not only a `p \to 0` issue; one also needs uniform control away from inverse-solution boundary effects such as `q \to 1`.

**Conclusion:** Count this as a real issue in both `.tex` files.

---

## Issue B: Equating `B_{cert}^{num}` with the idealized slackened certificate

**Gemini claim:** Step 4 of Theorem 5 incorrectly writes `B_{cert}^{num}(Q) = B_{cert}(Q)` and this undermines strict monotonicity for computed certificates.

**Adjudication:** **Mostly true, but narrower than stated.**

A bisection method naturally returns an upper bracket endpoint or other approximation satisfying something like
`q^\star \le B_{cert}^{num} \le q^\star + \eta_{num}`
for the true inverse `q^\star`, but not literal equality with the symbolic expression `q^\star + \eta_{num}` unless the algorithm is defined that way.

So the equality in Step 4 is indeed unjustified as written.

However, this does **not** destroy the deterministic strict monotonicity theorem if that theorem is interpreted as referring to the idealized symbolic quantity
`B_{cert} := \klinv(\cdot,\cdot) + \eta_{num}`.
What fails is the stronger, implicit interpretation that the **computed numerical outputs** inherit strict monotonicity without an additional separation margin.

**Conclusion:** Real issue in both `.tex` files, but best classified as a statement/implementation mismatch rather than a collapse of the theoretical monotonicity theorem itself.

---

## Issue C: Out-of-domain first argument for `\klinv`

**Gemini claim:** `p_{cert} = \hat L^{(m)} + \varepsilon_{mc}` may exceed `1`, so `\klinv` is undefined.

**Adjudication:** **Completely true.**

This is a clean correctness issue in the theorem statement and algorithm description. The obvious repair is
`p_{cert} := \min\{1, \hat L^{(m)} + \varepsilon_{mc}\}`.

**Conclusion:** Real issue in both `.tex` files.

---

## Issue D: Probability stated “over `S_1`” only

**Gemini claim:** the master theorem and related statements misidentify the probability space.

**Adjudication:** **True.**

Theorem 5 itself correctly reasons over the joint randomness including `S_1`, Monte Carlo draws, and numerical randomness. Later theorems compress this to probabilities over `S_1` alone. That is not formally correct unless the Monte Carlo and numerical randomness are removed from the theorem's setup.

**Conclusion:** Real issue in both `.tex` files.

## Additional Issues Not Captured by Gemini

## Issue E: Missing bridge from Zhou et al. to the present framework

**Copilot earlier claim:** the ImageNet non-vacuity step is not established because the paper does not show that Zhou et al.'s witness transfers unchanged to the split-sample framework used here.

**Adjudication:** **Still valid, but should be phrased carefully.**

This is best described as a **missing bridge argument**. The theorem currently cites Zhou et al. as if it automatically furnishes an ImageNet witness for the current split-sample PAC-Bayes-kl setup. The paper does not yet spell out why that transfer is legitimate under the present assumptions.

This does not prove the transfer is impossible. But without an explicit bridge, the current “ImageNet-scale solved in this framework” claim is not fully justified.

**Conclusion:** This remains one of the most important unresolved issues.

---

## Issue F: Universality versus polynomial-time computability

**Copilot earlier claim:** the paper claims universality over all finite-KL pairs while proving efficient computation only for special KL forms.

**Adjudication:** **Valid.**

Finite KL does not automatically imply efficient certification of a KL upper bound. So the paper should separate:
- a universal validity statement for the abstract PAC-Bayes-kl inequality, from
- a polynomial-time computation statement for a restricted computational subclass.

**Conclusion:** Real issue in both `.tex` files.

---

## Issue G: Predictive tightness is overclaimed

**Copilot earlier claim:** the theorem package presents predictive tightness as fully solved, but the actual theorem is conditional and depends on unknown population quantities.

**Adjudication:** **Valid.**

The Kendall-`\tau` theorem is mathematically meaningful, but it is not an operational ranking certificate because it depends on `\gapmax` and `\delta_L`, both defined in terms of true risks. This is better presented as a conditional structural theorem plus empirical evidence, rather than as a complete theorem-grade discharge of the ranking criterion.

**Conclusion:** Real issue in both `.tex` files, though more about claim strength than raw proof correctness.

## Final Consolidated Issue List

### Category 1: Easy statement fixes

1. Clamp `p_{cert}` to `[0,1]`.
2. Rewrite later probability statements over the correct joint randomness.
3. Clean up the wording around idealized versus computed certificates.
4. Remove unnecessary conditioning in the direct monotonicity theorem.

### Category 2: Medium claim-scope fixes

5. Restrict the polynomial-time theorem to settings with polynomial-time computable certified KL upper bounds.
6. Remove or weaken the continuous-`\Lambda` extension unless a full regularity proof is added.
7. Reframe predictive tightness as a conditional theorem plus empirical evidence.

### Category 3: Hard unresolved bridge

8. Either prove that Zhou et al.'s ImageNet witness instantiates the current split-sample framework, or weaken the theorem so the non-vacuity result is conditional rather than presented as an established witness for this framework.

## Final Bottom Line

- **Gemini was right about four genuine issues.**
- **Those four issues do exist in both `.tex` files.**
- **Gemini did miss important additional concerns.**
- **The earlier Copilot review is still substantially correct, with one refinement:** the Zhou/ImageNet objection should be framed as a missing bridge that may be repairable, rather than as flatly impossible.

## Practical Recommendation

If the goal is to preserve maximum correctness with minimal new work, the best route is:

1. fix the easy statement-level issues immediately;
2. narrow the computational and predictive-tightness claims;
3. either supply a genuine split-sample ImageNet witness or weaken the top-line “open problem solved” language.

That route would leave a much stronger and more defensible paper than the current strongest version of the headline claim.
