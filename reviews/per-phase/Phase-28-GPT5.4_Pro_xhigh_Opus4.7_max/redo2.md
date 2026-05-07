I checked the uploaded file I can currently see. It is **not fully updated yet**. It still has the old (B_{\mathrm{cert}}^{num}) / formal-envelope convention in several places.

Also, the file I can see begins at

```latex
\section[Monotonicity Properties of klinv]{Monotonicity Properties of $\klinv$}
```

so I cannot verify your updated Setup section from this upload. The comments below are for the uploaded excerpt.

The main remaining problem is:

[
B_{\mathrm{cert}}
]

still sometimes means the **formal envelope**

[
B_{\mathrm{ana}}+\eta_{num},
]

but under the convention we chose it must mean the **returned certified numerical endpoint**.

The intended convention is:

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

After this convention, (B_{\mathrm{cert}}^{num}) should disappear entirely.

---

## Remaining notation problems in the uploaded file

These are still present.

| Location                 | Current issue                                                                             | Fix                                                        |
| ------------------------ | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Certificate corollary    | Uses (B_{\mathrm{cert}}^{num})                                                            | Replace by (B_{\mathrm{cert}})                             |
| Certificate corollary    | Defines (B_{\mathrm{cert}}:=B_{\mathrm{ana}}+\eta_{num})                                  | Define (B_{\mathrm{env}}:=B_{\mathrm{ana}}+\eta_{num})     |
| Numerical-output remark  | Says ranking is for formal (B_{\mathrm{cert}}) and transfers to (B_{\mathrm{cert}}^{num}) | Replace completely                                         |
| Polynomial-time theorem  | Uses (B_{\mathrm{cert}}^{num})                                                            | Use returned (B_{\mathrm{cert}})                           |
| Direct Monotonicity      | Defines (B_{\mathrm{cert}}=\klinv+\eta_{num})                                             | This must be (B_{\mathrm{env}}), not (B_{\mathrm{cert}})   |
| Comparison theorem proof | Still says (\kl(1|q)=+\infty) for (q<1)                                                   | False; replace the (p=1) argument                          |
| Criterion 3              | Does not explicitly define (B_{\mathrm{cert}}) as returned endpoint vector                | Add definition                                             |
| Master theorem           | Says (B_{\mathrm{cert}}) is the “formal numerical certificate envelope”                   | Say it is the returned endpoint                            |
| Master theorem part II   | Still uses (B_{\mathrm{cert}}^{num})                                                      | Replace by (B_{\mathrm{cert}})                             |
| Final master consequence | Says “computed formal certificates”                                                       | Say “returned certified endpoints”                         |
| Familywise remark        | Says “formal certificates”                                                                | Say “returned certified endpoints” or “certificate values” |

A good sanity check after patching is:

```bash
grep -F "B_{\mathrm{cert}}^{num}" yourfile.tex
```

It should return nothing.

---

# 1. Add the missing (\klinv) well-definedness lemma

Your current file does not include the lemma, but later arguments would be cleaner and safer with it. Insert this immediately after Theorem `\ref{thm:mono-q}`.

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

# 2. Patch the strict monotonicity-in-(p) proof

