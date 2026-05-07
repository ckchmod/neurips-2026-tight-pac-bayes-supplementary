# Sync Plan Agent S1 — Full Paper vs Proof Note divergences

Scope: propose edits to
`/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex`
(1386 lines) so that it carries the same Tier-1/2/3 content applied to
`/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex`
(1149 lines) in commit `0a8a7a2` on branch `phase24-route-a-refresh`.

No files are edited in this report; all line numbers refer to the current
state of each file. The audit-side closure step is explicitly out of scope.

---

## Label reconciliation table (proof note → full paper)

The two documents use distinct labeling conventions. Every verbatim copy
must be rewritten against this map.

| Concept | Proof note label | Full paper label |
|---|---|---|
| PAC-Bayes-kl (cited) | `thm:pac-bayes-kl` | `thm:pac-bayes-kl` (same) |
| Analytic certificate envelope | `thm:certificate` | `thm:certificate` (same) |
| Returned numerical certificate | `cor:certificate-numerical` | `cor:certificate-numerical` (same) |
| Numerical-remark | `rem:numerical` | (no counterpart — absent) |
| Polynomial-time computability | `thm:polytime` | **`thm:poly-time`** |
| Pinsker | `lem:pinsker` | `lem:pinsker` (same) |
| Strict Pinsker | `lem:strict-pinsker` | `lem:strict-pinsker` (same) |
| Maurer constant dominance | `lem:maurer` (main text) | **`lem:maurer-dominance`** (in Appendix C) |
| Comparison / non-vacuity | **`thm:comparison`** | **`thm:non-vacuity`** |
| `klinv` monotonicity in ε (main text) | `thm:mono-eps` | (no main-text theorem; Appendix only) |
| `klinv` monotonicity in p (main text) | `thm:mono-p` | (no main-text theorem; Appendix only) |
| `klinv` monotonicity in q (main text) | `thm:mono-q` | (no main-text theorem; Appendix only) |
| Same lemmas — appendix version | (only one copy in note) | `lem:kl-mono-q`, `lem:klinv-mono-eps`, `lem:klinv-mono-p` (Appendix A) |
| Criterion 3 definition | `def:criterion3` | `def:criterion3` (same) |
| Kendall τ lower bound | `thm:kendall` | `thm:kendall` (same) |
| Direct monotonicity | `thm:monotonicity` | `thm:monotonicity` (same) |
| Master Theorem | `thm:master` | `thm:master` (same) |
| Tighter familywise remark | `rem:tighter` | `rem:tighter` (same) |
| KL=0 structural role (new, T3-A) | `rem:kl-zero-role` | (absent — must be added) |
| Formal-witness numerical remark | `rem:formal-witness` | (absent — full paper does not have an EfficientNet-B0 numerical walkthrough; proof note has it) |
| Legacy statistical certification | `rem:rank-certification` | `rem:rank-certification` (same) |
| Witness manifest | `app:witness-manifest` | `app:witness-manifest` (same, but demoted to a full appendix) |

Important structural difference: the full paper keeps all monotonicity
`klinv` lemmas in Appendix A (`app:monotonicity`, lines 1025–1066), uses
them inside the body as forward references, and does **not** have
numbered body-level monotonicity theorems. The proof note puts these as
body-level `thm:mono-q/eps/p`. Several Tier-2 fixes therefore land in
**Appendix A** of the full paper rather than in the body, unlike in the
proof note.

A second structural difference: the full paper has **full proof
appendices** (Appendix B `app:certificate`, Appendix C `app:comparison`,
Appendix E `app:kendall`, Appendix F `app:monotonicity-thm`) whose
contents mirror the main-text proofs of the proof note. Several Tier-2
fixes therefore need to be applied in **both** the body and the matching
appendix; otherwise the body and the appendix will diverge.

---

## Per-fix sync plan

---

### T1-A — Split strict-inequality conditions per-link

**Proof note location (lines 426–437)**. `thm:comparison` statement now
reads:

```
\begin{theorem}[Comparison theorem and non-vacuity]
\label{thm:comparison}
... B_{\kl}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Mc}},
with strict first inequality for all $n_1\ge 1$ (by Lemma~\ref{lem:strict-pinsker},
since $C_{\mathrm{Ma}}(n_1,\delta)=\ln(2\sqrt{n_1}/\delta)>0$ for all
$\delta\in(0,1)$ and $n_1\ge 1$, hence $\varepsilon_{\mathrm{Ma}}>0$),
and strict second inequality for $n_1\ge 2$ (by Lemma~\ref{lem:maurer}).
\end{theorem}
```

**Full paper target location (lines 259–271)**. Currently reads:

```
\begin{theorem}[Comparison theorem and non-vacuity]
\label{thm:non-vacuity}
... B_{\kl}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Mc}},
with strict inequalities for $n_1 \ge 2$ (the first by kl-inversion vs.\ Pinsker,
the second by Maurer vs.\ McAllester constants).
The proof chains Pinsker's inequality, a Maurer-vs-McAllester constant comparison,
and the strict comparison inequality (proof in Appendix~\ref{app:comparison}).
\end{theorem}
```

**Sync action**: ADAPT (same replacement content, but use full-paper
label `lem:maurer-dominance` in place of `lem:maurer`, and keep the
"proof in Appendix~\ref{app:comparison}" sentence intact).

**Proposed text edit**:

```
... with strict first inequality for all $n_1\ge 1$ (by
Lemma~\ref{lem:strict-pinsker}, since $C_{\mathrm{Ma}}(n_1,\delta)=\ln(2\sqrt{n_1}/\delta)>0$
for all $\delta\in(0,1)$ and $n_1\ge 1$, hence $\varepsilon_{\mathrm{Ma}}>0$),
and strict second inequality for $n_1\ge 2$ (by
Lemma~\ref{lem:maurer-dominance}).
The proof chains Pinsker's inequality, a Maurer-vs-McAllester constant comparison,
and the strict comparison inequality (proof in Appendix~\ref{app:comparison}).
```

**Secondary**: appendix body proof (Appendix C, lines 1189–1195).
Line 1191 currently reads `B_{\kl}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Ma}} < B_{\sqrt{}}^{\mathrm{Mc}} \quad (n_1 \ge 2).` This over-states strictness of the first inequality at n₁=1 where it actually is strict too (Lemma strict-pinsker) provided C_Ma>0, but states `\le` — mirror the per-link split here as well:

```
B_{\kl}^{\mathrm{Ma}} < B_{\sqrt{}}^{\mathrm{Ma}} < B_{\sqrt{}}^{\mathrm{Mc}} \quad (n_1 \ge 2),
\qquad
B_{\kl}^{\mathrm{Ma}} < B_{\sqrt{}}^{\mathrm{Ma}} = B_{\sqrt{}}^{\mathrm{Mc}} \quad (n_1 = 1).
```

This aligns the appendix with the corrected theorem statement and with the proof note (proof note lines 465–483).

---

### T1-B — Pretraining-sample disjointness for P_λ

**Proof note location (line 780)**. Reads:

```
Thus $P_\lambda$ is independent of $(S_1,T)$ --- indeed it may be regarded as
the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$,
provided the pretraining data used to produce the reference weights
$w_\lambda^{\mathrm{ref}}$ is disjoint from $(S_0,S_1,T)$. In our experiments,
$(S_0,S_1,T)$ is the seed-$123$ partition of the ImageNet-1K validation split
($20{,}000/15{,}000/15{,}000$ of the $50{,}000$ images), while every
$w_\lambda^{\mathrm{ref}}$ is pretrained on the disjoint ImageNet-1K training split
($\sim 1.28$M images), so this convention holds.
```

**Full paper target location (lines 519–527, §6.1)**. Currently reads:

```
Because the witness regime uses no fine-tuning, the posterior-selection rule
performs no $S_1$-dependent update and returns the same Gaussian:
Q_\lambda = P_\lambda.
Thus $P_\lambda$ is independent of $(S_1,T)$ --- indeed it may be regarded as
the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$ --- and
\KL(Q_\lambda\|P_\lambda)=0 for all $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$.
```

**Sync action**: COPY (with one trailing-em-dash adjustment). The full
paper has almost the same sentence but stops before the `provided ...`
clause. Add the disjointness statement + the seed-123 / train-1.28M fact
verbatim from the proof note.

**Proposed text edit** (replace the `--- and \KL ...` trailing block):

```
Thus $P_\lambda$ is independent of $(S_1,T)$ --- indeed it may be regarded as
the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$, provided
the pretraining data used to produce the reference weights
$w_\lambda^{\mathrm{ref}}$ is disjoint from $(S_0,S_1,T)$. In our experiments,
$(S_0,S_1,T)$ is the seed-$123$ partition of the ImageNet-1K validation split
($20{,}000/15{,}000/15{,}000$ of the $50{,}000$ images), while every
$w_\lambda^{\mathrm{ref}}$ is pretrained on the disjoint ImageNet-1K training
split ($\sim 1.28$M images), so this convention holds. Consequently
\KL(Q_\lambda\|P_\lambda)=0 for all $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$.
```

---

### T1-C — Certificate-side MC independence of audit sample T (Setup)

**Proof note location (line 84, §Setup)**. Reads:

```
All certificate-side Monte Carlo randomness (the i.i.d.\ draws
$\theta_{\lambda,j}\sim Q_\lambda$ used to form $\hat L_{S_1}^{(m)}$, and any
other randomness appearing in the computation of $B_{\mathrm{cert}}$) is
generated independently of the audit sample $T$ conditional on $(S_0,S_1)$.
This convention discharges the ``$U$ independent of $T$ conditional on
$(S_0,S_1)$'' hypothesis of Theorem~\ref{thm:kendall} when applied in the
Master Theorem.
```

**Full paper target location (lines 134–143, §Preliminaries / Setup)**.
The full paper's setup paragraph does not currently declare this
independence. Line 136:

```
A training sample $S = ((x_1, y_1), \dots, (x_n, y_n)) \sim \cD^n$ is split
as $S = S_0 \cup S_1$ with $|S_1| = n_1$. The prior is constructed from $S_0$
... For predictive-tightness certification we additionally use an audit sample
$T=((x'_1,y'_1),\dots,(x'_{n_2},y'_{n_2}))\sim \cD^{n_2}$, independent of
$(S_0,S_1)$. Let $h_\theta : \cX \to \cY$ ...
```

**Sync action**: COPY verbatim (labels are identical: both use `thm:kendall`).

**Proposed text edit**: insert the independence sentence immediately
after "independent of $(S_0,S_1)$.", before "Let $h_\theta : \cX \to \cY$":

```
... independent of $(S_0,S_1)$. All certificate-side Monte Carlo randomness
(the i.i.d.\ draws $\theta_{\lambda,j}\sim Q_\lambda$ used to form
$\hat L_{S_1}^{(m)}$, and any other randomness appearing in the computation of
$B_{\mathrm{cert}}$) is generated independently of the audit sample $T$
conditional on $(S_0,S_1)$. This convention discharges the ``$U$ independent
of $T$ conditional on $(S_0,S_1)$'' hypothesis of Theorem~\ref{thm:kendall}
when applied in the Master Theorem. Let $h_\theta : \cX \to \cY$ ...
```

---

### T1-D — MC-audit Bonferroni α-split with t_H

**Proof note location (lines 838–861, §9.1, new paragraph
"Monte Carlo audit Bonferroni split.")**. Proof note adds a full
Bonferroni split: choose `α_H > 0` and `{δ_audit,mc,λ}` with
`α_H + Σ δ_audit,mc,λ ≤ α`, redefine `t_H = √(ln(2M/α_H)/(2n_2))`,
and use padded intervals with `t_H + ε_audit,mc(λ)`.

**Full paper target location (lines 549–571, §6.1 "Audit-set intervals")**.
The full paper already handles the MC case but **without the α-split**:
it uses the same `t` (not `t_H`) for the Hoeffding part, and merely
adds `ε_audit,mc(λ)` with its own failure probability
`δ_audit,mc,λ`. Specifically (lines 563–571):

```
Then use the padded simultaneous intervals
I_\lambda = [ max{0, hat L_T^{(m_a)}(Q_\lambda) - t - ε_audit,mc(λ)} , ... ]
```

**Sync action**: EXPAND. The full paper needs to be rewritten to carry
both the un-split exact-audit case and the split Monte Carlo case, so
the familywise α covers both Hoeffding and MC events. This is the
canonical Bonferroni handling and also removes the silent double-use of
α.

**Proposed text edit** (replace lines 558–571):

```
\paragraph{Monte Carlo audit Bonferroni split.}
When the audit Gibbs losses are Monte Carlo approximated, the total audit
failure budget $\alpha$ must be split between the Hoeffding concentration of
the $n_2$ audit samples (each $\hat L_T(Q_\lambda)$ around $L_\cD(Q_\lambda)$)
and the Monte Carlo concentration of the $m_a$ posterior samples (each
$\hat L_T^{(m_a)}(Q_\lambda)$ around $\hat L_T(Q_\lambda)$). Choose $\alpha_H>0$
and $\{\delta_{\mathrm{audit,mc},\lambda}\}_{\lambda\in\Lambda}$ with
\[
\alpha_H+\sum_{\lambda\in\Lambda}\delta_{\mathrm{audit,mc},\lambda}\le \alpha,
\]
and replace the Hoeffding radius by $t_H=\sqrt{\ln(2M/\alpha_H)/(2n_2)}$. Let
$\hat L_T^{(m_a)}(Q_\lambda):=\frac{1}{m_a}\sum_{j=1}^{m_a}\hat L_T(h_{\theta_{\lambda,j}})$
with $\theta_{\lambda,j}\stackrel{\mathrm{iid}}{\sim}Q_\lambda$, and pick
$m_a$ large enough that Hoeffding on the Monte Carlo draws gives, for each
$\lambda\in\Lambda$, a certified half-width $\varepsilon_{\mathrm{audit,mc}}(\lambda)$
satisfying $\Pr(|\hat L_T^{(m_a)}(Q_\lambda)-\hat L_T(Q_\lambda)|\le \varepsilon_{\mathrm{audit,mc}}(\lambda))\ge 1-\delta_{\mathrm{audit,mc},\lambda}$.
By union bound over the $M$ Hoeffding events and the $M$ Monte Carlo events,
the simultaneous audit event has failure probability at most
$\alpha_H+\sum_\lambda \delta_{\mathrm{audit,mc},\lambda}\le\alpha$.
Then use the padded simultaneous intervals
\[
I_\lambda = \left[
\max\!\left\{0,\hat L_T^{(m_a)}(Q_\lambda)-t_H-\varepsilon_{\mathrm{audit,mc}}(\lambda)\right\},
\min\!\left\{1,\hat L_T^{(m_a)}(Q_\lambda)+t_H+\varepsilon_{\mathrm{audit,mc}}(\lambda)\right\}
\right].
\]
(In the exact-audit regime, $\alpha_H=\alpha$ and
$\delta_{\mathrm{audit,mc},\lambda}=0$, so $t_H=t$ and the padded intervals
reduce to the unpadded Hoeffding intervals above.)
```

