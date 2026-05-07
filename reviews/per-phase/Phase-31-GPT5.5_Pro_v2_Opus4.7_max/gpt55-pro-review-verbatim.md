# Phase 31 — ChatGPT 5.5 Pro Review (verbatim)

**Date**: 2026-04-24
**Reviewer**: ChatGPT 5.5 Pro
**Subject**: `Tight-PAC-Bayes/solveall-proof-post.tex` (post-Phase-30-polish state, commit `e95e103`)
**Context**: User fed the file again to GPT 5.5 Pro, in a fresh session, for a second independent review pass on top of Phase 30. The Phase 30 plan items (audit-MC certification subsection, per-witness table, manifest sidecar, pretrained-prior independence sentence, random-family corollary, τ₀ operationalization) had already been applied in commits `9c85a24` and `e95e103` (Phase 29 closure + Phase 30 polishes).

**Format**: GPT's text reproduced verbatim below. Adjudication artifacts (Opus 4.7 ultrathink + 4 parallel Opus 4.7 agents + final consensus) are saved as separate files in this directory.

---

I went through the TeX source and the rendered PDF. My overall assessment is:

The **abstract theorem chain**—the kl-inverse monotonicity lemmas, the sample-split PAC-Bayes certificate theorem, the fixed-family Kendall-audit theorem, and the fixed-family master theorem—is mostly sound **conditional on the stated assumptions** and on the imported PAC-Bayes-kl theorem.

The main problems are not in the elementary kl algebra. The main problems are in the **empirical/witness closure**, the **random-family-selection/probability accounting**, and the **scope of the claimed open-problem resolution**. In particular, the document does not, by itself, fully discharge the claimed ImageNet witness; it relies on external artifacts, unverified numerical certificates, and modeling assumptions about ImageNet/pretrained weights.

Below is a detailed review.

---

## 1. The core PAC-Bayes certificate theorem is basically correct, conditional on Theorem 5

The proof of Theorem 6, “Analytic certificate envelope,” is logically sound given the cited PAC-Bayes-kl inequality.

The key steps are correct:

\[
\kl(\hat L_{S_1}(Q)\|L_{\mathcal D}(Q))\le \varepsilon_{pb}(Q)
\]

implies

\[
L_{\mathcal D}(Q)
\le
\klinv(\hat L_{S_1}(Q),\varepsilon_{pb}(Q)),
\]

because if \(L_{\mathcal D}(Q)\ge \hat L_{S_1}(Q)\), then \(L_{\mathcal D}(Q)\) is feasible in the definition of the upper kl inverse, while if \(L_{\mathcal D}(Q)<\hat L_{S_1}(Q)\), the result is trivial since \(\klinv(p,\varepsilon)\ge p\).

The Monte Carlo step is also correct in form. Conditional on \((S_0,S_1)\), the quantities

\[
Z_j=\hat L_{S_1}(h_{\theta_j}),\qquad \theta_j\sim Q,
\]

are iid in \([0,1]\), so Hoeffding gives the stated event

\[
\left|\hat L_{S_1}^{(m)}(Q)-\hat L_{S_1}(Q)\right|\le \varepsilon_{mc}
\]

with probability at least \(1-\delta_{mc}\) when

\[
m\ge \frac{\ln(2/\delta_{mc})}{2\varepsilon_{mc}^2}.
\]

The use of

\[
p_{\rm cert}=\min\{1,\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}\}
\]

is also correct: on the MC event,

\[
\hat L_{S_1}(Q)\le \hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}
\]

and \(\hat L_{S_1}(Q)\le 1\), so indeed

\[
\hat L_{S_1}(Q)\le p_{\rm cert}.
\]

Then monotonicity of \(\klinv\) in \(p\) gives the advertised bound.

So Theorem 6 is fine as a conditional mathematical theorem.

---

## 2. The monotonicity and Pinsker lemmas are mostly sound

The proofs of the following are essentially correct:

\[
q\mapsto \kl(p\|q)
\]

is continuous and strictly increasing on \([p,1)\) for fixed \(p<1\);

\[
\klinv(p,\varepsilon)
\]

is well-defined;

\[
\klinv(p,\varepsilon)
\]

is nondecreasing in \(\varepsilon\);

\[
\klinv(p,\varepsilon)
\]

is nondecreasing in \(p\);

and

\[
\klinv(p,\varepsilon)\le p+\sqrt{\varepsilon/2}.
\]

