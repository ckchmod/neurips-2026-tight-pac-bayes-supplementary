Here is my careful assessment.

## Bottom line

The **local analytic core** is mostly okay: the monotonicity lemmas, the fixed-$Q$ certificate theorem, the Pinsker comparison, and the combinatorial Kendall-$\tau$ bound all look basically correct, modulo some minor boundary/exposition fixes.

But there are **several serious issues** with the **headline claim**, the **master theorem as applied to the experiments**, and the **empirical “certificate” claims**.

In particular, I do **not** think the document, as written, rigorously establishes the advertised conclusion
> “we resolved the open problem”

for the reasons below.

---

## Most important issues

| Issue | Severity | Why it matters |
|---|---:|---|
| The master theorem does **not literally cover the experiments** | **Major** | The theorem assumes one common prior $P$ and one common parameter space $\Theta \subset \mathbb R^d$, but the experiments vary both architecture and $\sigma$, hence vary both $d$ and the prior |
| The sample-splitting setup makes **direct Hoeffding bounds** available for all posteriors in the framework | **Major** | This directly contradicts the paper’s claim that direct concentration is unavailable in the $KL>0$ regime |
| The reported $80/80$ or $90/90$ non-vacuous “certificates” are **not formal certificates of Theorem 5** | **Major** | The experiments set $\varepsilon_{mc}=0$ and $\eta_{num}=0$ with finite $m$ and finite-precision numerics; these are plug-in approximations, not certified bounds |
| Criterion 3 (“predictive tightness”) is **not proved at the claimed strength** | **Major** | The theoretical Kendall-$\tau$ bound is admitted vacuous at observed scales, and the empirical overall $\tau=0.450$ is not “ranking agrees with true risk ranking” |
| The confidence accounting across many configurations is **not rigorous as presented** | **Major** | With $M=80$ and $\delta=0.05$ per configuration, the theorem’s simultaneous bound $1-M\delta$ is vacuous |
| “Certified polynomial-time computation” is only partially certified | **Medium / Major** | Only the scalar $kl^{-1}$ inversion tolerance is tracked; floating-point errors in forward passes and KL computation are not |

---

<details>
<summary><strong>1. The master theorem does not literally cover the experiments</strong></summary>

### What the theorem assumes

Theorem 14 assumes:

- one common parameter space $\Theta \subset \mathbb R^d$,
- one common prior $P$ on $\Theta$,
- a family of posteriors $\{Q_\lambda\}_{\lambda \in \Lambda}$ on that same $\Theta$.

### What the experiments actually do

The experiments vary:

- **architecture**, so the parameter dimension $d$ changes from $3.5$M to $304.3$M,
- **noise scale** $\sigma$, so the prior changes from
  $$
  P_\lambda = \mathcal N(w_{\text{early}}^{(\lambda)}, \sigma_\lambda^2 I_{d_\lambda})
  $$
  to different covariances for different $\lambda$.

So the experiment is really using a family
$$
\{(\Theta_\lambda, P_\lambda, Q_\lambda)\}_{\lambda \in \Lambda},
$$
not one fixed $(\Theta, P)$.

### Why this matters

As written, Theorem 14 does **not** cover a grid spanning multiple architectures and multiple priors.

That is fixable, but it needs to be stated correctly. Two standard fixes are:

#### Fix A: prior/posterior family formulation
State the theorem for a finite family
$$
\{(\Theta_\lambda, P_\lambda, Q_\lambda)\}_{\lambda \in \Lambda}
$$
with each $P_\lambda$ independent of $S_1$.

Then Theorem 5 can be applied separately to each $\lambda$, followed by a union bound.

#### Fix B: disjoint-union / mixture prior
Define a single space
$$
\Theta^\sharp := \bigsqcup_{\lambda \in \Lambda} \Theta_\lambda
$$
and a mixture prior
$$
P^\sharp := \sum_{\lambda \in \Lambda} \pi_\lambda \, (\delta_\lambda \otimes P_\lambda).
$$
Then for the posterior supported on one component,
$$
Q_\lambda^\sharp := \delta_\lambda \otimes Q_\lambda,
$$
one gets
$$
KL(Q_\lambda^\sharp \| P^\sharp)
= KL(Q_\lambda \| P_\lambda) - \ln \pi_\lambda.
$$

So a **model-index penalty** appears.

