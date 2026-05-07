# Phase 22: Revised TeX Review Follow-Up

**Date:** 2026-04-03  
**Scope:** revised `solveall-proof-post.tex`, revised `proof/tight-pac-bayes-paper.tex`, canonical problem statement in `tight-pac-bayes-bounds-deep-networks.md`  
**Method:** direct re-audit of the revised TeX files, cross-check against the canonical open-problem statement, parallel explore reviews, and Oracle sanity check

---

## Executive Summary

The revised TeX files are **substantially better** than the earlier versions.

They now fix or materially improve nearly all of the earlier issues:

- the official solved family is explicitly narrowed to \(\Lambda_\star\),
- criterion 2 is aligned with the canonical problem statement,
- plug-in versus formal certificate language is disclosed more carefully,
- multiple formal witnesses are now given on \(\Lambda_\star\),
- and the risk language is improved with explicit "test-estimated" wording and test-set uncertainty disclosure.

However, my final verdict remains:

> **Not yet a clean solved-status closure of the canonical open problem.**

The remaining blocker is no longer a local theorem bug or a broad framing collapse. It is now a **single concentrated closure issue**:

> the papers still claim that criterion 3 is satisfied in solved-status form, but the actual support for criterion 3 on \(\Lambda_\star\) remains primarily **empirical** (held-out test-estimated rank correlation), not a non-vacuous theorem-level statement for the certified bounds against the true Gibbs risks appearing in the canonical problem statement.

This is a much narrower objection than before, but it is still enough to stop me from saying the problem is fully solved **as written**.

---

## What the Revisions Successfully Fixed

## 1. Criterion 2 is now aligned with the canonical problem statement

The canonical problem statement says:

> "the certificate is computable to certified numerical accuracy in time polynomial …"  
> — `tight-pac-bayes-bounds-deep-networks.md`, lines 50–52

The earlier self-inflicted wording gap ("including optimization/selection of \(Q\)") is gone.

Revised wording:

- short proof:  
  > "compute the bound (including numerical certification of all terms) in polynomial time."  
  > — `solveall-proof-post.tex`, lines 58–60

- full paper:  
  > "compute the bound (including numerical certification of all terms) in polynomial time."  
  > — `proof/tight-pac-bayes-paper.tex`, lines 71–73

This is a real fix.

---

## 2. The claimed solved family is now explicit

This was one of the most important needed changes, and it has now been made.

Short proof:

> "We designate the *official solved family* \(\Lambda_\star\) as the 40 no-fine-tune configurations …"  
> — `solveall-proof-post.tex`, line 544

Full paper:

> "We designate the *official solved family* \(\Lambda_\star\) as the 40 no-fine-tune configurations …"  
> — `proof/tight-pac-bayes-paper.tex`, line 464

The full 80-config family is now described as supplementary rather than the primary criterion-3 evidence.

This is also a real fix.

---

## 3. Criterion 1 is much stronger than before

The revised files now do more than provide a single formal witness.

Short proof:

- 5 tracked witnesses on \(\Lambda_\star\): `solveall-proof-post.tex`, lines 546–562
- explicit summary sentence:  
  > "40/40 non-vacuous plug-in certificates with five formally tracked witnesses …"  
  > — line 564

Full paper:

- 5 tracked witnesses in Table `formal-witnesses`: `proof/tight-pac-bayes-paper.tex`, lines 466–483
- abstract now mentions:  
  > "five formally tracked certificates … on the official solved family \(\Lambda_\star\)"  
  > — line 52

This is a major improvement over the earlier one-witness situation. It makes the existential non-vacuity story far more robust.

---

## 4. Risk language and uncertainty disclosure are improved

Short proof now says:

> "True risk is estimated from a held-out test set. With 15,000 test images, the standard error of the test risk estimate is approximately 0.3 percentage points …"  
> — `solveall-proof-post.tex`, line 513

It also uses "test-estimated risk" in the MNIST line:

> "Best certificate \(B = 0.323\) (test-estimated risk …)"  
> — line 515

The paper similarly adds:

> "With 15,000 ImageNet test images, the standard error … is approximately 0.3 percentage points …"  
> — `proof/tight-pac-bayes-paper.tex`, line 399

and uses "test-estimated Gibbs risk" in the figure caption:

> "Certificate vs test-estimated Gibbs risk …"  
> — line 504

Again, this is a real improvement.

---

## What Still Prevents a Clean "Solved" Verdict

## The remaining blocker is criterion 3

The canonical problem statement asks for:

> "Predictive tightness across hyperparameters: over a hyperparameter family \(\Lambda\), \(\lambda\mapsto B_\lambda(S,\delta)\) is strongly positively associated with \(\lambda\mapsto \mathbb E_{\theta\sim Q_\lambda}[L_{\mathcal D}(h_\theta)]\)."  
> — `tight-pac-bayes-bounds-deep-networks.md`, line 52

This is important for two reasons:

1. the target object on the right is the **true Gibbs risk**, not merely a held-out estimate;
2. the target object on the left is the **certificate map** over a family.

The revised papers improve the family selection by moving to \(\Lambda_\star\), but they still do **not** provide a non-vacuous theorem-level criterion-3 guarantee for the relevant true-risk quantity.

### Why I still cannot sign off

The papers themselves explicitly admit that the theorem-level Kendall bound is vacuous at observed scales.

Full paper:

> "The theoretical \(\tau\) lower bound … is vacuous at all observed scales …"  
> — `proof/tight-pac-bayes-paper.tex`, line 511

Discussion repeats the same reality:

> "The theoretical rank-consistency guarantee … yields vacuous lower bounds …"  
> — lines 804–806

