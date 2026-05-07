Here is a careful review.

## Overall assessment

The paper’s **abstract mathematical framework is close to salvageable**, and several pieces are basically correct, especially the monotonicity lemmas, the cited PAC-Bayes-kl step, and the deterministic Kendall-$\tau$ counting argument.

However, **as written, the proof is not fully rigorous**. There are:

- a few **outright errors**,
- several **statement/proof mismatches**,
- some **hidden assumptions** that are needed but not stated,
- and some **empirical/theorem-interface gaps** that matter for the claimed “explicit ImageNet witness.”

The biggest issues are in:

1. **Theorem 5**: one inequality in the proof is false as written.
2. **Theorem 12 / Theorem 14**: mismatch about what randomness certificate values may depend on.
3. **Theorem 13**: hidden assumptions about common confidence budgets / common $\eta_{num}$.
4. **Theorem 14(II)**: it claims polynomial-time computation of the analytic $B_{\mathrm{cert}}$, but Theorem 7 only computes the numerical certified output.
5. **Section 11.1**: the stated audit-padding threshold $0.0102$ is numerically wrong.
6. **The empirical witness section**: the paper does not actually spell out enough to verify that the theorem hypotheses are satisfied for the displayed ImageNet witnesses.

---

## Short list of the main issues

| Location | Issue | Severity |
|---|---|---|
| Theorem 5 proof | The line $\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}\le p_{\mathrm{cert}}$ is false when the $\min\{1,\cdot\}$ clamp is active | **Serious / concrete error** |
| Theorem 12 vs. Theorem 14 | Theorem 12 requires $B_\lambda$ measurable w.r.t. $(S_0,S_1)$, but Theorem 5 certificates depend on Monte Carlo randomness | **Serious statement mismatch** |
| Theorem 13 | Needs common $\delta_{pb}$ and common $\eta_{num}$, or stronger hypotheses stated directly on $\varepsilon_{pb}^{\mathrm{cert}}$ | **Serious hidden assumption** |
| Theorem 14(II) | Claims polynomial-time computation of $B_{\mathrm{cert}}$, but Theorem 7 computes $B_{\mathrm{cert}}^{num}$ | **Serious mismatch** |
| Theorem 7 | Missing assumption that one can sample from $Q$ in polynomial time; cost not counted | **Moderate / substantive** |
| Section 11.1 | Uniform added audit half-width $0.0102$ is wrong; the bottleneck pair gives $0.0037$ | **Serious numerical error** |
| Section 11.1 | The explicit witness does not specify how the prior is constructed from $S_0$ only, nor whether audit Gibbs losses are exact or MC-certified | **Serious rigor gap** |
| Remark 17 | Treats $L_{\mathcal D}$ as if directly observable; also uses $\hat L$ where formal certificate should use $\hat L^{(m)}$ | **Serious supplementary error** |

---

<details>
<summary><strong>Detailed theorem-by-theorem comments</strong></summary>

## 1. Setup / notation

Mostly fine.

A few small points:

- The paper distinguishes:
  - the **analytic envelope** $B_{\mathrm{cert}}$,
  - and the **computed numerical output** $B_{\mathrm{cert}}^{num}$.

  This distinction is important later, but the paper does **not keep it cleanly separated** in later theorem statements and in the empirical section.

- The setup says the prior is constructed from $S_0$ and independent of $S_1$.  
  This is essential. The abstract theory is fine under that assumption.  
  But the empirical witness section does **not actually spell out** how the displayed ImageNet priors satisfy this.

---

## 2. Theorems 1–3: monotonicity of $\kl$ and $\klinv$

These are basically okay.

### Theorem 1

This is fine.

A cleaner derivative computation is:

$$
\frac{\partial}{\partial q}\,\kl(p\|q)
=
-\frac{p}{q}+\frac{1-p}{1-q}
=
\frac{q-p}{q(1-q)} > 0
\quad \text{for } q>p.
$$

No substantive issue.

### Theorem 2

Also basically fine.