Your current strict proof still has a gap in the subcase (q^*=p'). Replace only the strict part of Theorem `\ref{thm:mono-p}` with this.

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

# 3. Fix the certificate theorem / corollary structure

Right now the corollary appears before the theorem proof, and the proof immediately after the corollary actually proves the theorem. That is confusing.

Change the first proof after the corollary to explicitly say:

```latex
\begin{proof}[Proof of Theorem~\ref{thm:certificate}]
```

Also fix the Monte Carlo exact-computation case inside that proof. Replace the paragraph beginning

```latex
Let $E_{mc}$ be the event
```

through the Hoeffding sentence by:

```latex
Let \(E_{mc}\) be the event
\[
\left|
\hat L_{S_1}^{(m)}(Q)-\hat L_{S_1}(Q)
\right|
\le
\varepsilon_{mc}.
\]
In the exact-computation case,
\[
\hat L_{S_1}^{(m)}(Q)=\hat L_{S_1}(Q),
\]
so \(E_{mc}\) holds surely and
\[
\Pr(E_{mc}^c\mid S_0)=0=\delta_{mc}.
\]
Otherwise, conditional on \((S_0,S_1)\), the \(m\) random variables
\[
Z_j:=\hat L_{S_1}(h_{\theta_j}),
\qquad
\theta_j\stackrel{\mathrm{iid}}{\sim}Q=\mathcal Q(S_0,S_1),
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
```

Then replace your entire current corollary and numerical remark by the following. The corollary should appear **after** the proof of Theorem `\ref{thm:certificate}`.

```latex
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
Define the formal slack envelope
\[
B_{\mathrm{env}}(Q)
:=
B_{\mathrm{ana}}(Q)+\eta_{num}.
\]
On the same event as Theorem~\ref{thm:certificate},
\[
L_\cD(Q)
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
On the event from Theorem~\ref{thm:certificate}, we have
\[
L_\cD(Q)\le B_{\mathrm{ana}}(Q).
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
L_\cD(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q).
\]
\end{proof}

\begin{remark}[Analytic envelope vs.\ returned numerical certificate]
\label{rem:numerical}
The analytic certificate is
\[
B_{\mathrm{ana}}(Q)
=
\klinv\!\left(
p_{\mathrm{cert}},
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right).
\]
The quantity used for computed non-vacuity and computed ranking is the
returned certified endpoint \(B_{\mathrm{cert}}(Q)\), because it is
computable and, on the high-probability event, satisfies
\[
L_\cD(Q)\le B_{\mathrm{cert}}(Q).
\]
The formal slack envelope
\[
B_{\mathrm{env}}(Q)
:=
B_{\mathrm{ana}}(Q)+\eta_{num}
\]
is only a proof device, used explicitly in Theorem~\ref{thm:monotonicity}.
The three objects satisfy
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q).
\]
For non-vacuity of the actual returned risk certificate, the natural
sufficient condition is simply
\[
B_{\mathrm{cert}}(Q)<1.
\]
If one also wants to certify
\[
B_{\mathrm{env}}(Q)<1
\]
from the returned value alone, a sufficient condition is
\[
B_{\mathrm{cert}}(Q)+\eta_{num}<1.
\]
\end{remark}
```

---

# 4. Add the certified inversion assumption before the polynomial-time theorem

Your current polynomial-time theorem still uses ordinary bisection and still uses (B_{\mathrm{cert}}^{num}). Add this before Theorem `\ref{thm:polytime}`.

```latex
\begin{assumption}[Certified Bernoulli-kl inversion]
\label{ass:certified-klinv}
There is a certified inversion routine which, given
\(p\in[0,1]\), finite \(\varepsilon\ge0\), and tolerance \(\eta>0\),
returns \(\widehat q\in[0,1]\) satisfying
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
by an equivalent certified numerical method. The running time is polynomial
in the input bit length and in \(\log(1/\eta)\).
\end{assumption}
```

Then replace the first paragraph of Theorem `\ref{thm:polytime}` by:

```latex
Assume Assumption~\ref{ass:certified-klinv}. Let
\(T_{\mathrm{samp}}(Q)\) denote the cost of drawing one sample
\(\theta\sim Q\) from the representation of \(Q\), let
\(T_{\mathrm{fwd}}\) denote the cost of evaluating one weight sample
\(h_\theta\) on the full evaluation dataset~\(S_1\), and let
\(T_{\mathrm{KL}}\) denote the cost of computing \(\KL_{ub}(Q)\). For
fixed posterior \(Q\), a returned certificate \(B_{\mathrm{cert}}(Q)\)
satisfying
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q)
\]
and therefore, on the high-probability event of
Theorem~\ref{thm:certificate},
\[
L_\cD(Q)\le B_{\mathrm{cert}}(Q),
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
where \(m\) is the Monte Carlo sample count and
\(T_{\mathrm{inv}}(\eta_{num})\) is the cost of the certified
kl-inversion routine, equal to
\[
O(\log_2(1/\eta_{num}))
\]
in the exact-real bisection model.
```

Also replace the beginning of the proof:

```latex
The numerical certificate $B_{\mathrm{cert}}^{num}(Q) \le B_{\mathrm{cert}}(Q)$ ...
```

by:

```latex
The returned numerical certificate \(B_{\mathrm{cert}}(Q)\) for a single
posterior \(Q\), satisfying
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{env}}(Q),
\]
is computed by the following three-phase procedure:
```

And replace Phase 3 by:

```latex
\emph{Phase~3: certified kl-inverse computation.}
Compute a certified upper endpoint \(B_{\mathrm{cert}}(Q)\) for
\[
B_{\mathrm{ana}}(Q)
=
\klinv\!\left(
p_{\mathrm{cert}},
\varepsilon_{pb}^{\mathrm{cert}}(Q)
\right)
\]
such that
\[
B_{\mathrm{ana}}(Q)
\le
B_{\mathrm{cert}}(Q)
\le
B_{\mathrm{ana}}(Q)+\eta_{num}
=
B_{\mathrm{env}}(Q).
\]
If \(p_{\mathrm{cert}}=1\), then
\[
B_{\mathrm{ana}}(Q)=1,
\]
so the routine returns
\[
B_{\mathrm{cert}}(Q)=1.
\]
If \(p_{\mathrm{cert}}<1\), then
\(q\mapsto\kl(p_{\mathrm{cert}}\|q)\) is continuous and strictly
increasing on \([p_{\mathrm{cert}},1)\), with limit \(+\infty\) as
\(q\uparrow1\). By Assumption~\ref{ass:certified-klinv}, the certified
inversion routine returns \(B_{\mathrm{cert}}(Q)\) within additive
tolerance \(\eta_{num}\). In the exact-real bisection model, this requires
\[
\left\lceil\log_2(1/\eta_{num})\right\rceil
\]
steps up to harmless constants. In the bit model, the comparisons
\[
\kl(p_{\mathrm{cert}}\|q)\le\varepsilon_{pb}^{\mathrm{cert}}
\]
must be performed with certified or outward-rounded interval arithmetic.
```

---

# 5. Fix the comparison theorem (p=1) statement

This false statement is still present:

```latex
\kl(1\|q)=+\infty for q<1
```

Replace the (p=1) part of the equality analysis by:

```latex
The case \(p=1\) is immediate from the definition of \(\klinv\). The
feasible set is
\[
[1,1]=\{1\},
\]
so
\[
\klinv(1,\varepsilon)=1.
\]
Therefore, for every \(\varepsilon>0\),
\[
\klinv(1,\varepsilon)
=
1
<
1+\sqrt{\varepsilon/2}.
\]
This argument does not rely on the false statement that
\(\kl(1\|q)=+\infty\) for \(q<1\). In fact,
\[
\kl(1\|q)=\ln(1/q)
\]
for \(q\in(0,1]\).
```

Also replace the empirical non-vacuity remark by:

```latex
\begin{remark}[Empirical non-vacuity]
At theorem level, formal non-vacuity is carried by the explicit
five-configuration ImageNet family in Section~\ref{sec:empirical}, where
all five displayed returned certified endpoints satisfy
\[
B_{\mathrm{cert}}<1.
\]
Since on the certificate event
\[
L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda),
\]
this is the directly computable non-vacuity condition. The larger MNIST
and ImageNet sweeps remain supplementary plug-in evidence unless their
Monte Carlo, KL, numerical, and familywise confidence budgets are included
in the same simultaneous certificate.
\end{remark}
```

And in Step 3 replace:

```latex
where all five displayed formal certificates satisfy $B_{\mathrm{cert}}<1$
```

by:

```latex
where all five displayed returned certified endpoints satisfy
\[
B_{\mathrm{cert}}<1.
\]
```

---

# 6. Fix Criterion 3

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

# 7. Replace Direct Monotonicity

This is the biggest remaining semantic issue. Your current direct monotonicity section still defines

[
B_{\mathrm{cert}}(\lambda)
==========================

\klinv(\cdot,\cdot)+\eta_{num}(\lambda),
]

but under the new notation this is

[
B_{\mathrm{env}}(\lambda),
]

not (B_{\mathrm{cert}}(\lambda)).

Replace the whole Direct Monotonicity section by:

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

# 8. Patch the Master Theorem

In the item list, replace

```latex
\item $B_{\mathrm{cert}}(\lambda)$ be the formal numerical certificate envelope from Corollary~\ref{cor:certificate-numerical},
```

by:

```latex
\item \(B_{\mathrm{cert}}(\lambda)\) be the returned certified numerical
endpoint from Corollary~\ref{cor:certificate-numerical}, satisfying
\[
B_{\mathrm{ana}}(\lambda)
\le
B_{\mathrm{cert}}(\lambda)
\le
B_{\mathrm{env}}(\lambda),
\]
```

Replace the part (I) heading:

```latex
\textbf{Formal non-vacuity.}
```

by:

```latex
\textbf{Certified non-vacuity.}
```

Replace:

```latex
Consequently, if the computed values satisfy
```

by:

```latex
Consequently, if the returned certified values satisfy
```

Replace part (II):

```latex
All numerical certificate values $B_{\mathrm{cert}}^{num}(\lambda)$ and all audit intervals $I_\lambda$ are computable in polynomial time.
```

by:

```latex
All returned certificate values \(B_{\mathrm{cert}}(\lambda)\) and all
audit intervals \(I_\lambda\) are computable in polynomial time.
```

Replace the final consequence:

```latex
Consequently, any explicit realized family $\Lambda$ for which all computed formal certificates are strictly below $1$ and for which the audit-certified Kendall lower bound meets the chosen threshold $\tau_0$ is a rigorous witness family for the three closure criteria.
```

by:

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

In the proof, replace:

```latex
Let $U$ denote the aggregate certificate-computation randomness appearing in the realized certificate values $\{B_{\mathrm{cert}}(\lambda):\lambda\in\Lambda\}$.
```

by:

```latex
Let \(U\) denote the aggregate certificate-computation randomness appearing
in the returned certificate values
\[
\{B_{\mathrm{cert}}(\lambda):\lambda\in\Lambda\}.
\]
```

A cleaner master-proof event definition is:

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

Then define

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

This avoids unpacking the PAC-Bayes, Monte Carlo, and numerical events again inside the master theorem.

---

# 9. Patch the familywise-confidence remark

Replace:

```latex
Decreasing these budgets may enlarge the formal certificates through the PAC-Bayes and Monte Carlo tolerances, so the certificates should then be recomputed with the new allocation.
```

by:

```latex
Decreasing these budgets may enlarge the returned certified endpoints
through the PAC-Bayes and Monte Carlo tolerances, so the certificate values
should then be recomputed with the new allocation.
```

---

## Bottom line

This uploaded version is **still not using the new notation consistently**. The biggest remaining fixes are:

[
B_{\mathrm{cert}}^{num}
\quad\text{must be removed everywhere},
]

[
B_{\mathrm{cert}}
\quad\text{must mean the returned certified endpoint},
]

and

[
B_{\mathrm{env}}
================

B_{\mathrm{ana}}+\eta_{num}
\quad\text{must replace every old use of (B_{\mathrm{cert}}) as the formal envelope}.
]

The most important sections to fix are the **certificate corollary**, **polynomial-time theorem**, **direct monotonicity theorem**, and **master theorem**.

