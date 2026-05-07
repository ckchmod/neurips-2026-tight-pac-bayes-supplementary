# Phase 22: Audit Summary

**Date:** 2026-04-03  
**Scope:** `solveall-proof-post.tex`, `proof/tight-pac-bayes-paper.tex`, `tight-pac-bayes-bounds-deep-networks.md`  
**Method:** direct proof audit + appendix audit + cross-check against the project’s own closure criteria + Oracle sanity check

---

## Executive Summary

The current state is:

- **Local fixed-\(Q\) theorem core:** mostly sound.
- **Self-contained short proof (`solveall-proof-post.tex`):** not enough to justify “open problem solved” as written.
- **Long paper (`proof/tight-pac-bayes-paper.tex`):** stronger and better synchronized than the short proof, but still not sufficient for a clean solved-status claim.

The main remaining problems are **not** catastrophic local theorem failures. They are mostly **closure gaps** between:

1. what the open problem requires,
2. what the theorems actually prove,
3. what the experiments actually certify, and
4. what the abstract / conclusion currently claim.

The biggest blockers are:

1. **formal non-vacuity at practical scale is not yet shown for the reported family** (mostly plug-in, not tracked certificates),
2. **criterion 2 is not fully discharged in the open problem’s stated sense** if “optimization/selection of \(Q\)” is taken literally,
3. **criterion 3 is not rigorously closed at the claimed strength**, and
4. **familywise confidence accounting is too weak / vacuous in the reported experimental regime**.

---

## Canonical Closure Criteria

From `tight-pac-bayes-bounds-deep-networks.md`, the open problem asks for a PAC-Bayes framework that simultaneously achieves:

1. **Non-vacuity at practical scale:** certify \(B(S,\delta) < 1\) for standard large-scale deep-learning settings.
2. **Polynomial-time certifiability:** compute the bound, including optimization/selection and numerical certification, in polynomial time.
3. **Predictive tightness across hyperparameters:** the certificate ranking should strongly positively track the true Gibbs risks across a family \(\Lambda\).

This means solved-status requires **all three closure gates in one unified framework**, not just a sound fixed-\(Q\) certificate theorem plus empirical suggestiveness.

---

## What Checks Out

These parts appear basically sound, modulo a few minor boundary / exposition issues listed later.

1. **PAC-Bayes fixed-\(Q\) certificate chain**
   - The certificate theorem correctly combines:
     - the PAC-Bayes-kl event,
     - KL upper-bound monotonicity,
     - Monte Carlo concentration,
     - and numerical bracketing.
   - The event-composition / tower-property argument is coherent.

2. **Monotonicity package**
   - Monotonicity of \(\kl(p\|q)\) in \(q\),
   - monotonicity of \(\klinv\) in \(\varepsilon\),
   - monotonicity of \(\klinv\) in \(p\),
   all appear mathematically correct in substance.

3. **Pinsker-based comparison inequality**
   - The weak comparison inequality
     \[
     \klinv(p,\varepsilon) \le p + \sqrt{\varepsilon/2}
     \]
     is fine.

4. **Kendall-\(\tau\) combinatorial counting argument**
   - The repaired version using \(\gapmax\) rather than the earlier flawed intermediate quantity is locally coherent.

5. **Direct monotonicity theorem**
   - As a narrow pairwise sufficient condition, it is fine.

Bottom line: the project does appear to have a **real fixed-\(Q\) theorem package**, not empty handwaving.

---

## Prioritized Remaining Issues

## MAJOR 1 — Practical-scale non-vacuity is still mostly plug-in, not formal

### Where this appears

- `solveall-proof-post.tex`: lines 512–513, 541, 557–559, 565
- `proof/tight-pac-bayes-paper.tex`: lines 395–396, 404, 435, 510, abstract line 52, conclusion lines 793–795

### Problem

The experiments explicitly set:

- \(\varepsilon_{mc} = 0\)
- \(\eta_{num} = 0\)

and treat Monte Carlo / numerical error as negligible.

