# GPT 5.5 Pro v7 review — verbatim

**Source:** Round 5, post-commit `529c22f` (Phase 32 round 4 / r4 closure of GPT 5.5 Pro v6).
**Files reviewed:** `solveall-proof-post(12).tex`, `simulation/figures/sisyphus_route_a_final_audit_v2.json`.
**Bottom line (reviewer):** *"close to coherent under the paper's explicit idealizations"*; central theorem chain works; remaining objections are polishing, statement hygiene, and artifact consistency rather than fatal flaws.

---

I reviewed `solveall-proof-post(12).tex`. This revision is a meaningful improvement over post(11). The central theorem chain is now close to coherent under the paper's explicit idealizations, and most of the previous mathematical objections have been addressed.

I would **not** say "zero issues," but the remaining problems are now mostly polishing, statement hygiene, and artifact consistency rather than fatal flaws in the main PAC-Bayes/audit argument.

## What is now fixed

The previous random-family problem is largely fixed. Corollary 16 now uses a deterministic dominator

$$D_{\mathrm{mc}}\ge \sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$$

almost surely, instead of presenting a random probability lower bound. The proof also correctly separates

$$E_{pb,\mathrm{pool}} := \bigcap_{\lambda\in\Lambda_{\mathrm{pool}}}E_{pb,\lambda}$$

from the full certificate-pool event. That fixes the earlier overloading problem.

The measurability issue is also fixed in the empirical section. Line 910 now correctly distinguishes the family indices,

$$\Lambda_{\mathrm{Img}}^{(5)} \in \sigma(S_0,S_1,U_{\mathrm{plug-in}}),$$

from the returned certificate values,

$$B_{\mathrm{cert}}(\lambda) \in \sigma(S_0,S_1,U_{\mathrm{plug-in}},U_{\mathrm{cert}}).$$

That is the right formulation.

The finite-precision Gaussian model is now much better. The text explicitly treats the formal PAC-Bayes distribution as a continuous Gaussian pushed forward through a deterministic rounding map, and uses data processing to justify

$$\KL(\mathrm{round}_*Q_\lambda \,\|\, \mathrm{round}_*P_\lambda) \le \KL(Q_\lambda\,\|\,P_\lambda).$$

For the selected no-fine-tuning witnesses, $Q_\lambda=P_\lambda$, so the implemented rounded distributions coincide and the KL is exactly zero. That resolves the earlier continuous-Gaussian versus finite-precision-program mismatch.

The certificate/audit rational-counting convention is fixed. The setup now correctly says the certificate-side mean is

$$\hat L_{S_1}^{(m)}(Q_\lambda) = K_\lambda^{\mathrm{cert}}/(n_1m),$$

and the audit-side mean is

$$\hat L_T^{(m_a)}(Q_\lambda) = K_\lambda^{\mathrm{audit}}/(n_2m_a).$$

That removes the false IEEE-754 exact-representability claim.

The pseudorandom-seed language is also much improved. The theorem is now stated for ideal independent random variables, with SHA-256 replay described as an implementation/reproducibility device rather than a measure-theoretic proof of independence. That is the right distinction.

The arithmetic still checks. For the 70% allocation,

$$C(15000,0.0015625)\approx 11.962518, \qquad C/n_1\approx 7.9750\times 10^{-4},$$

and

$$\varepsilon_{mc} = \sqrt{\frac{\ln(2/0.025)}{20}} \approx 0.468083.$$

Using the displayed $p_{\mathrm{cert}}$ values gives approximately

$$0.62234,\ 0.63246,\ 0.67477,\ 0.71119,\ 0.77837,$$

matching the table.

For the 95% allocation,

$$C(15000,6.25\times 10^{-5})\approx 15.18139, \qquad \varepsilon_{mc}\approx 0.616478,$$

and the recomputed endpoints are approximately

$$0.7704,\ 0.7803,\ 0.8218,\ 0.8573,\ 0.9224,$$

matching the displayed rounded values.

