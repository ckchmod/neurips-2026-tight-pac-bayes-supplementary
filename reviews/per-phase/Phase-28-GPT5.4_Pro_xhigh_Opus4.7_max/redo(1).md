I checked the uploaded updated version. **It is not fully fixed yet.** The setup notation you described is right, but the uploaded proof still contains old notation and a few old proof issues.

The convention should be:

[
B_{\mathrm{ana}}(Q)
===================

\klinv!\left(
p_{\mathrm{cert}},
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right),
]

[
B_{\mathrm{cert}}(Q)
====================

\text{returned certified numerical upper endpoint},
]

[
B_{\mathrm{env}}(Q)
:=
B_{\mathrm{ana}}(Q)+\eta_{num},
]

with

[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q).
]

In the uploaded file, (B_{\mathrm{cert}}^{num}) still appears, and (B_{\mathrm{cert}}) is still defined as (B_{\mathrm{ana}}+\eta_{num}) in several places. Those must be changed.

One extra note: the uploaded file I see starts at the monotonicity section, not at the setup section. So I cannot verify whether your global setup section is now correct. The comments below are based on the uploaded excerpt.

---

## 1. Remaining old-notation occurrences

These still need to be fixed.

| Location in uploaded file     | Current issue                                                    | Correct change                                                                       |
| ----------------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| Certificate corollary         | Uses (B_{\mathrm{cert}}^{num})                                   | Use (B_{\mathrm{cert}})                                                              |
| Certificate corollary         | Defines (B_{\mathrm{cert}}:=B_{\mathrm{ana}}+\eta_{num})         | Define (B_{\mathrm{env}}:=B_{\mathrm{ana}}+\eta_{num})                               |
| Corollary proof               | Still uses (B_{\mathrm{cert}}^{num}) and old (B_{\mathrm{cert}}) | Replace with (B_{\mathrm{cert}}\le B_{\mathrm{env}})                                 |
| Numerical remark              | Still says (B_{\mathrm{cert}}) is formal envelope                | Replace completely                                                                   |
| Polynomial-time theorem       | Still uses (B_{\mathrm{cert}}^{num})                             | Use returned (B_{\mathrm{cert}})                                                     |
| Compact-(\Lambda) remark      | Says (\lambda\mapsto B_{\mathrm{cert}}) is Lipschitz             | Should be (B_{\mathrm{ana}}) or (B_{\mathrm{env}}), not returned (B_{\mathrm{cert}}) |
| Comparison non-vacuity remark | Says “formal certificates satisfy (B_{\mathrm{cert}}<1)”         | Say “returned certified endpoints satisfy (B_{\mathrm{cert}}<1)”                     |
| Comparison proof              | Still contains false claim (\kl(1|q)=+\infty) for (q<1)          | Replace equality analysis                                                            |
| Criterion 3                   | Does not define (B_{\mathrm{cert}}) as returned endpoint vector  | Add explicit sentence                                                                |
| Direct monotonicity           | Defines (B_{\mathrm{cert}}=\klinv+\eta_{num})                    | This must be (B_{\mathrm{env}}), not (B_{\mathrm{cert}})                             |
| Master theorem                | Says (B_{\mathrm{cert}}) is formal numerical envelope            | Say returned certified endpoint                                                      |
| Master theorem part II        | Still says (B_{\mathrm{cert}}^{num})                             | Replace by (B_{\mathrm{cert}})                                                       |
| Final master consequence      | Says “computed formal certificates”                              | Say “returned certified endpoints”                                                   |
| Familywise allocation remark  | Says “formal certificates”                                       | Prefer “returned certified endpoints” or “certificate values”                        |

---

# 2. Add the missing (\klinv) well-definedness lemma

Your current monotonicity proofs rely on well-definedness of (\klinv), but the uploaded excerpt does not include the lemma. Add this immediately after Theorem `\ref{thm:mono-q}`.