That means the reported 80/80 and 90/90 values are **plug-in approximations**, not the fully conservative certificates delivered by the formal certificate theorem.

The current documents do disclose this in places, but they still repeatedly slide into language like:

- “90/90 non-vacuous certificates”
- “all 80 configurations produce non-vacuous certificates”
- “we resolved the open problem”

These statements are too strong if the main practical-scale evidence is still plug-in.

### Why it blocks solved-status

Criterion 1 is not just “some plug-in values happen to be below 1.” It asks for **certified** non-vacuity with confidence.

Right now the project has:

- **many plug-in non-vacuous values**, and
- **at least one formal tracked witness**.

That is meaningful progress, but it is not the same thing as formal practical-scale closure for the reported family.

### Required fix

To close criterion 1 rigorously, you need a **predeclared modern family** \(\Lambda_\star\) and for each \(\lambda \in \Lambda_\star\):

- positive \(\varepsilon_{mc}\),
- positive or explicitly certified \(\eta_{num}\),
- proper familywise confidence allocation,
- and still \(B_{\mathrm{cert}}(\lambda) < 1\).

The easiest defensible route is **not** all 90 configs. It is a narrower predeclared ImageNet-scale family that still survives formal tracking.

---

## MAJOR 2 — Criterion 2 is only partially discharged relative to the open problem statement

### Where this appears

- Problem statement: `solveall-proof-post.tex` lines 56–60; `proof/tight-pac-bayes-paper.tex` lines 69–73
- Polynomial-time theorem: `solveall-proof-post.tex` lines 238–248; `proof/tight-pac-bayes-paper.tex` lines 203–215

### Problem

The polynomial-time theorem proves efficient computation for:

- a **fixed posterior \(Q\)**, or
- a **finite predeclared grid**.

But the open problem statement explicitly says polynomial-time certifiability should include:

- “optimization/selection of \(Q\)”

The current theorem package does **not** prove polynomial-time global posterior search over the relevant hypothesis class. It proves polynomial-time evaluation of certificates once the family is given.

### Why it blocks solved-status

If the problem statement is read literally, then “including optimization/selection of \(Q\)” is part of the target. The current theorem package does not fully close that broader algorithmic requirement.

### Required fix

You need to choose one of two paths:

1. **Narrow the existential pipeline** to a **finite predeclared family** and make exhaustive search over that family the official selection rule. Then criterion 2 is genuinely closed for that pipeline.
2. Or prove a stronger optimization theorem for posterior selection itself.

The first route is much more realistic and still compatible with an existential solve.

---

## MAJOR 3 — Criterion 3 is not rigorously proved at the claimed strength

### Where this appears

- `solveall-proof-post.tex`: lines 60, 365–379, 484–488, 539, 565
- `proof/tight-pac-bayes-paper.tex`: lines 73, 281–296, 345–349, 465–469, 481, 793–795

### Problem

The theorem-level predictive-tightness story currently has two parts:

1. a **conditional Kendall-\(\tau\) lower bound** in terms of unknown \(\gapmax\) and unknown \(\delta_L\), and
2. a **direct monotonicity theorem** that only gives a narrow pairwise sufficient condition.

The problem is that the Kendall bound is openly admitted to be **vacuous at observed scales**. The overall empirical result is roughly:

- \(\tau = 0.450\) overall,
- \(\tau = 0.987\) on the easy no-fine-tune subset,
- and very weak fine-tuned-only concordance in prior reviews.

That does **not** amount to a rigorous closure of “strong tracking across hyperparameters” in the sense advertised by the open problem statement.

### Why it blocks solved-status

Criterion 3 is the weakest part of the current package. The theory is structural and conditional; the empirical evidence is real but not strong enough to justify the headline claim for the whole reported family.

### Required fix

You need one of the following:

1. **A genuinely non-vacuous predictive-tightness theorem** for the selected family; or
2. **A familywise statistical certification of rank agreement** using held-out data, e.g. simultaneous confidence intervals / pairwise ordering certification / a lower confidence bound on Kendall \(\tau\) for the chosen family; or
3. **A narrower solved claim** for a regime where strong predictive tightness is actually formal and demonstrable.

