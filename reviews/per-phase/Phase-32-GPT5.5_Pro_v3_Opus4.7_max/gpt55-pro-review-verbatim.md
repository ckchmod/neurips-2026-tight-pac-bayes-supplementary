# GPT 5.5 Pro v3 Review — Verbatim

**Date**: 2026-04-25
**Reviewer**: GPT 5.5 Pro (third-pass review of `solveall-proof-post.tex` + Phase-29 JSON audit artifact)
**Context**: Sent both the short proof note (Phase-31 state, 26 pp, fully self-contained) and the Phase-29 audit closure JSON
**Phase**: 32 (review-then-adjudicate, following Phases 30/31 pattern)
**Model lineage**: First Phase 30 (GPT 5.5 Pro initial), then Phase 31 (GPT 5.5 Pro v2 review on bib/per-witness gaps), now Phase 32 (GPT 5.5 Pro v3 deeper review on the now-self-contained `.tex` + JSON together)

---

I reviewed both the TeX proof and the JSON audit artifact. My overall assessment is:

The **abstract PAC-Bayes/certificate theorem chain is mostly coherent** if its cited PAC-Bayes-kl theorem is accepted as an input. The main weak points are not in the elementary `klinv` algebra, but in the **empirical witness layer**, especially selection, independence, audit-MC certification, and the scope of what is actually certified.

I would not call the proof fully rigorous as written. I see several material issues that should be fixed or explicitly downgraded to assumptions.

## Checks that look sound

The arithmetic in the uploaded JSON is internally consistent with the manuscript's displayed certificate values.

For the five witnesses, using $n_1=15000$, $\delta_{pb}=0.0015625$, $\mathrm{KL}=0$, I get

$$
C(15000,0.0015625)=\ln(2\sqrt{15000}/0.0015625)\approx 11.9625,
$$

so

$$
\varepsilon_{pb}=C/n_1\approx 7.9750\times 10^{-4}.
$$

The manuscript's Monte Carlo half-width

$$
\varepsilon_{mc}
=
\sqrt{\frac{\ln(2/0.025)}{2\cdot 10}}
\approx 0.4680826
$$

matches the JSON. Recomputing the kl-inverse from the JSON's $p_{\mathrm{cert}}$ values gives the listed $B_{\mathrm{cert}}$ values to within $10^{-10}$. The audit intervals in the JSON also produce $9/10$ certified concordant pairs, matching the claimed Kendall lower bound $2(9)/10-1=0.8$.

So the displayed numerical table is not obviously arithmetically fabricated; the problems are mainly about whether the probabilistic and formal-certification assumptions really justify those numbers.

## Material issue 1: the setup uses a single parameter space, but the witness uses different architectures

The setup says

$$
\Theta\subseteq \mathbb R^d
$$

with a fixed $d$-dimensional parameter space. But the empirical witness combines ConvNeXt-Large, ViT-L/16, Swin-Tiny, EfficientNet-B0, and ResNet-18, whose parameter dimensions differ.

This is fixable, but it is currently not formalized. The clean fix is to define a common measurable hypothesis space such as

$$
\Theta
=
\bigsqcup_{\lambda\in\Lambda}
\{\lambda\}\times \mathbb R^{d_\lambda},
$$

with each prior/posterior supported on its own architecture component. Alternatively, state the PAC-Bayes theorem separately on each architecture-specific $\Theta_\lambda$, then union-bound the resulting events.

As written, the theorem package implicitly assumes all $(P_\lambda,Q_\lambda)$ live on one common $\Theta$, while the witness does not.

## Material issue 2: the random-family selection corollary is too strong as written

The corollary at lines 795–804 allows the displayed family $\Lambda$ to be selected by a rule measurable with respect to $(S_0,S_1,U)$, where $U$ includes certificate-computation randomness. It then charges only the Monte Carlo budgets of the selected configurations.

That is not valid in general.

If $U$ includes the same Monte Carlo draws used to estimate the selected certificates, then selection can bias the Monte Carlo error. For example, a selection rule could preferentially choose configurations whose Monte Carlo estimate happened to be too low. In that case, one cannot simply pay $\sum_{\lambda\in\Lambda}\delta_{mc,\lambda}$ after selection unless either:

1. Monte Carlo coverage is simultaneous over the whole pool;
2. the selection rule is independent of the Monte Carlo randomness used for the final certificate estimates;
3. fresh independent MC draws are used after selection; or
4. the selected family is measurable only with respect to $(S_0,S_1)$, using exact quantities.

The empirical protocol says the family is selected by a deterministic $(S_0,S_1)$-measurable "plug-in" rule, which would be fine if the plug-in values were exact. But for Gaussian Gibbs predictors on deep networks, exact $\hat L_{S_1}(Q)$ is not analytically available, and Appendix line 1219 explicitly says the displayed $B_{\mathrm{cert}}$ values depend on actual MC draws.

The proof needs to separate three things:

$$
U_{\mathrm{select}},\qquad U_{\mathrm{cert}},\qquad U_{\mathrm{audit}},
$$

and state which one the selection rule uses. If selection uses approximate plug-in MC, then either the whole 80-configuration pool needs simultaneous MC coverage, or final certificates need fresh independent draws after selection.

## Material issue 3: the Maurer–Pontil audit-MC formula is not the standard stated formula

Lines 995–1002 claim that the Maurer–Pontil empirical Bernstein half-width has the form

$$
\sqrt{\frac{2s_a^2\ln(3/\delta)}{m}}
+
\frac{3\ln(3/\delta)}{m}.
$$

But Maurer–Pontil's displayed Theorem 4 uses the form

$$
\sqrt{\frac{2V_n(Z)\ln(2/\delta)}{n}}
+
\frac{7\ln(2/\delta)}{3(n-1)}
$$

for bounded variables in $[0,1]$. Their paper defines $V_n$ as the Bessel-corrected sample variance, so the variance convention is compatible, but the constants and logarithms in the manuscript are different. ([McGill School of Computer Science][1])

This may be salvageable. Using the uploaded JSON variances, the manuscript's MP half-widths are actually larger than the standard two-sided MP radius I computed for all five witnesses. For example, the manuscript uses approximately

$$
0.01185,\ 0.00811,\ 0.00231,\ 0.00248,\ 0.01429,
$$

while the standard two-sided MP-style radii with $\ln(4/\delta)$ are approximately

$$
0.00965,\ 0.00661,\ 0.00188,\ 0.00203,\ 0.01174.
$$

So the audit conclusion likely survives. But the paper as written should not cite the displayed formula as "the Maurer–Pontil bound" unless it proves that variant or cites a source with exactly those constants. The most rigorous repair is to replace lines 995–1002 with the standard MP formula, recompute the table, and note that all pairwise separations still hold.

## Material issue 4: prior independence of public pretrained weights is assumed, not established

Lines 858–870 set

$$
P_\lambda=Q_\lambda=\mathcal N(w_\lambda^{\mathrm{ref}},\sigma^2I)
$$

using public pretrained weights, then argue that the prior is independent of $(S_1,T)$ because the ImageNet training split is disjoint from the validation split.

This is not automatically enough.

Disjointness of realized datasets does not by itself imply independence. Independence follows only under an additional superpopulation model in which the training and validation examples are independent draws. The manuscript gestures at this with "standard ML-theory idealization," but the theorem-level claim should state this as an explicit assumption.

There is also a practical concern: public pretrained checkpoints, architectures, preprocessing choices, and hyperparameters may have been influenced historically by ImageNet validation performance. If any of those choices used the same validation examples that are later split into $S_1$ and $T$, the PAC-Bayes prior-independence condition is compromised.

The fix is to state a sigma-field assumption: all architecture choices, checkpoints, preprocessing rules, and hyperparameter grids are measurable with respect to information independent of $(S_1,T)$. Without that, the empirical witness is not formally covered by Theorem 3.

## Material issue 5: the proof certifies Gibbs risk, not deterministic network risk

The theorem proves bounds for

$$
L_{\mathcal D}(Q)
=
\mathbb E_{\theta\sim Q}L_{\mathcal D}(h_\theta),
$$

i.e. the Gibbs predictor. It does not prove a bound for the deterministic pretrained network $h_{w_\lambda^{\mathrm{ref}}}$.

The conclusion acknowledges that a deterministic-transfer theorem is future work, which is good. But the title and several interpretive statements can easily be read as claiming certified bounds for standard deterministic deep networks. That stronger claim is not proved.