The short proof still frames criterion 3 through the theorem package:

> "The Kendall \(\tau\) lower bound is Theorem~… Direct monotonicity is Theorem~…"  
> — `solveall-proof-post.tex`, lines 500–501

and the paper does the same:

> "Criterion (III). The Kendall \(\tau\) lower bound is Theorem …"  
> — `proof/tight-pac-bayes-paper.tex`, lines 363–364

But the actual practical support for criterion 3 on \(\Lambda_\star\) is now:

- \(\tau = 0.987\), \(\rho = 0.999\),
- 775/780 concordant pairs,
- computed from **held-out test-estimated risks**,
- not from a theorem giving a non-vacuous bound for the true-risk ordering.

That is strong empirical evidence. It is not the same thing as a clean theorem-level closure of the criterion stated in the canonical markdown.

---

## Why this is not just semantics

The current papers still conclude in solved language:

Short proof:

> "We have resolved the open problem …"  
> — `solveall-proof-post.tex`, line 588

Full paper:

> "We have resolved the open problem …"  
> — `proof/tight-pac-bayes-paper.tex`, line 826

But the support structure is now asymmetric:

- **Criterion 1:** theorem + multiple formal witnesses  
- **Criterion 2:** theorem-level  
- **Criterion 3:** vacuous worst-case theorem + strong empirical proxy evidence on held-out estimates

That may be enough for a strong applied-statistics paper. It is still not obviously enough for an unqualified "open problem solved" claim, because the criterion being claimed is stronger than the theorem actually delivers.

---

## Why \(\Lambda_\star\) does not automatically fix this by itself

The revision does the right thing by making \(\Lambda_\star\) official. That removes the earlier "wrong family" objection.

But narrowing the family only solves the **scope** problem. It does not, by itself, solve the **evidence type** problem.

The evidence for criterion 3 on \(\Lambda_\star\) is still mainly:

- empirical \(\tau\) on held-out test data,
- rather than a theorem about the true Gibbs risks in the canonical problem.

So the gap has changed from:

> "wrong family + overclaim"

to:

> "right family, but criterion 3 is still evidenced empirically rather than formally closed."

That is much better, but it is still a gap.

---

## Confidence accounting is improved, but not enough to rescue criterion 3 by itself

The revised files do better on familywise confidence for \(\Lambda_\star\).

Short proof:

> "the familywise confidence for \(\Lambda_\star\) is \(1 - K\delta_{pb} - \delta_{mc} - \delta_{num}\)"  
> — `solveall-proof-post.tex`, line 544

Full paper:

> same statement  
> — `proof/tight-pac-bayes-paper.tex`, line 464

This is a useful improvement over the old 80-config framing. But it still mainly applies to the PAC-Bayes validity story and tracked-certificate story. It does **not** convert the empirical rank correlation on test-estimated risks into a theorem-level predictive-tightness result about the true Gibbs risks.

So confidence accounting is no longer the main blocker. It just also does not remove the criterion-3 gap.

---

## The cleanest way to describe the current status

The revised documents now support the following claims strongly:

1. A valid fixed-\(Q\) PAC-Bayes certificate framework exists.  
2. Polynomial-time certified computation is established under explicit assumptions.  
3. There is an official practical-scale family \(\Lambda_\star\) on ImageNet for which:
   - plug-in non-vacuity holds across all 40 configurations,
   - multiple tracked formal certificates are non-vacuous,
   - and empirical rank association is extremely strong.

What they do **not** yet support cleanly is:

> an unqualified statement that criterion 3, as stated in the canonical open problem, is fully solved in the same formal sense as criteria 1 and 2.

---

## What would make me change my verdict to "yes"

I do **not** think you need new deep math. But I think one of the following must happen.

### Option A — Explicitly weaken the solved claim to match the evidence type

State clearly that:

- criteria 1 and 2 are established formally,
- criterion 3 on \(\Lambda_\star\) is established by strong empirical validation against held-out test-estimated risks,
- and the theorem-level rank-consistency result is structural but vacuous at observed scales.

This would make the paper much more honest, but it would likely stop short of "open problem solved."

### Option B — Strengthen criterion 3's support enough for solved-status

For \(\Lambda_\star\), add a more formal family-level argument connecting the certified bounds to the true-risk ordering, for example via:

- simultaneous uncertainty intervals for the held-out risk estimates,
- pairwise ordering certification,
- or a lower-confidence-bound style argument for rank agreement.

This does not necessarily require a brand-new conceptual theorem. It may be enough to add a statistical inference layer on top of the existing \(\Lambda_\star\) experiments.

If that is done carefully, then I would be much more comfortable saying "yes, solved."

---

## Referee-Style Bottom Line

### What is now true

- The papers are **far stronger** than before.
- The main earlier objections about the wrong family, criterion 2 wording, weak witness support, and risk-language sloppiness are mostly fixed.
- The remaining issue is **narrow and specific**, not broad or fatal.

### What is still not true

- The revised papers still do **not** cleanly establish criterion 3 in theorem-level solved-status form for the same true-risk object appearing in the canonical problem statement.

### Final verdict

> **Not yet solved as written, but now extremely close.**

If I were refereeing this, I would no longer say "the solved claim is badly overstated." I would say:

> "The paper has been substantially repaired and now presents a serious near-solution. The remaining issue is whether the criterion-3 evidence on the official solved family \(\Lambda_\star\) is strong enough, in form as well as magnitude, to justify the unqualified solved-status claim."

That is a much narrower and more favorable position than before — but it is still short of a clean acceptance of "solved."