The existence/uniqueness argument for the maximizer is valid for $p<1$ and finite $\varepsilon$ because $q\mapsto \kl(p\|q)$ is continuous, strictly increasing on $[p,1)$, starts at $0$, and tends to $+\infty$ as $q\uparrow 1$.

### Theorem 3

This is also essentially correct.

Minor note: the theorem states strict monotonicity only when $\varepsilon>0$ and $p<p'$, but in fact strictness also holds at $\varepsilon=0$ since

$$
\klinv(p,0)=p < p' = \klinv(p',0)
\quad \text{if } p<p'.
$$

That is not an error, just a weaker-than-necessary statement.

---

## 3. Theorem 5: certificate correctness

This is the first place with a **real mathematical error**.

### The incorrect line

The proof says, on $E_{mc}$,

$$
\hat L_{S_1}(Q)
\le
\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}
\le
p_{\mathrm{cert}}.
$$

But by definition,

$$
p_{\mathrm{cert}}=\min\{1,\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}\}.
$$

So in general one has

$$
p_{\mathrm{cert}} \le \hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc},
$$

not the other way around.

A concrete counterexample:

- if $\hat L_{S_1}^{(m)}(Q)=0.9$ and $\varepsilon_{mc}=0.2$, then
- $\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}=1.1$,
- while $p_{\mathrm{cert}}=\min\{1,1.1\}=1$.

So the step $1.1 \le 1$ is false.

### How to fix it

The intended conclusion is still true, but it must be argued differently.

On $E_{mc}$,

$$
\hat L_{S_1}(Q)\le \hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}.
$$

Also always $\hat L_{S_1}(Q)\le 1$.

Therefore

$$
\hat L_{S_1}(Q)
\le
\min\{1,\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}\}
=
p_{\mathrm{cert}}.
$$

That is the correct argument.

### Analytic vs numerical certificate confusion

The theorem is stated for the analytic quantity

$$
B_{\mathrm{cert}}(Q)=\klinv(p_{\mathrm{cert}},\varepsilon_{pb}^{\mathrm{cert}}(Q))+\eta_{num}.
$$

If that is really the object of the theorem, then the event $E_{num}$ is mostly unnecessary except for the assumption $\KL(Q\|P)\le \KL_{ub}(Q)$ if that upper bound itself is random.

Why? Because the inequality

$$
\klinv(p_{\mathrm{cert}},\varepsilon_{pb}^{\mathrm{cert}}(Q))
\le
B_{\mathrm{cert}}(Q)
$$

holds **by definition**, not only on $E_{num}$.

So the proof mixes two different things:

- an **analytic envelope** theorem for $B_{\mathrm{cert}}$,
- and a **numerical correctness** theorem for $B_{\mathrm{cert}}^{num}$.

This is fixable, but the paper should choose one and state it cleanly.

### What is otherwise okay

The use of the PAC-Bayes-kl event uniform over all posteriors is fine.

The Monte Carlo Hoeffding step is also fine, even though $Q$ depends on $S_1$, because conditional on $(S_0,S_1)$ the samples $\theta_j\sim Q$ are i.i.d. from a fixed posterior.

---

## 4. Theorem 7: polynomial-time computability

The broad idea is fine, but the statement is **missing an important algorithmic assumption**.

### Missing assumption: efficient sampling from $Q$

Phase 2 says:

- draw $\theta_1,\dots,\theta_m\sim Q$,
- evaluate each sample on $S_1$.

But the theorem never assumes that one can sample from $Q$ in polynomial time.

That is a real omission. For an arbitrary posterior representation, polynomial-time evaluation of $\KL_{ub}(Q)$ does **not** imply polynomial-time exact i.i.d. sampling from $Q$.

So the theorem should explicitly assume something like:

- there is a polynomial-time sampling oracle for $Q$, or
- the posterior family is one from which exact/ certified sampling is polynomial-time.

### Exact vs numerical output mismatch

Theorem 7 computes a value $B_{\mathrm{cert}}^{num}(Q)$.

It does **not** compute the analytic quantity $B_{\mathrm{cert}}(Q)$ exactly.

That matters later in Theorem 14.

