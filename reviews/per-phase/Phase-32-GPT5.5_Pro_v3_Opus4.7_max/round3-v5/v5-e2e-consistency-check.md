# Phase 32 Round 3 (v5) — End-to-End Consistency Check

**Date.** 2026-04-25
**Files audited.** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (1395 lines via `solveall-proof-post.log` proxy), `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex`.
**Evidence.** Fresh `grep` output on both .tex and .log files; JSON spot-check on `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/figures/sisyphus_route_a_final_audit_v2.json`.

---

## Checklist

1. **[PASS] No broken cross-references.** `grep -n "??"` on both `.log` files returned zero matches. LaTeX rendered all `\ref{...}` cleanly.

2. **[PASS] Both .tex agree on numerical claims.**
   - 70% B_cert {0.622, 0.632, 0.675, 0.711, 0.778}: present at post.tex:951–955, 1055, 1252; paper.tex:673–677, 752, 1195, 1230. Identical.
   - 70% high-precision {0.62234, 0.63246, 0.67477, 0.71119, 0.77838}: post.tex:976–980, paper.tex:695–699. Identical.
   - 95% B_cert {0.770, 0.780, 0.822, 0.857, 0.922}: post.tex:1166, paper.tex:813. Identical.
   - $C(15000,6.25\!\times\!10^{-5})\!\approx\!15.18$: post.tex:1164, paper.tex:811. Identical.
   - $\varepsilon_{mc}\!\approx\!0.6165$: post.tex:1164, paper.tex:811. Identical.
   - $\delta_{pb,\lambda}=1.5625\!\times\!10^{-3}$ (70%) and $6.25\!\times\!10^{-5}$ (95%): both files match.
   - $|\Lambda|=5$, $\delta_{mc}=0.025$, $\eta_{num}=10^{-10}$, $m=10$: post.tex:925, 1311–1317; paper.tex:646, 1464–1470. Identical.
   - $\tau_a\ge 0.8$, $C=9$, $m_a\in\{1625,2380,8400,7820,1400\}$, walltime 38.24h on 3xH100: post.tex:1328, paper.tex:1481, plus paper.tex:54 abstract. Identical.

3. **[PASS] Λ_80 PAC-Bayes objects paragraph in both files.** `\paragraph{Formal specification of the $\Lambda_{80}$ PAC-Bayes objects.}` at post.tex:900 and paper.tex:621. Body text (the $w_a^{\mathrm{ref}}$ → prior → posterior → $\KL_{ub,\lambda}$ specification) is consistent and self-contained in both files.

4. **[PASS] $D_{\mathrm{mc}}$ dominator phrasing in Cor 16 consistent.** Five matches each in both files at post.tex:806, 808, 810 and paper.tex:512, 514, 516. The new wording "$D_{\mathrm{mc}}\ge\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ almost surely; ... For uniform per-configuration budgets ... and any almost-sure cardinality bound $|\Lambda|\le K$, one may take $D_{\mathrm{mc}}=K(\delta_{mc}+\delta_{num})$" appears verbatim in both.

5. **[PARTIAL — minor residual]** Selection-rule wording is now $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable in the binding selection-rule sentences (post.tex:893, 898, 902 hits; paper.tex:614, 619 hits). However, two LEGACY $(S_0,S_1)$-only selection-rule mentions remain:
   - **paper.tex:54** (abstract): "The $5$-member witness is an $(S_0,S_1)$-measurable post-hoc restriction of the $80$-configuration sweep $\Lambda_{80}$".
   - **paper.tex:1193** (Phase-28 narrative): "any deterministic $(S_0,S_1,U)$-measurable rule" — uses generic $U$ rather than $U_{\mathrm{plug-in}}$, and is in the historical-narrative paragraph, not the binding spec.
   - **post.tex:51** and **paper.tex:54** (introduction/abstract): "an $(S_0,S_1)$-measurable restriction of a pre-declared $80$-configuration pool".
   These are exposition that summarize the result; the formal selection-rule specification (post.tex:893, 898; paper.tex:614, 619) IS uniformly $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable. Recommend tightening abstract/intro for full uniformity (see Remediation).

6. **[FAIL — IEEE-754 still present.]** The literal phrase "IEEE-754" persists in BOTH files at post.tex:936 and paper.tex:657, in the finite-precision interpretation paragraph: "samples $\theta\sim P_\lambda$ rounded to the IEEE-754 grid before the forward pass". The "exactly representable" claim has been removed (zero matches). The surviving usage is expository (it characterizes one of two equivalent readings of $P_\lambda=Q_\lambda$), not a load-bearing claim about exactness. If the user's intent was full removal of any IEEE-754 mention from the Setup-region paragraphs, this is not yet achieved. If the intent was only to drop the "exactly representable" overclaim, this is achieved.

