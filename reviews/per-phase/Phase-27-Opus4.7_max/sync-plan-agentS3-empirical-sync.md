# Sync Plan Agent S3 — Empirical-section sync audit

Audit scope: verify that the seven §9.1 changes just applied to `solveall-proof-post.tex` are faithfully mirrored in the full paper `tight-pac-bayes-paper.tex`, with appropriate adaptations for the full paper's table/figure infrastructure and its additional header sections (abstract, intro Table 1, criterion summary, discussion, conclusion). All line numbers refer to the current commit (branch `phase24-route-a-refresh`).

Files:
- FULL PAPER: `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` (1386 lines)
- PROOF NOTE: `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (1149 lines; just revised)

---

## Fix-by-fix sync plan for §5 (7 changes)

### Fix 1 — NEW "Family-selection protocol" paragraph

**Proof note source (lines 766–767):**
> "**Family-selection protocol.** The displayed family $\Lambda_{\mathrm{Img}}^{(5)}$ was fixed by the following pre-registered selection rule, applied before any audit computation on $T$: (i) take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per architecture family over the larger $\Lambda_{80}$ sweep (yielding ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for Swin, and EfficientNet-B0 for Classic CNN); (ii) add ResNet-18 as a legacy Classic-CNN depth comparison. Step (i) is measurable with respect to $(S_0,S_1)$ only (the plug-in $B_{\kl}^{\mathrm{Ma}}$ values use $\hat L_{S_1}$ and $\KL_{ub}$); step (ii) is a fixed architectural choice independent of all data. Thus the family indices $\{\lambda_1,\dots,\lambda_5\}$ and hence the certificates $B_{\mathrm{cert}}(\lambda)$ are measurable with respect to $(S_0,S_1,U)$ (absorbed into the auxiliary non-audit randomness $U$ of Theorem~\ref{thm:kendall}) and independent of the audit sample $T$; Theorem~\ref{thm:kendall}'s 'fixed finite family' clause is to be read conditional on $(S_0,S_1,U)$, under which $\Lambda_{\mathrm{Img}}^{(5)}$ is deterministic."

**Corresponding full-paper location:** §5.1 "Explicit five-configuration ImageNet family", line 512, which currently contains a single terse sentence that plays the same conceptual role:

> "For theorem-level use, this displayed family is fixed in the manuscript independently of the final audit-side pair-count verification used to certify Criterion~3."

This sentence is inadequate: it asserts the family is "fixed in the manuscript" but does not spell out (a) how, (b) the plug-in-best-per-family + ResNet-18 rule, or (c) the $(S_0,S_1,U)$ measurability that discharges Theorem 3.6 (audit-Kendall)'s "fixed finite family" hypothesis.

**Proposed sync edit:** After line 512's "...fixed in the manuscript independently of the final audit-side pair-count verification used to certify Criterion~3." (in the paragraph that begins "The open problem is existential..."), insert a new `\paragraph{Family-selection protocol.}` block copied verbatim from proof-note lines 766–767, with the citation `Theorem~\ref{thm:kendall}` unchanged (label is identical in both documents: `thm:kendall`). No adaptation needed for the full paper because Table 1 reference is still available via `Table~\ref{tab:imagenet}` (line 627) for the $\Lambda_{80}$ plug-in values. Optionally add a forward reference: "(see Table~\ref{tab:imagenet} for the per-architecture plug-in best values underlying step (i))."

Place the new paragraph immediately before the line-512 sentence "Each configuration in $\Lambda_{\mathrm{Img}}^{(5)}$ is evaluated with a fully tracked formal certificate...". Estimated size: ~15 lines of TeX.

### Fix 2 — NEW pretraining-sample-disjointness clause inside the $P_\lambda$ construction

**Proof note source (line 780):**
> "Thus $P_\lambda$ is independent of $(S_1,T)$ — indeed it may be regarded as the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$, **provided the pretraining data used to produce the reference weights $w_\lambda^{\mathrm{ref}}$ is disjoint from $(S_0,S_1,T)$. In our experiments, $(S_0,S_1,T)$ is the seed-123 partition of the ImageNet-1K validation split (20,000/15,000/15,000 of the 50,000 images), while every $w_\lambda^{\mathrm{ref}}$ is pretrained on the disjoint ImageNet-1K training split ($\sim$1.28M images), so this convention holds.** Consequently $\KL(Q_\lambda\|P_\lambda)=0$..."

**Corresponding full-paper location:** §5.1, lines 519–527, contains the same $P_\lambda$/$Q_\lambda$ construction but the disjointness clause is missing. The existing full-paper text (line 523) is:

> "Thus $P_\lambda$ is independent of $(S_1,T)$ --- indeed it may be regarded as the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$ --- and $\KL(Q_\lambda\|P_\lambda)=0$ for all $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$."

**Proposed sync edit:** Replace the em-dash closure "--- and" with a parenthetical disjointness clause matching the proof note. Exact replacement:

- Old (line 523): `Thus $P_\lambda$ is independent of $(S_1,T)$ --- indeed it may be regarded as the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$ --- and`
- New: `Thus $P_\lambda$ is independent of $(S_1,T)$ --- indeed it may be regarded as the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$, provided the pretraining data used to produce the reference weights $w_\lambda^{\mathrm{ref}}$ is disjoint from $(S_0,S_1,T)$. In our experiments, $(S_0,S_1,T)$ is the seed-$123$ partition of the ImageNet-1K validation split ($20{,}000/15{,}000/15{,}000$ of the $50{,}000$ images), while every $w_\lambda^{\mathrm{ref}}$ is pretrained on the disjoint ImageNet-1K training split ($\sim 1.28$M images), so this convention holds. Consequently`

Estimated size: ~3 new sentences, ~4 lines of TeX. No adaptation needed.

### Fix 3 — NEW `rem:kl-zero-role` remark explicitly acknowledging KL=0 structural role

**Proof note source (lines 810–817):** new `\begin{remark}[Structural role of $\KL=0$ on this witness family]` `\label{rem:kl-zero-role}` placed immediately after the certificates table (lines 789–801) and the "Thus every member..." statement (lines 803–808). Content: $Q_\lambda=P_\lambda$ so $\KL=0$ and $\varepsilon_{pb}^{\mathrm{cert}}$ is an architecture-independent constant; ranking is a monotone consequence of a constant offset applied to the $p_{\mathrm{cert}}$-induced order; a finite-KL fine-tuning program with architecture-dependent work is a separate stronger program noted in the Conclusion.

**Corresponding full-paper location:** No matching remark currently exists anywhere in §5 of the full paper. The full paper already contains `KL(Q_\lambda\|P_\lambda)=0` (line 525) and the existing `Remark: Empirical non-vacuity` (lines 273–275) but nothing that articulates the constant-offset structural role.

**Proposed sync edit:** Insert the full proof-note `rem:kl-zero-role` verbatim into §5.1 of the full paper, placed immediately after line 547 ("Thus every member of $\Lambda_{\mathrm{Img}}^{(5)}$ satisfies $B_{\mathrm{cert}}(\lambda) < 1$, so the family gives five explicit ImageNet-scale formal non-vacuity witnesses.") and before the `\paragraph{Audit-set intervals.}` at line 549. Label `rem:kl-zero-role` is safe to reuse (no collision in the full paper). Add an optional back-reference to Theorem 3.4 (direct-monotonicity) since that theorem is where the $p_{\mathrm{cert}}$-induced order is formally invoked — e.g., close the remark with "(see Theorem~\ref{thm:monotonicity} for the direct-monotonicity form of this statement)".

Estimated size: ~10 lines of TeX (identical to the proof-note source).

Consistency note: this new remark should be cross-referenced from §6 Discussion / §7 Conclusion when those sections are synced (see below). The proof-note Conclusion at lines 1037 already says "A stronger future program remains a natural next step: it would move beyond the present sample-split Gibbs setting..." which covers the forward pointer.

### Fix 4 — NEW "Monte Carlo audit Bonferroni split" paragraph

**Proof note source (lines 838–861):** introduces $\alpha_H>0$ and $\{\delta_{\mathrm{audit,mc},\lambda}\}$ with $\alpha_H+\sum_\lambda\delta_{\mathrm{audit,mc},\lambda}\le\alpha$, replaces Hoeffding radius with $t_H=\sqrt{\ln(2M/\alpha_H)/(2n_2)}$, and uses padded intervals of half-width $t_H+\varepsilon_{\mathrm{audit,mc}}(\lambda)$. Exact-audit regime recovers $t_H=t$.

**Corresponding full-paper location:** §5.1, lines 549–571. The full paper already has two pieces:
1. Lines 549–557: Hoeffding radius `t ≈ 0.01329` with `\alpha=0.05, M=5`.
2. Lines 558–571: Monte Carlo-approximated audit case with half-width $\varepsilon_{\mathrm{audit,mc}}(\lambda)$, but using the **unsplit** radius `t` (not `t_H`) and without the explicit Bonferroni split between $\alpha_H$ and $\sum_\lambda\delta_{\mathrm{audit,mc},\lambda}$.

**The bug to fix:** The full paper (line 570) currently writes padded intervals as `[\hat L_T^{(m_a)} - t - \varepsilon_{\mathrm{audit,mc}}, ...]`. This silently overspends the audit budget: the same `t` that would be correct for the exact regime (with $\alpha = 0.05$) is reused in the MC regime without reallocating the Hoeffding budget. The proof note correctly splits: $\alpha_H + \sum_\lambda \delta_{\mathrm{audit,mc},\lambda} \le \alpha$, with $t_H = \sqrt{\ln(2M/\alpha_H)/(2n_2)}$.

**Proposed sync edit:**
- Insert a new `\paragraph{Monte Carlo audit Bonferroni split.}` block between current lines 557 and 558 (i.e., between the exact-audit interval block and the MC block). Copy proof-note lines 838–861 verbatim. Replace the existing MC-audit paragraph (lines 558–571) with the proof-note MC formulation (defining $\hat L_T^{(m_a)}(Q_\lambda)$, the union-bound failure probability, and the padded intervals with $t_H+\varepsilon_{\mathrm{audit,mc}}(\lambda)$).
- Add the final parenthetical: "(In the exact-audit regime, $\alpha_H=\alpha$ and $\delta_{\mathrm{audit,mc},\lambda}=0$, so $t_H=t$ and the padded intervals reduce to the unpadded Hoeffding intervals above.)" — copied from proof-note line 861.

Estimated size: ~25 lines of TeX, replacing ~15 lines of existing TeX; net ~+10 lines.

### Fix 5 — NEW rank-vs-value framing sentence

**Proof note source (line 926):**
> "Here 'predictive tightness' is interpreted in the rank-correlation sense permitted by the open problem ('for example, high rank correlation'); the absolute magnitude gap $B_{\mathrm{cert}}-L_\cD$ is dominated by $\varepsilon_{mc}$ at $m=10$ and tightens toward the plug-in value as $m\to\infty$, as documented in Remark~\ref{rem:formal-witness}."

**Corresponding full-paper location:** §5.1 "Existential witness branch" paragraph, line 597–598. Currently reads:
> "Because the open problem is existential, either explicit family may serve as the theorem-level witness once its corresponding audit-side separation condition is discharged. Concretely, $\Lambda_{\mathrm{Img}}^{(5)}$ yields Criterion~3 at threshold $\tau_0^{(5)}=0.8$, while the stricter subfamily $\Lambda_{\mathrm{Img}}^{(4)}$ yields Criterion~3 at threshold $\tau_0^{(4)}=1$."

**Proposed sync edit:** Add the rank-vs-value framing sentence after the existing "Existential witness branch" paragraph (after line 598). Note: the full paper does not have a `\label{rem:formal-witness}` remark — it was removed from §5 in an earlier phase; the closest equivalent is `Remark: Empirical non-vacuity` (line 273, `\label{}` not present) and the 3rd-party supplementary discussion under §5.2. Option A (adapt ref): reference Table~\ref{tab:formal-witnesses} and Table~\ref{tab:imagenet} instead:

"Here 'predictive tightness' is interpreted in the rank-correlation sense permitted by the open problem ('for example, high rank correlation'); the absolute magnitude gap $B_{\mathrm{cert}}-L_\cD$ visible in Table~\ref{tab:formal-witnesses} is dominated by $\varepsilon_{mc}$ at $m=10$ and tightens toward the plug-in values of Table~\ref{tab:imagenet} as $m\to\infty$."

Option B (add the remark): port the proof-note `rem:formal-witness` (lines 976–979) into the full paper. This is the cleaner sync but adds ~15 lines more content.

Recommendation: Option A (1 sentence). Estimated size: ~2 lines of TeX.

### Fix 6 — "Perfect-order subfamily" REFRAMED as "Perfect-order deterministic-restriction corollary"

**Proof note source (lines 903–924):** replaces the prior `\paragraph{Perfect-order subfamily.}` with `\paragraph{Perfect-order deterministic-restriction corollary.}`. Explicitly states $\Lambda_{\mathrm{Img}}^{(4)}$ is a deterministic restriction of the $\Lambda_{\mathrm{Img}}^{(5)}$ audit event (the choice of subset is deterministic once the audit intervals have been observed) and inherits the familywise confidence $1-\alpha$ without additional probability cost; it is **not a separate pre-registered theorem-level witness family but a post-hoc corollary on the already-covered event**.

**Corresponding full-paper location:** §5.1, lines 589–598:
> "**Perfect-order subfamily.** Define $\Lambda_{\mathrm{Img}}^{(4)} := ...$. If the audit intervals for this subfamily are the exact Hoeffding intervals above, then all 6 unordered pairs are certified concordant, so $\tau_a(B_{\mathrm{cert}},L_{\mathcal D}) = 1$ on the audit event. Using the rounded displayed intervals, this perfect-order conclusion is guaranteed for a uniform added audit half-width $r<0.0037$; for theorem-level use, the subfamily should likewise be certified from the unrounded stored audit outputs and the resulting direct pairwise separation checks.
> **Existential witness branch.** Because the open problem is existential, **either explicit family may serve as the theorem-level witness** once its corresponding audit-side separation condition is discharged. Concretely, $\Lambda_{\mathrm{Img}}^{(5)}$ yields Criterion~3 at threshold $\tau_0^{(5)}=0.8$, while the stricter subfamily $\Lambda_{\mathrm{Img}}^{(4)}$ yields Criterion~3 at threshold $\tau_0^{(4)}=1$."

**The bug to fix:** The bolded phrase "either explicit family may serve as the theorem-level witness" is now inconsistent with the proof-note reframing, which treats $\Lambda^{(4)}$ as a post-hoc deterministic restriction, not a separate pre-registered witness. The full paper's current framing still treats them as two co-equal witness families.

**Proposed sync edit:** (a) Rename the paragraph heading from `\paragraph{Perfect-order subfamily.}` to `\paragraph{Perfect-order deterministic-restriction corollary.}`. (b) Rewrite the paragraph body to match proof-note lines 903–921 verbatim (defining $\Lambda^{(4)}_{\mathrm{Img}}$ as the subset, noting $\binom{4}{2}=6$ pairs all certified concordant on $E_{\mathrm{audit}}$, explicit "deterministic restriction of the $\Lambda_{\mathrm{Img}}^{(5)}$ audit conclusion", "inherits the familywise confidence $1-\alpha$ without additional probability cost", "not a separate pre-registered theorem-level witness family but a post-hoc corollary on the already-covered event", the $r<0.0037$ rounded-interval note, and the direction to use unrounded stored outputs for theorem-level use). (c) Rewrite the `\paragraph{Existential witness branch.}` at line 597–598 to match proof-note line 924: remove "either explicit family may serve"; instead "$\Lambda_{\mathrm{Img}}^{(5)}$ serves as the theorem-level witness... the $\Lambda_{\mathrm{Img}}^{(4)}$ restriction then gives the sharper observational value $\tau_a=1$ on the same audit event... as a corollary, not as a separate pre-registered witness."

Estimated size: net neutral (~15 lines replace ~10 lines; +5 lines).

### Fix 7 — Padded audit-interval formula updated: uses $t_H$ instead of $t$ in the MC-audit regime

Already handled as part of Fix 4 above (same edit block; listing separately per the task spec). The full paper's current MC-regime formula at line 570 uses a bare `t` where `t_H` should appear.

---

## Secondary locations to sync

### Abstract (line 50+)

**Current text (line 53, full paper):**
> "...$9$ of the $10$ unordered pairs are certified concordant, yielding the lower bound $\tau_a \ge 0.8$, while a **four-configuration subfamily attains $\tau_a = 1$ under the corresponding stronger separation condition.** Certificate evaluation is polynomial-time..."

The bolded phrase frames $\Lambda^{(4)}$ as a separate pre-registered witness with its own separation condition. Under the Phase-27 reframing it should be a deterministic restriction on the same audit event.

**Proposed sync edit:** Replace "while a four-configuration subfamily attains $\tau_a = 1$ under the corresponding stronger separation condition" with: "on the same audit event, the deterministic-restriction corollary to the four-configuration subfamily further yields $\tau_a = 1$ without additional probability cost" — paralleling the proof-note Conclusion language at line 1021–1025. Net: 1-sentence rewording. ~1 line.

### Introduction Table 1 (line 93+, `tab:summary`)

**Current row (line 101):**
> "Pred.\ tightness & Audit Kendall theorem & $\tau_a\ge 0.8$ on $\Lambda_{\mathrm{Img}}^{(5)}$ once audit intervals are exact / sufficiently sharp; **$\tau_a=1$ on $\Lambda_{\mathrm{Img}}^{(4)}$ under stronger separation**"

The bolded clause has the same "stronger separation" framing that Fix 6 retires. Under the new framing, $\Lambda^{(4)}$ does not need a separate stronger condition — it is a deterministic restriction of the same event.

**Proposed sync edit:** Replace "under stronger separation" with "as a deterministic restriction on the same audit event" (or shorter: "on the same audit event (deterministic restriction)"). Net: ~4 words changed.

### §5.3 Criterion verification summary (line 669+, `tab:criteria`)

**Current row (line 679):**
> "3. Pred.\ tightness & Theorem-level / supplementary & $+1.0$ within-group plug-in & **$\tau_a\ge 0.8$ on $\Lambda_{\mathrm{Img}}^{(5)}$; $\tau_a=1$ on $\Lambda_{\mathrm{Img}}^{(4)}$**; overall plug-in $+0.450$"

Same "co-equal families" framing. **Proposed sync edit:** Replace the bolded subclause with "$\tau_a\ge 0.8$ on $\Lambda_{\mathrm{Img}}^{(5)}$ (with $\tau_a=1$ on the $\Lambda_{\mathrm{Img}}^{(4)}$ deterministic restriction)". Net: ~5 words changed.

### §6 Discussion (lines 974–990)

**Current text (line 979):**
> "The current theorem-level criterion~3 guarantee is intentionally based on observable audit intervals on the explicit witness **families $\Lambda_{\mathrm{Img}}^{(5)}$ and $\Lambda_{\mathrm{Img}}^{(4)}$**."

Plural "families" reads as two co-equal pre-registered witnesses.

**Proposed sync edit:** Replace with "...on the explicit witness family $\Lambda_{\mathrm{Img}}^{(5)}$ (together with the deterministic-restriction corollary $\Lambda_{\mathrm{Img}}^{(4)}$ on the same audit event)." Net: ~1 line reworded.

### §7 Conclusion (lines 993–1019)

**Current text (lines 1010–1012):**
> "**A four-configuration subfamily** attains perfect certified rank agreement, $\tau_a(B_{\mathrm{cert}},L_{\mathcal D}) = 1$."

This stands alone as a new sentence after the $\tau_a\ge 0.8$ statement, implying a separate witness. The proof-note Conclusion (lines 1021–1025) instead phrases this as:
> "On the same audit event, the deterministic-restriction corollary to the four-configuration subset $\Lambda_{\mathrm{Img}}^{(4)}$ (Section~\ref{sec:empirical}) further yields perfect certified rank agreement, $\tau_a(B_{\mathrm{cert}},L_{\mathcal D})\big|_{\Lambda_{\mathrm{Img}}^{(4)}} = 1$, as a post-hoc observation without additional probability cost."

**Proposed sync edit:** Rewrite the full-paper Conclusion sentence at lines 1010–1012 verbatim to match proof-note lines 1021–1025. Net: ~3 lines for ~2 lines (+1).

Also update line 947 in the Phase 24 discussion:
> "current theorem-level claims are carried only by the explicit witness **families $\Lambda_{\mathrm{Img}}^{(5)}$ and $\Lambda_{\mathrm{Img}}^{(4)}$**"

Proposed: "...carried only by the explicit witness family $\Lambda_{\mathrm{Img}}^{(5)}$ (with the $\Lambda_{\mathrm{Img}}^{(4)}$ deterministic restriction as a post-hoc corollary)."

### Appendix witness manifest (lines 1198–1249)

**Current text (lines 1205–1208):**
> "Its four-element perfect-order subfamily is $\Lambda_{\mathrm{Img}}^{(4)}=\{...\}$."

No disclaimer that $\Lambda^{(4)}$ is a restriction on the same audit event, not a separate pre-registered witness.

**Proposed sync edit:** Add a trailing sentence parallel to proof-note lines 1048–1052: "The four-element subset $\Lambda_{\mathrm{Img}}^{(4)}$ is not a separate pre-registered witness family but a post-hoc restriction on the $\Lambda_{\mathrm{Img}}^{(5)}$ audit event." Net: ~1 line added.

### Figures

The full paper has five figures (`fig4_comparison_theorem`, `fig_mnist_combined`, `fig_imagenet_combined`, `fig3_tau_phase_transition`, plus a section-5 theorem-level witness table `tab:formal-witnesses` at line 530). **None of the figure captions reference $\Lambda^{(4)}$ or $\Lambda^{(5)}$** directly — they reference the 10-architecture / 80-configuration plug-in sweep. No figure caption edits are required.

---

## Consistency checks

### Consistency check 1 — pre-reg rule vs larger sweep (Table `tab:imagenet`, line 627+)

The new Family-selection protocol (Fix 1) says: step (i) takes the best plug-in $B_{\kl}^{\mathrm{Ma}}$ per architecture family. We must verify that this rule, when applied to the full paper's $\Lambda_{80}$ sweep (Table `tab:imagenet`, lines 629–649), actually yields the same five architectures the proof note names.

From Table `tab:imagenet` (best plug-in $B_{\kl}^{\mathrm{Ma}}$ per architecture):
- ConvNeXt-Large: 0.147 (best in Modern CNN family)
- ConvNeXt-Tiny: 0.182 — same family, worse plug-in
- ViT-L/16: 0.157 (best in Vision Transformer family)
- ViT-B/16: 0.165, ViT-S/16: 0.201 — same family, worse plug-in
- Swin-Tiny: 0.201 (sole Swin entry — best by default)
- EfficientNet-B0: 0.239 (in Classic CNN family)
- MobileNetV2: 0.287 — Classic CNN family, worse than EfficientNet-B0
- ResNet-18: 0.304 — Classic CNN family, **worse** than both EfficientNet-B0 AND MobileNetV2
- ResNet-50: 0.999 — degenerate

The proof note's rule says: step (i) yields one per family, step (ii) adds ResNet-18 "as a legacy Classic-CNN depth comparison". This is internally consistent: Classic CNN's best plug-in is EfficientNet-B0 (0.239) — so step (i) selects EfficientNet-B0. ResNet-18 (0.304) is then added by step (ii) as a separate architectural-depth comparison. **No inconsistency.**

Caveat: the proof note groups {EfficientNet-B0, MobileNetV2, ResNet-18, ResNet-50} all under "Classic CNN" in Table `tab:imagenet`, and the step-(i) rule could in principle select MobileNetV2 as second-best Classic CNN — but the rule is explicitly "best per family", so EfficientNet-B0 wins. ResNet-18 is explicitly declared as an add-on (step (ii)), not as a per-family-best selection. MobileNetV2 is neither best-in-family nor added by step (ii), so it is correctly omitted. ResNet-50 is also omitted (degenerate). Consistent.

**One minor gap:** step (i) in the proof note lists "Swin" as a distinct family — the full paper's Table `tab:imagenet` does not have a "family" column. This is a cosmetic note: the best-per-family rule is well-defined provided the family taxonomy agrees, which it does with the table in the formal-witnesses table `tab:formal-witnesses` (lines 535–544) where Swin-Tiny is listed under "Swin".

### Consistency check 2 — KL=0 remark vs full paper's existing no-fine-tuning treatment

The proof note's new `rem:kl-zero-role` explicitly declares the constant-offset structural role of $\varepsilon_{pb}^{\mathrm{cert}}$. The full paper already states $\KL(Q_\lambda\|P_\lambda)=0$ (line 525) and has the direct-monotonicity theorem (Theorem 3.4, `thm:monotonicity`, lines 396–407) which depends on $p_{\mathrm{cert}}$ strictly increasing. **No conflict** — the remark is novel information that makes explicit what the existing Theorem 3.4 already implies on this witness family.

One small redundancy: proof-note lines 810–817 (the remark) and full-paper lines 519–527 (the $\KL=0$ statement) both carry the $\KL=0$ fact. After the sync, both will remain, but the remark re-states the fact in context and then draws the constant-offset conclusion. This is not a conflict, just a controlled restatement for emphasis. **No fix needed** beyond inserting the remark as described in Fix 3.

### Consistency check 3 — MC audit Bonferroni split and the familywise confidence accounting

The current full paper (lines 600–605) reports total confidence
\[
1 - \sum_\lambda(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}) - \alpha,
\]
with $\alpha=0.05$ used undifferentiated. After Fix 4/7, the audit-side will split $\alpha = \alpha_H + \sum_\lambda\delta_{\mathrm{audit,mc},\lambda}$, but the displayed exact-regime numbers ($\alpha=0.05$, $t\approx 0.01329$) and the stated simultaneous confidence lower bound of $0.70$ remain correct provided $\alpha_H=\alpha=0.05$ and $\delta_{\mathrm{audit,mc},\lambda}=0$ (exact-audit regime). The proof note correctly notes this reduction at line 861. The full-paper probability-accounting paragraph needs one small qualifier: "(including any audit-side Monte Carlo certification used to build the displayed intervals)" already appears at line 601, so **no additional edit required** beyond Fixes 4 and 7.

### Consistency check 4 — Cross-document structural agreement

After all seven fixes applied, both documents will share:
- A pre-registered best-plug-in-per-family + ResNet-18 selection rule that explicitly names $(S_0,S_1,U)$ measurability and binds into Theorem 3.6's "fixed finite family" hypothesis.
- An explicit disjointness clause for pretraining data vs $(S_0,S_1,T)$.
- A `rem:kl-zero-role` remark identifying the constant-offset structural role on the witness family.
- A Monte Carlo audit Bonferroni split with $\alpha_H + \sum\delta_{\mathrm{audit,mc},\lambda} \le \alpha$ and Hoeffding radius $t_H$.
- A rank-vs-value framing sentence (Option A) or remark (Option B).
- A single pre-registered witness family $\Lambda^{(5)}$, with $\Lambda^{(4)}$ reframed as a post-hoc deterministic restriction on the same audit event.

No conflict between documents after sync. Labels `rem:kl-zero-role`, `thm:kendall`, `thm:monotonicity`, `thm:certificate`, `tab:imagenet`, `tab:formal-witnesses`, `def:criterion3` are all either already present in both documents or safely new.

---

## Overall sync recommendation

Apply all seven fixes to the full paper in a single coordinated pass, with the six secondary-location updates (Abstract, Table 1, criterion summary, Discussion, Conclusion, Appendix witness manifest) bundled into the same commit to keep the reframing atomic. Fixes 1, 2, 3, 4, 6 are copy-with-minor-adaptation from the proof note; Fixes 5, 7 and the secondary-location updates are short surgical edits. No figure-caption edits and no Appendix-B/C/D mathematical edits are required.

**Two specific substantive (not cosmetic) fixes to prioritize:**
1. Fix 4/7 (MC audit Bonferroni split with $t_H$) — the current full-paper line 570 formula silently overspends the audit budget in the MC regime; it must be corrected before any external reviewer re-reads §5.1.
2. Fix 6 + Secondary locations (reframing $\Lambda^{(4)}$ as deterministic restriction) — the current full-paper Abstract, Intro Table 1, §5.1 "Existential witness branch", §5.3 `tab:criteria` row, §6 Discussion, §7 Conclusion, and §8 Appendix witness manifest all use the "two co-equal pre-registered witnesses" framing that the Phase-27 reframing retires. Five instances must be corrected together for internal consistency.

---

## Estimated TeX diff size

- §5.1 main-body sync (Fixes 1–7): **+50 lines new, ~15 lines rewritten, ~5 lines deleted** → net ~+45 lines.
- Secondary-location sync (Abstract + Intro Table 1 + §5.3 summary + §6 Discussion + §7 Conclusion + Appendix manifest): **~10 lines reworded, ~4 lines added** → net ~+4 lines.
- **Total: ~+50 lines net, touching 7 distinct paragraph/row/sentence locations across lines 50, 93, 500–600, 670, 940–1030, 1200.**

The sync is mechanical (copy-with-minor-adaptation) and does not introduce any new mathematical claims — it only imports into the full paper the disclosures, scoping, and budget-split corrections that the proof note already contains.

---

## Two-paragraph summary

The full paper §5 needs seven coordinated edits to mirror the proof note's §9.1 reframing. The five substantive proof-note additions (Family-selection protocol, pretraining-disjointness clause, `rem:kl-zero-role`, Monte Carlo audit Bonferroni split with $t_H$, and the Perfect-order deterministic-restriction corollary) all have corresponding §5.1 insertion points that currently either (a) omit the disclosure entirely or (b) use an earlier framing that is now inconsistent with the proof note. The most load-bearing change is the MC audit Bonferroni split (Fix 4/7): the current full-paper line 570 reuses the exact-audit Hoeffding radius `t` in the MC regime without reallocating the budget between Hoeffding and Monte Carlo concentration, which technically overspends $\alpha$ — this must be corrected to `t_H = √(ln(2M/α_H)/(2n_2))` with an explicit Bonferroni split. Separately, the "two co-equal pre-registered witness families" framing appears in six locations throughout the full paper (Abstract, Intro Table 1 row, §5.1 "Existential witness branch", §5.3 `tab:criteria` row, §6 Discussion line 979, §7 Conclusion lines 1010–1012 and 947, and Appendix witness manifest line 1205–1208) and must all be reframed simultaneously to the "one pre-registered $\Lambda^{(5)}$, with $\Lambda^{(4)}$ as deterministic restriction" framing to stay internally consistent with §5.1 after Fix 6.

One consistency check uncovered a minor structural point: the pre-registered "best plug-in per architecture family + ResNet-18" selection rule is indeed consistent with Table `tab:imagenet` (ConvNeXt-Large, ViT-L/16, Swin-Tiny, EfficientNet-B0 are each the best plug-in $B_{\kl}^{\mathrm{Ma}}$ in their respective families; ResNet-18 is explicitly an add-on rather than a per-family-best selection). The KL=0 remark does not duplicate or conflict with existing full-paper treatment of the no-fine-tuning regime — it adds a constant-offset structural interpretation on top of the existing $\KL(Q_\lambda\|P_\lambda)=0$ statement at line 525. Estimated TeX diff is ~+50 lines net, touching 7 paragraph/row/sentence locations; the changes are mechanical copy-with-adaptation with no new mathematical claims, and all labels (including the newly ported `rem:kl-zero-role`) are safe from collisions.
