# Agent 1 (Analyst) — Phase 32 round 3 (v5) adjudication of issues 1 and 2

**Scope:** v5 issues 1 (random-Λ lower bound, Cor 16) and 2 (selection-rule inconsistency).
**Files inspected:** `solveall-proof-post.tex` (lines 800–851, 877–896), `proof/tight-pac-bayes-paper.tex` (lines 506–535, 600–620).

---

## Issue 1 — random-Λ lower bound in Cor 16

**Verdict: GENUINE DEFECT (cosmetic but real).** GPT v5 is correct. The corollary statement at lines 803–806 (proof note) and 509–512 (full paper) currently displays the deterministic worst-case bound as the headline LHS of the corollary, then in the *same sentence* of the corollary statement asserts a tighter expression
$1-\sum_{\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}-\sum_\Lambda(\delta_{mc,\lambda}+\delta_{num,\lambda})-\alpha$
without a conditional qualifier on the corollary statement itself. The proof block (lines 829–832 / 529) does the conditional argument correctly via $\mathcal F_{\mathrm{sel}}$ and tower-integration, so the *math* is sound. But a reader who only reads the corollary statement sees a probability lower bound whose RHS contains the random sum $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$. Two clean fixes; we recommend the **deterministic-upper-bound option (b)** because (i) it lets the corollary statement remain unconditional, (ii) the witness has uniform per-config $\delta_{mc,\lambda}=0.025$, $\delta_{num,\lambda}=10^{-10}$, $|\Lambda|=5$, so a deterministic bound $D_{mc}=5(0.025+10^{-10})\approx 0.125$ holds a.s., and (iii) it requires the smallest edit while pre-empting the GPT objection.

### Edit 1A — `solveall-proof-post.tex`, lines 803–806

**OLD** (lines 803–806):
```
1 - \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\bigl(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr) - \alpha,
\]
the deterministic worst-case lower bound obtained by union-bounding the certificate-side Monte Carlo and numerical events over the entire pool. When $U_{\mathrm{cert}}$ is drawn fresh after selection so that the selection rule is independent of the cert-side MC, the second sum may be tightened to $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$, yielding the (random-$\Lambda$) lower bound $1-\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}-\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})-\alpha$ via the conditional argument in the proof.
```

**NEW** (replace verbatim):
```
1 - \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\bigl(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr) - \alpha,
\]
the deterministic worst-case lower bound obtained by union-bounding the certificate-side Monte Carlo and numerical events over the entire pool. Equivalently, when $U_{\mathrm{cert}}$ is drawn fresh after selection (so the selection rule is independent of the cert-side MC), the certificate-side Monte Carlo and numerical sum is bounded by any deterministic constant $D_{\mathrm{mc}}$ satisfying $D_{\mathrm{mc}}\ge\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ almost surely; the corollary then holds with the (deterministic) tighter lower bound
\[
1 - \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda} - D_{\mathrm{mc}} - \alpha,
\]
via the conditional argument given in the proof. For uniform per-configuration budgets $\delta_{mc,\lambda}\equiv\delta_{mc}$, $\delta_{num,\lambda}\equiv\delta_{num}$ and any almost-sure cardinality bound $|\Lambda|\le K$, one may take $D_{\mathrm{mc}}=K(\delta_{mc}+\delta_{num})$.
```

### Edit 1B — `proof/tight-pac-bayes-paper.tex`, lines 510–512

**OLD** (line 510 onward, the same sentence pattern):
```
1 - \sum_{\lambda\in\Lambda_{\mathrm{pool}}}\bigl(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr) - \alpha,
\]
the deterministic worst-case lower bound obtained by union-bounding the certificate-side Monte Carlo and numerical events over the entire pool. When $U_{\mathrm{cert}}$ is drawn fresh after selection so that the selection rule is independent of the cert-side MC, the second sum may be tightened to $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$, yielding the (random-$\Lambda$) lower bound $1-\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}-\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})-\alpha$ via the conditional argument in the proof.
```

**NEW** (identical text to Edit 1A, kept verbatim across both files for consistency).

### Witness application note (no edit; for record)