The strict upper-tail Pinsker proof is also correct. The derivative computation

\[
\frac{d}{dq}\{\kl(p\|q)-2(q-p)^2\}
=
\frac{(q-p)(2q-1)^2}{q(1-q)}
\]

is correct for \(q\in(p,1)\).

There are only small presentation issues here:

One minor boundary-case cleanup: in the proof of monotonicity of \(\klinv\) in \(p\), the derivative argument for \(p\mapsto \kl(p\|q)\) should explicitly exclude the degenerate \(q=0\) case or handle it separately. This is not a real mathematical gap, because the degenerate case is trivial, but the proof would be cleaner if it did not invoke derivatives in a boundary case.

Another minor issue: the comparison theorem defines variants using

\[
\varepsilon_{\rm Ma}
=
\frac{\KL(Q\|P)+C_{\rm Ma}}{n_1}.
\]

Strictly, this requires \(\KL(Q\|P)<\infty\) if one wants a finite numerical bound. If \(\KL=\infty\), the displayed finite expressions are not meaningful. The theorem should explicitly say “for finite \(\KL(Q\|P)\)” or “whenever the displayed quantities are finite.” This is harmless for the witness, where \(\KL=0\).

---

## 3. The fixed-family Kendall audit theorem is sound

Theorem 17 is mathematically correct.

If a pair satisfies