```latex
\begin{lemma}[Well-definedness of \(\klinv\)]
\label{lem:klinv-well-defined}
For every \(p\in[0,1]\) and every finite \(\varepsilon\ge0\), the set
\[
\{q\in[p,1]:\kl(p\|q)\le\varepsilon\}
\]
is nonempty and has a maximum. If \(p<1\), then
\[
\klinv(p,\varepsilon)\in[p,1)
\]
and is the unique \(q\in[p,1)\) satisfying
\[
\kl(p\|q)=\varepsilon.
\]
If \(p=1\), then
\[
\klinv(1,\varepsilon)=1.
\]
\end{lemma}

\begin{proof}
The set is nonempty because \(q=p\) is feasible and
\[
\kl(p\|p)=0.
\]
If \(p=1\), then the feasible set is contained in
\[
[1,1]=\{1\},
\]
so
\[
\klinv(1,\varepsilon)=1.
\]

Now suppose \(p<1\). By Theorem~\ref{thm:mono-q}, the map
\(q\mapsto\kl(p\|q)\) is continuous and strictly increasing on
\([p,1)\), equals \(0\) at \(q=p\), and tends to \(+\infty\) as
\(q\uparrow1\). Hence for every finite \(\varepsilon\ge0\), there exists
a unique \(q_\varepsilon\in[p,1)\) such that
\[
\kl(p\|q_\varepsilon)=\varepsilon.
\]
The feasible set is exactly \([p,q_\varepsilon]\), and therefore its
maximum is \(q_\varepsilon\).
\end{proof}
```

---

# 3. Patch the strict part of monotonicity in (p)