The current paper does **not** include that penalty, because it is effectively running separate priors per configuration.

### Consequence

The theorem-experiment bridge is not rigorous as written.

Also, the “sharper probability allocation” remark that the PAC-Bayes event is shared across all $\lambda$ only works under a **common prior**. It does **not** automatically hold for the experimental setup with varying priors.

</details>

---

<details>
<summary><strong>2. The sample-splitting setup makes direct Hoeffding bounds available for all posteriors in the framework</strong></summary>

This is, in my view, the single biggest conceptual issue.

### What the paper assumes

The setup explicitly says the prior and posterior are constructed from $S_0$, and $S_1$ is an independent evaluation sample.

So conditional on $S_0$, each $Q_\lambda$ is fixed and independent of $S_1$.

### Then a direct holdout bound is available

Define
$$
g_Q(x,y) := \mathbb E_{\theta \sim Q}[\ell(h_\theta(x),y)] \in [0,1].
$$
Then
$$
L_D(Q) = \mathbb E_{(x,y)\sim D}[g_Q(x,y)],
\qquad
\hat L_{S_1}(Q) = \frac{1}{n_1}\sum_{i=1}^{n_1} g_Q(x_i,y_i).
$$

Conditional on $S_0$, the random variables $g_Q(x_i,y_i)$ are iid and bounded in $[0,1]$. Therefore Hoeffding gives
$$
\Pr\!\left(
L_D(Q) \le \hat L_{S_1}(Q) + \sqrt{\frac{\ln(1/\delta)}{2n_1}}
\;\middle|\; S_0
\right)
\ge 1-\delta.
$$

For a finite grid $\Lambda$ with $|\Lambda|=M$, one immediately gets
$$
\Pr\!\left(
\forall \lambda \in \Lambda:\;
L_D(Q_\lambda)
\le
\hat L_{S_1}(Q_\lambda)
+
\sqrt{\frac{\ln(M/\delta)}{2n_1}}
\;\middle|\; S_0
\right)
\ge 1-\delta
$$
by union bound.

If the Gibbs empirical risk is approximated by Monte Carlo, just add $\varepsilon_{mc}$.

### Why this is a problem for the paper’s claims

The short proof says, in effect, that direct concentration is only comparable in the $KL=0$ regime, and unavailable in the fine-tuned $KL>0$ regime.

That is **false under the paper’s own setup**.

Because $Q_\lambda$ is built from $S_0$ only, **direct concentration is available for all $\lambda$, including all fine-tuned $KL>0$ posteriors**.

### Implication

The sample split makes the problem much easier and largely turns it into ordinary holdout validation of a fixed stochastic predictor.

So the paper does not show that PAC-Bayes is doing something essential here. It shows that one may apply a PAC-Bayes inequality in a setting where a simpler holdout bound already works.

That is not a flaw in the local mathematics, but it is a serious flaw in the interpretation and the “open problem solved” claim.

</details>

---

<details>
<summary><strong>3. The reported non-vacuous “certificates” are not formal certificates of Theorem 5</strong></summary>

This is a major rigor issue.

### What the theorem requires

Theorem 5 gives a formal certificate only if one tracks:

- $\varepsilon_{mc} > 0$ from finite-$m$ Monte Carlo concentration,
- $\eta_{num} > 0$ from numerical inversion tolerance,
- and (for full certification) the relevant probability allocation.

### What the experiments do

The experiments explicitly say they set
$$
\varepsilon_{mc} = 0, \qquad \eta_{num} = 0,
$$
and treat Monte Carlo and numerical error as negligible.

That means the reported bounds are **plug-in approximations**, not formal theorem-level certificates.

The paper does partially acknowledge this, but then continues to speak of “$80/80$ non-vacuous certificates” or “$90/90$ non-vacuous certificates.” That wording is too strong.

### Concrete numerical problem

For ImageNet they use $m=10$ weight samples.

If $\delta_{mc}=0.025$, then Hoeffding gives
$$
\varepsilon_{mc}
=
\sqrt{\frac{\ln(2/\delta_{mc})}{2m}}
=
\sqrt{\frac{\ln 80}{20}}
\approx 0.468.
$$