For $\Lambda_{\mathrm{Img}}^{(5)}$: $|\Lambda|=5$, $\delta_{mc}=0.025$, $\delta_{num}=10^{-10}$, hence $D_{\mathrm{mc}}=5(0.025+10^{-10})=0.125+5\times 10^{-10}\le 0.1250000005$. The familywise allocation block at lines 1122–1133 (proof note) already uses $\sum_{\Lambda_{\mathrm{Img}}^{(5)}}\delta_{mc,\lambda}=0.005$ deterministically (because the witness is a fixed 5-tuple by the time these numbers are added), so no numerical reallocation is needed downstream.

---

## Issue 2 — selection rule "deterministic $(S_0,S_1)$-measurable" vs "uses $U_{\mathrm{plug-in}}$"

**Verdict: GENUINE DEFECT (wording inconsistency).** GPT v5 is correct. Line 889 of the proof note (and line 610 of the full paper) say the rule is *deterministic $(S_0,S_1)$-measurable*; the parenthetical at the end of the same sentence then reads "measurable with respect to $(S_0,S_1,U)$ (absorbed into the auxiliary non-audit randomness $U$ of Theorem~\ref{thm:kendall})". The very next paragraph (line 896 / 617) describes $U_{\mathrm{plug-in}}$ as the MC randomness driving step (i). The cleanest reading is "$(S_0,S_1,U_{\mathrm{plug-in}})$-measurable", and the corollary hypothesis is already framed in $(S_0,S_1,U)$; we should make the witness paragraph match the abstract in which $U=U_{\mathrm{plug-in}}$ is the auxiliary non-audit randomness folded into Theorem 14 / Cor 16.

### Edit 2A — `solveall-proof-post.tex`, line 889

**OLD** (the exactly-one-sentence selection rule, line 889 — full sentence reproduced):
```
The displayed family $\Lambda_{\mathrm{Img}}^{(5)}$ is selected by the following deterministic $(S_0,S_1)$-measurable rule, applied before any audit computation on $T$: (i)~take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per architecture family over $\Lambda_{80}$ (yielding ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for Swin, and EfficientNet-B0 for Classic CNN); ties are broken lexicographically by $(\sigma,\text{fine-tune flag},\text{architecture key})$, with the lexicographic order itself fixed before observing the data (no actual ties occur in the realized values, by inspection); (ii)~add ResNet-18 as a legacy Classic-CNN depth comparison. Step~(i) is measurable with respect to $(S_0,S_1)$ (the plug-in $B_{\kl}^{\mathrm{Ma}}$ values use $\hat L_{S_1}$ and $\KL_{ub}$); step~(ii) is a fixed architectural choice independent of all data. Thus the family indices $\{\lambda_1,\dots,\lambda_5\}$ and the resulting certificates $B_{\mathrm{cert}}(\lambda)$ are measurable with respect to $(S_0,S_1,U)$ (absorbed into the auxiliary non-audit randomness $U$ of Theorem~\ref{thm:kendall}) and independent of the audit sample $T$; Theorem~\ref{thm:kendall}'s ``fixed finite family'' clause is therefore to be read conditional on $(S_0,S_1,U)$, under which $\Lambda_{\mathrm{Img}}^{(5)}$ is deterministic.
```

**NEW** (replace verbatim):
```
The displayed family $\Lambda_{\mathrm{Img}}^{(5)}$ is selected by the following $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable rule, applied before any audit computation on $T$: (i)~take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per architecture family over $\Lambda_{80}$ (yielding ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for Swin, and EfficientNet-B0 for Classic CNN); ties are broken lexicographically by $(\sigma,\text{fine-tune flag},\text{architecture key})$, with the lexicographic order itself fixed before observing the data (no actual ties occur in the realized values, by inspection); (ii)~add ResNet-18 as a legacy Classic-CNN depth comparison. Step~(i) is measurable with respect to $(S_0,S_1,U_{\mathrm{plug-in}})$ (the plug-in $B_{\kl}^{\mathrm{Ma}}$ values use $\hat L_{S_1}$, $\KL_{ub}$, and the plug-in Monte Carlo draws $U_{\mathrm{plug-in}}$); step~(ii) is a fixed architectural choice independent of all data. Thus the family indices $\{\lambda_1,\dots,\lambda_5\}$ and the resulting certificates $B_{\mathrm{cert}}(\lambda)$ are measurable with respect to $(S_0,S_1,U_{\mathrm{plug-in}})$ --- absorbed into the auxiliary non-audit randomness $U:=U_{\mathrm{plug-in}}$ of Theorem~\ref{thm:kendall} and Corollary~\ref{cor:master-random-family}, where it is required only that $U$ be independent of the audit sample $T$ conditional on $(S_0,S_1)$ --- and independent of the audit sample $T$. Theorem~\ref{thm:kendall}'s ``fixed finite family'' clause is therefore to be read conditional on $(S_0,S_1,U_{\mathrm{plug-in}})$, under which $\Lambda_{\mathrm{Img}}^{(5)}$ is deterministic.
```

