# GPT 5.5 Pro v6 review of solveall-proof-post(11).tex (Phase 32 round 4)

**Source:** GPT 5.5 Pro, fed `solveall-proof-post(11).tex` (the post-r3 file at commit `cb5678c`).
**Date received:** 2026-04-25 (Phase 32 round 4, post commit `cb5678c`).
**Bottom line (verbatim):** "This revision is substantially stronger than the previous one. I would now characterize the mathematical core as **close to correct under its stated idealizations**, with the main certificate arithmetic and audit-Bernstein calculation checking out."

The review text below is reproduced verbatim, with original formatting and inline math preserved.

---

I reviewed `solveall-proof-post(11).tex` carefully. This update fixes several of the earlier objections. My current assessment is:

The proof is now **much closer to a coherent theorem-level sample-split Gibbs/PAC-Bayes witness**, and the main numerical certificate arithmetic still checks out. But I still would **not** describe the draft as having zero defects. The remaining issues are narrower and mostly formalization/artifact-consistency problems, but a few are still mathematically material.

## What is now substantially fixed

The following earlier issues are now genuinely improved or essentially fixed.

The (\Lambda_{80}) pool is now formally specified. The draft explicitly defines the architecture/noise/fine-tune axes, gives a prior/posterior/KL object for every pool element, and explains that the full pool is used for PAC-Bayes coverage while the final MC-certified certificates are computed only for the selected five.

The selection rule is now correctly described as ((S_0,S_1,U_{\mathrm{plug-in}}))-measurable rather than merely ((S_0,S_1))-measurable. That resolves the earlier contradiction between "deterministic selection" and MC-driven plug-in selection.

The finite-precision loss-counting issue is much better. The draft no longer claims that fractions such as (1/(n_2m_a)) are exactly representable in IEEE-754. It now says the (0)-(1) losses are accumulated as integer counts and then treated as exact rationals or outward-rounded intervals. That is the right model.

The pseudorandom-seed discussion is also much better. The text now says the concentration inequalities are applied over ideal random variables or the random bit source before conditioning on a realized seed, and that the SHA-256 expansion is for reproducibility. That is close to the correct distinction.

The audit empirical-Bernstein attribution is now correct in the TeX. The displayed two-sided radius

[
\sqrt{\frac{2s_a^2\ln(3/\delta)}{m_a}}
+
\frac{3\ln(3/\delta)}{m_a}
]

is a conservative version of the Audibert–Munos–Szepesvári theorem because their Theorem 1 uses the MLE variance (V_t=(1/t)\sum_i(X_i-\bar X)^2), and the manuscript uses the larger Bessel-corrected variance. The source states the probability (1-3e^{-x}) and radius (\sqrt{2V_tx/t}+3bx/t).

The 70% and 95% arithmetic remains consistent. I recomputed the main values:

[
C(15000,0.0015625)\approx 11.962518,\qquad
\varepsilon_{pb}\approx 7.9750\times 10^{-4},
]

[
\varepsilon_{mc}
================

\sqrt{\frac{\ln(2/0.025)}{20}}
\approx 0.468083.
]

Using the displayed (p_{\mathrm{cert}}) values gives approximately

[
0.62234,\ 0.63246,\ 0.67477,\ 0.71119,\ 0.77838,
]

matching the manuscript. For the fixed 95% allocation, I recompute

[
C(15000,6.25\times 10^{-5})\approx 15.18139,
\qquad
\varepsilon_{mc}\approx 0.616478,
]

and the five endpoints are approximately

[
0.7704,\ 0.7803,\ 0.8218,\ 0.8573,\ 0.9224,
]

again matching the displayed rounded values.

The TeX compiles successfully after two passes, with no unresolved references. There are still overfull boxes, but they are presentation issues rather than proof failures.

## Remaining material issue 1: Corollary 16 still has a random-bound problem in the proof

The statement of Corollary 16 is improved because it introduces a deterministic (D_{\mathrm{mc}}) satisfying

