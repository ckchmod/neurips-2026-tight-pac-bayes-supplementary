# Phase 29 — GPT-5.4 Pro (xHigh) Reorganization & Addressing Review

- **Date:** 2026-04-21
- **Source model:** GPT-5.4 Pro (xHigh), single-turn review
- **Target file:** `Tight-PAC-Bayes/solveall-proof-post.tex` (Phase 28 state, 23 pp)
- **Context:** Route-A audit-side closure job 41597100 is pending on ARC (`crc`
  partition, StartTime ~2026-04-22T09:24). While the audit runs, we asked
  GPT-5.4 Pro for a reorg / rigor pass on the current proof note.

---

## User Prompt (verbatim)

> For this proof, is there a way to organize better so it's easier for
> readers to follow? Please go through the following proof carefully and
> with full detail and rigor, and point out any issues that you see.
> Obviously, I'm still working on theorem level audit part

Attachment: `solveall-proof-post.tex` (Phase-28 state; 23 pp; commits
`8802cbb`..`797f7d4` applied).

---

## GPT-5.4 Pro (xHigh) Response (verbatim)

Yes. The proof is much easier to trust if you separate **the abstract theorem package** from the **finite ImageNet witness instantiation** and from the **still-pending audit closure**. Right now the core mathematical chain is mostly sound under its stated assumptions, but the manuscript sometimes reads as if the witness is already theorem-level complete, while later sections correctly say the audit-side closure is still pending. That tension is the main reader-facing issue. The current document already has the right pieces: sample-split PAC-Bayes, certified kl inversion, polynomial-time evaluation, Kendall lower bound, master theorem, and an explicit ImageNet family. But the order makes readers work too hard to distinguish “proved theorem,” “conditional theorem,” “empirical artifact,” and “remaining closure dependency.”

## 1. Recommended reorganization

I would restructure the paper around two main results and one instantiation.

### Proposed top-level structure

**Section 1: Statement of scope and main conditional theorem**

Put the punchline up front:

> We prove a sample-split Gibbs-predictor PAC-Bayes framework. For any finite family whose certificates and audit intervals satisfy the stated computable conditions, the three criteria follow with probability at least (1-\Delta). The ImageNet family below is a candidate witness; its remaining theorem-level dependency is the certified audit-side Gibbs-risk interval computation.

This prevents the reader from thinking the audit closure is hidden.

**Section 2: Data split, predictors, randomness ledger**

Keep all randomness here:

[
S_0,\quad S_1,\quad U_{\mathrm{cert}},\quad T,\quad V_{\mathrm{audit}}.
]

Add a table like this:

| Symbol      | Meaning                 | May depend on                                                      | Independent of                                         |
| ----------- | ----------------------- | ------------------------------------------------------------------ | ------------------------------------------------------ |
| (P_\lambda) | prior                   | (S_0), external fixed data                                         | (S_1,T)                                                |
| (Q_\lambda) | posterior               | (S_0,S_1)                                                          | (T) conditional on (S_0,S_1)                           |
| (U)         | certificate MC/numerics | (S_0,S_1)                                                          | (T)                                                    |
| (V)         | audit MC                | (S_0,S_1,U,T) through evaluation, with sampling independent of (T) | sampling independent of (T) conditional on (S_0,S_1,U) |

This would make Theorems 17 and 21 much easier to parse.

**Section 3: Certificate theorem**

Move Theorem 6 and Corollary 7 earlier and combine them into one result with two outputs:

[
B_{\mathrm{ana}} \le B_{\mathrm{cert}} \le B_{\mathrm{env}}.
]

The reader should see the actual certificate theorem before the kl-inverse monotonicity machinery. The monotonicity lemmas can be stated as a short “Tools” subsection or pushed to an appendix.

**Section 4: Audit-to-Kendall theorem**

State Theorem 17 immediately after the certificate theorem. It is one of the core ideas.

**Section 5: Master theorem**

State Theorem 21 after the two ingredients. This becomes the conceptual center of the paper.