The empirical audit estimates are Gibbs MC means, not deterministic model risks. That is fine for the theorem as stated, but it should be made impossible to confuse this with deterministic ImageNet model certification.

## Material issue 6: the witness is a degenerate $\mathrm{KL}=0$ PAC-Bayes construction

The formal witness uses $Q_\lambda=P_\lambda$, no fine-tuning, and hence

$$
\mathrm{KL}(Q_\lambda\|P_\lambda)=0.
$$

This is mathematically valid, but it means the PAC-Bayes complexity term does no architecture-dependent work. The certificate ranking is essentially a monotone transform of the empirical Gibbs losses plus a common offset.

That does not break the stated finite-family theorem, but it weakens the claim that the construction resolves the intended "tight PAC-Bayes bounds for deep networks" problem in a substantive way. It is closer to a holdout-set concentration certificate for randomized pretrained models than to the usual PAC-Bayes story where a data-dependent posterior is balanced against a prior through a nontrivial KL term.

The manuscript partially acknowledges this in Remark 9, but the final conclusion still sounds stronger than the actual witness.

## Material issue 7: implementation-level "certification" is not fully formal

The proof requires certified computation of empirical losses, KL values, and kl-inverses. The kl-inverse arithmetic is handled conceptually, and $\mathrm{KL}=0$ is exact if $P=Q$ is represented exactly.

But the empirical losses come from deep-network forward passes in PyTorch/GPU arithmetic. Unless the model $h_\theta$ is defined as the floating-point program itself, ordinary GPU evaluation is not a formal real-arithmetic certificate. If the mathematical predictor is the real-valued neural network, then one would need certified forward evaluation or interval proof of every argmax/loss value.

This is not a problem for an empirical paper, but it is a rigor gap for the phrase "certified numerical output." The manuscript should either define the predictors as finite-precision programs or add a certified-forward-pass assumption.

## Smaller technical issues

The proof of strict monotonicity of $\klinv$ in $p$ has a minor boundary gap. In the strict case of Theorem 4, the proof says the derivative shows $r\mapsto \kl(r\|q^*)$ is strictly decreasing on $[0,q^*)$. The derivative argument only applies on $(0,q^*)$. This is easily fixed by treating $p=0$ separately or invoking continuity at $0$.

The comparison theorem should explicitly assume finite $\mathrm{KL}(Q\|P)$ or finite certified slack. If $\mathrm{KL}=\infty$, the displayed square-root and kl-inverse variants are not meaningful as finite certificates.

The random-family corollary gives a probability lower bound containing $\sum_{\lambda\in\Lambda}$, where $\Lambda$ is random. A probability lower bound should be deterministic, or stated conditionally. A clean version would use a worst-case bound, such as the full-pool MC budget, or assume $|\Lambda|=5$ with uniform budgets.

The exact-audit interval calculation before the MC-padded audit section should be explicitly labeled illustrative. The theorem-level audit conclusion uses the MC-padded MP intervals, not the no-padding intervals.

The global confidence level of the displayed witness is only $0.70$. That is not mathematically invalid, but the conclusion should say explicitly that the simultaneous theorem-level witness is at confidence $70\%$, unless the budgets are recomputed. A reader expecting a conventional $95\%$ statement could otherwise misunderstand the claim.

## Bottom line

The core abstract theorem chain is plausible after minor technical polishing. The empirical witness, however, is not fully rigorous as written. The main repairs I would require are:

1. formalize architecture-dependent parameter spaces;
2. fix the random-selection/Monte Carlo optional-selection issue;
3. replace or justify the audit empirical-Bernstein formula;
4. make prior-independence of pretrained weights a precise assumption;
5. clarify that the result certifies Gibbs predictors, not deterministic networks;
6. specify whether forward-pass computations are finite-precision programs or real-valued networks requiring certified arithmetic.

After those changes, the manuscript would support a narrower but coherent claim: a **sample-split, Gibbs-predictor, KL-zero, pretrained-model witness with audit-certified rank correlation at global confidence $0.70$**. It does not yet rigorously establish the stronger full-data/deterministic/deep-network PAC-Bayes claim that many readers will infer from the title.

[1]: https://www.cs.mcgill.ca/~colt2009/papers/012.pdf "Empirical Bernstein Bounds and Sample Variance Penalization"