[
D_{\mathrm{mc}}
\ge
\sum_{\lambda\in\Lambda}
(\delta_{mc,\lambda}+\delta_{num,\lambda})
\quad\text{almost surely}.
]

That is the right way to avoid a random probability lower bound.

But the proof still ends the "tighter random-(\Lambda)" argument with

[
1
-

## \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}

\sum_{\lambda\in\Lambda}
(\delta_{mc,\lambda}+\delta_{num,\lambda})
------------------------------------------

\alpha.
]

Since (\Lambda) is random, this expression is still random unless the statement is explicitly conditional on the selection sigma-field. Tower integration does **not** turn the random sum into that same random expression. It gives either

[
1
-

## \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}

\mathbb E!\left[
\sum_{\lambda\in\Lambda}
(\delta_{mc,\lambda}+\delta_{num,\lambda})
\right]
-------

\alpha,
]

or the deterministic bound

[
1
-

## \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}

## D_{\mathrm{mc}}

\alpha.
]

For the actual witness this is easy to fix, because (|\Lambda|=5), (\delta_{mc,\lambda}=0.025), and (\delta_{num,\lambda}=0), so one can take

[
D_{\mathrm{mc}}=5(0.025)=0.125.
]

But the proof should not say that tower integration "recovers" the random expression. It should conclude with (D_{\mathrm{mc}}) or with an expectation.

## Remaining material issue 2: (E_{\mathrm{cert,pool}}) is overloaded

In the first half of Corollary 16, the proof defines

[
E_{\mathrm{cert,pool}}
======================

\bigcap_{\lambda\in\Lambda_{\mathrm{pool}}}
E_{\mathrm{cert},\lambda},
]

where (E_{\mathrm{cert},\lambda}) includes PAC-Bayes, MC, and numerical events. That is fine for the deterministic full-pool union-bound version.

But in the tighter fresh-(U_{\mathrm{cert}}) argument, the proof says:

> The PAC-Bayes coverage continues to ride on the global event (E_{\mathrm{cert,pool}}) at the original cost (\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}).

That is not quite right, because (E_{\mathrm{cert,pool}}) as defined included MC and numerical events too. The tighter argument needs a separate event, for example

[
E_{pb,\mathrm{pool}}
====================

\bigcap_{\lambda\in\Lambda_{\mathrm{pool}}}
E_{pb,\lambda},
]

with failure probability

[
\Pr(E_{pb,\mathrm{pool}}^c\mid S_0)
\le
\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}.
]

Then, conditional on the selection sigma-field, use fresh (U_{\mathrm{cert}}) to cover only the selected (\lambda)'s MC/numerical events.

So the repair is mostly notational, but it matters. Right now the proof uses (E_{\mathrm{cert,pool}}) in two different senses.

## Remaining material issue 3: the manuscript still conflates (U_{\mathrm{plug-in}}) and (U_{\mathrm{cert}}) in one place

Line 893 says:

> the family indices ({\lambda_1,\dots,\lambda_5}) and the resulting certificates (B_{\mathrm{cert}}(\lambda)) are measurable with respect to ((S_0,S_1,U_{\mathrm{plug-in}})).

The family indices are measurable with respect to ((S_0,S_1,U_{\mathrm{plug-in}})). But the returned formal certificates are not, because the manuscript later says they use fresh independent (U_{\mathrm{cert}}) after selection.

The correct statement is:

[
\Lambda_{\mathrm{Img}}^{(5)}
\text{ is measurable with respect to }
\sigma(S_0,S_1,U_{\mathrm{plug-in}}),
]

while

[
B_{\mathrm{cert}}(\lambda)
\text{ is measurable with respect to }
\sigma(S_0,S_1,U_{\mathrm{plug-in}},U_{\mathrm{cert}}).
]

Similarly, Theorem 12's "fixed finite family" clause should be read conditional on the selection sigma-field for the family, but the ranking values (B_{\mathrm{cert}}) are fixed only after also conditioning on (U_{\mathrm{cert}}).

This is easily fixable, but as written it is false.

