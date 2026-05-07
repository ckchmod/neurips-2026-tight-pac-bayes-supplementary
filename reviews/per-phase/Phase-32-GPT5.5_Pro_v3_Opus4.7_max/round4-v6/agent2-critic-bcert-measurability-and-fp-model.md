# Critic Adjudication — v6 Issues 3 & 4

**Reviewer:** Critic agent (Opus 4.7, 1M context), Phase 32 round 4
**Mode:** THOROUGH
**Files inspected:**
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (lines 893, 921, 936)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` (lines 614, 642, 657)
- `gpt55-pro-v6-review-verbatim.md`

(File reconstructed from the critic agent's task-completion message; the agent ran with read-only tools.)

---

## Issue 3 — `B_cert` measurability missing `U_cert`

**Classification: GENUINE DEFECT (self-introduced by r3 polish).** v6 is mathematically correct: the family indices $\Lambda_{\mathrm{Img}}^{(5)}$ are $\sigma(S_0,S_1,U_{\mathrm{plug-in}})$-measurable, but each $B_{\mathrm{cert}}(\lambda)$ depends on the cert-side MC draws $U_{\mathrm{cert}}$ (the formal $m=10$ draws explicitly defined in the very next paragraph as "generated independently of $U_{\mathrm{plug-in}}$ after selection"). Treating both as $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable is internally inconsistent with the three-stream decomposition the same paragraph relies on.

Confidence: **HIGH.**

### Proposed edit — `solveall-proof-post.tex` line 893 (single sentence inside the `Step (i)/(ii)` paragraph)

**OLD (verbatim, the trailing two sentences of line 893):**
`Thus the family indices $\{\lambda_1,\dots,\lambda_5\}$ and the resulting certificates $B_{\mathrm{cert}}(\lambda)$ are measurable with respect to $(S_0,S_1,U_{\mathrm{plug-in}})$ --- absorbed into the auxiliary non-audit randomness $U:=U_{\mathrm{plug-in}}$ of Theorem~\ref{thm:kendall} and Corollary~\ref{cor:master-random-family}, where it is required only that $U$ be independent of the audit sample $T$ conditional on $(S_0,S_1)$ --- and independent of the audit sample $T$. Theorem~\ref{thm:kendall}'s ``fixed finite family'' clause is therefore to be read conditional on $(S_0,S_1,U_{\mathrm{plug-in}})$, under which $\Lambda_{\mathrm{Img}}^{(5)}$ is deterministic.`

**NEW (verbatim replacement):**
`Thus the family indices $\{\lambda_1,\dots,\lambda_5\}$ are measurable with respect to $\sigma(S_0,S_1,U_{\mathrm{plug-in}})$, while the formal certificates $B_{\mathrm{cert}}(\lambda)$ for $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$ are measurable with respect to $\sigma(S_0,S_1,U_{\mathrm{plug-in}},U_{\mathrm{cert}})$, since they additionally depend on the cert-side Monte Carlo draws of paragraph~(b) below. Both $\sigma$-fields are absorbed into the auxiliary non-audit randomness $U:=(U_{\mathrm{plug-in}},U_{\mathrm{cert}})$ of Theorem~\ref{thm:kendall} and Corollary~\ref{cor:master-random-family}, where it is required only that $U$ be independent of the audit sample $T$ conditional on $(S_0,S_1)$, which is satisfied by construction (cf.\ paragraph~(c) below). The ``fixed finite family'' clause of Theorem~\ref{thm:kendall} is therefore to be read conditional on $\sigma(S_0,S_1,U_{\mathrm{plug-in}})$ for the family indices and on $\sigma(S_0,S_1,U_{\mathrm{plug-in}},U_{\mathrm{cert}})$ for the ranking values $B_{\mathrm{cert}}(\lambda)$; under either conditioning $\Lambda_{\mathrm{Img}}^{(5)}$ is deterministic, and under the latter the ranking values are deterministic as well.`

### Proposed edit — `tight-pac-bayes-paper.tex` line 614 (mirror; identical replacement)

---

## Issue 4 — Finite-precision Gaussian model for full $\Lambda_{80}$

