# Phase 17 — Codex Rigorous Audit Summary (2026-03-23)

## Scope

Reviewed materials:

- `solveall-proof-post.tex` (self-contained 10-theorem proof post)
- `proof/tight-pac-bayes-paper.tex` (full paper with appendices)
- `tight-pac-bayes-bounds-deep-networks.md` (open problem criteria)

Method:

- Full source read of both TeX documents
- Theorem dependency-chain verification
- External citation checks (Maurer 2004, McAllester 2003, Pinsker)
- Consolidated referee-style issue audit with severity ordering

---

## Executive Summary

The core analytic theorem chain is internally consistent. No fatal mathematical error was found in the central derivations (monotonicity lemmas, certificate theorem, Pinsker comparison theorem, Kendall-τ counting bound, and direct monotonicity theorem).

After cross-validation against the source text, the main conclusion is more specific: the strongest points in this audit are mostly **salience / framing checks**, not discoveries of hidden gaps. The paper already explicitly discloses the plug-in convention for the empirical certificates, the vacuity of the worst-case Kendall-τ lower bound at observed scales, and the conditional nature of the existence theorem. The main corrections to the original Phase 17 summary are: (i) fix the continuous-`\Lambda` line references, (ii) explicitly acknowledge Theorem 3.7 / Direct Monotonicity as a real non-vacuous pairwise ordering result, and (iii) soften several minor items that were already clearly stated in the paper.

---

## Prioritized Issues

### MAJOR 1 — “90/90 non-vacuous certificates” are empirical plug-in approximations, though this is already disclosed clearly in the paper

**Locations:** `paper.tex:383-392`, `proof-post.tex:509`, witness at `proof-post.tex:554-556`

The empirical sweep sets `\varepsilon_{mc}=0` and `\eta_{num}=0`. That is a plug-in convention, not a fully conservative finite-confidence certification pipeline for all 90 model-dataset pairs.

Only one explicit formal witness is provided with nonzero error budgets (`\varepsilon_{mc}=0.005`, `\eta_{num}=10^{-9}`) yielding a valid certificate.

However, the paper itself already says this explicitly in multiple places: the empirical section labels the reported values as plug-in approximations to the formal certificates, and the proof-post includes a dedicated formal-witness remark.

**Impact:** this is best read as a headline-level clarity issue, not a hidden flaw. A more careful wording distinction between **formal certificates** and **plug-in empirical summaries** would make the presentation tighter, but the underlying disclosure is already present.

---

### MAJOR 2 — The worst-case Kendall-τ theorem is practically vacuous at observed scales, but the paper also contains a real non-vacuous pairwise structural result

**Locations:** theorem at `paper.tex:279-305`, acknowledgement at `paper.tex:477-478` and `paper.tex:768`

The Kendall-τ lower bound depends on unknown population risk gaps and a guard quantity (`\delta_L`). The paper itself notes the theoretical lower bound is vacuous at observed scales.

Empirical τ values (e.g., 0.987 no-fine-tune) are strong but are empirical observations, not direct practical-strength theorem consequences.

That said, the original Phase 17 summary under-emphasized Theorem 3.7 / Direct Monotonicity, which gives a deterministic, non-vacuous pairwise sufficient condition: when empirical risk decreases and `KL_{ub}` does not increase, the certificate strictly decreases. This does not rescue the worst-case global Kendall-τ bound, but it is a genuine and practically relevant structural contribution for Criterion (III).

**Impact:** the right reading is balanced: the global worst-case τ theorem is structurally correct but practically vacuous at current scales, while Direct Monotonicity provides a meaningful non-vacuous pairwise ordering guarantee in favorable regimes.

---

### MAJOR 3 — “Resolved” framing is mathematically defensible as an existence-theorem claim, but can still be read too strongly by non-specialists

**Locations:** `paper.tex:52`, `paper.tex:316-359`, `paper.tex:785-787`, `proof-post.tex:450-498`, `proof-post.tex:562`

The narrative says the open problem is “resolved” and criteria are “simultaneously achieved.”

But theorem-grade details are:

- Criterion (I): sufficient-form statement (`B_cert < 1` implies non-vacuity), not unconditional existence guarantee
- Criterion (II): polynomial-time under explicit assumptions (A5-A6)
- Criterion (III): conditional structural τ guarantee with vacuity acknowledged at practical scale

The open problem itself is phrased as an existence question (“determine whether there exists a PAC-Bayes framework…”), and the Master Theorem explicitly lists assumptions (A1)–(A6) while labeling Criterion (I) as a sufficient condition. The discussion section also says the proof establishes existence, not optimality.

**Impact:** this is better classified as a framing/salience point than as a substantive overclaim. The current wording is mathematically standard for an existence theorem, though a short qualifier such as “under standard assumptions” could reduce misreading risk for non-specialist readers.

---

### MINOR 4 — Empirical rank tests use estimated risk, not true population risk (already disclosed explicitly)

**Locations:** `paper.tex:370-380`, `proof-post.tex:504-520`

Kendall τ computations use test-set estimates as proxies for `L_D(Q)`. This is standard and reasonable, and the paper already says the true Gibbs risk is estimated on a held-out test set.

---

### MINOR 5 — `\delta_num` interpretation is conceptually awkward

**Locations:** `paper.tex:197-201`, `proof-post.tex:230-236`

Bisection inversion is deterministic for fixed inputs, so assigning a probabilistic failure budget to numerical inversion is conceptually nonstandard unless tied to input randomness modeling. Not fatal, but exposition can be tightened. This remains the clearest genuinely useful expositional note from the original Phase 17 audit.

---

### MINOR 6 — Poly-time theorem depends on model-class assumptions, but this conditionality is already explicit in the theorem statement

**Locations:** `paper.tex:202-230`, `proof-post.tex:237-266`

Polynomial-time claim is valid under assumptions (A5-A6), which are natural for standard architectures/losses but not universal across all possible model classes. However, the theorem itself already states this conditionality, so this should not be treated as a substantive issue.

---

### MINOR 7 — Continuous-`\Lambda` extension is explicitly presented as a sketch/remark, not a proved ingredient of the main finite-grid results

**Correct locations:** `paper.tex:211-212` (forward pointer), Appendix discussion around `paper.tex:912-913`, and `proof-post.tex:263`

Finite-class results are formalized; the covering-number extension is discussed but not proved in full detail. The original Phase 17 summary cited the wrong line ranges here. Substantively, though, the paper already labels the extension as omitted and says the main results use only finite grids, so this is not a hidden gap in the theorem package.

---

## What Checked Out

- Monotonicity lemmas (KL in `q`, inverse-KL in `\varepsilon`, inverse-KL in `p`) are mathematically consistent.
- Certificate theorem derivation from PAC-Bayes-kl inequality is coherent.
- Pinsker-based comparison inequality is correctly used.
- Kendall-τ combinatorial counting argument is valid.
- External citations/constant forms (Maurer, McAllester, Pinsker) are correctly stated with relevant hypotheses.

---

## Bottom Line

The mathematical core is sound. After cross-validation, the strongest takeaways from this audit are mostly about **reader-facing framing and emphasis**, not undisclosed proof defects:

1. Keep a clear distinction between **formal certificates** and **plug-in empirical summaries**, even though the paper already discloses this.
2. Distinguish the **vacuous worst-case Kendall-τ theorem at observed scales** from the paper’s real non-vacuous pairwise result via **Direct Monotonicity**.
3. Read “resolved” as a standard **existence-theorem** claim under explicit assumptions, not as an unconditional no-assumptions statement.
4. Treat `\delta_{num}` as a small expositional cleanup item.