If you want a real solved-status result, the cleanest move is to predeclare a family and then certify rank agreement on that family using a separate validation/test-based inferential argument.

---

## MAJOR 4 — Simultaneous confidence accounting is too weak / vacuous as stated

### Where this appears

- `solveall-proof-post.tex`: lines 367–371, 464–465, 503–506
- `proof/tight-pac-bayes-paper.tex`: lines 283–287, 331, 356, 365–367, experimental lines 432–433

### Problem

The Master Theorem and Kendall event use a bound of the form:

\[
\Pr(\mathcal E \mid S_0) \ge 1 - M\delta.
\]

For the reported ImageNet family, this becomes useless if interpreted with per-configuration \(\delta=0.05\) and \(M=80\).

The sharper “shared PAC-Bayes event” logic only applies when the relevant subfamily shares a common prior. For varying priors, you must at least group by common prior structure or pay a union bound over prior groups.

### Why it blocks solved-status

You cannot claim the whole family is jointly certified at meaningful confidence without a real familywise confidence budget.

### Required fix

Introduce a single **global** failure budget \(\delta_{\mathrm{tot}}\) for the target family and allocate it properly across:

- PAC-Bayes events (grouped by common prior if needed),
- MC approximation events,
- numerical events,
- and any empirical rank/tightness inference layer.

Then state all familywise claims relative to that global budget.

---

## MAJOR 5 — The project still uses “true risk” language where only test estimates are available

### Where this appears

- `solveall-proof-post.tex`: lines 60, 539, 565
- `proof/tight-pac-bayes-paper.tex`: lines 73, 393, 467–469, 474, 795

### Problem

The empirical sections refer to:

- “true risk”
- “true Gibbs risk”
- “gap of 1.3\%”
- ranking agreement with true risk

But in the experiments, these are based on a **held-out test split**, not on exact access to \(L_{\mathcal D}(Q)\).

### Why it matters

This especially matters for criterion 3 because many pairwise differences may be small, so test-set uncertainty can matter materially for rank conclusions.

### Required fix

Replace this language with:

- **test-estimated risk**,
- **estimated gap on a held-out split**,
- or add a proper simultaneous inference layer if you want theorem-level claims about the empirical risk ordering proxy.

---

## MINOR 1 — Boundary justification gap in monotonicity of \(\kl(p\|q)\) in \(q\)

### Where this appears

- `solveall-proof-post.tex`: lines 117–123
- `proof/tight-pac-bayes-paper.tex`: lines 812–818

### Problem

The derivative argument proves strict increase on \((p,1)\), but the statement claims strict increase on \([p,1)\). This is true, but the proof should add one sentence closing the left boundary.

### Fix

Add a short boundary argument showing that for any \(q>p\), the integral of the positive derivative over \((p,q)\) is positive, or otherwise explicitly justify strict increase from \(q=p\).

---

## MINOR 2 — Boundary handling in monotonicity of \(\klinv\) in \(p\)

### Where this appears

- `solveall-proof-post.tex`: lines 141–149
- `proof/tight-pac-bayes-paper.tex`: lines 836–844

### Problem

The derivative-in-\(p\) argument is written as though it covers the full range cleanly, but the theorem allows \(p=0\). This is likely fine by continuity, but the proof should say so explicitly rather than implicitly.

### Fix

Handle \(p=0\) separately or explicitly close it by continuity.

---

## MINOR 3 — Strictness/equality analysis in the comparison theorem is underproved

### Where this appears

- `solveall-proof-post.tex`: lines 340–341
- `proof/tight-pac-bayes-paper.tex`: lines 241–245 and appendix lines 949–951

### Problem

The weak inequality

\[
\klinv(p,\varepsilon) \le p + \sqrt{\varepsilon/2}
\]

is fine. The stronger statement about equality iff \(\varepsilon=0\), and the strictness explanation for all relevant boundary cases, is not fully proved as written.