**Classification: GENUINE DEFECT (self-introduced by r3 polish).** The r3 patch (line 921 / 642) asserts that the continuous-Gaussian formula $\|v_\lambda\|^2/(2\sigma^2)$ "serves as a certified upper bound for the implemented finite-precision sampler" without specifying which sampler model is meant. v6 is correct that this is a model-dependent claim: rounding-after-Gaussian admits a clean DPI argument, but direct discrete Box-Muller/Marsaglia does not. Worse, line 936 / 657 explicitly offers Box-Muller/Marsaglia as a permissible reading — exactly the model under which the upper bound is *not* automatic. The two paragraphs are jointly inconsistent.

Confidence: **HIGH.**

### Proposed edit A — `solveall-proof-post.tex` line 921 (replace the trailing clause after the $\KL_{ub,\lambda}$ display)

**OLD (verbatim, the sentence beginning at "which is the exact"):**
`which is the exact $\KL(Q_\lambda\|P_\lambda)$ at the abstract-Gaussian level and serves as a certified upper bound for the implemented finite-precision sampler.`

**NEW:**
`which is the exact $\KL(Q_\lambda\|P_\lambda)$ at the abstract-Gaussian level. For every $\lambda\in\Lambda_{80}$, the formal PAC-Bayes object is the continuous Gaussian distribution composed with the fixed deterministic finite-precision rounding map $\mathrm{round}:\mathbb R^{\dim(w_a)}\to\mathcal G_{\mathrm{fp}}$ used by the predictor $h_\theta$ during evaluation; the data-processing inequality applied to this rounding map yields $\KL(\mathrm{round}_*Q_\lambda\,\|\,\mathrm{round}_*P_\lambda)\le \KL(Q_\lambda\|P_\lambda)=\KL_{ub,\lambda}$, so the continuous Gaussian KL is a certified upper bound for the implemented sampler at every pool element. For the selected no-fine-tune witnesses, $Q_\lambda=P_\lambda$ as continuous Gaussians, hence $\mathrm{round}_*Q_\lambda=\mathrm{round}_*P_\lambda$ and the implemented-distribution KL is exactly zero.`

### Proposed edit B — `solveall-proof-post.tex` line 936 (delete the Box-Muller/Marsaglia alternative reading)

**OLD (verbatim line 936):**
`For the present finite-precision interpretation of $h_\theta$, $P_\lambda=Q_\lambda$ may equivalently be read either as the abstract continuous Gaussian (with samples $\theta\sim P_\lambda$ rounded to the implemented finite-precision grid before the forward pass) or directly as the implemented finite-precision sampling distribution induced by the standard Box--Muller / Marsaglia routine. In either reading $\KL(Q_\lambda\|P_\lambda)=0$ exactly, since the two distributions coincide as measures on the same parameter space, and Theorem~\ref{thm:certificate} applies on the implemented distribution.`

**NEW:**
`For the present finite-precision interpretation of $h_\theta$, $P_\lambda=Q_\lambda$ is read as the abstract continuous Gaussian composed with the fixed deterministic rounding map of the previous paragraph; equivalently, samples $\theta\sim P_\lambda$ are drawn at full precision and rounded to the implemented finite-precision grid before the forward pass. Since $Q_\lambda=P_\lambda$ as continuous Gaussians, the rounded distributions also coincide and $\KL(\mathrm{round}_*Q_\lambda\,\|\,\mathrm{round}_*P_\lambda)=0$ exactly, so Theorem~\ref{thm:certificate} applies on the implemented distribution with zero certified KL upper bound.`

### Proposed edits A' and B' — `tight-pac-bayes-paper.tex` lines 642 and 657

Mirror images of A and B. Apply the same NEW replacements (the new wording subsumes both readings).

---

## Audit summary

| Issue | Classification | Files touched | Net structural change |
|---|---|---|---|
| 3 | Genuine self-introduced (r3) | post 893, paper 614 | Split measurability into two $\sigma$-fields; redefine $U:=(U_{\mathrm{plug-in}},U_{\mathrm{cert}})$ |
| 4 | Genuine self-introduced (r3) | post 921+936, paper 642+657 | Commit to "Gaussian-then-round" model; invoke DPI; remove Box-Muller alternative |

**No numerical values change.** The five $B_{\mathrm{cert}}$ endpoints, both 70% and 95% allocations, and Cor-16 arithmetic ($D_{\mathrm{mc}}=0.125$) are unaffected, because the witness regime is $Q=P$ on no-fine-tune slabs. The fixes are formalization-only.

**Verdict on v6 issues 3 and 4: ACCEPT v6's diagnosis. Apply both edits.**