### Complexity statement is a bit too informal

A more precise familywise complexity would make explicit that with per-candidate budget $\delta_{mc}/M$,

$$
m = O\!\left(\frac{\log(M/\delta_{mc})}{\varepsilon_{mc}^2}\right).
$$

As written, that dependence is hidden inside $m$. That is not wrong if $m$ is understood as the chosen per-candidate sample size, but it is sloppy.

---

## 5. Lemma 8 and Lemma 9

These are fine.

---

## 6. Theorem 10: comparison theorem

This is mostly okay, but there is a **small rigor gap** in the strictness discussion.

The proof uses that for Bernoulli KL,

$$
\kl(p\|q) > 2(p-q)^2
\quad \text{for } p\neq q.
$$

That is true, but the paper does not really prove the strict version; it only proved the weak Pinsker inequality.

This is easy to repair by a short argument, for example using the integral remainder formula:

$$
\kl(p\|q)-2(p-q)^2
=
\int_q^p (p-t)\left(\frac{1}{t(1-t)}-4\right)\,dt,
$$

and the integrand is nonnegative and not identically zero on any nontrivial interval.

So this is a **minor gap**, not a fatal flaw.

A smaller presentational issue: the theorem title says “comparison theorem and non-vacuity,” but the theorem itself does **not** prove non-vacuity. Non-vacuity comes only later from the explicit witness family.

---

## 7. Theorem 12: audit-certified Kendall-$\tau$ lower bound

The deterministic counting argument itself is fine.

But there is an important **statement mismatch** with later use.

### The measurability assumption is too restrictive

The theorem assumes that each $B_\lambda$ is measurable with respect to $(S_0,S_1)$.

But the actual certificates from Theorem 5 depend on Monte Carlo randomness through $\hat L_{S_1}^{(m)}(Q)$, and possibly numerical randomness in more general implementations.

So in the intended application, $B_{\mathrm{cert}}(\lambda)$ is really measurable with respect to something like

$$
(S_0,S_1,\Xi_{\mathrm{cert}}),
$$

not just $(S_0,S_1)$.

### Why this matters

Theorem 14 later invokes Theorem 12 using the certificates from Theorem 5.  
As written, that invocation is **not justified**, because Theorem 12’s hypotheses are not met.

### How to fix it

The theorem should be stated more generally.

For example:

- let $\Xi$ denote all auxiliary randomness independent of $T$,
- assume $B_\lambda$ is measurable w.r.t. $(S_0,S_1,\Xi)$,
- assume $I_\lambda$ is measurable w.r.t. $(S_0,S_1,\Xi,T)$,
- and assume

$$
\Pr(E_{\mathrm{audit}} \mid S_0,S_1,\Xi)\ge 1-\alpha.
$$

Then the proof is unchanged.

### Same issue for audit Monte Carlo randomness

If the audit Gibbs losses are Monte Carlo approximated, then the intervals $I_\lambda$ also depend on additional randomness.  
The current statement of Theorem 12 does not allow that either.

So the theorem is too narrow for the applications later claimed.

---

## 8. Theorem 13: direct monotonicity

This theorem has a **hidden assumption problem**.

The proof uses

$$
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
=
\frac{\KL_{ub}(\lambda)+C(n_1,\delta_{pb})}{n_1}.
$$

So it assumes the same $\delta_{pb}$ for both $\lambda$ and $\lambda'$.

But in the Master Theorem and the empirical section, budgets may vary by configuration or prior group.

### Why the theorem as stated is not sufficient

The statement only assumes:

- same $\varepsilon_{mc}$,
- smaller Monte Carlo empirical loss,
- $\KL_{ub}(\lambda)\le \KL_{ub}(\lambda')$.

That is **not enough** if the PAC-Bayes budgets differ, because

$$
\frac{\KL_{ub}(\lambda)+C(n_1,\delta_{pb,\lambda})}{n_1}
$$

can be larger than

$$
\frac{\KL_{ub}(\lambda')+C(n_1,\delta_{pb,\lambda'})}{n_1}
$$