The audit bottleneck arithmetic also checks. With $\alpha_H=0.030$,

$$t_H=\sqrt{\frac{\ln(10/0.030)}{30000}}\approx 0.0139154.$$

Using the uploaded JSON variances and $\delta_{\mathrm{audit,mc}}=0.002$, I get

$$\varepsilon_{\mathrm{eB}}(\text{Swin})\approx 0.002638, \qquad \varepsilon_{\mathrm{eB}}(\text{EffB0})\approx 0.002837,$$

so

$$2t_H+\varepsilon_{\mathrm{eB}}(\text{Swin})+\varepsilon_{\mathrm{eB}}(\text{EffB0}) \approx 0.033306.$$

The raw audit-mean gap is

$$0.2234339727-0.1892788016 \approx 0.034155,$$

leaving margin about

$$8.49\times 10^{-4},$$

which matches the manuscript's $+0.85\times 10^{-3}$ claim.

The TeX compiles after two passes with no unresolved references. There are still overfull boxes and minor `hyperref` bookmark warnings, but no compilation failure.

## Remaining issue 1: Corollary 16's statement still uses $U$ ambiguously

The proof and empirical section now distinguish $U_{\mathrm{plug-in}}$ and $U_{\mathrm{cert}}$, but the statement of Corollary 16 still says the random subfamily is selected by a rule measurable with respect to

$$(S_0,S_1,U).$$

That is ambiguous because $U$ in the Master Theorem is the aggregate certificate-computation randomness, which later includes $U_{\mathrm{cert}}$. But $U_{\mathrm{cert}}$ is supposed to be generated **after** selection.

The statement should say:

$$\Lambda \text{ is selected by a rule measurable with respect to } \sigma(S_0,S_1,U_{\mathrm{plug-in}}),$$

and then the returned certificate values are computed using fresh independent $U_{\mathrm{cert}}$.

The proof already effectively does this at line 841, so this is mostly a statement-level cleanup.

## Remaining issue 2: Corollary 16 should explicitly restate the audit hypothesis

Corollary 16 invokes the conclusions of the Master Theorem for a random selected family, but its statement does not explicitly say that the audit-event hypothesis of Theorem 15 holds for the realized selected family. The proof uses that hypothesis at lines 831–833.

A clean version would add something like:

> Assume that, conditional on the selected family and on $(S_0,S_1,U_{\mathrm{plug-in}},U_{\mathrm{cert}})$, the audit intervals satisfy the hypothesis of Theorem 15 with failure budget $\alpha$, uniformly over realizations of the selection sigma-field.

For the empirical witness this is satisfied by the independent audit construction, but the corollary statement should say it.

## Remaining issue 3: $\delta_{num}$ is confused with $\eta_{num}$ in one place

Line 845 says:

$$\delta_{num,\lambda}\equiv 10^{-10}.$$

That is not consistent with the rest of the manuscript. The value $10^{-10}$ is the deterministic bisection tolerance

$$\eta_{num}=10^{-10},$$

not a numerical failure probability.

The manuscript elsewhere correctly says that for deterministic certified bisection,

$$\delta_{num}=0.$$

So line 845 should be changed to:

$$\delta_{num,\lambda}\equiv 0, \qquad \eta_{num,\lambda}\equiv 10^{-10},$$

and therefore

$$D_{\mathrm{mc}}=5(0.025)=0.125.$$

This does not materially affect the probability accounting, since the current erroneous addition is only $5\times 10^{-10}$, but it is conceptually wrong.

## Remaining issue 4: the artifact still does not match the TeX

The TeX now says the artifact logs the salt structure and stream separation for

$$U_{\mathrm{plug-in}},\qquad U_{\mathrm{cert}},\qquad U_{\mathrm{audit}}.$$

But the JSON file currently available in this session, `sisyphus_route_a_final_audit_v2.json`, still contains stale labels such as:

```text
"purpose": "Proof-correct Route-A Lambda^(5) audit closure with Maurer-Pontil Bernstein"
"concentration_tool_authoritative": "Maurer-Pontil empirical Bernstein (2009)"
"audit_mc_half_width_maurer_pontil"
"audit_interval_maurer_pontil"
"certification_maurer_pontil_authoritative"
```

I also do not see `salt`, `plugin`, `U_cert`, `U_audit`, or explicit per-stream domain-separation fields in the uploaded JSON.

So the TeX has been repaired, but the available artifact has not. This is not a mathematical flaw in the theorem chain, but it is a proof-audit consistency issue. If the artifact is part of the claimed certificate, the JSON should be regenerated or renamed fields should be added.

## Remaining issue 5: the selection rule is still not fully reproducible from the proof text alone

The paper says the selected five are obtained by taking the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per architecture family over $\Lambda_{80}$, then adding ResNet-18.

That is plausible, but for a self-contained audit trail, the manuscript should specify or log:

$$\mathcal A_{10}\to \{\text{Modern CNN},\text{Vision Transformer},\text{Swin},\text{Classic CNN}\}$$

as a fixed architecture-family map, and provide the relevant plug-in values or artifact entries showing that the rule actually yields ConvNeXt-Large, ViT-L/16, Swin-Tiny, and EfficientNet-B0.

Right now the text states the outcome "by inspection," but the proof document itself does not fully show the inspection. Since the family is now explicitly displayed and the proof is existential, this is not fatal, but it would strengthen reproducibility.

## Remaining issue 6: checkpoint independence remains an assumption, not established internally

The prior-independence assumption is now stated clearly enough. But line 954 still says the pretrained weights are trained exclusively on the ImageNet training split, with no validation-set leakage and no validation-trained distillation.

That may be true for the intended checkpoints, but it is an external factual claim not proved inside the manuscript. For theorem-level rigor, I would keep the softer formulation:

> Under Assumption 21, the public checkpoints, architectures, preprocessing rules, and hyperparameter grids are treated as measurable with respect to a sigma-field independent of $(S_1,T)$.

The current wording is acceptable if the companion artifact documents those checkpoint provenance claims, but the proof note itself should not make it sound as though disjoint train/validation indices alone establish everything about public checkpoint independence.

## Remaining issue 7: minor presentation/build issues remain

The TeX compiles, but there are still overfull boxes around the family displays, especially near lines 895, 1151, and 1266. There are also harmless `hyperref` warnings from math in the section title "Kendall $\tau$ Lower Bound."

These are not mathematical problems, but they remain presentation defects.

## Bottom line

This revision fixes the main mathematical defects I previously flagged. I now view the core result as essentially coherent under its explicit assumptions:

$$\text{sample split} + \text{Gibbs predictors} + \text{KL-zero no-fine-tune witnesses} + \text{pool PAC-Bayes coverage} + \text{fresh selected-family MC} + \text{independent audit intervals} \Rightarrow \text{non-vacuity and certified Kendall lower bound}.$$

The remaining issues I would fix before calling the document fully audit-clean are:

1. replace $U$ by $U_{\mathrm{plug-in}}$ in Corollary 16's selection statement;
2. explicitly restate the audit-event hypothesis in Corollary 16;
3. correct $\delta_{num}=10^{-10}$ to $\eta_{num}=10^{-10}$, with $\delta_{num}=0$;
4. update the JSON artifact to remove stale Maurer–Pontil labels and log the claimed stream/salt provenance;
5. make the architecture-family selection rule reproducible from the proof or artifact;
6. keep checkpoint independence framed as an assumption unless external provenance is supplied.

After those repairs, I would be comfortable saying the manuscript supports the precise theorem-level claim it now mostly states: a sample-split, KL-zero, finite-precision Gibbs PAC-Bayes ImageNet witness with non-vacuous returned certificates and an audit-certified Kendall lower bound $\tau_a\ge 0.8$, with the displayed 70% and fixed 95% global-confidence allocations arithmetically consistent.