So any configuration with
$$
\hat L^{(m)}_{S_1}(Q) > 1 - 0.468 = 0.532
$$
has
$$
p_{cert} = \min\{1,\hat L^{(m)}_{S_1}(Q)+\varepsilon_{mc}\} = 1,
$$
and hence
$$
B_{cert}(Q) = kl^{-1}_+(1,\varepsilon_{pb}^{cert}) + \eta_{num} = 1+\eta_{num},
$$
which is vacuous.

So with $m=10$, many of the fine-tuned / near-vacuous ImageNet configurations cannot possibly remain formally non-vacuous under Theorem 5.

This by itself shows that the reported $80/80$ non-vacuity is **not** a theorem-level result under the stated experimental settings.

### It gets worse for simultaneous guarantees

If you want a simultaneous Monte Carlo guarantee over $M=80$ configurations with total budget $\delta_{mc}=0.025$, then per configuration you need roughly $\delta_{mc}/80$, giving
$$
\varepsilon_{mc}
=
\sqrt{\frac{\ln(2M/\delta_{mc})}{2m}}
=
\sqrt{\frac{\ln 6400}{20}}
\approx 0.662
\quad\text{for } m=10.
$$

Then any configuration with empirical Gibbs loss above about $0.338$ becomes formally vacuous after the MC correction.

So the simultaneous, rigorous version is much farther from the reported plug-in numbers than the paper suggests.

### Another issue: $\eta_{num}=0$ is not literally implementable by bisection

A bisection routine cannot terminate with exact $\eta_{num}=0$ in finite time unless there is some special closed form or exact arithmetic oracle. So “we set $\eta_{num}=0$” is not literally a certified computational statement.

It is just a plug-in numerical approximation.

### Conclusion

The experiments may provide useful numerical evidence, but they do **not** establish the formal theorem-level claim “$80/80$” or “$90/90$ certified non-vacuous bounds.”

At most, they show:

- many **plug-in approximations** are non-vacuous,
- and the paper gives **one** explicit formal witness with tracked tolerances.

That is much weaker than the headline claim.

</details>

---

<details>
<summary><strong>4. Criterion 3 (“predictive tightness”) is not proved at the advertised strength</strong></summary>

This is another major issue.

### The theorem-level result is too weak

Theorem 12 says roughly:

- if the unknown true-risk separation $\delta_L$ is large enough compared to the unknown maximum certificate gap $gap_{max}$,
- then Kendall $\tau_a$ is bounded below.

This is mathematically fine, but it is **not operational**:

- $\delta_L$ is unknown,
- $gap_{max}$ depends on the unknown true risks $L_D(Q_\lambda)$,
- so the theorem does not give a usable predictive-tightness certificate from observable quantities.

### The long version itself admits the theoretical bound is vacuous

The longer paper explicitly says the theoretical $\tau$ lower bound is **vacuous at observed scales**.

Once the paper itself concedes that, it cannot honestly claim that criterion 3 is theoretically discharged at ImageNet scale.

### The empirical results are not strong enough either

The reported overall ImageNet Kendall correlation is
$$
\tau = 0.450.
$$
That corresponds to a substantial number of discordant pairs.

In the long version, Table 3 gives:

- all 80 configs: about $27.3\%$ discordant,
- fine-tuned only: $\tau_b \approx 0.097$.

That fine-tuned-only number is especially important: the nontrivial $KL>0$ regime is **exactly** where predictive tightness is poor.

So the paper’s own experiments show that the certificate ranking is **not** strongly aligned with true-risk ranking in the regime where PAC-Bayes is supposed to matter.

### Also, “true risk” is only estimated

The experiments do not observe $L_D(Q)$; they estimate it on a held-out finite test split.

So the reported:

- “gap of $1.3\%$,”
- overall Kendall $\tau$,
- and ranking claims

are all based on **test-set estimates**, not population truth, and no confidence intervals are given for those quantities.

### Conclusion

Criterion 3 is not established in the advertised sense.

A more honest statement would be something like:

> The paper proves a weak, worst-case Kendall-$\tau$ lower bound in terms of unknown quantities, and empirically observes moderate rank correlation overall and strong rank correlation only in the trivial $KL=0$ subset.

That is very different from “the bound ranking agrees with true risk ranking.”

</details>

---

<details>
<summary><strong>5. The confidence accounting across many configurations is not rigorous as presented</strong></summary>

### The theorem’s simultaneous guarantee

Theorem 14 gives a simultaneous guarantee of roughly
$$
1 - M\delta
$$
when applying Theorem 5 separately with per-configuration confidence $1-\delta$.