**Section 6: Finite-pool selection theorem**

Add a formal theorem or proposition for the (\Lambda_{80}\to\Lambda^{(5)}_{\mathrm{Img}}) selection step. This currently appears only in prose in Section 11. It deserves to be formal because it is exactly the thing readers will worry about.

Suggested statement:

> Let (\Gamma) be a finite candidate pool, and suppose PAC-Bayes events are union-bounded over all (\gamma\in\Gamma). Let (A(S_0,S_1,U)\subseteq\Gamma) be any non-audit-measurable selection rule. Then on the simultaneous event over (\Gamma), every selected element inherits the PAC-Bayes certificate. If Monte Carlo estimates used in the final certificates are generated only after selection, only the selected-family MC budgets are needed; if the same MC estimates are used for selection, MC coverage must also be union-bounded over the selection pool.

That single proposition would make the Section 11 selection protocol much cleaner.

**Section 7: Witness instantiation**

Split this into three explicitly labeled subsections:

1. **Completed certificate-side witness:** (B_{\mathrm{cert}}<1) for the five ImageNet configurations, subject to stored MC/numerical artifacts.
2. **Pending audit-side closure:** exact Gibbs audit losses or MC-padded audit intervals must certify the same (C=9) pair count.
3. **Supplementary plug-in sweeps:** MNIST/ImageNet sweeps, not used for theorem-level closure.

Right now the document does say this, but it says it repeatedly in different places. Put it once, sharply.

**Appendix A: kl-inverse lemmas**

The monotonicity lemmas are correct and useful, but they are not the narrative core. Moving them to an appendix would improve readability.

**Appendix B: numerical/certified arithmetic details**

Put bit-model arithmetic, Gaussian sampling, interval arithmetic, and stored artifact reproducibility here.

---

## 2. Main proof-critical issues

### Issue 1: The theorem-level witness is still conditional on the audit Gibbs-risk certification

This is the biggest substantive point. The manuscript correctly says the remaining closure dependency is the audit-side step: either the audit Gibbs risks must be evaluated exactly, or the MC-padded audit intervals from unrounded stored audit outputs must preserve the same nine concordant pairs. That means the current ImageNet witness should not yet be presented as fully theorem-level closed unless that audit artifact is actually available and certified.

The safest language is:

> The theorem package is complete. The displayed ImageNet family becomes a theorem-level witness once the audit-side Gibbs-risk intervals are certified with the stated separations.

Avoid phrases like “the theorem-level claim uses” or “this gives the theorem-level criterion 3 conclusion” unless immediately followed by “conditional on the audit-side closure condition.”

### Issue 2: The audit table must certify Gibbs risks, not deterministic model risks

The theoretical object is

[
L_{\mathcal D}(Q_\lambda)
=========================

\mathbb E_{\theta\sim Q_\lambda}
\mathbb E_{(x,y)\sim \mathcal D}\ell(h_\theta(x),y).
]

The audit table lists “Audit-risk estimate” values such as (0.134,0.142,0.189,0.223,0.286). These look like standard deterministic ImageNet top-1 error rates. If they are deterministic risks of (h_{w_{\mathrm{ref}}}), they do **not** directly certify (L_{\mathcal D}(Q_\lambda)) for the Gaussian Gibbs posterior (Q_\lambda=\mathcal N(w^{\mathrm{ref}}_\lambda,\sigma^2I)).

To use Theorem 17, the intervals must contain (L_{\mathcal D}(Q_\lambda)), not merely (L_{\mathcal D}(h_{w_{\mathrm{ref}}})). So Section 11 should state, unambiguously, one of the following:

[
\widehat L_T(Q_\lambda)
=======================

\frac1{n_2}\sum_{i=1}^{n_2}
\mathbb E_{\theta\sim Q_\lambda}
\ell(h_\theta(x_i'),y_i')
]

was computed exactly; or

[
\widehat L_T^{(m_a)}(Q_\lambda)
===============================

\frac1{m_a}\sum_{j=1}^{m_a}
\widehat L_T(h_{\theta_{\lambda,j}})
]

was computed with a certified MC half-width (\varepsilon_{\mathrm{audit},mc}(\lambda)). Without this, the criterion-3 theorem is not yet instantiated.

### Issue 3: The finite-pool selection argument should be a formal proposition

Section 11 selects (\Lambda^{(5)}*{\mathrm{Img}}) by a deterministic ((S_0,S_1))-measurable rule from a larger (\Lambda*{80}) sweep, and then says simultaneous PAC-Bayes coverage over (\Lambda_{80}) makes the selection harmless. That argument is right in spirit, but it is central enough that it should not be only prose.

The current Master Theorem is stated for a fixed finite family (\Lambda). The Section 11 application actually uses a larger PAC-Bayes selection pool (\Gamma=\Lambda_{80}) and a selected displayed subfamily (\Lambda=A(S_0,S_1,U)). Formally separating (\Gamma) from (\Lambda) would remove ambiguity.

Also distinguish two cases:

[
\text{selection uses exact plug-in quantities}
]

versus

[
\text{selection uses Monte Carlo estimates}.
]

If the same Monte Carlo estimates are used both for selection and final certification, then MC coverage should be union-bounded over the whole selection pool, not just the selected five. If selection uses exact deterministic plug-in values and fresh MC is used only for the selected certificates, then paying MC budget only for the selected five is fine.

### Issue 4: The formal distribution (Q) must match the implemented sampling distribution

The theorem uses (Q_\lambda=\mathcal N(w_\lambda^{\mathrm{ref}},\sigma^2I)). In a bit-level certified implementation, actual machine sampling is not an exact draw from a real-valued Gaussian. For a theorem-level computational certificate, you need one of these conventions:

1. Work in an ideal real-arithmetic/oracle-sampling model, and state that the implementation is evidence for the idealized certificate.
2. Define (Q_\lambda) to be the actual finite-precision sampling distribution used by the code.
3. Prove a distributional approximation bound transferring the certificate from the implemented sampler to the ideal Gaussian.

Right now the proof theorem is mathematically fine, but the theorem-level empirical witness needs to say which of these is intended.

### Issue 5: Require finite certified KL upper bounds explicitly

The definition of (\kl^{-1}*+(p,\varepsilon)) is for finite (\varepsilon\ge 0). Theorem 6 assumes (\mathrm{KL}*{ub}(Q)\ge \mathrm{KL}(Q|P)), but should also state

[
\mathrm{KL}_{ub}(Q)<\infty
]

on the realized computation. Otherwise (\varepsilon^{\mathrm{cert}}*{pb}(Q)) may be infinite, and (B*{\mathrm{ana}}) is not defined under the earlier definition.

In the displayed no-fine-tuning witness this is harmless because (Q_\lambda=P_\lambda) and (\mathrm{KL}=0), but the abstract theorem should include the finite-KL condition.

### Issue 6: The confidence level of the displayed witness is only (0.70)

The Section 11 probability accounting gives

[
1-0.125-0.125-0-0.05=0.70.
]

That is a valid confidence statement if the target is (\Delta=0.30), but readers may expect something like (0.95). The manuscript should state near the witness table:

> The displayed witness uses a global confidence lower bound of (0.70). Other global confidence levels can be obtained by reallocating budgets and recomputing the certificates.

Do not let readers infer that the witness has (95%) familywise confidence just because the audit sub-budget is (\alpha=0.05).

---

## 3. Section-by-section proof audit

### Setup and notation

The setup is mostly sound. The sample-split conditioning argument is correct: once (S_0) is fixed, (P(S_0)) is independent of (S_1), and the posterior is a measurable kernel in (S_1). That is exactly the right way to apply stochastic-kernel PAC-Bayes.

Recommended additions:

[
\mathrm{KL}(Q|P)<\infty
\quad\text{or at least}\quad
\mathrm{KL}_{ub}(Q)<\infty.
]

Also define deterministic tie-breaking for neural-network predictions (h_\theta(x)) if logits tie. This is a small measurability/detail issue, but it is easy to close.

### kl-inverse lemmas

Theorems 1–4 are mathematically sound. The proof of monotonicity in (p) is a little long, but correct.

I would downgrade these from “Theorem” to “Lemma” or move them to an appendix. Readers do not need to encounter four theorem-numbered technical facts before seeing the main PAC-Bayes certificate.

One small wording improvement in Lemma 2: when (\varepsilon=0), the unique solution is (q_\varepsilon=p). The current statement covers this, but adding that parenthetical prevents a reader from momentarily wondering whether the equality-level case is being handled separately.

### PAC-Bayes-kl input theorem

The theorem is fine as a cited input. Two things to fix:

First, the uploaded PDF has stale or incorrect citation numbering. For example, Theorem 5 cites “[2,1]” while the reference list has Rivasplata et al. as [3], and Lemma 11 cites Pinsker as [5] even though Pinsker appears as [6]. There is also a visible unresolved “[?]” around the Maurer–Pontil empirical Bernstein citation in the audit MC discussion. A clean rebuild from the TeX file appears likely to fix this, but the uploaded PDF should not be circulated in its current citation state.

Second, the theorem says (n_1\ge 8). That is harmless, but later some auxiliary statements use (n_1\ge 1). No contradiction, but the master theorem should inherit (n_1\ge 8) explicitly.

### Theorem 6: certificate correctness

The proof is correct under the stated assumptions. The structure is good:

[
E_{pb}
\quad+\quad
E_{mc}
\quad+\quad
\mathrm{KL}*{ub}\ge \mathrm{KL}
\quad+\quad
\text{monotonicity of }\kl^{-1}*+
]

gives

[
L_{\mathcal D}(Q)\le B_{\mathrm{ana}}(Q).
]

The case split

[
L_{\mathcal D}(Q)\ge \widehat L_{S_1}(Q)
\quad\text{versus}\quad
L_{\mathcal D}(Q)<\widehat L_{S_1}(Q)
]

is correct and avoids needing (L_{\mathcal D}(Q)) to be on the upper branch.

Suggested improvements:

State explicitly that (Q) is selected before the Monte Carlo samples used for (\widehat L_{S_1}^{(m)}(Q)), or else condition on any selection randomness separately. If MC samples are used to select (Q), then one needs either a union bound or a selection-stable argument.

Also define (\varepsilon_{mc}) in the witness section, not only in the theorem. For (m=10) and (\delta_{mc}=0.025),

[
\varepsilon_{mc}
================

\sqrt{\frac{\ln(2/\delta_{mc})}{2m}}
\approx 0.468.
]

This is large and explains why the formal (B_{\mathrm{cert}}) values are much looser than the plug-in values. The proof already says this in Remark 25, but the witness table would be clearer if it listed (\varepsilon_{mc}).

### Corollary 7: returned numerical certificate

This is fine. I like the separation

[
B_{\mathrm{ana}}
\le
B_{\mathrm{cert}}
\le
B_{\mathrm{env}}.
]

The document should keep repeating that **ranking and non-vacuity are about (B_{\mathrm{cert}})**, not (B_{\mathrm{env}}), unless an ordering-margin argument is invoked.

### Theorem 10: polynomial-time certificate evaluation

The high-level theorem is fine, but it currently hides two implementation-sensitive assumptions:

1. How exact or certified sampling from (Q) is represented.
2. How floating-point neural-network evaluation is reconciled with the mathematical predictor (h_\theta).

For a theorem-level certificate, I would add a paragraph:

> The theorem is stated for the represented stochastic predictor actually sampled and evaluated by the certified implementation. If the intended mathematical posterior is a real Gaussian, then either exact oracle sampling is assumed, or an additional finite-precision approximation argument is required.

The compact-continuous-(\Lambda) remark should probably be moved out of the proof or removed. It is not used in the finite-grid theorem chain, and it introduces derivative/Lipschitz claims that would require their own proof.

### Theorem 14: comparison theorem

The Pinsker comparison is correct. The equality analysis is careful, including the (p=1) case.

But organizationally, this theorem is not needed for the master theorem. It is useful explanatory material, not a core proof ingredient. I would move it after the master theorem or to an appendix.

Also, since the theorem first introduces four variants,

[
B_{\kl}^{\mathrm{Ma}},
\quad
B_{\sqrt{}}^{\mathrm{Ma}},
\quad
B_{\kl}^{\mathrm{Mc}},
\quad
B_{\sqrt{}}^{\mathrm{Mc}},
]

the comparison chain should display the missing middle object too, perhaps as

[
B_{\kl}^{\mathrm{Ma}}
\le
B_{\kl}^{\mathrm{Mc}}
\le
B_{\sqrt{}}^{\mathrm{Mc}},
\qquad
B_{\kl}^{\mathrm{Ma}}
<
B_{\sqrt{}}^{\mathrm{Ma}}
\le
B_{\sqrt{}}^{\mathrm{Mc}}.
]

The current displayed chain is true, but it underuses the four-object setup.

### Theorem 17: Kendall lower bound

The deterministic argument is correct. If (u_\lambda<\ell_{\lambda'}), then on the audit event,

[
L_{\mathcal D}(Q_\lambda)
\le
u_\lambda
<
\ell_{\lambda'}
\le
L_{\mathcal D}(Q_{\lambda'}),
]

so the pair is truly concordant. Pessimizing every uncounted pair as discordant gives

[
\tau_a
\ge
\frac{C-(N-C)}{N}
=================

\frac{2C}{N}-1.
]

The tie-breaking language is acceptable, but I would make it even more explicit that this is a **tie-broken Kendall pairwise score**, not necessarily the default software definition of Kendall’s (\tau_a).

Recommended addition: immediately after Theorem 17, add a formal “Audit interval construction” proposition proving the exact and MC-padded intervals. Right now that construction appears later in Section 11. It should be a theorem-level ingredient.

### Theorem 19: direct monotonicity

The theorem is correct. The line

[
a<b,\quad c\le d
\implies
a+c<b+d
]

is valid, so the final step is okay.

But this theorem is not really used in the Master Theorem. It is useful for explaining why rankings are monotone when KL and numerical tolerances are ordered, especially in the (Q=P), (\mathrm{KL}=0) witness. I would either move it to an appendix or introduce it explicitly as “optional ranking sanity check.”

Also, if (\delta_{pb,\lambda}) varies by (\lambda), the proof should not write a common (C(n_1,\delta_{pb})). The positivity argument still works, but the notation should be generalized.

### Theorem 21: master theorem

The master theorem is conceptually correct for a fixed finite family. The probability calculation is clean:

[
\Pr(E^c\mid S_0)
\le
\sum_{\lambda\in\Lambda}
(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda})
+\alpha.
]

The issue is not the theorem itself; it is the later application to an (S_1)-selected subfamily from (\Lambda_{80}). Add the finite-pool selection proposition described above.

Also, Part II says audit intervals are polynomial-time computable. Since the audit interval computation can require forward passes over (T) and audit MC samples, you should either give a runtime expression analogous to Theorem 10 or explicitly state that this is an assumption of the master theorem.

---

## 4. Witness-section issues

### The (Q=P), (\mathrm{KL}=0) witness is valid but should be framed carefully

Using

[
P_\lambda=Q_\lambda
===================

\mathcal N(w_\lambda^{\mathrm{ref}},\sigma^2I)
]

gives (\mathrm{KL}(Q_\lambda|P_\lambda)=0). That is mathematically valid if the pretrained weights are fixed independently of (S_1) and (T). The manuscript says the reference weights come from ImageNet training data disjoint from the validation split. To avoid philosophical objections, phrase it as:

> We condition on the released pretrained weights as fixed external objects, or equivalently assume they are produced from data independent of ((S_0,S_1,T)).

Disjointness alone is not the same thing as independence unless the data-generation model says so.

Also, because (\mathrm{KL}=0), the witness does not demonstrate an architecture-dependent PAC-Bayes KL/risk tradeoff. The manuscript already notes this, and that remark is important. I would move it earlier, directly under the witness definition.

### “Pre-registered” is not quite the right word

The reader’s guide calls (\Lambda_{\mathrm{Img}}^{(5)}) “pre-registered,” but Section 11 says it is selected by an ((S_0,S_1))-measurable rule from (\Lambda_{80}). That is not pre-registered in the strict sense; it is **sample-split-selected under simultaneous pool coverage**.

Better wording:

> the displayed pool-covered selected witness family

or

> the (S_1)-selected five-configuration witness family, covered by a Bonferroni PAC-Bayes event over (\Lambda_{80}).

### The four-model perfect-order subset should remain a corollary, not a witness

The text mostly handles this correctly. The four-model subset is selected after seeing that ConvNeXt/ViT intervals overlap, so it should not be described as a separately validated witness family. It is fine as:

> a post-hoc deterministic restriction of an already-covered five-family audit event.

I would remove (\tau_0^{(4)}=1) from the main criterion definition and mention it only in the witness corollary, to avoid implying it is an independently pre-specified criterion.

### Store and report unrounded quantities

The manuscript says theorem-level use should rely on unrounded stored audit values. Good. Do the same for (B_{\mathrm{cert}}). The rounded table has (0.622) and (0.632), a visible separation of exactly (0.010), while the text says the minimum separation exceeds (0.01). That may be true unrounded, but the table alone does not show it.

A small “artifact table” would help:

| Quantity                                    |     Stored? | Used for theorem? |
| ------------------------------------------- | ----------: | ----------------: |
| (\widehat L_{S_1}^{(m)}(Q_\lambda))         |         yes |               yes |
| (p_{\mathrm{cert}}(\lambda))                |         yes |               yes |
| (B_{\mathrm{cert}}(\lambda)) unrounded      |         yes |               yes |
| (\widehat L_T^{(m_a)}(Q_\lambda)) unrounded | pending/yes |               yes |
| (\varepsilon_{\mathrm{audit},mc}(\lambda))  | pending/yes |               yes |

---

## 5. Smaller writing and formatting issues

The uploaded PDF has visible colored link boxes around citations and references. For a proof note, they make the page visually noisy. Use

```latex
\hypersetup{hidelinks}
```

or a restrained `colorlinks=true` setup.

There are several overfull boxes in the compiled document, especially around long displayed set definitions and witness-family equations. Break the long (\Lambda_{\mathrm{Img}}^{(5)}) definitions manually or use `aligned`.

The “Reader’s Guide” is too dense. Replace it with a short dependency diagram:

[
\text{kl lemmas}
\to
\text{certificate theorem}
\to
\text{master theorem}
]

and

[
\text{audit intervals}
\to
\text{Kendall lower bound}
\to
\text{criterion 3}.
]

The references/citations in the uploaded PDF need a clean rebuild. The PDF shows stale citation numbers and an unresolved citation marker in the audit MC paragraph. This is easy to fix but important before sharing.

---

## 6. Bottom-line assessment

The abstract theorem chain is in good shape. The PAC-Bayes certificate proof, the kl-inverse monotonicity tools, the numerical-certificate sandwich, the Kendall lower bound, and the master union-bound argument are all basically sound under the assumptions stated.

The main things to fix before presenting this as theorem-level closed are:

1. formalize the (\Lambda_{80}\to\Lambda^{(5)}_{\mathrm{Img}}) selection argument;
2. certify audit intervals for **Gibbs** risks, not deterministic risks;
3. specify whether (Q) is an ideal Gaussian or the finite-precision implemented sampling distribution;
4. state the global confidence level (0.70) explicitly;
5. make the “pending audit closure” status impossible to miss;
6. clean-rebuild the PDF so citations are correct.

Once the audit-side Gibbs-risk intervals are certified and the selection/sampling conventions are formalized, the proof package should be much easier for readers to verify.