\[
B_\lambda<B_{\lambda'}
\quad\text{and}\quad
u_\lambda<\ell_{\lambda'},
\]

then on the audit coverage event,

\[
L_{\mathcal D}(Q_\lambda)
\le u_\lambda
< \ell_{\lambda'}
\le L_{\mathcal D}(Q_{\lambda'}),
\]

so the pair is certainly concordant. Pessimizing all uncounted pairs as discordant gives

\[
\tau_a
\ge
\frac{C-(N-C)}{N}
=
\frac{2C}{N}-1.
\]

This part is fine.

The tie-breaking language is a bit awkward but acceptable. A cleaner version would define \(\tau_a\) using a deterministic total order from the start, and then state that the theorem’s counted pairs are a subset of the concordant pairs under that order.

---

## 4. The fixed-family master theorem is mostly fine

For a **fixed finite family** \(\Lambda\), Theorem 21 is essentially correct.

It combines:

\[
\Pr(E_{\rm cert,\lambda}^c\mid S_0)
\le
\delta_{pb,\lambda}
+
\delta_{mc,\lambda}
+
\delta_{num,\lambda}
\]

with

\[
\Pr(E_{\rm audit}^c\mid S_0,S_1,U)\le \alpha
\]

and uses a union bound plus tower property.

That is fine.

The master theorem is best read as:

> If the PAC-Bayes certificates are valid for every member of a fixed finite family, and if the audit intervals simultaneously cover the true Gibbs risks, then the family satisfies non-vacuity, polynomial-time computability, and the stated Kendall lower bound.

As a theorem, this is correct.

---

## 5. The random-family-selection corollary has a real probability-accounting problem

Corollary 22 is one of the more serious issues.

It says that if a random subfamily

\[
\Lambda\subseteq \Lambda_{\rm pool}
\]

is selected by a rule measurable with respect to \((S_0,S_1,U)\), then the conclusions hold with probability at least

\[
1
-
\sum_{\lambda\in\Lambda_{\rm pool}}\delta_{pb,\lambda}
-
\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})
-
\alpha.
\]

There are two problems.

First, the right-hand side is random if \(\Lambda\) is random. An unconditional probability lower bound cannot usually have a random quantity on the right unless the statement is carefully formulated conditionally. A clean statement would replace the selected-family sum by a deterministic upper bound, for example

\[
\sum_{\lambda\in\Lambda_{\rm pool}}(\delta_{mc,\lambda}+\delta_{num,\lambda}),
\]

or by a deterministic maximum over all possible selected subfamilies.

Second, and more importantly, the selection rule is allowed to depend on \(U\). But \(U\) is the certificate-computation randomness. If \(\Lambda\) is selected using the same Monte Carlo randomness whose concentration events are being certified, then one cannot generally pay Monte Carlo failure probability only over the selected family after selection. Selection can bias toward failed Monte Carlo events.

A safe version would require one of the following:

1. \(\Lambda\) is selected using only \((S_0,S_1)\), before certificate-side Monte Carlo randomness is generated; or

2. the Monte Carlo and numerical events are certified simultaneously over the whole pool \(\Lambda_{\rm pool}\); or

3. the selected family is chosen first, and then fresh independent certificate Monte Carlo randomness is generated only for the selected family.

As written, the corollary is too broad.

This matters because the empirical section says the displayed family is selected from an 80-configuration pool using plug-in certificate values. If those plug-in values were computed exactly from \(\hat L_{S_1}(Q)\), then selection depends only on \(S_1\), and the issue is less severe. But if they were Monte Carlo approximations, then selection depends on certificate-side randomness and needs stronger accounting.

---

## 6. The empirical witness is not self-contained in the uploaded proof

This is the largest practical gap.

The theorem-level ImageNet claim depends on numerical facts such as:

\[
B_{\rm cert}
=
0.622,\ 0.632,\ 0.675,\ 0.711,\ 0.778,
\]

and on audit intervals such as

\[
[0.1728,0.2057],
\qquad
[0.2068,0.2400].
\]

But the uploaded manuscript gives only rounded tables and refers to an external JSON artifact. The proof itself does not include enough raw data to verify the certificate.

For a rigorous self-contained witness, the document should include, at minimum, for each of the five configurations:

\[
\hat L_{S_1}^{(m)}(Q_\lambda),
\quad
m,
\quad
\varepsilon_{mc},
\quad
p_{\rm cert},
\quad
\KL_{ub},
\quad
\varepsilon_{pb}^{\rm cert},
\quad
B_{\rm ana},
\quad
B_{\rm cert},
\quad
\eta_{num},
\]

with enough precision to verify \(B_{\rm cert}<1\).

For the audit closure, it should include:

\[
\hat L_T^{(m_a)}(Q_\lambda),
\quad
m_a,
\quad
s_a^2(\lambda),
\quad
\varepsilon_{\rm audit,mc}^{\rm MP}(\lambda),
\quad
t_H,
\quad
I_\lambda
\]

with enough precision to verify every claimed separation.

This is especially important because the bottleneck separation is reported as only

\[
0.20682-0.20572
=
1.10\times 10^{-3}.
\]

That margin is positive, but it is small enough that rounded tables are not a proof. The proof needs unrounded interval endpoints or a certified pairwise separation table.

The text says such an artifact exists, but the uploaded proof does not contain it. So the empirical theorem-level witness is not fully discharged by the document alone.

---

## 7. The Maurer-Pontil audit bound is asserted, not proved with matching constants

The empirical section uses the half-width

\[
\varepsilon^{\rm MP}_{\rm audit,mc}(\lambda)
=
\sqrt{
\frac{2s_a^2(\lambda)\ln(3/\delta_{\rm audit,mc,\lambda})}{m_a(\lambda)}
}
+
\frac{3\ln(3/\delta_{\rm audit,mc,\lambda})}{m_a(\lambda)}.
\]

This may be a valid empirical-Bernstein-style bound, but the manuscript does not prove the exact form or quote a theorem with exactly these constants, exactly this variance convention, and exactly this two-sided failure probability.

Since the audit certification is a theorem-level step, the paper should either:

1. state and prove the exact empirical Bernstein inequality used; or

2. quote a precise theorem from Maurer-Pontil with matching constants and explain the conversion to the displayed two-sided half-width.

As written, Theorem 17 assumes valid audit intervals, and the empirical section asserts that the MP formula produces such intervals. That leaves a gap unless the exact external result and constants are nailed down.

---

## 8. The ImageNet independence model is an assumption, not proved

The theoretical setup requires:

\[
S_1\sim \mathcal D^{n_1},
\qquad
T\sim \mathcal D^{n_2},
\qquad
T\perp (S_0,S_1),
\]

and the prior must be independent of \(S_1\).

The empirical witness uses a seed-123 split of the ImageNet validation set into

\[
20{,}000/15{,}000/15{,}000
\]

and pretrained weights from the ImageNet training split.

This is mathematically valid only under an explicit probabilistic modeling assumption: the relevant ImageNet examples must be regarded as iid draws from a population distribution, and the pretrained weights must be measurable with respect to data independent of the validation split. The manuscript acknowledges this as a “standard ML-theory idealization,” but this is still an assumption, not a proven fact about the fixed benchmark files.

There is also a prior-independence issue. The setup says the prior is constructed from \(S_0\), but in the witness the prior is constructed from external pretrained weights and ignores \(S_0\). That is fine if the pretrained weights are treated as deterministic constants or as functions of an independent pretraining sample. But the formal setup should say this explicitly. The clean way to write it is:

Let \(R\) be the pretraining data and all pretraining randomness, independent of \((S_0,S_1,T)\). The prior \(P_\lambda\) is measurable with respect to \(R\). Condition on \(R\). Then \(P_\lambda\) is fixed and independent of \(S_1\) and \(T\).

Without this formalization, the empirical prior-independence claim is under-specified.

---

## 9. The pretrained-weight provenance is a hidden assumption

The proof assumes that every pretrained reference weight vector

\[
w_\lambda^{\rm ref}
\]

was trained on data disjoint from \((S_0,S_1,T)\), and in particular did not use the audit split.

For a rigorous certificate, this needs to be documented for each checkpoint. It is not enough to say “standard pretrained weights” unless the checkpoint provenance is fixed and auditable.

If a pretrained checkpoint used validation data, test data, distillation from a model trained on validation data, or any model-selection process involving the audit examples, prior independence would fail.

The proof can avoid this issue by explicitly treating the pretrained weights as deterministic constants chosen before \(S_1\) and \(T\) are sampled. But then the empirical interpretation must be that the weights are fixed external objects, not random outputs of a training sample from the same probability space. Either formalization is possible; the paper needs to choose one and state it carefully.

---

## 10. The confidence level of the final witness is only 70%

The final probability accounting gives:

\[
1-0.125-0.125-0.05
=
0.70.
\]

So the concrete displayed witness is certified only with confidence at least \(70\%\), i.e. \(\delta=0.30\).

That is not mathematically wrong, but it is weaker than what many readers expect from a PAC-Bayes certificate. The open problem statement says “with confidence \(1-\delta\).” If arbitrary \(\delta\) is allowed, then \(\delta=0.30\) is technically a confidence statement. But if the intended standard is, say, \(95\%\) confidence, this manuscript does not exhibit the recomputed \(95\%\)-confidence witness.

The paper says one may reallocate budgets to target a larger confidence level, but that is not enough. The certificate values and audit intervals change when the budgets change. To prove a \(95\%\)-confidence witness, the paper must recompute and display the \(95\%\)-budget values and verify that:

\[
B_{\rm cert}(\lambda)<1
\]

still holds for all five configurations, and that the audit Kendall lower bound still reaches the chosen threshold.

---

## 11. The result certifies Gibbs predictors, not deterministic neural networks

The paper is careful to state this caveat, but it is important.

The theorem certifies

\[
L_{\mathcal D}(Q)
=
\mathbb E_{\theta\sim Q}
\mathbb E_{(x,y)\sim \mathcal D}
[\ell(h_\theta(x),y)].
\]

It does not certify the deterministic risk of the pretrained network

\[
h_{w_\lambda^{\rm ref}}.
\]

For the witness,

\[
Q_\lambda
=
P_\lambda
=
\mathcal N(w_\lambda^{\rm ref},\sigma^2I).
\]

So the certified object is a stochastic Gaussian-perturbed Gibbs classifier. If the open problem is interpreted as asking for bounds on deterministic trained high-capacity models, this proof does not solve that stronger problem. The manuscript says this in the scope caveat, but the conclusion sometimes sounds stronger than the theorem actually proves.

A deterministic-transfer theorem would be needed to pass from the Gibbs risk to the reference deterministic network risk.

---

## 12. The \(Q=P\), \(\KL=0\) witness is mathematically valid but substantively narrow

In the formal witness,

\[
Q_\lambda=P_\lambda
\]

and therefore

\[
\KL(Q_\lambda\|P_\lambda)=0.
\]

This is a valid PAC-Bayes construction, assuming prior independence. But it means the PAC-Bayes complexity term does no architecture-dependent work. The ranking is essentially driven by the empirical/audit risks, plus a common kl-inversion offset.

The manuscript acknowledges this in Remark 24. Still, it is important: the “PAC-Bayes pipeline” here is not certifying a nontrivial posterior learned from \(S_1\), nor is it demonstrating a KL/risk tradeoff across architectures. It is certifying stochastic pretrained predictors under a sample-split evaluation regime.

That is not a formal error, but it narrows the interpretation of the claimed solution.

---

## 13. The family \(\Lambda_{80}\) is not fully specified in the proof

The certificate-side selection argument relies on a deterministic pre-data pool

\[
\Lambda_{80}
\]

and says that the displayed five configurations are selected from this pool by a deterministic \((S_0,S_1)\)-measurable rule.

For this to be rigorous, the paper should fully specify:

1. the 10 architectures;
2. the full grid of \(\sigma\) values;
3. the fine-tuning flags;
4. all tie-breaking rules;
5. the exact selection rule;
6. the plug-in values used to select the five configurations.

The current text gives the selected five and describes the rule, but it does not fully enumerate the 80 configurations or provide enough data to verify that the stated rule really returns the displayed family.

This is not a problem for the abstract theorem, but it is a problem for the explicit witness claim.

---

## 14. The selection rule needs deterministic tie-breaking

The family-selection protocol says “take the best plug-in representative per architecture family.” If two configurations tie, the rule is ambiguous.

For measurability and audit independence, the selection rule should include a deterministic tie-breaker fixed before seeing \(S_1\) or \(T\). For example:

lexicographic order by architecture key, then \(\sigma\), then fine-tuning flag.

The same issue appears in any ranking computation involving equal certificate values. The Kendall theorem handles ties abstractly, but the family-selection rule itself should also specify ties.

---

## 15. The audit sample is used correctly only if selection happens before audit inspection

The five-configuration family may be selected using \(S_1\); that is okay if PAC-Bayes coverage is union-bounded over the whole 80-configuration pool.

The five-configuration family must not be selected using \(T\). The paper says it is selected before audit computation, which is the right condition.

However, the four-configuration \(\Lambda_{\rm Img}^{(4)}\) is explicitly a post-hoc restriction after observing the audit intervals. The manuscript says this is only a corollary and not a separate pre-registered witness. That is the right caveat.

Still, the conclusion should be careful not to present the four-configuration \(\tau_a=1\) result as an independent solution of Criterion 3. The real theorem-level pre-audit witness is the five-configuration family with lower bound \(0.8\), not the post-hoc four-configuration perfect-order subset.

---

## 16. The finite-grid polynomial-time theorem is conditional and should not be oversold

The polynomial-time theorem is fine as an abstract statement:

\[
O\!\left(
T_{\rm KL}
+
m(T_{\rm samp}+T_{\rm fwd})
+
T_{\rm inv}
\right).
\]

But the empirical witness involves sampling from high-dimensional Gaussians and evaluating large neural networks. A truly rigorous bit-model certificate needs a precise model for:

1. how Gaussian samples are represented;
2. whether samples are exact real Gaussians or finite-precision pseudorandom draws;
3. how forward passes are computed;
4. how classification decisions are certified under floating-point arithmetic;
5. whether the mathematical \(Q\) equals the implemented sampling distribution.

The theorem assumes these issues away by defining \(T_{\rm samp}\), \(T_{\rm fwd}\), and certified interval arithmetic. That is acceptable for a theorem, but the empirical certificate should specify the exact computational model.

If the implementation uses ordinary GPU floating point, then the formal stochastic predictor is not literally the ideal Gaussian \(Q=\mathcal N(w,\sigma^2I)\). One can still make the proof rigorous by defining \(Q\) to be the actual finite-precision sampling distribution, but then the KL and sampling assumptions must be stated for that distribution.

---

## 17. The compact-continuous-\(\Lambda\) remark is underproved

The proof of Theorem 10 includes a remark extending finite grids to compact continuous \(\Lambda\). This is explicitly said to be omitted and not used, so it is not a fatal issue.

But the remark is not justified as written. Lipschitzness of

\[
\lambda\mapsto \klinv(p_{\rm cert}(\lambda),\varepsilon(\lambda))
\]

requires uniform control away from singular regimes. It is not enough to say \(p_{\rm cert}(\lambda)<1\) pointwise. One needs a uniform margin such as

\[
p_{\rm cert}(\lambda)\le 1-\rho
\]

and suitable control preventing the inverse from approaching problematic boundary behavior. The derivative of the inverse can become large near some boundaries.

Since the main results use only finite grids, this can simply remain a clearly labeled informal extension, or be removed.

---

## 18. The exact numerical kl-inversion certificate is not shown

The paper assumes a certified inversion routine returning

\[
B_{\rm ana}(Q)
\le
B_{\rm cert}(Q)
\le
B_{\rm ana}(Q)+\eta_{num}.
\]

This is fine as a theorem-level assumption.

But the empirical witness should include the actual numerical certificate: interval arithmetic logs, brackets, or enough values to independently verify the sandwich. The displayed values are rounded to three decimals, which is not enough to certify:

\[
B_{\rm cert}<1
\]

in a fully formal sense. Here the values are far below 1, so the practical concern is small, but the proof document still does not contain the numerical certification.

---

## 19. The proof does not actually prove the displayed \(B_{\rm cert}\) values

For example, the EfficientNet-B0 discussion says:

\[
\varepsilon_{mc}\approx 0.468,
\qquad
p_{\rm cert}\approx 0.693,
\qquad
B_{\rm ana}\approx 0.711.
\]

This is plausible. But the paper does not show the actual sampled value

\[
\hat L_{S_1}^{(m)}(Q)
\]

that produced \(p_{\rm cert}\), nor does it show the certified kl-inverse calculation.

So the theorem says, “If these values are the certified outputs, then the witness works.” It does not let a reader verify from the paper alone that those are indeed the certified outputs.

---

## 20. The audit exact-loss discussion may confuse readers

The section first presents exact audit intervals using the displayed audit-risk estimates and says \(C=9\). It later says exact audit is not practically available and the theorem-level conclusion is discharged by the Monte Carlo audit regime.

That is okay, but the exact-audit discussion should be explicitly labeled as illustrative. The theorem-level audit conclusion should rely only on the MP-padded intervals.

Otherwise a reader may mistakenly think the exact Gibbs audit losses were computed.

---

## 21. The paper's interpretation of "predictive tightness" is defensible but weak

The open problem asks that bounds "strongly track true test risks," for example through high rank correlation. The paper formalizes this as a finite-family Kendall-\(\tau_a\) threshold.

That is a reasonable formalization, but it is not the only possible one. The achieved certified lower bound is

\[
\tau_a\ge 0.8
\]

on a family of only five configurations. That is mathematically nontrivial, but it is a modest finite-family statement. It does not show tightness in absolute magnitude:

\[
B_{\rm cert}-L_{\mathcal D}
\]

is still large, and the paper acknowledges that the formal \(m=10\) certificates are much looser than plug-in values.

So the claim "predictive tightness" should consistently be phrased as "rank-correlation predictive tightness on this finite Gibbs family," not as absolute tightness of the PAC-Bayes bounds.

---

## 22. The open-problem conclusion is stronger than the theorem chain warrants

The theorem chain establishes a conditional statement:

Given the sample-split Gibbs setting, valid prior independence, valid certified numerical computations, valid audit intervals, and the displayed empirical witness data, the three formalized criteria are satisfied for a finite ImageNet-scale Gibbs family.

That is valuable, but it is narrower than the broad title and conclusion suggest.

In particular, it does not establish:

1. a full-data PAC-Bayes bound;
2. a deterministic-network risk bound;
3. a nontrivial learned posterior with finite nonzero KL;
4. arbitrary high-confidence empirical closure;
5. a self-contained independently checkable ImageNet certificate inside the paper;
6. predictive tightness beyond a small finite family under a chosen Kendall threshold.

The manuscript does disclose some of these limitations, but the final "SOLVED"-style framing should be softened unless those stronger points are added.

---

## 23. Summary of what I would change before considering the proof rigorous

The most important fixes are:

1. **Fix Corollary 22.** Do not allow selection depending on certificate randomness \(U\) unless MC/numerical coverage is simultaneous over the whole pool, or unless fresh MC randomness is generated after selection.

2. **Make the empirical witness self-contained.** Include the raw certificate-side and audit-side numerical data with enough precision to verify every inequality.

3. **State the exact empirical Bernstein theorem used.** Match the constants in the MP half-width formula.

4. **Formalize the pretraining/prior independence model.** Either condition on deterministic pretrained weights or introduce an independent pretraining sample \(R\).

5. **Specify the full \(\Lambda_{80}\) pool and deterministic tie-breaking.**

6. **Recompute for the intended global confidence level.** If the target is \(95\%\), display the \(95\%\)-budget certificate values and audit intervals.

7. **Keep the scope narrow in the conclusion.** The result is for sample-split Gibbs predictors, not deterministic trained networks.

---

## Bottom line

I do **not** see a fatal flaw in the core fixed-family PAC-Bayes/Kendall theorem chain.

I do see several serious issues with the claim that the paper, as uploaded, fully and rigorously discharges the empirical ImageNet witness and hence resolves the open problem in the broad sense. The proof is best described as a strong conditional framework plus a claimed computational witness, but the computational witness is not self-contained and depends on assumptions/artifacts that are not fully proved inside the document.