## Remaining material issue 4: the finite-precision Gaussian model is still a little mixed for the full (\Lambda_{80}) pool

For the five theorem-level no-fine-tuning witnesses, the (P=Q) construction is safe: regardless of whether (P,Q) are continuous Gaussians rounded before evaluation or implemented finite-precision sampling distributions, the KL is exactly zero because the two measures are identical.

The full (\Lambda_{80}) pool is more delicate. For fine-tuned entries, the draft defines

[
P_\lambda=\mathcal N(w_a^{\mathrm{ref}},\sigma^2I),
\qquad
Q_\lambda=\mathcal N(w_a^{\mathrm{ref}}+v_\lambda(S_0),\sigma^2I),
]

and then claims

[
\KL_{ub,\lambda}
================

\frac{|v_\lambda(S_0)|_2^2}{2\sigma^2}
]

is exact at the abstract-Gaussian level and "serves as a certified upper bound for the implemented finite-precision sampler."

The first part is correct for continuous Gaussians with common covariance. The second part needs a model choice or proof. If the implemented sampler is defined as "draw from the continuous Gaussian and then apply a deterministic rounding map," then the data-processing inequality gives

[
\KL(\mathrm{round}*#Q|\mathrm{round}*#P)
\le
\KL(Q|P),
]

so the continuous formula is a valid upper bound. But if (P,Q) are instead the direct discrete distributions induced by a finite Box–Muller/Marsaglia routine, the continuous Gaussian KL formula is not automatically an upper bound.

A clean fix is to say:

> For every (\lambda\in\Lambda_{80}), the formal PAC-Bayes object is the continuous Gaussian distribution followed by the fixed rounding map used by the finite-precision predictor. The continuous Gaussian KL is used as a certified upper bound by data processing. For the selected no-fine-tuning witnesses, (P=Q) and therefore the implemented-distribution KL is exactly zero.

That would reconcile the full-pool coverage with the finite-precision program model.

## Remaining material issue 5: the random-seed language is close, but the artifact claim remains too strong

The theorem text now distinguishes ideal randomness from deterministic replay. That is good.

But Appendix A still says a single master seed (b_0=123) is logged, and that stream-disjoint pseudorandom outputs are treated as independent random sources under a SHA-256-as-PRF idealization.

For a theorem-level probability statement, either:

1. (b_0) should be explicitly modeled as the realized value of an independent random seed, with the probability statement taken before conditioning on that value; or
2. the proof should use ideal independent random variables (U_{\mathrm{plug-in}},U_{\mathrm{cert}},U_{\mathrm{audit}}), and the SHA-256 implementation should be described only as a reproducibility approximation to that model.

A fixed deterministic seed (123) is not itself random, and SHA-256-as-PRF is a computational/cryptographic idealization rather than literal statistical independence. The current text mostly acknowledges this in Section 11, but the appendix wording still reads as if the deterministic PRF streams themselves discharge the concentration assumptions.

The safest wording is:

> The mathematical theorem is stated for ideal independent random variables. The logged SHA-256 streams are used to reproduce the realized experiment and are interpreted as an implementation of the ideal randomness assumption, not as a proof of independence in the purely measure-theoretic model.

## Remaining material issue 6: the setup says the audit-MC mean is propagated into kl bisection

Line 89 now says:

[
\hat L_T^{(m_a)}(Q_\lambda)=K_\lambda/(n_2m_a)
]

is an exact rational and is "propagated into the certified bisection."

But the kl bisection for the PAC-Bayes certificate uses

[
\hat L_{S_1}^{(m)}(Q_\lambda),
]

not the audit mean (\hat L_T^{(m_a)}(Q_\lambda)). The audit mean is used for the audit intervals.

The intended point is right, but the sentence should say something like:

> The same exact-rational convention applies to the certificate-side mean (\hat L_{S_1}^{(m)}(Q_\lambda)=K_\lambda/(n_1m)), which is propagated into the certified kl bisection. The audit-side mean (\hat L_T^{(m_a)}(Q_\lambda)=K_\lambda/(n_2m_a)) is propagated into the audit interval calculation.

As written, it names the wrong empirical mean for the bisection step.

## Remaining material issue 7: the uploaded JSON artifact is still inconsistent with the TeX

The TeX now references `sisyphus_route_a_final_audit_v2.json` and says it logs the salt structure and realized cert-side draw transcripts.

The JSON file currently available in this session still has stale labels such as:

[
\texttt{audit_mc_half_width_maurer_pontil},
\qquad
\texttt{audit_interval_maurer_pontil},
\qquad
\texttt{certification_maurer_pontil_authoritative}.
]

It also has no `plugin` or `salt` fields that I could find. It does contain certificate empirical loss draws and audit shard seeds, but not the full three-stream domain-separation structure claimed in the appendix.

This may simply mean the updated artifact was not uploaded here. But as of the files I can inspect, the TeX and JSON artifact are not yet consistent.

## Remaining issue 8: the familywise-confidence remark should distinguish fixed and random families

Remark 17 says that for a target confidence level it suffices to choose budgets satisfying

[
\sum_{\lambda\in\Lambda}
(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda})
+
\alpha
\le
\Delta_{\mathrm{target}}.
]

