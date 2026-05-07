# Analyst Adjudication: GPT 5.5 Pro v6 Issues 1 & 2 (Cor 16 proof)

**Reviewer:** Analyst agent (Opus 4.7, 1M context), Phase 32 round 4
**Scope:** v6 Issues 1 (random-Λ in proof body) and 2 ($E_{\mathrm{cert,pool}}$ overload).

Both classified as **GENUINE DEFECTS — self-introduced by r3 polish** (commit `cb5678c`). The corollary statement was correctly hardened in r3, but the proof body's tighter-bound paragraph was not re-derived; it still contains random-$\Lambda$ language and conflates the pool event's PAC-Bayes failure cost with its full failure cost.

## Issue 1 — Random-$\Lambda$ in tower step

### Classification: GENUINE DEFECT (self-introduced, r3)

v6 is mathematically correct. The corollary statement (lines 806–810 / 512–516) advertises the deterministic dominator $D_{\mathrm{mc}}\ge\sum_{\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ a.s. and the deterministic lower bound $1-\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}-D_{\mathrm{mc}}-\alpha$, but the proof's last display ends with the random sum $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$. Tower-integrating the conditional probability over $\mathcal F_{\mathrm{sel}}$ yields $\mathbb E[\sum_\Lambda(\cdot)]$ (deterministic expectation), **not** $\sum_\Lambda(\cdot)$. The proof must conclude with either the expectation form or — preferably, since the corollary advertises it — the deterministic dominator $D_{\mathrm{mc}}$.

### Edit 1A — `solveall-proof-post.tex` lines 833–836

**OLD (verbatim, lines 833–836):**
```latex
For the tighter (random-$\Lambda$) lower bound, suppose the cert-side Monte Carlo randomness $U_{\mathrm{cert}}$ is drawn fresh after $\Lambda$ is fixed --- formally, conditional on the selection $\sigma$-field $\mathcal F_{\mathrm{sel}}=\sigma(S_0,S_1,U_{\mathrm{plug-in}})$ that determines $\Lambda$. On this conditioning, $\Lambda$ is deterministic, and the Hoeffding and numerical events for $\Lambda$ alone fail with total probability at most $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ over the fresh $U_{\mathrm{cert}}$. The PAC-Bayes coverage continues to ride on the global event $E_{\mathrm{cert,pool}}$ at the original cost $\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}$ (which is $\mathcal F_{\mathrm{sel}}$-measurable up to that probability). Tower-integrating over $\mathcal F_{\mathrm{sel}}$ recovers
\[
1 - \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda} - \sum_{\lambda\in\Lambda}\bigl(\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr) - \alpha.
\]
```

**NEW:**
```latex
For the tighter (random-$\Lambda$) lower bound, suppose the cert-side Monte Carlo randomness $U_{\mathrm{cert}}$ is drawn fresh after $\Lambda$ is fixed --- formally, conditional on the selection $\sigma$-field $\mathcal F_{\mathrm{sel}}=\sigma(S_0,S_1,U_{\mathrm{plug-in}})$ that determines $\Lambda$. On this conditioning, $\Lambda$ is deterministic, and the Hoeffding and numerical events for $\Lambda$ alone fail with conditional probability at most $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ over the fresh $U_{\mathrm{cert}}$. PAC-Bayes coverage rides on the deterministic-pool event $E_{pb,\mathrm{pool}}:=\bigcap_{\lambda\in\Lambda_{\mathrm{pool}}}E_{pb,\lambda}$ defined above, with $\Pr(E_{pb,\mathrm{pool}}^c\mid S_0)\le\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}$, and this cost is $\mathcal F_{\mathrm{sel}}$-measurable. Tower-integrating over $\mathcal F_{\mathrm{sel}}$ and applying the deterministic dominator $D_{\mathrm{mc}}\ge\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ a.s.\ yields the deterministic tighter lower bound
\[
1 - \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda} - D_{\mathrm{mc}} - \alpha,
\]
matching the statement of the corollary. (Without invoking $D_{\mathrm{mc}}$, the same tower step yields the equivalent expectation form $1-\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}-\mathbb E[\sum_{\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})]-\alpha$.) For the realized witness, $|\Lambda|=5$, $\delta_{mc,\lambda}\equiv 0.025$, and $\delta_{num,\lambda}\equiv 0$, so $D_{\mathrm{mc}}=5(0.025)=0.125$ is admissible.
```