---

### T1-E — Equality analysis in comparison Step 1 bridging

**Proof note location (lines 451–463)**. Reads (relevant addition):

```
For $\varepsilon > 0$ and $p \in (0,1)$: Pinsker's inequality is strict when
$q^* > p$, which holds because $\varepsilon > 0$ and the unique solution of
$\kl(p\|q^*)=\varepsilon$ on $[p,1)$ (established in the proof of
Theorem~\ref{thm:mono-eps}) is strictly above $p$. Since
$\kl(p\|q) > 2(p-q)^2$ for $q\ne p$ with $p\in(0,1)$
(Lemma~\ref{lem:strict-pinsker}), the bound is strict. The case $p=0$ is also
strict. Define g(q) := -ln(1-q) - 2q^2 ... then g(q)>0 for every q in (0,1) ...
The case $p = 1$: \klinv(1,\varepsilon) = 1 (since ... only q=1 is feasible) ...
```

**Full paper target location (lines 1167–1175, Appendix C)**. Current
appendix body already has a brief version but does NOT explicitly
justify `q*>p` or `klinv(1,ε)=1`:

```
\emph{Equality analysis.} If $\varepsilon = 0$, then $\kl(p\|q^*) = 0$ forces
$q^* = p$, giving equality. For $\varepsilon > 0$ and $p \in [0,1)$, we have
$q^*>p$, so Lemma~\ref{lem:strict-pinsker} makes the Pinsker step strict.
The boundary case $p = 1$ gives $\klinv(1,\varepsilon) = 1 < 1 + \sqrt{\varepsilon/2}$
for $\varepsilon > 0$.
```