7. **[PASS] Seed-conditioning direction fixed.** "applied conditional on the realized" → zero matches in both files. "applied over the law of" → matches at post.tex:923 and paper.tex:644 (one instance each). Both files now read "the Hoeffding / empirical-Bernstein concentration inequalities are applied over the law of these random variables".

8. **[PASS] Master seed $b_0=123$ in reproducibility appendix.** post.tex:1331 and paper.tex:1484 both contain "A single master base seed $b_0=123$ is logged in the run artifact `sisyphus_route_a_final_audit_v2.json`". Domain-separation salt structure $(b_0,\mathtt{"plugin"})$, $(b_0,\mathtt{"cert"})$, $(b_0,\mathtt{"audit"},\dots)$ is identically described in both files.

9. **[PASS] Absolute-error fix applied.** `|B_{\mathrm{cert}}-B_{\mathrm{ana}}|` → zero matches in both files. The one-sided envelope `B_{\mathrm{ana}}\le B_{\mathrm{cert}}\le B_{\mathrm{ana}}+\eta_{num}` is present at post.tex:985 and paper.tex:689 (table caption) — both correctly state the one-sided certificate-safe interval.

10. **[PASS] 70% per-witness micro-table values unchanged.** post.tex:976–980 displays `0.13483, 0.14505, 0.18789, 0.22489, 0.29356` for $\hat L_{S_1}^{(m)}$. The paper.tex twin at 695–699 displays the identical column. None of the v5 edits perturbed these.

11. **[PASS] JSON audit-MC means consistent with displayed text.** The JSON `audit_loss_mean` field gives `{0.13278994, 0.14174033, 0.18927880, 0.22343397, 0.28631819}` for {ConvNeXt-Large, ViT-L/16, Swin-Tiny, EfficientNet-B0, ResNet-18}. Displayed audit-risk estimates in both .tex are `{0.133, 0.142, 0.189, 0.223, 0.286}` (post.tex:951–955; paper.tex:673–677). All five round to the displayed 3-decimal value (the ResNet-18 entry $0.28631819\to 0.286$ is the closest case but rounds correctly). Match confirmed.

---

## Overall Verdict

**Status:** PASS with two non-blocking observations.
**Blockers:** 0 mathematical, 2 expositional uniformity items.

The 18 v5 edits are internally consistent across both .tex files. All numerical constants, the new $D_{\mathrm{mc}}$ Cor 16 dominator, the $\Lambda_{80}$ formal-specification paragraph, the master-seed appendix paragraph, the seed-conditioning direction reversal, and the absolute-error → one-sided-envelope fix are uniformly present. JSON↔text spot-check passes. No unresolved LaTeX cross-references.

The only residuals are:
- (Item 5) Three legacy $(S_0,S_1)$-measurable mentions in the abstract/intro that summarize but do not formally specify the selection rule.
- (Item 6) "IEEE-754" still appears in the finite-precision-interpretation paragraph as a description of the rounding grid, not as an "exactly representable" claim.

Both are expositional rather than mathematical; the proof's correctness is unaffected.

---

## Remediation (optional uniformity polish)

If full uniformity of selection-rule wording is desired:

**Edit A.** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` line 54 (abstract):
- old: `The $5$-member witness is an $(S_0,S_1)$-measurable post-hoc restriction of the $80$-configuration sweep $\Lambda_{80}$,`
- new: `The $5$-member witness is an $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable post-hoc restriction of the $80$-configuration sweep $\Lambda_{80}$,`

**Edit B.** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` line 51 (introduction):
- old: `Section~\ref{sec:empirical} exhibits the explicit witness family $\Lambda_{\mathrm{Img}}^{(5)}$ (an $(S_0,S_1)$-measurable restriction of a pre-declared $80$-configuration pool $\Lambda_{80}$),`
- new: `Section~\ref{sec:empirical} exhibits the explicit witness family $\Lambda_{\mathrm{Img}}^{(5)}$ (an $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable restriction of a pre-declared $80$-configuration pool $\Lambda_{80}$),`

**Edit C.** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` line 1193 (Phase-28 narrative):
- old: `any deterministic $(S_0,S_1,U)$-measurable rule restricting the pool`
- new: `any $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable rule restricting the pool`

**Edit D (optional, only if v5 review explicitly asked for IEEE-754 removal).** Both files post.tex:936 and paper.tex:657:
- old: `as the abstract continuous Gaussian (with samples $\theta\sim P_\lambda$ rounded to the IEEE-754 grid before the forward pass)`
- new: `as the abstract continuous Gaussian (with samples $\theta\sim P_\lambda$ rounded to the implemented finite-precision grid before the forward pass)`

These are non-blocking; the v5-state proof package is internally consistent and ready for the Phase 32 round 3 commit/push as-is.