### But the experiments use $\delta=0.05$

For ImageNet, $M=80$. If $\delta=0.05$ is per configuration, then
$$
1 - M\delta = 1 - 80\cdot 0.05 = -3,
$$
which is vacuous.

So the empirical statement “all 80 configurations are certified at confidence $0.05$” does **not** follow from Theorem 14 as stated.

### The paper’s “sharper probability allocation” does not rescue the experiments

Remark 15 says one can sharpen the simultaneous probability by paying the PAC-Bayes failure budget once.

That only works if:

1. the PAC-Bayes event is genuinely shared, which requires a **common prior**, and
2. the MC/numerical budgets are reallocated appropriately across configurations.

But the experiments vary the prior across $\sigma$ and architecture, and also use plug-in $\varepsilon_{mc}=0$.

So the sharpened remark does **not** match the empirical setup as presented.

### Consequence

The confidence story for the global “$80/80$” or “$90/90$” claim is not rigorous.

The paper should either:

- state those are **per-configuration plug-in observations**, or
- redo the experiments with proper global confidence budgeting.

</details>

---

<details>
<summary><strong>6. “Certified polynomial-time computation” is only partially certified</strong></summary>

Theorem 7 is fine as an **idealized exact-arithmetic complexity statement**:

- compute $KL^{ub}$,
- compute a Monte Carlo estimate,
- invert the scalar $kl$ inequality by bisection.

That is polynomial-time under the stated assumptions.

But the experimental claim is stronger: it suggests **certified practical computation**.

That is not established.

### What is tracked
Only the scalar inversion tolerance $\eta_{num}$ is tracked in the theorem.

### What is not tracked
The experiments do **not** certify:

- floating-point error in forward passes,
- floating-point error in KL computation,
- possible misclassification flips from numerical rounding,
- error in evaluating $kl(p\|q)$ inside bisection itself.

So the end-to-end computation is not numerically certified in the strong sense suggested by the wording.

This is not fatal to the abstract complexity theorem, but it **is** a problem for the empirical “certified computation” narrative.

</details>

---

## Theorem-by-theorem comments

<details>
<summary><strong>Local mathematical checks</strong></summary>

### Theorems 1–3: monotonicity of $kl$ and $kl^{-1}_+$
These look correct.

Minor comments:

- In Theorem 3, the strictness statement is weaker than it could be. Even when $\varepsilon=0$, one has
  $$
  kl^{-1}_+(p,0)=p,
  $$
  so if $p<p'$ then strict inequality still holds. Not an error; just not maximally sharp.

---

### Theorem 4: PAC-Bayes-$kl$
Assuming Maurer’s cited result is exactly this version, I do not see a local issue.

---

### Theorem 5: certified bound
The argument is basically correct.

One small rigor point: in Step 1, from
$$
kl(\hat L_{S_1}(Q)\|L_D(Q)) \le \varepsilon_{pb}(Q),
$$
the bound
$$
L_D(Q)\le kl^{-1}_+\!\big(\hat L_{S_1}(Q),\varepsilon_{pb}(Q)\big)
$$
needs a tiny case split:

- if $L_D(Q)\ge \hat L_{S_1}(Q)$, use the definition of $kl^{-1}_+$,
- if $L_D(Q)<\hat L_{S_1}(Q)$, then trivially
  $$
  L_D(Q) < \hat L_{S_1}(Q) \le kl^{-1}_+\!\big(\hat L_{S_1}(Q),\varepsilon_{pb}(Q)\big).
  $$

The step is true; it is just slightly under-explained.

---

### Lemma 8: Pinsker
The proof on the interior is fine.

Minor rigor issue: “extension to boundaries by continuity” is a bit sloppy because $kl(p\|q)$ becomes $+\infty$ at corners like $(p,q)=(1,0)$ or $(0,1)$, so not literally continuous on the closed square. Better to handle boundary cases directly.

Again, not fatal.

---

### Theorem 10: comparison theorem
The main inequality looks correct.

Minor issue: the strictness discussion explicitly handles $p\in(0,1)$ and $p=1$, but not $p=0$. The theorem is still true; the proof just does not explicitly close that boundary case.

Also, the theorem title includes “non-vacuity,” but the theorem itself does **not** prove non-vacuity; it only proves an analytic comparison and then appeals to experiments for the witness.