### Edit 1B — `proof/tight-pac-bayes-paper.tex` line 533

**OLD (verbatim, line 533, last sentence of the proof):**
```latex
For the tighter (random-$\Lambda$) lower bound, when $U_{\mathrm{cert}}$ is drawn fresh after $\Lambda$ is fixed --- formally, conditional on $\mathcal F_{\mathrm{sel}}=\sigma(S_0,S_1,U_{\mathrm{plug-in}})$ that determines $\Lambda$ --- the Hoeffding and numerical events for $\Lambda$ alone fail with total probability at most $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ over the fresh $U_{\mathrm{cert}}$. PAC-Bayes coverage continues to ride on $E_{\mathrm{cert,pool}}$ at the original cost $\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}$. Tower-integrating recovers the displayed tighter lower bound.
```

**NEW:**
```latex
For the tighter (random-$\Lambda$) lower bound, when $U_{\mathrm{cert}}$ is drawn fresh after $\Lambda$ is fixed --- formally, conditional on $\mathcal F_{\mathrm{sel}}=\sigma(S_0,S_1,U_{\mathrm{plug-in}})$ that determines $\Lambda$ --- the Hoeffding and numerical events for $\Lambda$ alone fail with conditional probability at most $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ over the fresh $U_{\mathrm{cert}}$. PAC-Bayes coverage rides on the PAC-Bayes-only pool event $E_{pb,\mathrm{pool}}:=\bigcap_{\lambda\in\Lambda_{\mathrm{pool}}}E_{pb,\lambda}$ (defined above), whose failure probability is $\Pr(E_{pb,\mathrm{pool}}^c\mid S_0)\le\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}$ and which is $\mathcal F_{\mathrm{sel}}$-measurable. Tower-integrating over $\mathcal F_{\mathrm{sel}}$ and applying any deterministic dominator $D_{\mathrm{mc}}\ge\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ a.s.\ recovers the deterministic tighter lower bound $1-\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}-D_{\mathrm{mc}}-\alpha$ stated in the corollary; for the witness, $D_{\mathrm{mc}}=5(0.025)=0.125$.
```

## Issue 2 — $E_{\mathrm{cert,pool}}$ overload

### Classification: GENUINE DEFECT (self-introduced, r3)

v6 is correct. The proof defines $E_{\mathrm{cert,pool}}=\bigcap_{\Lambda_{\mathrm{pool}}}E_{\mathrm{cert},\lambda}$ where each $E_{\mathrm{cert},\lambda}$ bundles PB + MC + numerical (lines 813–815 / 519–521); failure cost is $\sum_{\Lambda_{\mathrm{pool}}}(\delta_{pb}+\delta_{mc}+\delta_{num})$. The tighter argument then says PAC-Bayes "rides on $E_{\mathrm{cert,pool}}$ at cost $\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}$" — undercharging the failure cost of the named event by $\sum_{\Lambda_{\mathrm{pool}}}(\delta_{mc}+\delta_{num})$. Mathematically the tighter bound is still recoverable, but only through a separate PB-only pool event. Repair: factor $E_{\mathrm{cert},\lambda}=E_{pb,\lambda}\cap E_{mc,\lambda}\cap E_{num,\lambda}$, define $E_{pb,\mathrm{pool}}:=\bigcap_{\Lambda_{\mathrm{pool}}}E_{pb,\lambda}$ with $\Pr(E_{pb,\mathrm{pool}}^c\mid S_0)\le\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}$, then carry PB on $E_{pb,\mathrm{pool}}$ and MC/num on a fresh-$U_{\mathrm{cert}}$ event for the selected $\Lambda$.

### Edit 2A — `solveall-proof-post.tex` insertion after line 815, before line 817