### Edit 2B — `proof/tight-pac-bayes-paper.tex`, line 610

**OLD** (full paper, line 610, the analogous sentence — substantively identical to Edit 2A's OLD).

**NEW** (apply the same wording as Edit 2A's NEW, preserving the cross-references to `tab:imagenet`/`thm:kendall` etc. that are specific to the long paper).

### Prerequisite consistency check (additional polish, not raised by user)

Line 894 (proof note) / 615 (full paper) and 1133 (proof note) describe $\Lambda_{\mathrm{Img}}^{(5)}$ as a "post-hoc $(S_0,S_1,U)$-measurable restriction of a uniformly-covered pool". The $U$ here is implicitly $U_{\mathrm{plug-in}}$ in context, but for full coherence with the new wording, a one-token edit on line 894 — replacing "deterministic $(S_0,S_1,U)$-measurable rule" with "$(S_0,S_1,U_{\mathrm{plug-in}})$-measurable rule" and "post-hoc $(S_0,S_1,U)$-measurable restriction" with "post-hoc $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable restriction" — preserves the convention that $U$ in the abstract Cor 16 hypothesis equals $U_{\mathrm{plug-in}}$ in this concrete witness. Apply the same change at line 615 in the full paper. (Polish; does not affect any numerical claim.)

---

## Summary table

| Issue | Severity | File(s) | Lines | Change type |
|------|---------|--------|-------|-------------|
| 1 (random-Λ LB) | Genuine defect (formal, fixable in 4 lines) | both | proof note 803–806; full paper 510–512 | replace one sentence with $D_{\mathrm{mc}}$ deterministic upper bound |
| 2 (selection rule) | Genuine defect (wording) | both | proof note 889 + 894; full paper 610 + 615 | replace "deterministic $(S_0,S_1)$" with "$(S_0,S_1,U_{\mathrm{plug-in}})$" throughout |

Total mathematical content unchanged: deterministic $D_{\mathrm{mc}}=5(0.025+10^{-10})$ matches the proof's existing 70% allocation arithmetic ($\sum_{\Lambda_{\mathrm{Img}}^{(5)}}\delta_{mc,\lambda}=0.005$ figure already deterministic). The 70% / 95% endpoints, $\tau_a\ge 0.8$, and Bonferroni union bound over $\Lambda_{80}$ are untouched.

## Recommendations

1. Apply both edits in v5; recompile both PDFs.
2. v5 should explicitly reply to GPT: "issue 1 fixed via $D_{\mathrm{mc}}$ deterministic upper bound; issue 2 fixed by uniformly using $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable wording."
3. Have the verifier agent confirm no other instance of "deterministic $(S_0,S_1)$-measurable" / "deterministic $(S_0,S_1,U)$" appears outside the harmonized passages.

### Open Questions

- [ ] Should the corollary statement also flag the case "$U_{\mathrm{cert}}$ shares randomness with $U_{\mathrm{plug-in}}$" → this is already covered by the *equivalent* clause on line 802 ("certificate-side Monte Carlo coverage may itself be enforced simultaneously over $\Lambda_{\mathrm{pool}}$"), so no extra edit needed; flag for verifier.
- [ ] Does the Appendix A manifest currently log the distinct base seeds for $U_{\mathrm{plug-in}}$ vs $U_{\mathrm{cert}}$? GPT issue 7 says no — separate scope, but the analyst's edit 2A leaves the claim "logged in Appendix~\ref{app:witness-manifest}" intact, which only stands up if appendix logging is added (out of scope for this agent; flag for whoever owns issue 7).