Your strict monotonicity proof still has a small endpoint gap when (q^*=p'). Replace the strict monotonicity paragraph in Theorem `\ref{thm:mono-p}` by this.

```latex
\emph{Strict monotonicity.}
Suppose \(\varepsilon>0\) and \(p<p'\). If \(p'=1\), then
\[
\klinv(1,\varepsilon)=1
\]
by Lemma~\ref{lem:klinv-well-defined}, while
\[
\klinv(p,\varepsilon)<1
\]
because \(p<1\). Hence the inequality is strict.

Now suppose \(p'<1\). Let
\[
q^*:=\klinv(p,\varepsilon).
\]
If \(q^*<p'\), then
\[
\klinv(p',\varepsilon)\ge p'>q^*,
\]
so the inequality is strict.

It remains to consider \(q^*\ge p'\). If \(q^*=p'\), then
\[
\kl(p'\|q^*)=\kl(p'\|p')=0<\varepsilon.
\]
By continuity of \(q\mapsto\kl(p'\|q)\) on \([p',1)\), there exists
\(q>q^*\) sufficiently close to \(q^*\) such that
\[
\kl(p'\|q)<\varepsilon.
\]
Thus \(q\) is feasible for \((p',\varepsilon)\), and therefore
\[
\klinv(p',\varepsilon)\ge q>q^*.
\]

Finally suppose \(q^*>p'\). Since \(p<p'<q^*\), the map
\(r\mapsto\kl(r\|q^*)\) is strictly decreasing on \([0,q^*)\), so
\[
\kl(p'\|q^*)<\kl(p\|q^*).
\]
By Lemma~\ref{lem:klinv-well-defined},
\[
\kl(p\|q^*)=\varepsilon.
\]
Hence
\[
\kl(p'\|q^*)<\varepsilon.
\]
Again, by continuity, there exists \(q>q^*\) sufficiently close to
\(q^*\) such that
\[
\kl(p'\|q)<\varepsilon.
\]
Thus
\[
\klinv(p',\varepsilon)\ge q>q^*=\klinv(p,\varepsilon).
\]
```

---

# 4. Replace the Certificate Correctness section

Your current certificate theorem still has the old issue

[
m\ge \frac{\ln(2/\delta_{mc})}{2\varepsilon_{mc}^2},
]

without handling (\varepsilon_{mc}=0). It also places the theorem proof after the corollary, which is structurally confusing. Replace the whole Certificate Correctness section with this.

```latex
\section{Certificate Correctness}

\begin{theorem}[Analytic certificate envelope for posterior-selection rules]
\label{thm:certificate}
Assume \(n_1\ge8\). For \(\mathcal D^{|S_0|}\)-almost every realization
of \(S_0\), assume:
\begin{enumerate}
    \item \(P=P(S_0)\) is a fixed prior on \(\Theta\), independent of
    \(S_1\);
    \item \(S_1\mapsto Q=\mathcal Q(S_0,S_1)\) is a measurable
    posterior-selection kernel;
    \item \(\KL_{ub}(Q)\ge\KL(Q\|P)\) is a deterministic certified upper
    bound, measurable as a function of the realized computation.
\end{enumerate}

Assume either
\[
\varepsilon_{mc}>0,\qquad
\delta_{mc}\in(0,1),\qquad
m\ge
\left\lceil
\frac{\ln(2/\delta_{mc})}{2\varepsilon_{mc}^2}
\right\rceil,
\]
or else the exact Gibbs empirical loss \(\hat L_{S_1}(Q)\) is computed
directly, in which case
\[
\varepsilon_{mc}=0,\qquad
\delta_{mc}=0,\qquad
\hat L_{S_1}^{(m)}(Q):=\hat L_{S_1}(Q).
\]

For \(\delta_{pb}\in(0,1)\), define
\[
p_{\mathrm{cert}}
:=
\min\!\left\{
1,\,
\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}
\right\},
\]
\[
\varepsilon_{pb}^{\mathrm{cert}}(Q)
:=
\frac{\KL_{ub}(Q)+C(n_1,\delta_{pb})}{n_1},
\]
and
\[
B_{\mathrm{ana}}(Q)
:=
\klinv\!\left(
p_{\mathrm{cert}},
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right).
\]
Then, for \(\mathcal D^{|S_0|}\)-almost every \(S_0\),
\[
\Pr\!\left[
L_{\mathcal D}(Q)\le B_{\mathrm{ana}}(Q)
\,\middle|\,S_0
\right]
\ge
1-\delta_{pb}-\delta_{mc},
\]
where the probability is over \(S_1\) and all certificate-side Monte Carlo
randomness.
\end{theorem}

\begin{proof}
Fix \(S_0\) outside the null set on which the stated assumptions may fail.
Conditional on this \(S_0\), the prior \(P=P(S_0)\) is fixed and
independent of \(S_1\), and
\[
S_1\mapsto Q=\mathcal Q(S_0,S_1)
\]
is a measurable posterior-selection kernel. Therefore
Theorem~\ref{thm:pac-bayes-kl} applies conditionally on this \(S_0\).

Let
\[
E_{pb}
:=
\left\{
\kl\!\left(
\hat L_{S_1}(Q)\,\|\,L_{\mathcal D}(Q)
\right)
\le
\frac{\KL(Q\|P)+C(n_1,\delta_{pb})}{n_1}
\right\}.
\]
Then
\[
\Pr(E_{pb}\mid S_0)\ge1-\delta_{pb}.
\]

On \(E_{pb}\), write
\[
\varepsilon_{pb}(Q)
:=
\frac{\KL(Q\|P)+C(n_1,\delta_{pb})}{n_1}.
\]
If
\[
L_{\mathcal D}(Q)\ge \hat L_{S_1}(Q),
\]
then \(L_{\mathcal D}(Q)\) is feasible in the definition of \(\klinv\), so
\[
L_{\mathcal D}(Q)
\le
\klinv\!\left(
\hat L_{S_1}(Q),
\varepsilon_{pb}(Q)
\right).
\]
If instead
\[
L_{\mathcal D}(Q)<\hat L_{S_1}(Q),
\]
then
\[
L_{\mathcal D}(Q)
\le
\hat L_{S_1}(Q)
\le
\klinv\!\left(
\hat L_{S_1}(Q),
\varepsilon_{pb}(Q)
\right),
\]
because \(\klinv(p,\varepsilon)\ge p\). Therefore, on \(E_{pb}\),
\[
L_{\mathcal D}(Q)
\le
\klinv\!\left(
\hat L_{S_1}(Q),
\varepsilon_{pb}(Q)
\right).
\]

Let
\[
E_{mc}
:=
\left\{
\left|
\hat L_{S_1}^{(m)}(Q)-\hat L_{S_1}(Q)
\right|
\le
\varepsilon_{mc}
\right\}.
\]
In the exact-computation case, \(E_{mc}\) holds surely. Otherwise,
conditional on \((S_0,S_1)\), the random variables
\[
Z_j:=\hat L_{S_1}(h_{\theta_j}),
\qquad
\theta_j\stackrel{\mathrm{iid}}{\sim}Q,
\]
are i.i.d., take values in \([0,1]\), and satisfy
\[
\mathbb E[Z_j\mid S_0,S_1]
=
\hat L_{S_1}(Q).
\]
Hoeffding's inequality gives
\[
\Pr(E_{mc}^c\mid S_0,S_1)\le\delta_{mc}.
\]
Taking conditional expectation over \(S_1\) yields
\[
\Pr(E_{mc}^c\mid S_0)\le\delta_{mc}.
\]

On \(E_{pb}\cap E_{mc}\), the deterministic KL upper-bound assumption gives
\[
\varepsilon_{pb}(Q)
\le
\varepsilon_{pb}^{\mathrm{cert}}(Q).
\]
By monotonicity of \(\klinv\) in its second argument,
\[
\klinv\!\left(
\hat L_{S_1}(Q),
\varepsilon_{pb}(Q)
\right)
\le
\klinv\!\left(
\hat L_{S_1}(Q),
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right).
\]
Also, on \(E_{mc}\),
\[
\hat L_{S_1}(Q)
\le
\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc},
\qquad
\hat L_{S_1}(Q)\le1.
\]
Hence
\[
\hat L_{S_1}(Q)
\le
\min\!\left\{
1,\,
\hat L_{S_1}^{(m)}(Q)+\varepsilon_{mc}
\right\}
=
p_{\mathrm{cert}}.
\]
By monotonicity of \(\klinv\) in its first argument,
\[
\klinv\!\left(
\hat L_{S_1}(Q),
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right)
\le
\klinv\!\left(
p_{\mathrm{cert}},
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right)
=
B_{\mathrm{ana}}(Q).
\]
Therefore
\[
L_{\mathcal D}(Q)\le B_{\mathrm{ana}}(Q)
\]
on \(E_{pb}\cap E_{mc}\). Finally,
\[
\Pr(E_{pb}\cap E_{mc}\mid S_0)
\ge
1-\delta_{pb}-\delta_{mc}.
\]
\end{proof}

\begin{corollary}[Returned numerical certificate]
\label{cor:certificate-numerical}
Suppose a deterministic certified inversion routine returns
\(B_{\mathrm{cert}}(Q)\) satisfying
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{ana}}(Q)+\eta_{num}.
\]
Define
\[
B_{\mathrm{env}}(Q)
:=
B_{\mathrm{ana}}(Q)+\eta_{num}.
\]
Then, on the same event as Theorem~\ref{thm:certificate},
\[
L_{\mathcal D}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q).
\]
If the inversion routine is randomized, an additional numerical failure
budget \(\delta_{num}\) may be included: the displayed sandwich condition
is then required to hold on a numerical event of conditional probability
at least \(1-\delta_{num}\), given \((S_0,S_1)\) and all previous
certificate-side randomness.
\end{corollary}

\begin{proof}
On the event from Theorem~\ref{thm:certificate},
\[
L_{\mathcal D}(Q)\le B_{\mathrm{ana}}(Q).
\]
By assumption,
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{ana}}(Q)+\eta_{num}
=
B_{\mathrm{env}}(Q).
\]
Therefore
\[
L_{\mathcal D}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q).
\]
\end{proof}

\begin{remark}[Analytic envelope versus numerical output]
\label{rem:numerical}
The exact analytic certificate is
\[
B_{\mathrm{ana}}(Q)
=
\klinv\!\left(
p_{\mathrm{cert}},
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right).
\]
The returned certified numerical endpoint is \(B_{\mathrm{cert}}(Q)\),
satisfying
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q),
\qquad
B_{\mathrm{env}}(Q):=B_{\mathrm{ana}}(Q)+\eta_{num}.
\]
All computed non-vacuity and Kendall-ranking statements use
\(B_{\mathrm{cert}}\), not \(B_{\mathrm{env}}\).
\end{remark}
```

---

# 5. Add a certified inversion assumption before the polynomial-time theorem

Your polynomial-time theorem still assumes ordinary bisection is automatically certified. Add this before Theorem `\ref{thm:polytime}`.

```latex
\begin{assumption}[Certified Bernoulli-kl inversion]
\label{ass:certified-klinv}
There is a certified inversion routine which, given
\(p\in[0,1]\), finite \(\varepsilon\ge0\), and tolerance \(\eta>0\),
returns a value \(\widehat q\in[0,1]\) satisfying
\[
\klinv(p,\varepsilon)
\le
\widehat q
\le
\klinv(p,\varepsilon)+\eta.
\]
In the exact-real arithmetic model, this is obtained by monotone bisection.
In the bit model, all comparisons of the form
\[
\kl(p\|q)\le\varepsilon
\]
are performed with certified interval arithmetic and outward rounding, or
by an equivalent certified numerical method.
\end{assumption}
```

Then replace old (B_{\mathrm{cert}}^{num}) language in the polynomial-time theorem by (B_{\mathrm{cert}}). The key replacement is:

```latex
For fixed posterior \(Q\), a returned certificate \(B_{\mathrm{cert}}(Q)\)
satisfying
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q)
\]
and therefore, on the high-probability event,
\[
L_{\mathcal D}(Q)\le B_{\mathrm{cert}}(Q),
\]
is computable in time
\[
O\!\left(
T_{\mathrm{KL}}
+
m\bigl(T_{\mathrm{samp}}(Q)+T_{\mathrm{fwd}}\bigr)
+
T_{\mathrm{inv}}(\eta_{num})
\right),
\]
where \(T_{\mathrm{inv}}(\eta_{num})\) is the runtime of the certified
inversion routine. In the exact-real bisection model,
\[
T_{\mathrm{inv}}(\eta_{num})
=
O(\log(1/\eta_{num})).
\]
```

Also replace Phase 3 by:

```latex
\emph{Phase~3: certified kl-inverse bisection.}
If \(p_{\mathrm{cert}}=1\), then
\[
B_{\mathrm{ana}}(Q)=\klinv(1,\varepsilon_{pb}^{\mathrm{cert}})=1,
\]
so the routine returns
\[
B_{\mathrm{cert}}(Q)=1.
\]
If \(p_{\mathrm{cert}}<1\), then
\(q\mapsto\kl(p_{\mathrm{cert}}\|q)\) is continuous and strictly increasing
on \([p_{\mathrm{cert}},1)\), equals \(0\) at \(q=p_{\mathrm{cert}}\),
and tends to \(+\infty\) as \(q\uparrow1\). By
Assumption~\ref{ass:certified-klinv}, the certified inversion routine
returns \(B_{\mathrm{cert}}(Q)\) satisfying
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{ana}}(Q)+\eta_{num}
=
B_{\mathrm{env}}(Q).
\]
```

---

# 6. Fix the compact-(\Lambda) remark

Your compact-(\Lambda) remark currently says the returned value
(\lambda\mapsto B_{\mathrm{cert}}(\lambda)) is Lipschitz. That is not
automatic, because returned numerical endpoints can have implementation-level
discontinuities. State it for (B_{\mathrm{ana}}) or (B_{\mathrm{env}}).

Replace that remark with:

```latex
\emph{Remark (extension to compact continuous \(\Lambda\)).}
The finite-grid result extends to compact
\(\Lambda\subset\mathbb R^d\) via standard covering-number arguments,
under additional regularity. Assuming
\(\lambda\mapsto \KL(Q_\lambda\|P_\lambda)\) is \(L_K\)-Lipschitz,
\(\lambda\mapsto \hat L_{S_1}(Q_\lambda)\) is \(L_L\)-Lipschitz, and
\(p_{\mathrm{cert}}(\lambda)<1\) for all \(\lambda\in\Lambda\), the
analytic envelope map
\[
\lambda\mapsto B_{\mathrm{ana}}(\lambda)
=
\klinv\!\left(
p_{\mathrm{cert}}(\lambda),
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
\right)
\]
is Lipschitz on \(\Lambda\) under the corresponding away-from-boundary
conditions. If \(\eta_{num}(\lambda)\) is constant, or more generally
Lipschitz, then
\[
B_{\mathrm{env}}(\lambda)
=
B_{\mathrm{ana}}(\lambda)+\eta_{num}(\lambda)
\]
is also Lipschitz. Denoting by \(L_{\mathrm{env}}\) a Lipschitz constant
for \(B_{\mathrm{env}}\), an \(\varepsilon_{\mathrm{net}}\)-net of size
\[
M
\le
\left(
\frac{2R L_{\mathrm{env}}}{\varepsilon_{\mathrm{approx}}}
\right)^d
\]
covers \(\Lambda\) to certificate accuracy \(\varepsilon_{\mathrm{approx}}\).
A full proof of this extension is omitted; the main results use only
finite grids.
```

---

# 7. Fix the comparison theorem (p=1) error

Your updated proof still says:

```latex
\kl(1\|q)=+\infty for q<1
```

That is false. The correct formula is

[
\kl(1|q)=\ln(1/q),
]

finite for (q\in(0,1]). Replace the equality-analysis paragraph with:

```latex
\emph{Equality analysis.}
If \(\varepsilon=0\), then Lemma~\ref{lem:klinv-well-defined} gives
\[
q^*=\klinv(p,0)=p,
\]
so equality holds.

Now suppose \(\varepsilon>0\). If \(p<1\), then
Lemma~\ref{lem:klinv-well-defined} gives
\[
q^*\in(p,1)
\qquad\text{and}\qquad
\kl(p\|q^*)=\varepsilon.
\]
By Lemma~\ref{lem:strict-pinsker},
\[
\varepsilon
=
\kl(p\|q^*)
>
2(q^*-p)^2.
\]
Therefore
\[
q^*
<
p+\sqrt{\varepsilon/2}.
\]

If \(p=1\), then the feasible set in the definition of \(\klinv\) is
\[
[1,1]=\{1\}.
\]
Hence
\[
\klinv(1,\varepsilon)=1
<
1+\sqrt{\varepsilon/2}
\]
for every \(\varepsilon>0\).
```

I would also rename the theorem:

```latex
\begin{theorem}[Comparison theorem]
```

rather than:

```latex
\begin{theorem}[Comparison theorem and non-vacuity]
```

because the comparison theorem itself does not prove non-vacuity; the empirical witness does.

Replace the empirical non-vacuity remark with:

```latex
\begin{remark}[Empirical non-vacuity]
At theorem level, formal non-vacuity is carried by the explicit
five-configuration ImageNet family in Section~\ref{sec:empirical}, where
all five displayed returned certified endpoints satisfy
\[
B_{\mathrm{cert}}<1.
\]
The larger MNIST and ImageNet sweeps remain supplementary plug-in evidence
unless their Monte Carlo, KL, numerical, and familywise confidence budgets
are included in the same simultaneous certificate.
\end{remark}
```

And in Step 3 replace “formal certificates” by “returned certified endpoints.”

---

# 8. Clarify Criterion 3

Replace Definition `\ref{def:criterion3}` by:

```latex
\begin{definition}[Criterion~3 at threshold \(\tau_0\)]
\label{def:criterion3}
Fix a finite family \(\Lambda\) with \(|\Lambda|\ge2\). Let
\[
B_{\mathrm{cert}}
:=
\left(
B_{\mathrm{cert}}(Q_\lambda)
\right)_{\lambda\in\Lambda}
\]
denote the vector of returned certified numerical endpoints. We say that
the predictive-tightness criterion is satisfied at threshold
\(\tau_0\in[-1,1]\) if
\[
\tau_a(B_{\mathrm{cert}},L_{\mathcal D})\ge \tau_0.
\]
For the explicit witness families in Section~\ref{sec:empirical}, the two
thresholds used in the manuscript are
\[
\tau_0^{(5)}:=0.8
\qquad\text{for }\Lambda_{\mathrm{Img}}^{(5)},
\qquad
\tau_0^{(4)}:=1
\qquad\text{for }\Lambda_{\mathrm{Img}}^{(4)}.
\]
\end{definition}
```

---

# 9. Replace Direct Monotonicity with a (B_{\mathrm{env}}) theorem

This section is still wrong under the new notation. It currently defines

[
B_{\mathrm{cert}}(\lambda)
==========================

\klinv(\cdot,\cdot)+\eta_{num}(\lambda),
]

but that expression is now (B_{\mathrm{env}}), not (B_{\mathrm{cert}}).

Replace the whole section with:

```latex
\section{Direct Monotonicity}

For a hyperparameter grid \(\Lambda\) with associated posteriors
\(\{Q_\lambda\}_{\lambda\in\Lambda}\), write
\[
\KL_{ub}(\lambda):=\KL_{ub}(Q_\lambda).
\]
For this theorem only, define the formal slack envelope
\[
B_{\mathrm{env}}(\lambda)
:=
\klinv\!\left(
p_{\mathrm{cert}}(\lambda),
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
\right)
+
\eta_{num}(\lambda).
\]
This theorem concerns \(B_{\mathrm{env}}\), not the returned numerical
endpoint \(B_{\mathrm{cert}}\).

\begin{theorem}[Direct monotonicity of the formal envelope]
\label{thm:monotonicity}
Assume
\[
p_{\mathrm{cert}}(\lambda)
<
p_{\mathrm{cert}}(\lambda')
\le
1,
\]
\[
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
\le
\varepsilon_{pb}^{\mathrm{cert}}(Q_{\lambda'}),
\]
and
\[
\eta_{num}(\lambda)
\le
\eta_{num}(\lambda').
\]
Then
\[
B_{\mathrm{env}}(\lambda)
<
B_{\mathrm{env}}(\lambda').
\]
\end{theorem}

\begin{proof}
Since
\[
\KL_{ub}(\lambda)\ge0
\]
and
\[
C(n_1,\delta_{pb})
=
\ln(2\sqrt{n_1}/\delta_{pb})>0
\]
for \(n_1\ge1\) and \(\delta_{pb}\in(0,1)\), we have
\[
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)>0.
\]
By strict monotonicity of \(\klinv\) in its first argument,
Theorem~\ref{thm:mono-p},
\[
\klinv\!\left(
p_{\mathrm{cert}}(\lambda),
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
\right)
<
\klinv\!\left(
p_{\mathrm{cert}}(\lambda'),
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
\right).
\]
By weak monotonicity of \(\klinv\) in its second argument,
Theorem~\ref{thm:mono-eps},
\[
\klinv\!\left(
p_{\mathrm{cert}}(\lambda'),
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
\right)
\le
\klinv\!\left(
p_{\mathrm{cert}}(\lambda'),
\varepsilon_{pb}^{\mathrm{cert}}(Q_{\lambda'})
\right).
\]
Therefore
\[
\klinv\!\left(
p_{\mathrm{cert}}(\lambda),
\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)
\right)
<
\klinv\!\left(
p_{\mathrm{cert}}(\lambda'),
\varepsilon_{pb}^{\mathrm{cert}}(Q_{\lambda'})
\right).
\]
Adding \(\eta_{num}(\lambda)\) to the left and
\(\eta_{num}(\lambda')\) to the right preserves strict inequality because
\[
\eta_{num}(\lambda)\le\eta_{num}(\lambda').
\]
Thus
\[
B_{\mathrm{env}}(\lambda)
<
B_{\mathrm{env}}(\lambda').
\]
\end{proof}

\begin{remark}[Returned endpoints versus formal envelopes]
The returned endpoints satisfy
\[
B_{\mathrm{ana}}(\lambda)
\le
B_{\mathrm{cert}}(\lambda)
\le
B_{\mathrm{env}}(\lambda).
\]
Therefore an ordering of \(B_{\mathrm{env}}\) does not automatically imply
the same ordering of the returned endpoints \(B_{\mathrm{cert}}\), unless
the numerical routine is also known to preserve the relevant ordering or
the ordering is certified by an explicit separation margin. In the master
theorem and in Criterion~3, the Kendall ranking is taken with respect to
the returned values \(B_{\mathrm{cert}}\).
\end{remark}
```

---

# 10. Patch the Master Theorem notation

In the Master Theorem item list, replace:

```latex
\item $B_{\mathrm{cert}}(\lambda)$ be the formal numerical certificate envelope from Corollary~\ref{cor:certificate-numerical},
```

with:

```latex
\item \(B_{\mathrm{cert}}(\lambda)\) be the returned certified numerical
endpoint from Corollary~\ref{cor:certificate-numerical}, satisfying
\[
B_{\mathrm{ana}}(\lambda)
\le
B_{\mathrm{cert}}(\lambda)
\le
B_{\mathrm{env}}(\lambda).
\]
```

Replace part (I)’s heading:

```latex
\textbf{Formal non-vacuity.}
```

with:

```latex
\textbf{Certified non-vacuity.}
```

Replace:

```latex
Consequently, if the computed values satisfy
```

with:

```latex
Consequently, if the returned certified values satisfy
```

Replace part (II):

```latex
All numerical certificate values $B_{\mathrm{cert}}^{num}(\lambda)$ and all audit intervals $I_\lambda$ are computable in polynomial time.
```

with:

```latex
All returned certificate values \(B_{\mathrm{cert}}(\lambda)\) and all
audit intervals \(I_\lambda\) are computable in polynomial time.
```

Replace the final consequence:

```latex
Consequently, any explicit realized family $\Lambda$ for which all computed formal certificates are strictly below $1$ and for which the audit-certified Kendall lower bound meets the chosen threshold $\tau_0$ is a rigorous witness family for the three closure criteria.
```

with:

```latex
Consequently, any explicit realized family \(\Lambda\) for which all
returned certified endpoints satisfy
\[
B_{\mathrm{cert}}(\lambda)<1
\qquad
\text{for every }\lambda\in\Lambda,
\]
and for which the audit-certified Kendall lower bound meets the chosen
threshold \(\tau_0\), is a rigorous witness family for the three closure
criteria.
```

In the Master Theorem proof, replace:

```latex
Let $U$ denote the aggregate certificate-computation randomness appearing in the realized certificate values $\{B_{\mathrm{cert}}(\lambda):\lambda\in\Lambda\}$.
```

with:

```latex
Let \(U\) denote the aggregate certificate-computation randomness appearing
in the returned certificate values
\[
\{B_{\mathrm{cert}}(\lambda):\lambda\in\Lambda\}.
\]
```

The rest of the Master Theorem proof is mostly okay after this notation change, but it would be cleaner to define a single event:

```latex
For each \(\lambda\in\Lambda\), let \(E_{\mathrm{cert},\lambda}\) be the
event on which Corollary~\ref{cor:certificate-numerical} gives
\[
L_{\mathcal D}(Q_\lambda)
\le
B_{\mathrm{cert}}(\lambda).
\]
Then
\[
\Pr(E_{\mathrm{cert},\lambda}^c\mid S_0)
\le
\delta_{pb,\lambda}
+
\delta_{mc,\lambda}
+
\delta_{num,\lambda}.
\]
```

Then use:

```latex
E
:=
\left(
\bigcap_{\lambda\in\Lambda}
E_{\mathrm{cert},\lambda}
\right)
\cap
E_{\mathrm{audit}}.
```

This avoids repeatedly unpacking (E_{pb,\lambda}), (E_{mc,\lambda}), and (E_{num,\lambda}).

---

# 11. Patch the familywise confidence remark

Replace:

```latex
Decreasing these budgets may enlarge the formal certificates through the PAC-Bayes and Monte Carlo tolerances, so the certificates should then be recomputed with the new allocation.
```

with:

```latex
Decreasing these budgets may enlarge the returned certified endpoints
through the PAC-Bayes and Monte Carlo tolerances, so the certificate values
should then be recomputed with the new allocation.
```

---

## Bottom line

The update is only partially applied. The proof still has the old convention in the certificate corollary, numerical remark, polynomial-time theorem, direct monotonicity theorem, master theorem, and comparison non-vacuity text.

The most important remaining fixes are:

[
B_{\mathrm{cert}}^{num}\quad\text{should disappear},
]

[
B_{\mathrm{cert}}\quad\text{should mean the returned endpoint},
]

and

[
B_{\mathrm{env}}=B_{\mathrm{ana}}+\eta_{num}
\quad\text{should replace every old use of (B_{\mathrm{cert}}) as the formal envelope}.
]

The Direct Monotonicity theorem is the biggest semantic one: it must be a theorem about (B_{\mathrm{env}}), not (B_{\mathrm{cert}}).