**Sync action**: EXPAND. The full paper's one-liner for `q*>p` is
correct but relies on `[0,1)` and does not separately handle the
`p=0` strict case (the proof note's `g(q)` diversion) and does not
spell out why `klinv(1,ε)=1`. Insert the bridging sentences.

**Proposed text edit** (replace the "Equality analysis" block in Appendix C, lines 1174–1175):

```
\emph{Equality analysis.} If $\varepsilon = 0$, then $\kl(p\|q^*) = 0$ forces
$q^* = p$, giving equality. For $\varepsilon > 0$ and $p \in (0,1)$: Pinsker's
inequality is strict when $q^* > p$, which holds because $\varepsilon > 0$ and
the unique solution of $\kl(p\|q^*)=\varepsilon$ on $[p,1)$ (established in the
proof of Lemma~\ref{lem:klinv-mono-eps}) is strictly above $p$. Since
$\kl(p\|q) > 2(p-q)^2$ for $q\ne p$ with $p\in(0,1)$
(Lemma~\ref{lem:strict-pinsker}), the bound is strict. The case $p=0$ is also
strict: define $g(q):=-\ln(1-q)-2q^2$ on $[0,1)$; then $g(0)=0$ and
$g'(q)=\frac{1}{1-q}-4q=\frac{(2q-1)^2}{1-q}\ge 0$ (positive except at
$q=\tfrac12$), so $g(q)>0$ for $q\in(0,1)$, i.e.\ $\kl(0\|q)>2q^2$. The case
$p=1$: $\klinv(1,\varepsilon)=1$ since $\kl(1\|q)=+\infty$ for $q<1$ makes
$q=1$ the only feasible point, hence $\klinv(1,\varepsilon)=1<1+\sqrt{\varepsilon/2}$
for $\varepsilon>0$.
```

Note the label swap: proof note cites `thm:mono-eps`; in the full paper
this lemma lives in Appendix A as `lem:klinv-mono-eps`.

---

### T1-F — Family-selection protocol + Λ^(4) reframing as corollary

**Proof note locations**:
- Protocol paragraph at lines 766–767 ("Family-selection protocol.")
- Λ^(4) reframing at lines 903–921 ("Perfect-order deterministic-restriction
  corollary.")
- Existential witness branch at lines 923–926

Key new content:

```
\paragraph{Family-selection protocol.}
The displayed family $\Lambda_{\mathrm{Img}}^{(5)}$ was fixed by the following
pre-registered selection rule, applied before any audit computation on $T$:
(i)~take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per
architecture family over the larger $\Lambda_{80}$ sweep ... (ii)~add
ResNet-18 as a legacy Classic-CNN depth comparison. Step~(i) is measurable
with respect to $(S_0,S_1)$ only ... (absorbed into the auxiliary non-audit
randomness $U$ of Theorem~\ref{thm:kendall}) and independent of the audit
sample $T$; Theorem~\ref{thm:kendall}'s ``fixed finite family'' clause is to
be read conditional on $(S_0,S_1,U)$, under which $\Lambda_{\mathrm{Img}}^{(5)}$
is deterministic.
```

And:

```
\paragraph{Perfect-order deterministic-restriction corollary.}
On the same audit event $E_{\mathrm{audit}}$ that delivers the simultaneous
coverage $1-\alpha$ for $\Lambda_{\mathrm{Img}}^{(5)}$, restricting attention
to the $4$-configuration subset ... all of which are certified concordant on
$E_{\mathrm{audit}}$ ... This is a deterministic restriction of the
$\Lambda_{\mathrm{Img}}^{(5)}$ audit conclusion (the choice of subset is
deterministic once the audit intervals have been observed) and inherits the
familywise confidence $1-\alpha$ without additional probability cost; it is
not a separate pre-registered theorem-level witness family but a post-hoc
corollary on the already-covered event.
```

And:

```
\paragraph{Existential witness branch.}
Because the open problem is existential, $\Lambda_{\mathrm{Img}}^{(5)}$
serves as the theorem-level witness once the corresponding audit-side
separation condition is discharged, yielding Criterion~3 at threshold
$\tau_0^{(5)}=0.8$; the $\Lambda_{\mathrm{Img}}^{(4)}$ restriction then gives
the sharper observational value $\tau_a=1$ on the same audit event ... as a
corollary, not as a separate pre-registered witness.
```

**Full paper target locations**:

1. §6.1 around lines 502–512 — no Family-selection protocol paragraph exists.
2. §6.1 lines 589–598 — currently calls Λ^(4) a "Perfect-order subfamily" (paragraph header) rather than a deterministic-restriction corollary, and its "Existential witness branch" paragraph (lines 597–598) still implies both families are separately pre-registered:

```
\paragraph{Existential witness branch.}
Because the open problem is existential, either explicit family may serve as
the theorem-level witness once its corresponding audit-side separation
condition is discharged. Concretely, $\Lambda_{\mathrm{Img}}^{(5)}$ yields
Criterion~3 at threshold $\tau_0^{(5)}=0.8$, while the stricter subfamily
$\Lambda_{\mathrm{Img}}^{(4)}$ yields Criterion~3 at threshold $\tau_0^{(4)}=1$.
```

3. Conclusion lines 997–1013 — currently says "a four-configuration subfamily attains perfect certified rank agreement" without the "on the same audit event" deterministic-restriction framing.
4. Appendix `app:witness-manifest` line 1205: "Its four-element perfect-order subfamily is" — should be reframed as "The deterministic-restriction corollary uses the four-element subset ..."
5. §1.1 Table 1 (`tab:summary`) row 3 (line 101): currently reads "τ_a ≥ 0.8 on Λ^(5) once audit intervals are exact / sufficiently sharp; τ_a=1 on Λ^(4) under stronger separation" — phrasing suggests Λ^(4) is a separate witness. Needs slight reword.
6. §7 Table 4 (`tab:criteria`) row 3 (line 679): same phrasing issue.

**Sync action**: EXPAND + ADAPT across five locations.

**Proposed text edits**:

(a) **Insert Family-selection protocol paragraph** into full paper §6.1, after line 512 ("For these five witnesses, the displayed certificate parameters are $m=10,...$"). Copy verbatim from proof note lines 766–767. (Label `thm:kendall` is identical.)

(b) **Replace the §6.1 "Perfect-order subfamily" paragraph** (lines 589–595) with the proof note's "Perfect-order deterministic-restriction corollary" (lines 903–921), verbatim. Labels `\Lambda_{\mathrm{Img}}^{(4)}` and `E_{\mathrm{audit}}` are identical; the only cross-ref inside this block is to Section~\ref{sec:empirical}, which needs no change (sections have the same name in both).

(c) **Replace the §6.1 "Existential witness branch" paragraph** (lines 597–598) with the proof note version (lines 923–926):

```
\paragraph{Existential witness branch.}
Because the open problem is existential, $\Lambda_{\mathrm{Img}}^{(5)}$
serves as the theorem-level witness once the corresponding audit-side
separation condition is discharged, yielding Criterion~3 at threshold
$\tau_0^{(5)}=0.8$; the $\Lambda_{\mathrm{Img}}^{(4)}$ restriction then gives
the sharper observational value $\tau_a=1$ on the same audit event
(Definition~\ref{def:criterion3} threshold $\tau_0^{(4)}=1$) as a corollary,
not as a separate pre-registered witness.
```

(d) **Conclusion** (lines 1010–1013): change "A four-configuration subfamily attains perfect certified rank agreement" to "On the same audit event, the deterministic-restriction corollary to the four-configuration subset $\Lambda_{\mathrm{Img}}^{(4)}$ further yields perfect certified rank agreement, $\tau_a(B_{\mathrm{cert}},L_{\mathcal D})\big|_{\Lambda_{\mathrm{Img}}^{(4)}}=1$, as a post-hoc observation without additional probability cost."

(e) **Appendix `app:witness-manifest`** (lines 1205–1208): replace "Its four-element perfect-order subfamily is" with:

```
The deterministic-restriction corollary uses the four-element subset
$\Lambda_{\mathrm{Img}}^{(4)}=\{\text{ConvNeXt-Large},\text{Swin-Tiny},\text{EfficientNet-B0},\text{ResNet-18}\}\times\{\sigma=0.001\}$,
which is not a separate pre-registered witness family but a post-hoc
restriction on the $\Lambda_{\mathrm{Img}}^{(5)}$ audit event.
```

(f) **Table 1 `tab:summary` row 3** (line 101): change last column from
"$\tau_a\ge 0.8$ on $\Lambda_{\mathrm{Img}}^{(5)}$ once audit intervals are exact / sufficiently sharp; $\tau_a=1$ on $\Lambda_{\mathrm{Img}}^{(4)}$ under stronger separation"
to
"$\tau_a\ge 0.8$ on $\Lambda_{\mathrm{Img}}^{(5)}$; $\tau_a=1$ on the deterministic-restriction corollary $\Lambda_{\mathrm{Img}}^{(4)}$".

(g) **Table 4 `tab:criteria` row 3** (line 679): parallel reword — "$\tau_a=1$ on $\Lambda_{\mathrm{Img}}^{(4)}$" → "$\tau_a=1$ on deterministic-restriction corollary $\Lambda_{\mathrm{Img}}^{(4)}$".

---

### T1-G — Scope caveat about sample-split Gibbs limitation (§Open Problem / §1)

**Proof note location (line 78, §Open Problem)**. Reads:

```
\emph{Scope caveat.} The present package resolves the three criteria within
the sample-split Gibbs-predictor setting. A stronger program would replace
the sample-split with a full-data PAC-Bayes regime and add an explicit
transfer theorem from Gibbs risk to the corresponding deterministic
predictor; this is separate from the theorem chain established here and is
discussed only briefly in the Conclusion.
```

**Full paper target location**. The full paper has an analogous but
weaker Discussion section (§8.2 "Beyond the present sample-split Gibbs
framework", lines 984–986) and a Conclusion sentence (line 1017), but
has **no caveat in the Introduction / §1**. The closest location is §1.1
around line 89 (end of the "Our Contribution" bullets):

```
Validity is universal over all admissible prior-posterior pairs with finite
KL inside this sample-split setup; polynomial-time computability
(Theorem~\ref{thm:poly-time}) additionally requires that one can draw
$\theta\sim Q$ and compute a certified upper bound ...
```

**Sync action**: COPY (single label swap — the Conclusion is `§9` rather than a labelled `\S`, but the note just says "the Conclusion" which remains correct in both files).

**Proposed text edit**: insert directly after line 89:

```
\emph{Scope caveat.} The present package resolves the three criteria within
the sample-split Gibbs-predictor setting. A stronger program would replace
the sample-split with a full-data PAC-Bayes regime and add an explicit
transfer theorem from Gibbs risk to the corresponding deterministic
predictor; this is separate from the theorem chain established here and is
discussed only briefly in the Discussion and Conclusion (Section~\ref{sec:discussion}).
```

(Adapted to reference `sec:discussion`, which exists in the full paper
and does not exist in the proof note.)

---

### T2-A — Strict Pinsker q=1 case

**Proof note location (line 397)**. Reads:

```
For $q=1$ and $p<1$, $\kl(p\|1)=+\infty > 2(1-p)^2$ directly. The case $p=1$
is vacuous because $q\in[p,1]$ forces $q=1$.
```

**Full paper target location (lines 311–327, `lem:strict-pinsker`)**. The
full paper's proof currently says:

```
Thus $\kl(p\|q)>2(q-p)^2$ for all $p<1$ and $q>p$. The case $p=1$ is vacuous
because $q\in[p,1]$ forces $q=1$.
```

The **q=1, p<1** case is missing (the proof says "q>p" but never
separately handles `q=1`, even though `q∈[p,1]`).

**Sync action**: COPY (one-sentence insertion).

**Proposed text edit** (line 326, between `q>p` and `The case $p=1$`):

```
Thus $\kl(p\|q)>2(q-p)^2$ for all $p<1$ and $q\in(p,1)$. For $q=1$ and $p<1$,
$\kl(p\|1)=+\infty > 2(1-p)^2$ directly. The case $p=1$ is vacuous because
$q\in[p,1]$ forces $q=1$.
```

---

### T2-B — Pinsker boundary extension

**Proof note location (line 371)**. Proof note's `lem:pinsker` proof now
ends with:

```
For $p\in\{0,1\}$ with $q\in(0,1)$, continuity of $p\mapsto\kl(p\|q)$ on $[0,1]$
gives the inequality by limits. For $q\in\{0,1\}$ with $p\ne q$,
$\kl(p\|q)=+\infty$ and the inequality is immediate; for $p=q\in\{0,1\}$,
both sides vanish.
```

**Full paper target location (lines 291–301, `lem:pinsker` proof)**. Currently ends with:

```
f(p) \ge \tfrac{1}{2} \cdot 4 \cdot (p-q)^2 = 2(p-q)^2.
Extension to boundaries by continuity.
\end{proof}
```

**Sync action**: EXPAND. Replace the terse "Extension to boundaries by
continuity." with the proof note's explicit boundary paragraph.

**Proposed text edit** (line 300): replace "Extension to boundaries by continuity." with:

```
For $p\in\{0,1\}$ with $q\in(0,1)$, continuity of $p\mapsto\kl(p\|q)$ on
$[0,1]$ gives the inequality by limits. For $q\in\{0,1\}$ with $p\ne q$,
$\kl(p\|q)=+\infty$ and the inequality is immediate; for $p=q\in\{0,1\}$,
both sides vanish.
```

---

### T2-C — Monotonicity thm:mono-p Case 2 at p=0

**Proof note location (line 156)**. Reads:

```
At $p = 0$ the conclusion $\kl(0\|q) \ge \kl(p'\|q)$ follows from continuity of
$p\mapsto \kl(p\|q)$ on $[0,q)$ combined with this strict decrease: letting
$p\downarrow 0$ in $\kl(p\|q)\ge \kl(p'\|q)$ for $p\in(0,p')$.
```

**Full paper target location (line 1063, Appendix A
`lem:klinv-mono-p`)**. Currently reads:

```
Indeed, for $p \in (0,q)$ the partial derivative ... is strictly negative ...;
at $p = 0$ the conclusion $\kl(0\|q) \ge \kl(p'\|q)$ follows by continuity of
$p \mapsto \kl(p\|q)$ at $p = 0$.
```

The full paper version has a shorter sentence; the proof note spells out
the "combined with strict decrease: letting p↓0" mechanism explicitly.

**Sync action**: ADAPT (one-sentence expansion).

**Proposed text edit** (replace "at $p = 0$ ... at $p=0$."):

```
at $p = 0$ the conclusion $\kl(0\|q) \ge \kl(p'\|q)$ follows from continuity of
$p\mapsto \kl(p\|q)$ on $[0,q)$ combined with this strict decrease: letting
$p\downarrow 0$ in $\kl(p\|q)\ge \kl(p'\|q)$ for $p\in(0,p')$.
```

---

### T2-D — Certificate theorem Hoeffding+tower clarification

**Proof note location (line 254)**. Reads (Hoeffding step):

```
Then $\Pr(E_{mc}^c\mid S_0)\le \delta_{mc}$ by Hoeffding conditional on
$(S_0,S_1)$ --- since the $m$ draws $\theta_j$ are i.i.d.\ from
$Q=\mathcal Q(S_0,S_1)$ given $(S_0,S_1)$ --- followed by the tower property
to marginalize over $S_1$.
```

**Full paper target location (Appendix B, `app:certificate`, line 1107)**.
Currently reads:

```
where the $E_{mc}$ bound uses the tower property:
$\Pr(E_{mc}^c \mid S_0) = \E[\Pr(E_{mc}^c \mid S_1, Q) \mid S_0] \le \delta_{mc}$,
since $\Pr(E_{mc}^c \mid S_1, Q) \le 2e^{-2m\varepsilon_{mc}^2} \le \delta_{mc}$ by
Hoeffding's inequality and the choice
$m \ge \ln(2/\delta_{mc})/(2\varepsilon_{mc}^2)$.
```

The appendix version is already fairly explicit — it states the tower
step and the Hoeffding conditional-on-$(S_1,Q)$ step explicitly. The
proof note's phrasing is slightly different (conditions on $(S_0,S_1)$
and emphasizes the i.i.d. draws from $Q=\mathcal Q(S_0,S_1)$), but the
content is equivalent.

**Sync action**: ADAPT — harmonize wording to emphasize "the m draws
θ_j are i.i.d. from $Q=\mathcal Q(S_0,S_1)$ given $(S_0,S_1)$". This is
tighter and closer to the proof note. Rewrite slightly:

**Proposed text edit** (replace line 1107):

```
where the $E_{mc}$ bound uses the tower property: conditional on $(S_0,S_1)$,
the $m$ Monte Carlo draws $\theta_j$ are i.i.d.\ from
$Q=\mathcal Q(S_0,S_1)$, so by Hoeffding's inequality
$\Pr(E_{mc}^c \mid S_0,S_1) \le 2e^{-2m\varepsilon_{mc}^2} \le \delta_{mc}$
(using $m \ge \ln(2/\delta_{mc})/(2\varepsilon_{mc}^2)$); taking expectations
over $S_1$ gives $\Pr(E_{mc}^c \mid S_0) \le \delta_{mc}$.
```

---

### T2-E — Kendall theorem "pessimize uncounted pair"

**Proof note location (line 538, Section 8 proof body)**. Reads:

```
Hence at least $C$ pairs are concordant. In the worst case, we pessimize
every uncounted pair to discordant (contribution $-1$) after the fixed
deterministic tie-breaking; counted pairs contribute $+1$. This gives
$\#\mathrm{concordant}\ge C$ and $\#\mathrm{discordant}\le N-C$.
```

**Full paper target locations**:
- Body proof sketch (line 383, `thm:kendall`'s inline proof sketch): "In the worst case, every uncounted pair contributes $-1$ after deterministic tie-breaking"
- Full proof (Appendix E, `app:kendall`, line 1270): "Hence at least $C$ pairs are concordant. In the worst case, every uncounted pair contributes $-1$ after the fixed deterministic tie-breaking."

**Sync action**: COPY to both the body sketch and Appendix E. The
"pessimize" phrasing is clearer and avoids suggesting that uncounted
pairs are structurally discordant.

**Proposed text edits**:

Line 383 (body sketch):

```
Hence at least $C$ pairs are concordant. In the worst case, we pessimize
every uncounted pair to discordant (contribution $-1$) after the fixed
deterministic tie-breaking, yielding $\tau_a(B,L_{\mathcal D}) \ge (2C/N)-1$.
The full proof is given in Appendix~\ref{app:kendall}.
```

Line 1270 (Appendix E full proof):

```
Hence at least $C$ pairs are concordant. In the worst case, we pessimize
every uncounted pair to discordant (contribution $-1$) after the fixed
deterministic tie-breaking; counted pairs contribute $+1$. This gives
$\#\mathrm{concordant}\ge C$ and $\#\mathrm{discordant}\le N-C$. Since the
total number of unordered pairs is $N$, Kendall's $\tau_a$ satisfies ...
```

---

### T2-F — Direct monotonicity ε_pb^cert > 0 derivation

**Proof note location (lines 594–595)**. Reads:

```
\emph{Step 1 (Strict monotonicity in the first argument).} Since
$\KL_{ub}(\lambda)\ge 0$ and $C(n_1,\delta_{pb})=\ln(2\sqrt{n_1}/\delta_{pb})>0$
for all $n_1\ge 1$ and $\delta_{pb}\in(0,1)$, we have
$\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)=(\KL_{ub}(\lambda)+C(n_1,\delta_{pb}))/n_1>0$.
Theorem~\ref{thm:mono-p} therefore gives ...
```

**Full paper target location (Appendix F, `app:monotonicity-thm`, line
1288)**. Currently reads:

```
\emph{Step 1 (Strict monotonicity in the first argument).} Since
$\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda) > 0$ in the present certificate
setting, Lemma~\ref{lem:klinv-mono-p} gives ...
```

The full paper asserts $\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)>0$ without
derivation. The proof note derives it from KL_ub ≥ 0 and C(n₁,δ_pb)>0.

**Sync action**: EXPAND. Insert the derivation sentence.

**Proposed text edit** (replace line 1288):

```
\emph{Step 1 (Strict monotonicity in the first argument).} Since
$\KL_{ub}(\lambda)\ge 0$ and $C(n_1,\delta_{pb})=\ln(2\sqrt{n_1}/\delta_{pb})>0$
for all $n_1\ge 1$ and $\delta_{pb}\in(0,1)$, we have
$\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)=(\KL_{ub}(\lambda)+C(n_1,\delta_{pb}))/n_1>0$.
Lemma~\ref{lem:klinv-mono-p} therefore gives ...
```

(Label swap: `thm:mono-p` → `lem:klinv-mono-p`.)

---

### T2-H (optional) — Rank-vs-value tightness framing in §9.1

**Proof note location (line 926)**. Reads:

```
Here ``predictive tightness'' is interpreted in the rank-correlation sense
permitted by the open problem (``for example, high rank correlation''); the
absolute magnitude gap $B_{\mathrm{cert}}-L_\cD$ is dominated by
$\varepsilon_{mc}$ at $m=10$ and tightens toward the plug-in value as
$m\to\infty$, as documented in Remark~\ref{rem:formal-witness}.
```

**Full paper target location**. The full paper **does not** have a
`rem:formal-witness` (it lives in the proof note only — lines 976–979 —
and walks through EfficientNet-B0's convergence at m=10, 100, 1000).
The full paper's §6 has a shorter `rem:rank-certification` (line 664).

**Sync action**: OMIT as a verbatim copy, but apply a **compressed
version** of T2-H without the `rem:formal-witness` cross-reference. The
compressed form only mentions the tightening claim without forwarding
to a remark that does not exist in the full paper:

**Proposed text edit** — insert into §6.1 (after the "Existential
witness branch" paragraph, at around line 598):

```
Here ``predictive tightness'' is interpreted in the rank-correlation sense
permitted by the open problem (``for example, high rank correlation''); the
absolute magnitude gap $B_{\mathrm{cert}}-L_\cD$ is dominated by
$\varepsilon_{mc}$ at $m=10$ and tightens toward the plug-in value as
$m\to\infty$ (see Table~\ref{tab:imagenet} for the corresponding plug-in
$B_{\kl}^{\mathrm{Ma}}$ gaps, which are all within $2$ percentage points).
```

Alternative: port the full `rem:formal-witness` block from the proof
note into §7 "Supplementary plug-in evidence" as a new remark, alongside
`rem:rank-certification`. That decision is left to the author; the
critical sync-action is to at least add the compressed framing sentence
so readers understand the m=10 gap.

---

### T2-I (optional) — Stored Monte Carlo realizations note

**Proof note location (lines 1088–1090, Appendix `app:witness-manifest`)**.
Reads:

```
\paragraph{Stored Monte Carlo realizations.}
The displayed $B_{\mathrm{cert}}$ values in Section~\ref{sec:empirical} depend
on the actual Monte Carlo draws $\{\theta_{\lambda,j}\}_{j=1}^{m}\sim Q_\lambda$
used to form $\hat L_{S_1}^{(m)}(Q_\lambda)$. The repository-backed audit
artifact archives these realized per-architecture values of
$\hat L_{S_1}^{(m)}(Q_\lambda)$ together with the RNG seed $123$ used to
generate them, enabling external bit-exact reproduction of the displayed
$B_{\mathrm{cert}}$ table; without access to these stored realizations,
external reconstruction via the $\hat L_T$ proxy is accurate only within the
i.i.d.\ sampling-noise envelope between $S_1$ and $T$ (approximately $0.003$
per architecture at $n_1=n_2=15{,}000$).
```

**Full paper target location**: Appendix `app:witness-manifest` (lines
1198–1250) has `\paragraph{Concrete protocol}`,
`\paragraph{Certificate-side parameters}`,
`\paragraph{Repository-backed audit artifact}`,
`\paragraph{Implementation files}` — but **no** "Stored Monte Carlo
realizations" paragraph.

**Sync action**: COPY verbatim as a new `\paragraph`, inserted between
"Certificate-side parameters" and "Repository-backed audit artifact"
(i.e., between the existing lines 1243 and 1245).

**Proposed text edit** (insert after line 1243):

```
\paragraph{Stored Monte Carlo realizations.}
The displayed $B_{\mathrm{cert}}$ values in Section~\ref{sec:empirical} depend
on the actual Monte Carlo draws $\{\theta_{\lambda,j}\}_{j=1}^{m}\sim Q_\lambda$
used to form $\hat L_{S_1}^{(m)}(Q_\lambda)$. The repository-backed audit
artifact archives these realized per-architecture values of
$\hat L_{S_1}^{(m)}(Q_\lambda)$ together with the RNG seed $123$ used to
generate them, enabling external bit-exact reproduction of the displayed
$B_{\mathrm{cert}}$ table; without access to these stored realizations,
external reconstruction via the $\hat L_T$ proxy is accurate only within the
i.i.d.\ sampling-noise envelope between $S_1$ and $T$ (approximately $0.003$
per architecture at $n_1=n_2=15{,}000$).
```

---

### T3-A — Remark rem:kl-zero-role on KL=0 structural role

**Proof note location (lines 810–817, §9.1)**. Full text:

```
\begin{remark}[Structural role of $\KL=0$ on this witness family]
\label{rem:kl-zero-role}
Because the witness family uses no fine-tuning ($Q_\lambda=P_\lambda$),
$\KL(Q_\lambda\|P_\lambda)=0$ for every $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$,
and the PAC-Bayes complexity slack reduces to the architecture-independent
constant $\varepsilon_{pb}^{\mathrm{cert}}=C(n_1,\delta_{pb})/n_1$.
Ranking preservation on $\Lambda_{\mathrm{Img}}^{(5)}$ is therefore a monotone
consequence of a constant offset applied to the $p_{\mathrm{cert}}$-induced
ordering; the PAC-Bayes complexity term does no architecture-dependent work
on this family. The theorem-level witness satisfies Criterion~3 in the
existential sense asked by the open problem. A witness family in which the
PAC-Bayes complexity term does architecture-dependent work (finite-KL
fine-tuning, with a genuine KL/risk tradeoff across $\lambda$) is a separate
and stronger program, noted in the Conclusion.
\end{remark}
```

**Full paper target location**: §6.1 — currently has no remark on
KL=0's structural role. Natural insertion point: immediately after the
five-witness table (line 547, after "...gives five explicit ImageNet-scale
formal non-vacuity witnesses.") and before the `\paragraph{Audit-set intervals.}`
at line 549.

**Sync action**: COPY verbatim.

**Proposed text edit** (insert after line 547, before line 549):

```
\begin{remark}[Structural role of $\KL=0$ on this witness family]
\label{rem:kl-zero-role}
Because the witness family uses no fine-tuning ($Q_\lambda=P_\lambda$),
$\KL(Q_\lambda\|P_\lambda)=0$ for every $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$,
and the PAC-Bayes complexity slack reduces to the architecture-independent
constant $\varepsilon_{pb}^{\mathrm{cert}}=C(n_1,\delta_{pb})/n_1$. Ranking
preservation on $\Lambda_{\mathrm{Img}}^{(5)}$ is therefore a monotone
consequence of a constant offset applied to the $p_{\mathrm{cert}}$-induced
ordering; the PAC-Bayes complexity term does no architecture-dependent work
on this family. The theorem-level witness satisfies Criterion~3 in the
existential sense asked by the open problem. A witness family in which the
PAC-Bayes complexity term does architecture-dependent work (finite-KL
fine-tuning, with a genuine KL/risk tradeoff across $\lambda$) is a separate
and stronger program, noted in the Discussion and Conclusion.
\end{remark}
```

(Adapted trailing phrase: "noted in the Conclusion" → "noted in the
Discussion and Conclusion", since the full paper has both a Discussion
§8 and a Conclusion §9 with the continuation-program disclosure.)

---

## Additional sync points (beyond the 16 fixes)

### Abstract Λ^(4) language (full paper)

**Location (lines 50–53)**. Reads:

```
... under that condition, $9$ of the $10$ unordered pairs are certified
concordant, yielding the lower bound $\tau_a \ge 0.8$, while a
four-configuration subfamily attains $\tau_a = 1$ under the corresponding
stronger separation condition. ...
```

The abstract treats Λ^(4) as a distinct subfamily with its own
"stronger separation condition", which contradicts T1-F's corollary
framing. Needs adjustment:

**Proposed text edit**:

```
... under that condition, $9$ of the $10$ unordered pairs are certified
concordant, yielding the lower bound $\tau_a \ge 0.8$; on the same audit
event, the four-configuration deterministic-restriction corollary attains
$\tau_a = 1$ without additional probability cost. ...
```

### Abstract Λ^(4) language (proof note)

Also check proof note abstract-like Reader's Guide (line 50): "together
with its deterministic-restriction corollary $\Lambda_{\mathrm{Img}}^{(4)}$
on the same audit event". This is already consistent with the new T1-F
framing, so **no change needed** in the proof note.

### Introduction Table 1 (`tab:summary`)

Already addressed in **T1-F (f)**: row 3 needs Λ^(4) reframing as a
deterministic-restriction corollary.

### AI Assistance Disclosure

**Location (line 57, full paper abstract)** and **line 45 (proof note
disclosure)**.

- Proof note (line 45): mentions "25 review phases" — up-to-date.
- Full paper (line 57): mentions "25 review phases" — up-to-date.

No change needed for the phase count itself. However, since the current
branch is `phase24-route-a-refresh` and the 16 fixes constitute a new
adjudication round (Claude-Opus-4.7 × GPT-5.4-Pro three-round debate),
a **Phase 26/27 disclosure** is the natural addition; see next section.

### Phase-26/27 addition in Methodology section

**Existing coverage**. Full paper §5 "AI-Assisted Proof Methodology"
already has §5.27 "Phase 24: final theorem-level reframing" (line 941)
and §5.28 "Phase 25: re-adjudication after the final reframing" (line
954). Phase-26 is absent; phase-27 is absent.

**Sync action**: ADD a new subsection §5.29 (or numbered Phase 26)
summarizing the current Opus-4.7 × GPT-5.4-Pro three-round adversarial
review whose result is the 16 Tier-1/2/3 fixes.

**Proposed text edit** (insert after line 971, before §6 Discussion at
line 974):

```
\subsection{Phase 26: proof-note consistency pass (Claude~Opus~4.7 $\times$ GPT-5.4~Pro)}
\label{sec:phase26}

After the Phase~25 re-adjudication, the proof note
(\texttt{solveall-proof-post.tex}) underwent a focused three-round
Claude~Opus~4.7~$\times$~GPT-5.4~Pro adversarial review on the theorem-level
statements, with the aim of tightening every per-link strict-inequality
condition, MC-audit Bonferroni allocation, and randomness-scope
declaration. The review adjudicated 16 Tier-1/Tier-2/Tier-3 fixes organized by
severity: Tier~1 (moderate) included (i)~per-link strict-inequality
conditions in the comparison theorem; (ii)~explicit pretraining-sample
disjointness for the no-fine-tuning prior; (iii)~certificate-side
Monte-Carlo independence of the audit sample in Setup; (iv)~MC-audit
Bonferroni $\alpha$-split between Hoeffding and Monte Carlo events;
(v)~bridging sentences in the comparison Step~1 equality analysis;
(vi)~a family-selection protocol paragraph reframing
$\Lambda_{\mathrm{Img}}^{(4)}$ as a deterministic-restriction corollary of
the $\Lambda_{\mathrm{Img}}^{(5)}$ audit event rather than a separate
pre-registered witness; and (vii)~a scope caveat about the sample-split
Gibbs limitation in the Introduction. Tier~2 (minor) included additional
boundary cases in Pinsker and strict Pinsker, a Case~2 at $p=0$ spelling
in monotonicity, an explicit Hoeffding-conditional-on-$(S_0,S_1)$ plus
tower step in the certificate proof, a pessimize-uncounted-pair rewording
in the Kendall $\tau$ theorem, and an explicit
$\varepsilon_{pb}^{\mathrm{cert}}>0$ derivation in the direct monotonicity
theorem. Tier~3 added a remark on the structural role of $\KL=0$ on the
witness family, acknowledging that ranking preservation on the
no-fine-tune family reduces to a constant offset applied to the
$p_{\mathrm{cert}}$-induced ordering and that a stronger KL$>0$ program
is a separate open direction.

\subsection{Phase 27: full-paper sync after the Phase-26 proof-note pass}
\label{sec:phase27}

After the Phase~26 proof-note fixes were committed on branch
\texttt{phase24-route-a-refresh}, a Phase~27 sync pass ported the same 16
Tier-1/2/3 fixes from the proof note into the present full paper, with
label reconciliation (for example, proof-note \texttt{thm:comparison}
maps to full-paper \texttt{thm:non-vacuity}, proof-note
\texttt{thm:polytime} maps to full-paper \texttt{thm:poly-time}, and the
proof-note body-level monotonicity theorems \texttt{thm:mono-eps} and
\texttt{thm:mono-p} map to the full-paper appendix lemmas
\texttt{lem:klinv-mono-eps} and \texttt{lem:klinv-mono-p}). No new
adjudication was performed; the full paper inherits the Phase~26
theorem-level state. The remaining theorem-level obligation is the
audit-side certification step, unchanged by this sync pass.
```

Additionally, the full paper abstract (line 57) currently says "25
review phases" and the introduction bullet-list (line 122) stops at
Phase 25. If Phase 26 and 27 are adopted, update:

- **Line 57** ("using multi-LLM adversarial verification across 25 review phases"): change to "across 27 review phases" (or keep 25 if author prefers to defer the Phase-26/27 labels until after acceptance).
- **Line 122**: add one bullet:

  ```
  \item \textbf{Proof-note consistency pass in Phase~26 (Claude~Opus~4.7 $\times$ GPT-5.4~Pro three-round review)} sharpened per-link strict-inequality conditions, MC-audit Bonferroni allocation, and randomness-scope declarations; \textbf{Phase~27} then ported the resulting 16 Tier-1/2/3 fixes from the proof note into the full paper.
  ```

- Parallel update to proof note (line 45 disclosure) if Phase 26/27 labels are adopted there as well. (The proof note's "25 review phases" becomes "27".)

### Appendix B "Proof of Theorem certificate" and T2-D

Already addressed in **T2-D**. The full paper's Appendix B (lines 1069–1108)
currently has a correct but slightly different wording of the tower+Hoeffding
step; the proposed edit harmonizes wording to the proof-note phrasing without
changing the math.

### Appendix E "Full Proof of Theorem kendall" and T2-E

Already addressed in **T2-E**. The appendix version currently reads "every
uncounted pair contributes $-1$"; the proposed edit replaces with "we
pessimize every uncounted pair to discordant (contribution $-1$)".

### Numerical remark (rem:numerical) absent in full paper

The proof note (lines 306–315) has a `\begin{remark}[Analytic envelope
vs.\ numerical output]\label{rem:numerical}` that clarifies the relation
$B_{\mathrm{ana}} \le B_{\mathrm{cert}}^{num} \le B_{\mathrm{cert}}$ and
notes that ranking statements in Theorems kendall and monotonicity are
stated for $B_{\mathrm{cert}}$ and transfer to $B_{\mathrm{cert}}^{num}$
whenever the ordering margin exceeds $\eta_{num}$.

The full paper has the same definitions (Corollary `cor:certificate-numerical`,
lines 208–223) but no equivalent explanatory remark. Adding
`rem:numerical` to the full paper §3.1 would improve consistency but is
**outside the scope** of the 16-fix sync — flagged here as an optional
follow-up. No proposed edit at this time.

### rem:formal-witness absent in full paper

The proof note has a `rem:formal-witness` (lines 976–979) with the
EfficientNet-B0 convergence walkthrough at m=10, 100, 1000, used as the
cross-reference target of T2-H. The full paper does not have this
remark. This is **outside the 16-fix scope** except insofar as T2-H's
compressed rewrite avoids referencing it; see T2-H above. Porting the
full `rem:formal-witness` to the full paper §7 is an optional enrichment.

---

## Overall sync recommendation

All 16 Tier-1/2/3 fixes from the proof-note Phase-26 pass need to be
ported to the full paper. The sync is not a blind copy: the full paper
uses distinct labels (`thm:non-vacuity` vs `thm:comparison`,
`thm:poly-time` vs `thm:polytime`, `lem:maurer-dominance` vs
`lem:maurer`, `lem:klinv-mono-p/eps` in the appendix vs `thm:mono-p/eps`
in the body) and has a different section architecture (Appendix A
monotonicity lemmas, Appendix B certificate proof, Appendix C
comparison proof, Appendix E Kendall proof, Appendix F direct
monotonicity proof). Several fixes therefore land in **both** the body
and the matching appendix — particularly T1-A (comparison body + Appendix
C inequality direction), T1-E (Appendix C equality analysis), T2-D
(Appendix B Hoeffding+tower), T2-E (body sketch + Appendix E pessimize
wording), and T2-F (Appendix F ε_pb^cert>0 derivation). Nine fixes are
body-only: T1-B, T1-C, T1-D, T1-F, T1-G, T2-A, T2-B, T2-C, T2-H, T2-I,
T3-A.

Beyond the 16 fixes, four additional sync actions are required: the
abstract's Λ^(4) "stronger separation condition" wording needs the
deterministic-restriction reframing; Table 1 `tab:summary` row 3 and
Table 4 `tab:criteria` row 3 need the parallel reword; the Methodology
section needs new §5.29 (Phase 26) and §5.30 (Phase 27) subsections
documenting this adjudication round; and the "25 review phases" counts
in both abstract (line 57) and bullet list (line 122) need updating if
Phase-26/27 labels are adopted. Estimated total edit footprint: roughly
**28–35 proposed edit blocks**, adding about **150–180 lines of new or
replaced text** across the full paper — concentrated in §2 Setup (T1-C),
§3 Main Results (T1-A body, T2-B Pinsker boundary, T2-E body sketch),
§6 Empirical (T1-B, T1-D, T1-F, T2-H, T3-A), §8 Discussion / §9
Conclusion (T1-F conclusion paragraph, T1-G Introduction caveat), §5
Methodology (Phase-26/27 subsections), and Appendices A–F (T1-A
secondary, T1-E, T2-A, T2-C, T2-D, T2-E secondary, T2-F, T2-I). No
mathematical content changes — every proposed edit is a clarification
or a disclosure of an already-used hypothesis; the theorem chain in the
full paper is already valid and is preserved by the sync.