---

### Theorem 12: Kendall-$\tau$ lower bound
The combinatorial argument looks correct.

Minor comments:

- The theorem is about $\tau_a$, but the empirical section often reports $\tau_b$ or unlabeled $\tau$. That should be kept consistent.
- If certificate ties occur, the definition of “concordant/discordant” should be stated carefully. The lower bound remains safe if tied pairs are treated as not concordant and not discordant, but the convention should be explicit.

---

### Theorem 13: direct monotonicity
This looks correct under the stated assumptions, including the added condition
$$
\hat L^{(m)}_{S_1}(Q_{\lambda'})+\varepsilon_{mc}<1
$$
that keeps the clamp inactive.

---

### Theorem 14: master theorem
The assembly is fine **if** the assumptions hold.

But the theorem has two important issues:

1. It does not literally match the experiments because it assumes a common $\Theta$ and common prior $P$.
2. In the short version, the runtime polynomial list drops the dependence on $\log(1/\eta_{num})$ that Theorem 7 included.

</details>

---

## Additional scope issue: the theorem bounds Gibbs risk, not deterministic network risk

This is not a logical flaw, but it is important.

The whole paper bounds
$$
L_D(Q),
$$
the risk of the **Gibbs predictor** that samples weights from the posterior.

That is **not** the same as the risk of the deterministic network at $w_{\text{final}}$.

The empirical tables mix deterministic error and Gibbs quantities, which can be informative, but the actual certificate is only for the stochastic Gibbs model.

So if the intended open problem was about deterministic deep networks in the usual deployment sense, this paper does not directly solve that problem.

---

## Internal consistency issue in the long version

In the longer version there are a couple of internal tensions worth flagging:

- It explicitly says the theoretical Kendall-$\tau$ bound is **vacuous at observed scales**.
- It reports fine-tuned-only rank correlation near
  $$
  \tau_b \approx 0.097,
  $$
  which is not strong predictive tightness.
- Yet the abstract and conclusion still say all three criteria are resolved.

That is not mathematically consistent as a high-level claim.

There is also at least one numerical/counting inconsistency in the methodology/history narrative (the “48 additional configurations … yielding 90/90 total” line), though that is more of a document-quality issue than a proof issue.

---

## What I think remains valid after all these criticisms

I want to be fair: I do think the following core statements are basically right.

1. **For a fixed prior-posterior pair** with prior independent of $S_1$, the PAC-Bayes-$kl$ bound plus a Monte Carlo correction plus scalar bisection does give a valid upper bound.
2. That bound is **polynomial-time computable** under the stated idealized assumptions.
3. The $kl$-inverse bound is indeed **tighter than** the Pinsker square-root relaxation, and Maurer’s constant is tighter than McAllester’s.
4. There is a correct worst-case Kendall-$\tau$ lower bound in terms of unknown gap quantities.

So the **local theorem package** is mostly fine.

What fails is the much stronger claim that this package, together with the experiments as run, **rigorously solves the advertised open problem**.

---

## What would need to be fixed

If this were being revised, I would recommend at least:

1. **Restate the master theorem** for a family $\{(\Theta_\lambda,P_\lambda,Q_\lambda)\}$, or explicitly use a disjoint-union/mixture-prior construction.
2. **Delete the claim** that direct concentration is unavailable for the fine-tuned $KL>0$ regime under this sample-split setup.
3. **Stop calling the experimental plug-in bounds “certificates”** unless the Monte Carlo and numerical tolerances are actually tracked.
4. **Weaken criterion 3 claims** to what is actually shown:
   - a weak theorem in unknown quantities,
   - moderate empirical correlation overall,
   - strong correlation only in the trivial $KL=0$ subset.
5. **Fix the confidence accounting** for the multi-configuration claims.
6. If “certified computation” is meant literally, **track end-to-end numerical error**, not only scalar inversion tolerance.

---

## Final assessment

If I had to summarize in one sentence:

> The narrow mathematical lemmas are mostly sound, but the bridge from those lemmas to the headline “open problem solved” claim is not rigorous as written, and several of the empirical/theoretical interpretations are overstated.

If you want, I can next do one of two things:

1. rewrite the paper’s main theorem package into a **fully correct weaker version**, or  
2. go line-by-line through the short 12-page proof and mark **exactly which sentences I would change**.
