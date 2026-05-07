# Critic Adjudication — v5 Issues 3 and 4

**Reviewer:** Critic agent (Opus 4.7, 1M context), Phase 32 round 3
**Files inspected:**
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` lines 877–898
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` lines 598–618
- v5 review verbatim, items 3 and 4

(Note: this file was reconstructed from the critic agent's task-completion message; the agent itself was running with read-only tools and could not write the file directly.)

---

## Issue 3 — $\Lambda_{80}$ formally used but not formally specified

**Verdict: GENUINE DEFECT (formalization gap; mathematically minor, formally consequential).**

**Diagnosis.** GPT is correct. Both .tex files invoke a Bonferroni union bound over the entire 80-config pool $\Lambda_{80}$ (post line 894, paper line 615), which is a *PAC-Bayes coverage event* over 80 admissible $(P_\lambda, Q_\lambda)$ pairs. A simultaneous PAC-Bayes statement over $\Lambda_{80}$ requires every $\lambda$ in the pool to have a well-defined $(P_\lambda, Q_\lambda, \KL_{ub,\lambda})$ — otherwise the union bound is rhetorical. The current text only defines these objects for the displayed 5 (post lines 900–914). The 30 fine-tune × 4 σ-grid configs, the 40 no-fine-tune ones outside the witness, and the σ ∈ {0.003, 0.005, 0.01} configs lack explicit specification.

This does **not** change any number — only the 5 witnesses are tracked through certified arithmetic — but the formal coverage event used in family-selection requires the pool's PAC-Bayes objects to exist. A round-trip-tight proof must say so.

**Proposed insertion** — new paragraph immediately *after* the `Certificate-side pool coverage` paragraph (post line 894) and *before* the randomness-source paragraph (post line 896). Insert the **same** paragraph in `tight-pac-bayes-paper.tex` between lines 615 and 617.

```latex
\paragraph{Formal specification of the $\Lambda_{80}$ PAC-Bayes objects.}
The simultaneous PAC-Bayes coverage event of the previous paragraph is well-defined only if every $\lambda\in\Lambda_{80}$ carries an admissible PAC-Bayes triple $(P_\lambda,Q_\lambda,\KL_{ub,\lambda})$. We make these objects explicit here. For each architecture $a\in\mathcal A_{10}$, let $w_a^{\mathrm{ref}}$ denote the publicly distributed pretrained checkpoint; $w_a^{\mathrm{ref}}$ is measurable with respect to a $\sigma$-field independent of $(S_0,S_1,T)$ under the prior-independence assumption above. For every $\lambda=(a,\sigma,f)\in\Lambda_{80}$ define the prior
\[
P_\lambda \;=\; \mathcal N\!\left(w_a^{\mathrm{ref}},\,\sigma^2 I\right),
\]
which is $(S_0,S_1,T)$-independent. The posterior selection rule is
\[
Q_\lambda \;=\;
\begin{cases}
P_\lambda & \text{if } f=\text{no-fine-tune},\\
\mathcal N\!\bigl(w_a^{\mathrm{ref}}+v_\lambda(S_0),\,\sigma^2 I\bigr) & \text{if } f=\text{fine-tune},
\end{cases}
\]
where $v_\lambda:S_0\mapsto v_\lambda(S_0)\in\mathbb R^{\dim(w_a)}$ is the deterministic $S_0$-measurable mean shift produced by the standard fine-tune procedure of Appendix~\ref{app:witness-manifest} (a fixed number of SGD steps on $S_0$ with the deterministic optimizer schedule recorded there); the shift is independent of $(S_1,T)$. The certified KL upper bound is then the closed form for two Gaussians sharing covariance $\sigma^2 I$:
\[
\KL_{ub,\lambda} \;=\;
\begin{cases}
0 & \text{if } f=\text{no-fine-tune},\\
\dfrac{\|v_\lambda(S_0)\|_2^2}{2\sigma^2} & \text{if } f=\text{fine-tune},
\end{cases}
\]
which is the exact $\KL(Q_\lambda\|P_\lambda)$ at the abstract-Gaussian level and serves as a certified upper bound for the implemented finite-precision sampler. The plug-in loss estimator used by step~(i) of the family-selection rule is the standard sample-mean estimator $\hat L_{S_1}^{(m_{\mathrm{plug}})}(Q_\lambda)$ with the plug-in MC count $m_{\mathrm{plug}}$ recorded in Appendix~\ref{app:witness-manifest}; these plug-in values are not used in any formal certificate. The full $\Lambda_{80}$ pool is invoked only for the simultaneous PAC-Bayes coverage event and family-selection measurability; the formal Monte-Carlo-certified endpoints $B_{\mathrm{cert}}(\lambda)$ of Theorem~\ref{thm:certificate} are computed only for the five $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$ selected by that protocol.
```

---

## Issue 4 — Pseudorandom-seed conditioning direction is wrong

**Verdict: GENUINE DEFECT (mathematically wrong as stated; trivially fixable; identical bug appears in both .tex files).**

**Diagnosis.** Confirmed. Post line 896 says "MC concentration inequalities are applied conditional on the realized random base seed in the standard way." Once the base seed is realized, the SHA-256 expansion is deterministic — there is no randomness to concentrate over. Hoeffding/empirical-Bernstein operate on the law of the i.i.d. random variables $U_{\mathrm{cert}}, U_{\mathrm{audit}}$ themselves, not on a δ-mass conditional on the seed. The same wording defect appears in `tight-pac-bayes-paper.tex` line 617.

This is a real formalization defect, but it is purely linguistic — every numerical claim in the paper is correct under the proper framing.

**Proposed replacement — `solveall-proof-post.tex` line 896 (the third sentence of the randomness-sources paragraph).**

OLD (verbatim, second half of line 896 starting from "The base seed is modeled..."):
> The base seed is modeled as an independent random source; the SHA-256 expansion provides bit-exact reproducibility once that base seed is realized, so MC concentration inequalities are applied conditional on the realized random base seed in the standard way.

NEW:
> Formally, $U_{\mathrm{cert}}$ and $U_{\mathrm{audit}}$ are modeled as ideal i.i.d.\ random variables generating the required draws from $Q_\lambda$, and the Hoeffding / empirical-Bernstein concentration inequalities are applied over the law of these random variables (equivalently, over the random base seed / random bit source from which the implementation derives them). The SHA-256 expansion of the realized base seed is a deterministic implementation detail used only to reproduce one realization of $(U_{\mathrm{cert}}, U_{\mathrm{audit}})$ for auditability; once the seed is realized, the sample sequence is fixed and the concentration event has either occurred or failed, but the validity of the inequality is established before conditioning on the realized seed.

**Proposed replacement — `tight-pac-bayes-paper.tex` line 617 (parenthetical inside paragraph (c)).**

OLD (verbatim parenthetical):
> (the bit-exact deterministic expansion provides reproducibility once that base seed is realized; MC concentration inequalities are applied conditional on the realized base seed)

NEW:
> ($U_{\mathrm{audit}}$ is modeled as an ideal i.i.d.\ random variable generating $m_a$ draws from $Q_\lambda$, with the Hoeffding / empirical-Bernstein concentration inequalities applied over the law of $U_{\mathrm{audit}}$ — equivalently, over the random base seed that generates it — and the deterministic SHA-256 expansion serving only as an auditability mechanism for one realized draw)

---

## Summary Table

| Issue | Verdict | Files affected | Severity | Numerical impact |
|---|---|---|---|---|
| 3 ($\Lambda_{80}$ pool spec) | GENUINE DEFECT | post.tex ≈ line 895; paper.tex ≈ line 616 | MAJOR (formalization) | None |
| 4 (seed conditioning) | GENUINE DEFECT | post.tex line 896; paper.tex line 617 | MAJOR (formalization) | None |