even when $\KL_{ub}(\lambda)\le \KL_{ub}(\lambda')$.

Likewise, the proof adds “the common term $\eta_{num}$,” so it also assumes the same $\eta_{num}$ for both configurations. That is not stated.

### How to fix it

Either:

- explicitly assume common $\delta_{pb}$ and common $\eta_{num}$,

or better:

- replace the hypothesis $\KL_{ub}(\lambda)\le \KL_{ub}(\lambda')$ by the **actual needed condition**
  $$
  \varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)\le \varepsilon_{pb}^{\mathrm{cert}}(Q_{\lambda'}),
  $$
- and assume the same $\eta_{num}$, or incorporate the two $\eta_{num}$ values explicitly.

As written, the theorem is not valid at the stated level of generality.

---

## 9. Theorem 14: master theorem

This is where several earlier mismatches get inherited.

### Part (II): exact-vs-numerical mismatch

Part (II) says:

> All certificate values $B_{\mathrm{cert}}(\lambda)$ are computable in polynomial time.

But Theorem 7 only computes the **numerical** value $B_{\mathrm{cert}}^{num}(\lambda)$.

It does **not** establish polynomial-time exact computation of the analytic envelope

$$
B_{\mathrm{cert}}(\lambda)
=
\klinv(\cdot,\cdot)+\eta_{num}.
$$

So part (II) is overstated.

The correct statement should be about $B_{\mathrm{cert}}^{num}(\lambda)$.

### Part (III): depends on the Theorem 12 mismatch

Part (III) applies Theorem 12 to $B_{\mathrm{cert}}(\lambda)$ coming from Theorem 5. But those are random through Monte Carlo certificate computation, while Theorem 12 as written only allows dependence on $(S_0,S_1)$.

So part (III) does **not formally follow** from the stated Theorem 12.

Again, this is fixable by broadening Theorem 12.

---

</details>

---

<details>
<summary><strong>Detailed comments on the empirical / witness section</strong></summary>

## 10. Section 11.1: the $0.0102$ padding threshold is wrong

This is a concrete arithmetic error.

The paper says that for the $5$-configuration family, the conclusion $C=9$ still holds whenever every added audit half-width is at most $0.0102$.

That cannot be right, because one of the counted separated pairs is:

- Swin-Tiny: $I_{\mathrm{Swin}}=[0.1757,0.2023]$
- EfficientNet-B0: $I_{\mathrm{EffB0}}=[0.2097,0.2363]$

The displayed gap is

$$
0.2097 - 0.2023 = 0.0074.
$$

If every interval is enlarged by at most $r$, then to keep this pair separated you need

$$
0.2023 + r < 0.2097 - r,
$$

i.e.

$$
2r < 0.0074,
\qquad \text{so} \qquad
r < 0.0037.
$$

So a **uniform** padding bound of $0.0102$ is far too large.  
The bottleneck pair is Swin-Tiny vs EfficientNet-B0, not ViT-L/16 vs Swin-Tiny.

So the correct displayed uniform threshold is at most about $0.0037$, not $0.0102$.

### Even the $0.0037$ should be handled carefully

Using only the rounded intervals printed in the paper, the strict inequality required by Theorem 12 would really call for

$$
r < 0.0037,
$$

not merely $r \le 0.0037$,

because equality gives touching endpoints, not strict separation.  
Possibly the unrounded internal numbers justify a slightly different threshold, but then the paper needs to show them.

---

## 11. The explicit witness family is under-specified

This is one of the biggest rigor problems.

The whole theorem-level claim depends on the displayed ImageNet configurations actually satisfying the hypotheses of the abstract theorems.

But the paper does **not** give enough detail to verify that.

### Missing item 1: how exactly is the prior constructed from $S_0$ only?

The theory requires:

$$
P_\lambda = P_\lambda(S_0),
\qquad
P_\lambda \perp S_1.
$$

The empirical section lists architectures and $\sigma=0.001$, “no fine-tuning,” but it does not actually say:

- how the prior center was trained,
- on what data it was trained,
- whether it used only $S_0$,
- whether any hyperparameter tuning leaked information from $S_1$.

This matters enormously.

If these are just standard off-the-shelf ImageNet models trained on the full training set, then the PAC-Bayes theorem does **not** apply.

So the paper must spell out the actual prior construction for the witness family.

### Missing item 2: are the audit Gibbs losses exact or Monte Carlo approximated?

The theorem-level claim uses audit intervals around the Gibbs audit losses.

But for deep-net Gibbs predictors, exact computation of $\hat L_T(Q_\lambda)$ is generally nontrivial or infeasible.

The paper says:

- if exact, use Hoeffding intervals,
- if Monte Carlo approximated, enlarge by certified half-widths.

But then the actual witness section presents intervals using the table’s “audit-risk estimates” **without saying which case this is**.

So at present, the theorem-level witness is incomplete:

- if the audit Gibbs losses were exact, the paper should explain how;
- if they were Monte Carlo approximated, the paper must give:
  - the audit Monte Carlo sample count,
  - the half-widths,
  - the failure budgets,
  - and the updated global confidence accounting.

None of that is shown.

### Missing item 3: familywise confidence accounting omits audit-MC failure if audit loss is approximated

The global confidence calculation in Section 11.1 is

$$
1 - \sum_{\lambda}(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}) - \alpha = 0.70.
$$

That is fine **only if** the audit intervals are already simultaneous at level $1-\alpha$ without extra randomness.

If the audit Gibbs losses were Monte Carlo approximated, then there should be additional audit Monte Carlo failure terms somewhere in the budget.

So either:

- the audit losses were exact, and the paper should say so clearly,
- or the stated $0.70$ confidence accounting is incomplete.

### Missing item 4: exact witness values are not reconstructible from the paper

Because the formal certificates use Monte Carlo with $m=10$, the values depend on realized random draws.

But the paper does not give:

- the realized $\hat L_{S_1}^{(m)}(Q_\lambda)$,
- the random seed,
- full-precision values,
- or an auditable certificate log.

So the final “explicit witness” claim is not really self-contained.

---

## 12. Possible family-selection issue

This one depends on how the family was chosen, so I’ll phrase it conditionally.

The theorem-level witness family $\Lambda_{\mathrm{Img}}^{(5)}$ appears in a paper that also reports a much larger sweep.

If the $5$-model witness family was chosen **after** looking at the larger sweep using the same audit data, then the Bonferroni factor $M=5$ is not enough. One would need either:

- pre-specification of the witness family, or
- simultaneous control over the larger searched family.

The manuscript does not make this clear.

### Important nuance

The $4$-model subfamily $\Lambda_{\mathrm{Img}}^{(4)}$ is less problematic **if** it is being taken as a subset of an already simultaneously certified $5$-family, because simultaneous coverage for the $5$ models automatically implies coverage for any subset.

So the real issue is not the move from $5$ to $4$; the real issue is whether the initial $5$ were fixed independently of the audit-based search or were selected post hoc from a larger sweep.

---

## 13. The “formal” certificates in the empirical section are not clearly the same object as the theorem’s $B_{\mathrm{cert}}$

This is a notation/rigor issue.

Theorems 5 and 7 carefully distinguish:

- $B_{\mathrm{cert}}$: analytic envelope,
- $B_{\mathrm{cert}}^{num}$: computed numerical upper endpoint.

But the empirical tables simply report “$B_{\mathrm{cert}}$” values.

Unless the paper is actually computing exact $\klinv$ values, these should really be $B_{\mathrm{cert}}^{num}$ values, or the notation should be redefined.

This matters because Theorem 14(II) also confuses the two notions.

---

## 14. Remark 17 has multiple problems

This supplementary remark contains some genuine mistakes.

### Problem 1: it uses $\hat L$ where the formal certificate should use $\hat L^{(m)}$

The formal certificate from Theorem 5 is

$$
B_{\mathrm{cert}}
=
\klinv\bigl(\min\{\hat L_{S_1}^{(m)}+\varepsilon_{mc},1\},c\bigr)+\eta_{num},
$$

not

$$
\klinv\bigl(\min\{\hat L+\varepsilon_{mc},1\},c\bigr)+\eta_{num}.
$$

So the statement

> the formal certificate is therefore a monotone function of $\hat L$ alone

is false in general.

With $m=10$, Monte Carlo noise can definitely change the ranking.

This is not a small notational slip; it invalidates the monotonicity argument given there.

### Problem 2: it reports $\tau(B_{\mathrm{cert}},L_{\mathcal D})$ as if $L_{\mathcal D}$ were known

The true risks $L_{\mathcal D}(Q_\lambda)$ are unknown.

So claims like

$$
\tau(B_{\mathrm{cert}},L_{\mathcal D}) = 0.974
$$

cannot literally be computed from finite data unless there is some additional argument showing the true risks are known, which there is not.

Likewise, a $p$-value for correlation with the true risks is not something one gets directly from a finite test set.

If the author means correlation with **estimated** risks, the notation needs to be corrected.

### Problem 3: ties from clamping need explicit tie-breaking

The remark says that several configurations clamp at $1$, creating ties.

Then Kendall’s $\tau_a$ depends on the deterministic tie-breaking rule.  
The theorem earlier requires such a rule to be fixed, but the remark does not specify it.

This is supplementary, but still not rigorous as written.

---

## 15. The final confidence level is only $0.70$

This is not a logical error, but it is worth noting.

With the displayed familywise budget allocation, the simultaneous confidence for the theorem-level witness is only $0.70$.

That is mathematically valid if the goal is just existence with confidence $1-\Delta$ for some $\Delta$, but it is much weaker than what many readers will implicitly expect from a “formal certificate” claim.

So this should be presented more cautiously.

---

</details>

---

## Minor issues / polish issues

These are less serious, but still worth fixing:

- **Theorem 10 strictness**: the proof uses strict Pinsker for Bernoulli without really proving it.
- **Theorem 10 wording**: “strict inequalities for $n_1\ge2$” is slightly imprecise; the first inequality is strict whenever $\varepsilon_{\mathrm{Ma}}>0$, which is already true for any $\delta\in(0,1)$.
- **Theorem 7**: the continuous-$\Lambda$ remark uses $\KL(Q_\lambda\|P)$ where it should presumably say $\KL(Q_\lambda\|P_\lambda)$.
- **Theorem 5 / 14**: the paper should pick one object to call “the certificate”:
  - either the analytic envelope $B_{\mathrm{cert}}$,
  - or the actual computed one-sided numerical output $B_{\mathrm{cert}}^{num}$.
- **Rounded interval endpoints**: several later threshold claims depend on very small margins, so rounded values are not enough for a rigorous theorem-level presentation.

---

## Bottom line

My bottom-line judgment is:

- The **core abstract framework is close to correct**, but not yet airtight.
- The **main theorem chain is not fully rigorous as written** because of:
  - the false clamp inequality in Theorem 5,
  - the Theorem 12 / Theorem 14 randomness mismatch,
  - hidden assumptions in Theorem 13,
  - and the exact-vs-numerical mismatch in Theorem 14(II).
- The **explicit ImageNet witness section is the weakest part**:
  - it contains a real arithmetic error ($0.0102$),
  - and it does not provide enough information to verify that the empirical objects satisfy the hypotheses of the theorems.

So I would **not** regard the proof, in its current form, as fully rigorous.

That said, I also do **not** think it is hopelessly broken. A substantial part of it can be repaired by:

1. fixing the clamp step in Theorem 5,
2. broadening Theorem 12 to condition on all non-audit randomness,
3. correcting Theorem 13’s hypotheses,
4. restating Theorem 14(II) in terms of $B_{\mathrm{cert}}^{num}$,
5. fixing the $0.0102$ numerical error,
6. and fully specifying the empirical witness construction.

If you want, I can next do one of two things:

1. **rewrite Theorems 5, 12, 13, and 14 in a corrected rigorous form**, or  
2. **produce a line-by-line redline of the LaTeX text with exact replacement wording**.
