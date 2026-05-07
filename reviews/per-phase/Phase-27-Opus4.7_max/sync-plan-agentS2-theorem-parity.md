# Sync Plan Agent S2 — Theorem-statement parity audit

Scope: pairwise comparison of every `theorem`, `lemma`, `corollary`,
`definition`, and `remark` environment in

- FULL PAPER: `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` (1386 lines)
- PROOF NOTE: `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (1149 lines)

Goal: verify mathematical content (hypotheses + conclusion) is identical
up to notation; flag any substantive divergence in the *statement*
(proofs are out of scope). Label differences are tabulated but not
counted as divergences if the underlying math is the same.

This is a statement-level audit only. Audit-side closure, AI-methodology
narrative, empirical tables, and experimental section text are out of
scope except where they inhabit a numbered environment.

---

## Shared theorems table

| # | Object name | Full paper label @ line | Proof note label @ line | Content identical (Y/N) | If N, nature of difference |
|---|---|---|---|---|---|
| T1 | PAC-Bayes-kl inequality | `thm:pac-bayes-kl` @ 171–177 | `thm:pac-bayes-kl` @ 164–171 | Y (up to notation) | Proof note appends a one-line sentence "Inverting the $\kl$ constraint via $\klinv$ yields an explicit upper bound on $L_\cD(Q)$." *inside* the theorem environment; full paper has the same sentence but *outside* the theorem (line 179). Mathematical statement (hypotheses $n_1\ge 8$, measurable posterior kernel, $[0,1]$-valued loss, Maurer constant $\ln(2\sqrt{n_1}/\delta)$, confidence $1-\delta$) is identical. |
| T2 | Analytic certificate envelope | `thm:certificate` @ 187–206 | `thm:certificate` @ 178–197 | Y | Hypotheses ($n_1\ge 8$, $m\ge \ln(2/\delta_{mc})/(2\varepsilon_{mc}^2)$, prior $P=P(S_0)$ independent of $S_1$, $Q=\mathcal Q(S_0,S_1)$, $\KL_{ub}(Q)\ge\KL(Q\|P)$ deterministic), definitions of $p_{\mathrm{cert}}$, $\varepsilon_{pb}^{\mathrm{cert}}(Q)$, $B_{\mathrm{ana}}(Q)$, and conclusion (with prob $\ge 1-\delta_{pb}-\delta_{mc}$, $L_\cD(Q)\le B_{\mathrm{ana}}(Q)$) are word-for-word identical. |
| T3 | Polynomial-time certificate evaluation | `thm:poly-time` @ 227–239 | `thm:polytime` @ 320–331 | Y (up to trivial prose reordering) | Both state the same runtime $O(T_{\mathrm{KL}}+m(T_{\mathrm{samp}}(Q)+T_{\mathrm{fwd}})+\log_2(1/\eta_{num}))$ for a single posterior, the same grid-union formula, the same bit-model / certified-arithmetic parenthetical, and the same polynomiality conclusion. The only prose difference: proof note lists $T_{\mathrm{samp}}$, $T_{\mathrm{fwd}}$, $T_{\mathrm{KL}}$ inline in the first sentence, while full paper pushes their definitions to a bullet list earlier and ends with a sentence "The runtime analysis and a covering-number extension for continuous $\Lambda$ (under additional regularity) are given in Appendix~\ref{app:poly-time}." Label difference: `thm:poly-time` vs `thm:polytime`. |
| T4 | Comparison theorem and non-vacuity | `thm:non-vacuity` @ 259–271 | `thm:comparison` @ 426–437 | **N — substantive** | See Divergence D1. Strict-inequality clause differs: full paper says "strict inequalities for $n_1\ge 2$ (the first by kl-inversion vs. Pinsker, the second by Maurer vs. McAllester constants)"; proof note splits per-link: "strict first inequality for all $n_1\ge 1$ ... and strict second inequality for $n_1\ge 2$." Analytic content otherwise identical. |
| T5 | Audit-certified Kendall $\tau$ lower bound | `thm:kendall` @ 347–380 | `thm:kendall` @ 488–521 | Y | Hypotheses (audit sample $T\sim\mathcal D^{n_2}$ independent of $(S_0,S_1)$; auxiliary randomness $U,V$; $|\Lambda|=M\ge 2$; certificate values $B_\lambda$ measurable in $(S_0,S_1,U)$; intervals $I_\lambda$ measurable in $(S_0,S_1,U,T,V)$; $\Pr(E_{\mathrm{audit}}\mid S_0,S_1,U)\ge 1-\alpha$; $L_\cD(Q_\lambda)\in I_\lambda$ on $E_{\mathrm{audit}}$; deterministic tie-breaking rule), the definition of $C$ (same pair of either-direction conditions), and the conclusion $\tau_a(B,L_\cD)\ge 2C/N -1$ with the $C=N\Rightarrow \tau_a=1$ specialization, are word-for-word identical. Minor cosmetic: full paper uses `$\tau$` in title, proof note uses "tau" (no math). |
| T6 | Direct monotonicity | `thm:monotonicity` @ 396–407 | `thm:monotonicity` @ 580–591 | Y | Same three hypotheses ($p_{\mathrm{cert}}(\lambda)<p_{\mathrm{cert}}(\lambda')<1$, $\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)\le \varepsilon_{pb}^{\mathrm{cert}}(Q_{\lambda'})$, $\eta_{num}(\lambda)\le \eta_{num}(\lambda')$), same conclusion ($B_{\mathrm{cert}}(\lambda)<B_{\mathrm{cert}}(\lambda')$). |
| T7 | Master theorem (certified sample-split Gibbs framework for all three criteria) | `thm:master` @ 420–454 | `thm:master` @ 615–672 | Y (up to one presentational extra) | Setup (a)–(e), budget allocation, $\Delta$ definition, probability guarantee $1-\Delta$, and parts (I)–(III) are identical. Only prose difference: proof note's part (III) adds one sentence "Therefore the realized family satisfies Criterion~3 at every threshold $\tau_0$ with $\tau_0\le 2C/\binom{|\Lambda|}{2}-1$ in the sense of Definition~\ref{def:criterion3}." (lines 664–668). Full paper does not include this sentence, but its final paragraph (line 453) makes the equivalent claim "any explicit realized family ... for which the audit-certified Kendall lower bound meets the chosen threshold $\tau_0$ is a rigorous witness family ...", so the mathematical content is equivalent. Not flagged as divergence. |
| T8 | Monotonicity of $\kl(p\|q)$ in $q$ | (Appendix A) `lem:kl-mono-q` @ 1029–1032 | (Body §2) `thm:mono-q` @ 122–125 | Y | Identical statement: for fixed $p\in[0,1)$, $q\mapsto \kl(p\|q)$ continuous, strictly increasing on $[p,1)$, $\kl(p\|p)=0$, $\lim_{q\uparrow 1}\kl(p\|q)=+\infty$. Environment type and label differ (lemma in appendix vs theorem in body); mathematical content identical. |
| T9 | Monotonicity of $\klinv$ in $\varepsilon$ | (Appendix A) `lem:klinv-mono-eps` @ 1042–1045 | (Body §2) `thm:mono-eps` @ 135–138 | Y | For fixed $p\in[0,1]$, weak monotonicity, strict when $p<1$ and $\varepsilon<\varepsilon'$. Identical. |
| T10 | Monotonicity of $\klinv$ in $p$ | (Appendix A) `lem:klinv-mono-p` @ 1053–1056 | (Body §2) `thm:mono-p` @ 146–149 | Y | For fixed $\varepsilon\ge 0$, weak monotonicity, strict when $\varepsilon>0$ and $p<p'$. Identical. |

---

## Shared lemmas table

| # | Object name | Full paper label @ line | Proof note label @ line | Content identical (Y/N) | If N, nature of difference |
|---|---|---|---|---|---|
| L1 | Pinsker's inequality | `lem:pinsker` @ 286–289 | `lem:pinsker` @ 357–360 | Y | "For all $p,q\in[0,1]$: $\kl(p\|q)\ge 2(p-q)^2$." Identical. |
| L2 | Strict Pinsker on the upper-tail branch | `lem:strict-pinsker` @ 303–309 | `lem:strict-pinsker` @ 374–380 | Y | Statement identical: "For every $p\in[0,1]$ and every $q\in[p,1]$ with $q\ne p$, $\kl(p\|q)>2(q-p)^2$." Full domain $p\in[0,1]$ is already covered (the $p=q=1$ case is excluded by $q\ne p$; the $p=1$ branch is vacuous since $q\in[p,1]\Rightarrow q=1$, as both files explicitly note). There is no "q=1 case" that exists in the proof note but is missing from the full paper — both files cover the same domain and make the same vacuity argument at $p=1$. *Proof*-side (out of scope for this audit) has a minor text difference: the full paper proof's final clause reads "for all $p<1$ and $q>p$" while the proof-note proof explicitly handles $q=1$ with a finite-$<\infty$ argument. This is a proof-level presentation choice, not a statement divergence. |
| L3 | Maurer constant dominance | (Appendix C) `lem:maurer-dominance` @ 1154–1161 | (Body §5) `lem:maurer` @ 400–407 | Y | "For all $n\ge 1$ and $\delta\in(0,1)$: $C_{\mathrm{Ma}}(n,\delta)=\ln(2\sqrt{n}/\delta)\le \ln(2n/\delta)=C_{\mathrm{Mc}}(n,\delta)$. Equality iff $n=1$." Identical statement; labels differ. Full paper places the lemma in Appendix C; proof note places it in the body immediately before the comparison theorem. Mathematical statement identical. |

---

## Shared corollaries, remarks, and definitions table

| # | Object name | Full paper label @ line | Proof note label @ line | Content identical (Y/N) | If N, nature of difference |
|---|---|---|---|---|---|
| C1 | Returned numerical certificate | `cor:certificate-numerical` @ 208–223 | `cor:certificate-numerical` @ 199–214 | Y | Same statement: $B_{\mathrm{ana}}(Q)\le B_{\mathrm{cert}}^{num}(Q)\le B_{\mathrm{ana}}(Q)+\eta_{num}$, $B_{\mathrm{cert}}(Q):=B_{\mathrm{ana}}(Q)+\eta_{num}$, conclusion $L_\cD(Q)\le B_{\mathrm{cert}}^{num}(Q)\le B_{\mathrm{cert}}(Q)$ on the same event as Theorem `thm:certificate`; same optional randomized-inversion $\delta_{num}$ note. Identical. |
| D1 | Criterion 3 at threshold $\tau_0$ | `def:criterion3` @ 329–343 | `def:criterion3` @ 551–565 | Y | Both define predictive tightness at threshold $\tau_0\in[-1,1]$ via $\tau_a(B_{\mathrm{cert}},L_\cD)\ge \tau_0$; both fix $\tau_0^{(5)}:=0.8$ for $\Lambda_{\mathrm{Img}}^{(5)}$ and $\tau_0^{(4)}:=1$ for $\Lambda_{\mathrm{Img}}^{(4)}$. Identical. |
| R1 | Empirical non-vacuity | `rem:-` (untagged) @ 273–275 | `rem:-` (untagged) @ 439–441 | Y | Both state: five-configuration ImageNet family provides formal non-vacuity with all $B_{\mathrm{cert}}<1$; larger sweep retained as supplementary plug-in evidence; tightest plug-in $B=0.147$ (ConvNeXt-Large). Trivial phrasing difference: full paper says "all 90 reported plug-in values are non-vacuous, with ... gap of 1.3\%"; proof note says "all 80 ImageNet configurations and all 10 MNIST configurations yield plug-in $B_{\kl}^{\mathrm{Ma}}<1$, with the tightest plug-in value $B=0.147$ (ConvNeXt-Large)." Both convey the same content (80+10=90); the proof note is the cleaner formulation. |
| R2 | Familywise confidence allocation | `rem:tighter` @ 487–494 | `rem:tighter` @ 729–740 | Y | Target $1-\Delta_{\mathrm{target}}$, sufficient condition $\sum_\lambda(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda})+\alpha\le \Delta_{\mathrm{target}}$, and the recomputation warning. Identical. |
| R3 | Legacy statistical certification on the 40-configuration subset | `rem:rank-certification` @ 664–667 | `rem:rank-certification` @ 981–984 | Y | Identical wording: supplementary historical context before Phase 24 rewrite; formal Kendall around $0.97$ under the corresponding finite-$m$ allocation. |
| R4 | Analytic envelope vs. numerical output | **(absent)** | `rem:numerical` @ 306–315 | **N — structural** | Proof note-only remark. States $B_{\mathrm{ana}}(Q)=\klinv(p_{\mathrm{cert}},\varepsilon_{pb}^{\mathrm{cert}}(Q))$; the bisection routine returns $B_{\mathrm{cert}}^{num}(Q)$ with $B_{\mathrm{ana}}(Q)\le B_{\mathrm{cert}}^{num}(Q)\le B_{\mathrm{cert}}(Q)=B_{\mathrm{ana}}(Q)+\eta_{num}$; ranking statements (Kendall and direct monotonicity) are stated for $B_{\mathrm{cert}}$ and transfer to $B_{\mathrm{cert}}^{num}$ whenever the ordering margin exceeds $\eta_{num}$. Full paper conveys most of this content inside `cor:certificate-numerical` and in the bullet-list preamble, but does not have a dedicated numerical-envelope remark. See Divergence D2. |
| R5 | Structural role of $\KL=0$ on this witness family | **(absent)** | `rem:kl-zero-role` @ 810–817 | **N — structural** | Proof note-only remark. States that because $\KL(Q_\lambda\|P_\lambda)=0$ on the no-fine-tuning witness family, $\varepsilon_{pb}^{\mathrm{cert}}=C(n_1,\delta_{pb})/n_1$ is an architecture-independent constant, so ranking preservation is a monotone consequence of a constant offset applied to the $p_{\mathrm{cert}}$-ordering. Full paper has no such remark. See Divergence D3. |
| R6 | Formal non-vacuity witness with tracked error tolerances | **(absent)** | `rem:formal-witness` @ 976–979 | **N — structural** | Proof note-only remark. Provides the EfficientNet-B0 numerical walkthrough at $\sigma=0.001$, $m=10$, $\delta_{pb}=\delta_{mc}=0.025$, $\eta_{num}=10^{-10}$: $\varepsilon_{mc}\approx 0.468$, $p_{\mathrm{cert}}\approx 0.693$, $\KL=0$, $C(n_1,\delta_{pb})\approx 9.19$, $\varepsilon_{pb}^{\mathrm{cert}}\approx 6.13\times 10^{-4}$, $B_{\mathrm{cert}}\approx 0.709<1$, plus $m=100,1000$ convergence numbers. Full paper has no equivalent remark anywhere (confirmed via content-level search for `0.709`, `\varepsilon_{mc}`, `6.13`, and `Hoeffding gives`: the only 0.709 is the table entry, and the numerical walkthrough is absent). See Divergence D4. |

---

## Substantive divergences (those requiring sync)

### D1. Comparison-theorem strict-inequality clause — per-link split

- **Proof note**: `thm:comparison` states strict first inequality $B_{\kl}^{\mathrm{Ma}}<B_{\sqrt{}}^{\mathrm{Ma}}$ for all $n_1\ge 1$ (via Lemma `lem:strict-pinsker` using $C_{\mathrm{Ma}}(n_1,\delta)>0$ for $\delta\in(0,1)$, $n_1\ge 1$), and strict second inequality $B_{\sqrt{}}^{\mathrm{Ma}}<B_{\sqrt{}}^{\mathrm{Mc}}$ for $n_1\ge 2$ (via Lemma `lem:maurer`).
- **Full paper**: `thm:non-vacuity` states both inequalities strict only for $n_1\ge 2$, without the per-link split. This is weaker than the proof-note statement: the first inequality is actually strict for $n_1=1$ as well, since $C_{\mathrm{Ma}}(1,\delta)=\ln(2/\delta)>0$ gives $\varepsilon_{\mathrm{Ma}}>0$ and Lemma `lem:strict-pinsker` applies. The full paper's Appendix C proof (line 1191) matches the weaker body statement: `B_{\kl}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Ma}} < B_{\sqrt{}}^{\mathrm{Mc}} \quad (n_1 \ge 2).`
- **Sync recommendation**: adopt the proof-note split in the full paper body and Appendix C proof. (Same fix flagged by sync-plan-agentS1 as T1-A.)

### D2. Analytic-vs-numerical-output remark missing

- **Proof note**: `rem:numerical` provides a crisp statement that the ranking theorems (`thm:kendall`, `thm:monotonicity`) are stated for $B_{\mathrm{cert}}$ (the formal envelope) and transfer to $B_{\mathrm{cert}}^{num}$ (the numerical output) whenever the ordering margin exceeds $\eta_{num}$.
- **Full paper**: this content is dispersed (partly inside `cor:certificate-numerical`, partly in the bullet-list preamble, partly implicit). No single remark articulates the "transfer to numerical output" condition.
- **Sync recommendation**: add a matching remark after `cor:certificate-numerical` (lines 208–223) or at the end of §3, to close this exposition gap. Optional (expositional, not load-bearing for any theorem).

### D3. $\KL=0$ structural-role remark missing

- **Proof note**: `rem:kl-zero-role` (after the witness-family table) notes that the witness family uses no fine-tuning, so $\KL(Q_\lambda\|P_\lambda)=0$, so $\varepsilon_{pb}^{\mathrm{cert}}$ is architecture-independent, and ranking preservation on $\Lambda_{\mathrm{Img}}^{(5)}$ is a monotone consequence of a constant offset applied to the $p_{\mathrm{cert}}$-induced ordering. It also flags that a finite-KL fine-tuning witness (with architecture-dependent KL work) is a separate, stronger program.
- **Full paper**: section §6 paragraph at lines 519–527 states $\KL(Q_\lambda\|P_\lambda)=0$ but does not articulate the structural consequence or the finite-KL caveat.
- **Sync recommendation**: add the same remark to the full paper (likely after line 547, just after "five explicit ImageNet-scale formal non-vacuity witnesses"). Flagged by sync-plan-agentS1 as T3-A.

### D4. Formal-witness-with-tracked-tolerances remark missing

- **Proof note**: `rem:formal-witness` provides the EfficientNet-B0 numerical walkthrough showing $B_{\mathrm{cert}}\approx 0.709<1$ at $m=10$ plus convergence behavior at $m=100$ and $m=1000$ (toward the plug-in $0.239$).
- **Full paper**: this numerical walkthrough is completely absent. The table entry "0.709" appears at line 541 in `tab:formal-witnesses`, but no derivation or convergence discussion is provided anywhere in the paper.
- **Sync recommendation**: add the same remark to the full paper (right after `tab:formal-witnesses` at line 545, or right after the `rem:kl-zero-role` insertion in D3). This ties the table entries to the formal envelope construction and closes what is otherwise an unexplained "0.709" in the main text.

---

## Label reconciliation (differences that can stay as-is)

The following are purely label / environment-type differences. The
mathematical statements are identical and no syncing is required for
statement parity (the full paper's labels are canonical for the
published form).

| Concept | Proof note label | Full paper label | Env difference | Notes |
|---|---|---|---|---|
| Polynomial-time certificate evaluation | `thm:polytime` | `thm:poly-time` | — | Keep full-paper hyphen form. Cross-doc citations must use the matching label. |
| Comparison theorem and non-vacuity | `thm:comparison` | `thm:non-vacuity` | — | Different mnemonic; both acceptable. |
| Maurer constant dominance | `lem:maurer` (body §5) | `lem:maurer-dominance` (Appendix C) | body vs appendix | Proof note hoists the lemma into the body immediately before the comparison theorem; full paper places it in Appendix C. Statement identical. |
| Monotonicity of $\kl(p\|q)$ in $q$ | `thm:mono-q` (body §2) | `lem:kl-mono-q` (Appendix A) | theorem vs lemma, body vs appendix | Proof note promotes the three $\klinv$ monotonicity results to body-level theorems in §2; full paper keeps them as lemmas in Appendix A, cited from the body by forward reference. Statements identical. |
| Monotonicity of $\klinv$ in $\varepsilon$ | `thm:mono-eps` (body §2) | `lem:klinv-mono-eps` (Appendix A) | theorem vs lemma, body vs appendix | Same structural split. |
| Monotonicity of $\klinv$ in $p$ | `thm:mono-p` (body §2) | `lem:klinv-mono-p` (Appendix A) | theorem vs lemma, body vs appendix | Same structural split. |

These differences are presentational and have been in both documents
across multiple review phases; they are intentional and should be
preserved.

---

## Overall verdict

**Match status**: 13 of 16 shared mathematical objects have identical
statements up to notation and environment-type. Every theorem (T1–T10)
and every corollary (C1) and definition (D1) match mathematically; the
only statement-level divergence among theorems is the strict-inequality
clause in the comparison theorem (T4/D1). All three remark-level
divergences (D2, D3, D4) are cases where the proof note has a
*dedicated* remark that the full paper lacks, not cases where the two
disagree mathematically.

**Sync required**:
1. **Mandatory (statement-level)**: D1 — fix the comparison-theorem
   strict-inequality clause in the full paper (both the body
   theorem `thm:non-vacuity` at lines 259–271 and the Appendix C proof
   at line 1191) to match the proof note's per-link split (strict
   first inequality for all $n_1\ge 1$, strict second inequality for
   $n_1\ge 2$). This is the one statement-level correction.
2. **Recommended (expositional)**: D2, D3, D4 — port the three
   proof-note-only remarks (`rem:numerical`, `rem:kl-zero-role`,
   `rem:formal-witness`) into the full paper so the two documents carry
   the same expository scaffolding. These do not change any theorem;
   they make the current full-paper theorems and table entries easier
   to read and tie the "0.709" witness value to its construction.

**Label differences to remember** (cross-document citations):
- `thm:polytime` (note) ↔ `thm:poly-time` (paper).
- `thm:comparison` (note) ↔ `thm:non-vacuity` (paper).
- `lem:maurer` (note) ↔ `lem:maurer-dominance` (paper).
- `thm:mono-q/eps/p` (note, §2 body theorems) ↔ `lem:kl-mono-q` /
  `lem:klinv-mono-eps` / `lem:klinv-mono-p` (paper, Appendix A
  lemmas).

No theorem or lemma has a genuine mathematical conflict; the comparison
theorem is the only statement-level sync target, and the three remark
additions are pure expository carryover.
