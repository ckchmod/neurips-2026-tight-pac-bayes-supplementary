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

Main concerns are **claim-strength mismatches** between theorem-grade results and narrative-level claims. In short: several headline claims read as unconditional/practical-scale resolution, while the proved statements are conditional/structural and, in places, empirically instantiated via plug-in settings.

---

## Prioritized Issues

### MAJOR 1 — “90/90 non-vacuous certificates” are reported as certificates but computed as plug-in values

**Locations:** `paper.tex:383-392`, `proof-post.tex:509`, witness at `proof-post.tex:554-556`

The empirical sweep sets `\varepsilon_{mc}=0` and `\eta_{num}=0`. That is a plug-in convention, not a fully conservative finite-confidence certification pipeline for all 90 model-dataset pairs.

Only one explicit formal witness is provided with nonzero error budgets (`\varepsilon_{mc}=0.005`, `\eta_{num}=10^{-9}`) yielding a valid certificate.

**Impact:** headline “90/90 certificates” overstates formal certification status unless all 90 are recomputed with strictly positive MC/numerical error budgets.

---

### MAJOR 2 — Predictive-tightness theorem is conditional and practically vacuous at observed scales

**Locations:** theorem at `paper.tex:279-305`, acknowledgement at `paper.tex:477-478` and `paper.tex:768`

The Kendall-τ lower bound depends on unknown population risk gaps and a guard quantity (`\delta_L`). The paper itself notes the theoretical lower bound is vacuous at observed scales.

Empirical τ values (e.g., 0.987 no-fine-tune) are strong but are empirical observations, not direct practical-strength theorem consequences.

**Impact:** Criterion (III) is structurally proven, but practical predictive tightness remains empirical/conditional in current form.

---

### MAJOR 3 — Master-theorem / abstract framing overstates unconditional closure

**Locations:** `paper.tex:52`, `paper.tex:316-359`, `paper.tex:785-787`, `proof-post.tex:450-498`, `proof-post.tex:562`

The narrative says the open problem is “resolved” and criteria are “simultaneously achieved.”

But theorem-grade details are:

- Criterion (I): sufficient-form statement (`B_cert < 1` implies non-vacuity), not unconditional existence guarantee
- Criterion (II): polynomial-time under explicit assumptions (A5-A6)
- Criterion (III): conditional structural τ guarantee with vacuity acknowledged at practical scale

**Impact:** theorems establish a coherent conditional framework; phrasing should distinguish this from unconditional practical-scale closure.

---

### MINOR 4 — Empirical rank tests use estimated risk, not true population risk

**Locations:** `paper.tex:370-380`, `proof-post.tex:504-520`

Kendall τ computations use test-set estimates as proxies for `L_D(Q)`. Standard and reasonable, but should be explicitly described as proxy-based empirical τ.

---

### MINOR 5 — `\delta_num` interpretation is conceptually awkward

**Locations:** `paper.tex:197-201`, `proof-post.tex:230-236`

Bisection inversion is deterministic for fixed inputs, so assigning a probabilistic failure budget to numerical inversion is conceptually nonstandard unless tied to input randomness modeling. Not fatal, but exposition can be tightened.

---

### MINOR 6 — Poly-time theorem depends on model-class assumptions

**Locations:** `paper.tex:202-230`, `proof-post.tex:237-266`

Polynomial-time claim is valid under assumptions (A5-A6), which are natural for standard architectures/losses but not universal across all possible model classes.

---

### MINOR 7 — Continuous-`\Lambda` extension is a sketch, not full proof

**Locations:** `paper.tex:760-775`, `proof-post.tex:540-552`

Finite-class results are formalized; covering-number extension is discussed but not proved in full detail.

---

## What Checked Out

- Monotonicity lemmas (KL in `q`, inverse-KL in `\varepsilon`, inverse-KL in `p`) are mathematically consistent.
- Certificate theorem derivation from PAC-Bayes-kl inequality is coherent.
- Pinsker-based comparison inequality is correctly used.
- Kendall-τ combinatorial counting argument is valid.
- External citations/constant forms (Maurer, McAllester, Pinsker) are correctly stated with relevant hypotheses.

---

## Bottom Line

The mathematical core is largely sound. The high-priority corrections are primarily editorial/theorem-claim alignment:

1. Separate **formal certificates** from **plug-in summaries** in headline language.
2. Separate **theorem-grade structural guarantees** from **empirical practical tightness**.
3. Rephrase “resolved”/“simultaneously achieved” claims to match conditional assumptions and current empirical-vs-theoretical scope.