**OLD (verbatim, lines 813–821):**
```latex
For each $\lambda\in\Lambda_{\mathrm{pool}}$, let $E_{\mathrm{cert},\lambda}$ denote the per-$\lambda$ certificate event of Corollary~\ref{cor:certificate-numerical} (PAC-Bayes-kl bound, Monte Carlo concentration, and numerical bracket simultaneously valid), on which $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$. Define the \emph{global pool event}
\[
E_{\mathrm{cert,pool}} := \bigcap_{\lambda\in\Lambda_{\mathrm{pool}}} E_{\mathrm{cert},\lambda}.
\]
By the simultaneous-pool hypothesis and a union bound over the deterministic pool $\Lambda_{\mathrm{pool}}$,
\[
\Pr\bigl(E_{\mathrm{cert,pool}}^c \,\bigm|\, S_0\bigr)\;\le\;\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\bigl(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr).
\]
The event $E_{\mathrm{cert,pool}}$ is measurable with respect to $\sigma(S_0,S_1,U)$, and on it the certificate inequality $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$ holds for every $\lambda\in\Lambda_{\mathrm{pool}}$ simultaneously. Consequently it holds for every $\lambda$ in any $(S_0,S_1,U)$-measurable subfamily $\Lambda\subseteq\Lambda_{\mathrm{pool}}$, regardless of the random realization of $\Lambda$ --- the random selection rule cannot evict an already-covered configuration.
```

**NEW:**
```latex
For each $\lambda\in\Lambda_{\mathrm{pool}}$, factor the per-$\lambda$ certificate event of Corollary~\ref{cor:certificate-numerical} as $E_{\mathrm{cert},\lambda}=E_{pb,\lambda}\cap E_{mc,\lambda}\cap E_{num,\lambda}$, where $E_{pb,\lambda}$ is the PAC-Bayes-kl coverage event (with $\Pr(E_{pb,\lambda}^c\mid S_0)\le\delta_{pb,\lambda}$), $E_{mc,\lambda}$ is the certificate-side Monte Carlo concentration event (with $\Pr(E_{mc,\lambda}^c\mid S_0,S_1)\le\delta_{mc,\lambda}$), and $E_{num,\lambda}$ is the numerical-bracket event (with $\Pr(E_{num,\lambda}^c)\le\delta_{num,\lambda}$). On $E_{\mathrm{cert},\lambda}$, $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$. Define the \emph{full-cert pool event}
\[
E_{\mathrm{cert,pool}} := \bigcap_{\lambda\in\Lambda_{\mathrm{pool}}} E_{\mathrm{cert},\lambda},
\]
and the \emph{PAC-Bayes-only pool event}
\[
E_{pb,\mathrm{pool}} := \bigcap_{\lambda\in\Lambda_{\mathrm{pool}}} E_{pb,\lambda}.
\]
By the simultaneous-pool PAC-Bayes hypothesis and a union bound over $\Lambda_{\mathrm{pool}}$,
\[
\Pr\bigl(E_{pb,\mathrm{pool}}^c \,\bigm|\, S_0\bigr)\;\le\;\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda},
\]
and a further union bound over the MC and numerical events gives
\[
\Pr\bigl(E_{\mathrm{cert,pool}}^c \,\bigm|\, S_0\bigr)\;\le\;\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\bigl(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr).
\]
Both events are measurable with respect to $\sigma(S_0,S_1,U)$, and on $E_{\mathrm{cert,pool}}$ the certificate inequality $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$ holds for every $\lambda\in\Lambda_{\mathrm{pool}}$ simultaneously. Consequently it holds for every $\lambda$ in any $(S_0,S_1,U)$-measurable subfamily $\Lambda\subseteq\Lambda_{\mathrm{pool}}$, regardless of the random realization of $\Lambda$ --- the random selection rule cannot evict an already-covered configuration.
```

### Edit 2B — `proof/tight-pac-bayes-paper.tex` lines 519–527