### Fix

Either:

- prove the strictness carefully, including boundary cases, or
- weaken the theorem statement to the weak inequality and reserve strictness only for the parts actually proved.

---

## MINOR 4 — The continuous-\(\Lambda\) extension remains a sketch, not a closure tool

### Where this appears

- `solveall-proof-post.tex`: lines 264–265
- `proof/tight-pac-bayes-paper.tex`: lines 214, appendix lines 920–921

### Problem

This extension is explicitly only a sketch / remark. That is fine, but it should not be mentally counted as helping solve the open problem.

### Fix

No urgent math change needed. Just keep it clearly separate from the main closure story.

---

## The Core Strategic Mistake

The project is still trying to justify solved-status through a combination of:

- a universal-looking theorem package,
- plug-in empirical success,
- and a conditional predictive-tightness theorem.

That combination is **not enough**.

The open problem is **existential**. So the shortest rigorous solution path is:

1. pick **one explicit PAC-Bayes pipeline**,
2. fix **one explicit modern family** \(\Lambda_\star\),
3. prove all three criteria **for that same family**,
4. with **formal** confidence accounting and **no plug-in shortcuts**.

That is much easier than proving a broad universal framework and then trying to argue the experiments instantiate it cleanly.

---

## Minimal Path to a Defensible Solved Claim

If the goal remains an actual solved-status claim, the shortest realistic path is:

### 1. Freeze an explicit target family

Predeclare a finite family \(\Lambda_\star\) of ImageNet-scale configurations.

This family should be chosen for **solvability**, not breadth. It does not need to be all 80 or all 90 configs.

### 2. Make criterion 1 fully formal on \(\Lambda_\star\)

For every \(\lambda \in \Lambda_\star\), compute a genuine tracked certificate with:

- MC correction,
- numerical tolerance,
- proper familywise confidence,
- and still \(B_{\mathrm{cert}}(\lambda) < 1\).

### 3. Make criterion 2 literal for that pipeline

The official selection rule should be:

- exhaustive search over the finite predeclared family, or
- another explicitly polynomial-time search rule that is actually proved.

Then the algorithmic story matches the open problem’s wording.

### 4. Replace criterion 3’s current closure device

Do not rely on the vacuous \(\gapmax/\delta_L\) theorem as the main closure engine.

Instead, use the same predeclared family and prove a familywise rank-agreement result using held-out data, e.g.:

- simultaneous confidence intervals for test risks,
- certified pairwise orderings,
- a lower confidence bound on Kendall \(\tau\),
- or a narrower theorem on a regime where the ordering is structurally monotone.

### 5. Patch the remaining local proof gaps

Clean up:

- monotonicity boundary arguments,
- strictness in the comparison theorem,
- language around true risk vs test estimate,
- and familywise confidence wording.

---

## Recommended Claim Language Right Now

If no additional theorem/experiment work is done, the defensible claim is closer to:

> We establish a sound fixed-\(Q\) PAC-Bayes certificate framework with polynomial-time certificate computation, a comparison theorem showing kl-inversion improves on the Pinsker relaxation, strong empirical evidence of non-vacuity at modern scale, and a conditional/empirical predictive-tightness story.

What is **not** yet defensible is:

> The open problem is solved.

---

## Bottom Line

### Current assessment

- **Local analytic core:** mostly sound.
- **Self-contained short proof:** not enough for solved-status.
- **Long paper:** much stronger, but still not sufficient for a clean solved claim.

### Main blockers

1. Formal practical-scale non-vacuity is not yet proved for the reported family.  
2. Polynomial-time closure does not fully match the strongest reading of the open problem.  
3. Predictive tightness is conditional and empirically moderate overall, not rigorously closed at the claimed strength.  
4. Familywise confidence accounting is not yet strong enough for the reported grid.  

### Final verdict

This project appears **close to a strong paper** and **contains a real theorem package**, but it is **not yet a cleanly solved open problem** under the project’s own closure criteria.