That is correct for a fixed finite family. But the Section 11 witness uses a random selected family from (\Lambda_{80}), so the relevant accounting is

[
\sum_{\lambda\in\Lambda_{80}}\delta_{pb,\lambda}
+
D_{\mathrm{mc}}
+
\alpha
\le
\Delta_{\mathrm{target}},
]

with (D_{\mathrm{mc}}) bounding the selected-family MC/numerical budget.

The remark should explicitly say it is the fixed-family version, and then give the random-family/pool version separately.

## Smaller issues

The phrase "the resulting certificates (B_{\mathrm{cert}}) are measurable with respect to ((S_0,S_1,U_{\mathrm{plug-in}}))" is the most important small wording bug; it should include (U_{\mathrm{cert}}).

The phrase "standard SHA-256-as-PRF idealization" should be separated from theorem-level independence. It is fine for reproducibility, but not a purely mathematical substitute for independent sampling.

The TeX still has overfull boxes, including a large one around the displayed (\Lambda_{\mathrm{Img}}^{(5)}) family and another near the conclusion. This does not affect correctness.

The title still sounds broader than the theorem proves. The body now makes the Gibbs/sample-split/KL-zero scope much clearer, but "Tight PAC-Bayes Bounds for Deep Neural Networks" can still be read as a deterministic/full-data/deep-net PAC-Bayes claim. The theorem actually proves a narrower Gibbs, sample-split, rank-correlation witness.

## Bottom line

This revision is substantially stronger than the previous one. I would now characterize the mathematical core as **close to correct under its stated idealizations**, with the main certificate arithmetic and audit-Bernstein calculation checking out.

The remaining fixes I would require before calling it fully rigorous are:

1. fix Corollary 16's random-(\Lambda) proof to conclude with (D_{\mathrm{mc}}) or an expectation, not a random lower bound;
2. separate (E_{pb,\mathrm{pool}}) from (E_{\mathrm{cert,pool}});
3. correct the measurability claim for (B_{\mathrm{cert}}) to include (U_{\mathrm{cert}});
4. make the finite-precision Gaussian/rounding model explicit for all (\Lambda_{80}) entries;
5. phrase SHA-256 replay as implementation/reproducibility, not literal mathematical independence;
6. correct the setup sentence that sends the audit-MC mean into kl bisection;
7. update or replace the JSON artifact so its labels and stream provenance match the TeX.

After those changes, I would be comfortable saying the proof supports the precise claim:

> Under the explicit sample-split, Gibbs-predictor, prior-independence, ideal-randomness, finite-precision/rational-counting, and pre-specified-budget assumptions, the displayed five ImageNet configurations give non-vacuous PAC-Bayes-kl certificates and an audit-certified Kendall lower bound (\tau_a\ge 0.8), with both the 70% and fixed 95% global-confidence allocations arithmetically consistent.