**OLD (verbatim, lines 519–527):**
```latex
For each $\lambda\in\Lambda_{\mathrm{pool}}$, let $E_{\mathrm{cert},\lambda}$ denote the per-$\lambda$ certificate event of Corollary~\ref{cor:certificate-numerical} (PAC-Bayes-kl bound, Monte Carlo concentration, and numerical bracket simultaneously valid), on which $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$. Define the \emph{global pool event}
\[
E_{\mathrm{cert,pool}} := \bigcap_{\lambda\in\Lambda_{\mathrm{pool}}} E_{\mathrm{cert},\lambda}.
\]
By the simultaneous-pool hypothesis and a union bound over the deterministic pool $\Lambda_{\mathrm{pool}}$,
\[
\Pr\bigl(E_{\mathrm{cert,pool}}^c \,\bigm|\, S_0\bigr)\;\le\;\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\bigl(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr).
\]
The event $E_{\mathrm{cert,pool}}$ is measurable with respect to $\sigma(S_0,S_1,U)$, and on it the certificate inequality $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$ holds for every $\lambda\in\Lambda_{\mathrm{pool}}$ simultaneously. Consequently it holds for every $\lambda$ in any $(S_0,S_1,U)$-measurable subfamily $\Lambda\subseteq\Lambda_{\mathrm{pool}}$, regardless of the random realization of $\Lambda$.
```

**NEW:**
```latex
For each $\lambda\in\Lambda_{\mathrm{pool}}$, factor $E_{\mathrm{cert},\lambda}=E_{pb,\lambda}\cap E_{mc,\lambda}\cap E_{num,\lambda}$ from Corollary~\ref{cor:certificate-numerical} (PAC-Bayes-kl, certificate-side Monte Carlo, numerical bracket), with $\Pr(E_{pb,\lambda}^c\mid S_0)\le\delta_{pb,\lambda}$, $\Pr(E_{mc,\lambda}^c\mid S_0,S_1)\le\delta_{mc,\lambda}$, $\Pr(E_{num,\lambda}^c)\le\delta_{num,\lambda}$; on $E_{\mathrm{cert},\lambda}$, $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$. Define the full-cert pool event $E_{\mathrm{cert,pool}}:=\bigcap_{\lambda\in\Lambda_{\mathrm{pool}}}E_{\mathrm{cert},\lambda}$ and the PAC-Bayes-only pool event $E_{pb,\mathrm{pool}}:=\bigcap_{\lambda\in\Lambda_{\mathrm{pool}}}E_{pb,\lambda}$. Union bounds over the deterministic pool give
\[
\Pr(E_{pb,\mathrm{pool}}^c\mid S_0)\le\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda},\qquad \Pr(E_{\mathrm{cert,pool}}^c\mid S_0)\le\sum_{\Lambda_{\mathrm{pool}}}(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}).
\]
Both events are $\sigma(S_0,S_1,U)$-measurable, and on $E_{\mathrm{cert,pool}}$ the certificate inequality $L_\cD(Q_\lambda)\le B_{\mathrm{cert}}(\lambda)$ holds for every $\lambda\in\Lambda_{\mathrm{pool}}$ simultaneously, hence for every $\lambda$ in any $(S_0,S_1,U)$-measurable $\Lambda\subseteq\Lambda_{\mathrm{pool}}$.
```

## Cross-edit consistency check

- Edit 1A/1B references $E_{pb,\mathrm{pool}}$, which is introduced by Edit 2A/2B. Apply 2-edits **before** 1-edits.
- The deterministic-worst-case display at lines 829 / 531 still uses $E_{\mathrm{cert,pool}}$ correctly (full-cert pool, full failure cost) — **no change needed there**. Only the tighter-bound paragraph and the event-definition block change.
- Cor 16 statement lines 800–811 / 506–517 are already correct (introduced in r3 and confirmed by v6); leave as-is.
- Witness arithmetic ($D_{\mathrm{mc}}=5\cdot 0.025=0.125$) is unchanged; numerical certificates 0.622/0.632/0.675/0.711/0.778 (70%) and 0.770/0.780/0.822/0.857/0.922 (95%) are unaffected.
- After both edits, the proof exactly matches the corollary statement: $1-\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}-D_{\mathrm{mc}}-\alpha$.

## Severity ranking (analyst priority)

1. **Edit 2** (event decomposition) — must land first; Edit 1 depends on $E_{pb,\mathrm{pool}}$ being defined.
2. **Edit 1** (replace random-$\Lambda$ display with $D_{\mathrm{mc}}$) — closes the v6 bottom-line item #1 and #2 simultaneously.

Both edits are mathematically conservative (only restate what is already proven), so numerical witnesses, Bonferroni budget, and Section 11 audit closure are unchanged. After application, v6 issues 1 and 2 are fully discharged with no migration to other sections required.
