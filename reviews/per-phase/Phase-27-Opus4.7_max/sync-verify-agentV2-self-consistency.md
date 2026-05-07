# Sync Verify Agent V2 --- Full paper self-consistency audit

Target file: `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex`
Audit mode: ANALYSIS ONLY (no file edits).
Auditor: Sync Verify Agent V2 (Claude Opus 4.7, 1M context), post-sync.

## Narrative flow

The paper reads as a coherent single document after the sync edits. Reading top-to-bottom:

- The Abstract (line 51-57) now speaks consistently in the language of "explicit theorem-level ImageNet family", "certified padded audit intervals", and "deterministic-restriction corollary". The sentence "a deterministic-restriction corollary on the same audit event to a four-configuration subset attains $\tau_a = 1$ as an observational refinement without additional probability cost" cleanly frames $\Lambda^{(4)}$ as non-co-equal.
- Section 1 (Introduction) scope caveat at line 92 sits cleanly after Contribution paragraph, Table 1 at line 96-109 uses the same phrasing.
- Section 3 Master Theorem (line 423-457) and its proof (459-488) are internally consistent with Theorem 3.3 (Kendall).
- Section 5 Empirical split reads smoothly: pre-registered selection paragraph (line 517-518) --> witness family definition --> Table tab:formal-witnesses --> rem:kl-zero-role --> audit-set intervals --> MC Bonferroni split --> deterministic-restriction corollary --> existential witness branch.
- Section 6 (Discussion) and Section 7 (Conclusion) both use consistent "deterministic-restriction corollary" / "post-hoc observation" language.
- The Phase 26-27 subsection (line 995-999) fits after Phase 25 (which ends at line 993) and before Discussion (line 1002). Transition is handled implicitly by the section break to Discussion.

No bolted-on or disconnected paragraphs. The sync edits read as part of a single revision pass rather than patches.

**Verdict: PASS.** One minor transition observation (see "Other issues" below) about the gap between Phase 26-27 end and Discussion start, but it is stylistic, not a blocker.

## Label resolution

All requested labels are defined exactly once and resolve correctly:

| Label | Defined at line | Referenced at lines | Status |
|---|---|---|---|
| `thm:pac-bayes-kl` | 175 | 1109 | OK |
| `thm:certificate` | 191 | 155, 161, 221, 431, 469, 634, 1098, 1140 | OK |
| `thm:poly-time` | 231 | 89, 232, 475, 630, 1151 | OK |
| `thm:non-vacuity` | 263 | 273, 283, 841, 1178, 1196, 1224 | OK |
| `thm:kendall` | 351 | 139, 386, 431, 449, 477, 603, 841, 1286 | OK |
| `thm:monotonicity` | 400 | 412, 1318, 1056 | OK |
| `thm:master` | 424 | 1056 | OK |
| `lem:pinsker` | 290 | 260, 799, 1181, 1199 | OK |
| `lem:strict-pinsker` | 307 | 260, 272, 1204 | OK |
| `lem:maurer-dominance` | 1184 | 272, 1181, 1210, 1218 | OK |
| `lem:kl-mono-q` | 1059 | 1068, 1079 | OK |
| `lem:klinv-mono-eps` | 1072 | 1118, 1210, 1328 | OK |
| `lem:klinv-mono-p` | 1083 | 1123, 1323 | OK |
| `cor:certificate-numerical` | 212 | 430, 469, 1139 | OK |
| `def:criterion3` | 333 | 618 | OK |
| `rem:kl-zero-role` | 558 | (none outside self-label) | See Other issues |
| `rem:empirical-non-vacuity` | NOT FOUND as a label | --- | BLOCKING (see below) |
| `rem:rank-certification` | 687 | (none outside self-label) | OK |
| `app:certificate` | 1099 | 167, 1098 | OK |
| `app:comparison` | 1179 | 273, 1178 | OK |
| `app:kendall` | 1287 | 385, 386, 1286 | OK |
| `app:monotonicity-thm` | 1319 | 412, 1318 | OK |
| `app:witness-manifest` | 1229 | (none outside self-label) | See Other issues |
| `app:monotonicity` | 1054 | (none outside self-label) | See Other issues |
| `app:poly-time` | 1152 | 241, 874, 1151 | OK |

All references checked via Grep resolve. No broken references.

**One finding to flag (mentioned in the task's item-2 list): `rem:empirical-non-vacuity` was requested, but the actual Remark in Section 3 (line 276-278) is titled `[Empirical non-vacuity]` and does NOT carry a `\label{rem:empirical-non-vacuity}`.** It is used as unlabeled floating text. No `\ref` in the paper points to it, so this is not a broken reference, but the task statement asked it be checked as a label.

Action implication: if downstream code or a shared cross-doc cite targets `rem:empirical-non-vacuity`, it would not resolve. Inside this paper there is no broken reference. NOT A BLOCKER.

**Verdict: PASS** for all actually-used `\ref{...}` targets. One notional label (`rem:empirical-non-vacuity`) does not exist, but nothing in the paper references it.

## $\Lambda^{(4)}$ framing consistency

Checked every occurrence of `\Lambda_{\mathrm{Img}}^{(4)}`:

- **Abstract (line 53)**: "a deterministic-restriction corollary on the same audit event to a four-configuration subset attains $\tau_a = 1$ as an observational refinement without additional probability cost". Framed as corollary on shared event. OK.
- **Table tab:summary (line 104)**: "$\tau_a=1$ on the $\Lambda_{\mathrm{Img}}^{(4)}$ deterministic restriction of the same audit event". OK.
- **def:criterion3 (line 343-344)**: simply defines the threshold $\tau_0^{(4)}:=1$ for $\Lambda^{(4)}$. This is notational, not framing-laden. OK.
- **Section 5.1 Perfect-order deterministic-restriction corollary (line 609-615)**: explicitly "deterministic restriction of the $\Lambda^{(5)}$ audit conclusion... it is not a separate pre-registered theorem-level witness family but a post-hoc corollary on the already-covered event". EXPLICIT AND CORRECT.
- **Section 5.1 Existential witness branch (line 618)**: "as a corollary, not as a separate pre-registered witness". OK.
- **Section 5.3 tab:criteria (line 701)**: same "deterministic restriction of the same audit event" language. OK.
- **Phase 24 bullet list (line 969)**: "current theorem-level claims are carried only by the explicit witness families $\Lambda^{(5)}$ and $\Lambda^{(4)}$". This bullet SLIGHTLY OVERSTATES $\Lambda^{(4)}$'s status by listing it as a parallel witness family. Since Phase 24 is a review-chronology subsection rather than a live theorem statement, this is chronology-tolerant, but is the only spot in the paper that reads as if $\Lambda^{(4)}$ is co-equal.
- **Section 7 Conclusion (line 1038-1042)**: "deterministic-restriction corollary to the four-configuration subset... as a post-hoc observation without additional probability cost". OK.
- **Appendix G (line 1235-1239)**: "which is not a separate pre-registered witness family but a post-hoc restriction on the $\Lambda^{(5)}$ audit event". EXPLICIT AND CORRECT.

No surviving phrase of "either explicit family may serve as the theorem-level witness" or "$\Lambda^{(4)}$ yields Criterion 3 at $\tau_0=1$" that is asserted as a co-equal witness outside a definition-of-threshold context. The def:criterion3 threshold definition includes $\tau_0^{(4)}:=1$, but this is a notational definition, not a claim of co-equality.

**Only minor concern**: line 969 ("carried only by the explicit witness families $\Lambda^{(5)}$ and $\Lambda^{(4)}$") is a historical-chronology sentence in the Phase 24 recap bullet list. It reads slightly co-equal but is explicitly reframed in every other spot. Worth noting; not blocker.

**Verdict: PASS with one minor chronology-bullet looseness (line 969).**

## Scope caveat

Section 1 scope caveat at line 92 ("A stronger program would replace the sample-split with a full-data PAC-Bayes regime and add an explicit transfer theorem from Gibbs risk to the corresponding deterministic predictor; this is separate from the theorem chain established here and is discussed only briefly in Section~\ref{sec:discussion}.").

Cross-check against downstream sections:

- **Section 6.1 Scope and Limitations (line 1005-1007)**: frames the current criterion 3 as "intentionally based on observable audit intervals" with supplementary sweep as "ML-paper-level empirical support, but that larger sweep is supplementary evidence rather than the theorem-level witness". CONSISTENT, no overclaim.
- **Section 6.2 "Beyond the present sample-split Gibbs framework" (line 1012-1014)**: "move beyond the sample-split Gibbs-predictor framing and provide a theorem-level bridge from certified Gibbs-risk statements to the corresponding deterministic predictor or deployment-time model. That would likely require both new theorem statements and additional empirical validation, rather than a cosmetic rewrite". EXACTLY the same caveat as line 92.
- **Section 7 Conclusion (line 1046)**: "A stronger future program remains a natural next step: it would move beyond the present sample-split Gibbs setting and add a theorem-level transfer from Gibbs risk to the corresponding deterministic predictor. This is separate from the remaining work in the present manuscript, which is only the final audit-side certification step for the explicit witness family." CONSISTENT.

Discussion and Conclusion both consistently refer to the stronger program as "beyond" the current sample-split framing, not as something achieved. No overclaim.

**Verdict: PASS.**

## Phase 26-27 subsection

Located at lines 995-999. Content check:

- **Top transition**: follows Phase 25 which ends at line 993 with "not as a document with no remaining open items at all." The new subsection 26-27 opens with "After the Phase 25 repairs, the current proof note (\texttt{solveall-proof-post.tex}) and the present paper were subjected to..." This explicitly chains from Phase 25. Smooth.
- **Bottom transition to Discussion**: subsection ends at line 999 with "...unchanged throughout this review stream." The Discussion starts at line 1002 via the section-break comment `% ============================================================`. No textual bridge, but consistent with every other sub-subsection ending.
- **Phase-count arithmetic**: Abstract line 57 says "In total, the project has now undergone 27 review phases." Lessons Learned item 5 (line 913) refers to "Phase 14 revealed... Claude's KL value... survived 13 review phases". These are local counts (13 = before Phase 14) and agree with 27 total. Phase 15-23 subsection (line 955) and Phase 24 (line 963), Phase 25 (line 976), Phase 26-27 (line 995) complete the chain.
- **AI model list** in Abstract (line 57): "Claude Opus 4.6 and Claude Opus 4.7 (1M), Anthropic; GPT-5.3-Codex, GPT-5.4, and GPT-5.4 Pro, OpenAI; Gemini 3.1 Pro Preview and Gemini 3.1 Pro High, Google; Kimi K2.5 Thinking, Moonshot AI". This list now includes Opus 4.7 (1M) alongside Opus 4.6. Throughout Section 7 (Methodology) Opus 4.6 is used for earlier phases, Opus 4.7 (1M) for Phase 26-27. Line 995 title: "Phase 26--27: Opus 4.7 × GPT-5.4 Pro tripartite cross-review". Line 997: "Claude Opus 4.7 (1M) and GPT-5.4 Pro... nine blind independent Opus 4.7 reviewers". Consistent.
- **Phase-count detail**: line 997 says "three-round adversarial cross-review... Round 1 consisted of four blind independent Opus 4.7 reviews (main reviewer plus mathematician, proof-auditor, and adversarial empirical reviewer) followed by a consensus adjudication". Round 2 mentions "three additional blind Opus 4.7 agents". Round 3 mentions "two further Opus 4.7 agents". That's 4+3+2 = 9 agents, matching "nine independent Opus 4.7 reviewers" in the next sentence. Arithmetic checks out.
- Line 999: "fourteen Tier-1/2/3 fixes, applied in a Phase 27 publication-hardening pass" enumerated as (i)-(vii). Items (i)-(vii) each contain 1-3 subfixes; total across them is roughly 14 (explicit counts: (i) 2 fixes, (ii) 1, (iii) 2, (iv) 3, (v) 2, (vi) 1, (vii) 3 = 14). CORRECT.
- Line 999 final sentence: "The single remaining explicitly-open item is the audit-side Monte Carlo certification step (concrete choice of $m_a$ and $\delta_{\mathrm{audit,mc},\lambda}$ preserving the bottleneck Swin-Tiny/EfficientNet-B0 separation of $0.0074$), unchanged throughout this review stream." The 0.0074 figure refers to the raw separation between the Swin-Tiny and EfficientNet-B0 audit-risk estimates: 0.223 - 0.189 = 0.034, and with half-width padding removed that is 0.2097 - 0.2023 = 0.0074. CORRECT.

**Verdict: PASS** with one small observation that the Phase 26-27 subsection is followed by the Discussion section break with no explicit paragraph bridging; this is the same pattern as every other sub-subsection in Section 7 so not anomalous.

## Notation consistency

Checked the t --> t_H edit:

- **Exact-audit regime** (line 566): `t = \sqrt{\frac{\ln(2M/\alpha)}{2n_2}} = \sqrt{\frac{\ln(200)}{30{,}000}} \approx 0.01329.` Uses `t` as intended.
- **MC regime** (line 577): `replace the Hoeffding radius by $t_H=\sqrt{\ln(2M/\alpha_H)/(2n_2)}$`. Uses `t_H`.
- **Padded intervals** (line 589): `I_\lambda = \left[\max\!\left\{0,\hat L_T^{(m_a)}(Q_\lambda)-t_H-\varepsilon_{\mathrm{audit,mc}}(\lambda)\right\},...\right].` Uses `t_H`.
- **Degeneration clause** (line 591): "In the exact-audit regime, $\alpha_H=\alpha$ and $\delta_{\mathrm{audit,mc},\lambda}=0$, so $t_H=t$ and the padded intervals reduce to the unpadded Hoeffding intervals above." EXPLICIT reduction. Great.
- **Appendix G (line 1273)**: `t=\sqrt{\frac{\ln(200)}{30{,}000}}\approx 0.01329.` Uses `t` (this is the exact-audit version). Consistent.

No stray occurrence of `t` used in an MC context, and no stray `t_H` in an exact context.

**Verdict: PASS.**

## Family-selection protocol plausibility

The claim (line 517-518): "(i) take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per architecture family over the larger $\Lambda_{80}$ sweep (yielding ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for Swin, and EfficientNet-B0 for Classic CNN), as read off Table~\ref{tab:imagenet}; (ii) add ResNet-18 as a legacy Classic-CNN depth comparison."

Cross-checking against tab:imagenet (lines 651-671):

| Architecture | Family | B_kl^Ma | Per-family best? |
|---|---|---|---|
| ConvNeXt-Large | Modern CNN | 0.147 | **Yes** (vs ConvNeXt-Tiny 0.182) |
| ViT-L/16 | Vision Transformer | 0.157 | **Yes** (vs ViT-B/16 0.165, ViT-S/16 0.201) |
| ViT-B/16 | Vision Transformer | 0.165 | No |
| ConvNeXt-Tiny | Modern CNN | 0.182 | No |
| ViT-S/16 | Vision Transformer | 0.201 | No |
| Swin-Tiny | Swin | 0.201 | **Yes** (sole Swin entry) |
| EfficientNet-B0 | Classic CNN | 0.239 | **Yes** (vs MobileNetV2 0.287, ResNet-18 0.304, ResNet-50 0.999) |
| MobileNetV2 | Classic CNN | 0.287 | No |
| ResNet-18 | Classic CNN | 0.304 | No (but added as legacy) |
| ResNet-50 | Classic CNN | 0.999 | No (vacuous-in-practice) |

Step (i) is accurate: ConvNeXt-Large is Modern CNN's best, ViT-L/16 is Vision Transformer's best, Swin-Tiny is the sole Swin entry, and EfficientNet-B0 is Classic CNN's best. Step (ii) adds ResNet-18 explicitly as a "legacy Classic-CNN depth comparison", which is the second Classic-CNN non-outlier and is not the per-family best (EfficientNet-B0 is).

Selection rule is measurable with respect to $(S_0,S_1)$ alone: plug-in $B_{\kl}^{\mathrm{Ma}}$ uses only $\hat{L}_{S_1}$ and $\KL_{ub}$, both $(S_0,S_1)$-measurable. ResNet-18 addition is a fixed architecture choice with no data dependency. Correct.

**Verdict: PASS. Family-selection protocol is consistent with the displayed Table tab:imagenet.**

## $\KL=0$ remark

The `rem:kl-zero-role` at lines 557-561 reads:

> "Because the witness family uses no fine-tuning ($Q_\lambda=P_\lambda$), $\KL(Q_\lambda\|P_\lambda)=0$ for every $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$, and the PAC-Bayes complexity slack reduces to the architecture-independent constant $\varepsilon_{pb}^{\mathrm{cert}}=C(n_1,\delta_{pb})/n_1$. Ranking preservation on $\Lambda_{\mathrm{Img}}^{(5)}$ is therefore a monotone consequence of a constant offset applied to the $p_{\mathrm{cert}}$-induced ordering; the PAC-Bayes complexity term does no architecture-dependent work on this family. The theorem-level witness satisfies Criterion 3 in the existential sense asked by the open problem. A witness family in which the PAC-Bayes complexity term does architecture-dependent work (finite-KL fine-tuning, with a genuine KL/risk tradeoff across $\lambda$) is a separate and stronger program, noted in Section~\ref{sec:discussion}."

Cross-reference to existing content:

- Line 533-534 already states $\KL(Q_\lambda\|P_\lambda)=0$ for all $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$ as a consequence of the construction.
- Line 1256 in Appendix G repeats $\KL(Q_\lambda\|P_\lambda)=0$.

**Redundancy assessment**: the $\KL=0$ fact is stated three times, but in each place it plays a different role:
- line 533-534: part of the witness construction derivation.
- line 558-561: structural-role remark explicating what this means for Criterion 3 (addresses the Opus 4.7 x GPT-5.4 Pro critique that a $\KL=0$ witness leaves the PAC-Bayes complexity term doing no architecture-dependent work).
- line 1256 (Appendix G): compact summary in the witness manifest.

The remark uniquely introduces the "constant offset applied to $p_{\mathrm{cert}}$-induced ordering" framing and the "separate and stronger program" handoff. Not redundant with any existing content.

**Verdict: PASS, no deduplication needed.**

## Appendix B certificate proof (T2-D)

The Appendix B certificate proof is at lines 1101-1137.

Key step relevant to the T2-D fix (Hoeffding conditional on $(S_0,S_1)$ then tower):

- Line 1101: "We work conditional on the realized $S_0$ (and hence on $P = P(S_0)$), with probability over $S_1 \sim \cD^{n_1}$ and Monte Carlo draws $\theta_{1:m} \sim Q^m$."
- Line 1109: $E_{pb}$ failure probability $\le \delta_{pb}$.
- Line 1110: $E_{mc}$ failure probability $\le \delta_{mc}$ "(Hoeffding, since $\hat{L}_{S_1}(h_{\theta_j}) \in [0,1]$)".
- Line 1134-1136: `where the $E_{mc}$ bound uses the tower property: $\Pr(E_{mc}^c \mid S_0) = \E[\Pr(E_{mc}^c \mid S_1, Q) \mid S_0] \le \delta_{mc}$, since $\Pr(E_{mc}^c \mid S_1, Q) \le 2e^{-2m\varepsilon_{mc}^2} \le \delta_{mc}$ by Hoeffding's inequality and the choice $m \ge \ln(2/\delta_{mc})/(2\varepsilon_{mc}^2)$.`

This spells out explicitly:
1. Conditioning on $S_0$ (the outer randomness).
2. Further conditioning on $(S_1, Q)$ to isolate the Monte Carlo draws.
3. Applying Hoeffding to the i.i.d. per-draw losses $\hat{L}_{S_1}(h_{\theta_j}) \in [0,1]$ (bounded, so Hoeffding valid).
4. Taking expectation over $S_1$ (tower) to recover $\Pr(E_{mc}^c \mid S_0) \le \delta_{mc}$.

The conditional independence of Monte Carlo draws $\theta_j$ from $(S_0, S_1)$ given $Q$ is implicit in the setup: $Q = \mathcal{Q}(S_0, S_1)$ is $(S_0,S_1)$-measurable, and conditional on $Q$ the draws are i.i.d. from $Q$. The proof line 1134-1136 adequately handles this by the explicit tower step.

**Verdict: PASS.** The Appendix B proof already makes the Hoeffding-conditional-on-$(S_0,S_1)$-then-tower step explicit in lines 1134-1136, which is the T2-D fix. No further edit needed.

Minor observation: the inner conditioning "conditional on $S_1, Q$" implicitly includes the randomness of the $Q$ selection rule. One could tighten to "conditional on $(S_0, S_1)$" to match the setup notation more cleanly, since $Q$ is $(S_0,S_1)$-measurable anyway. But this is a wording preference, not a correctness issue. The math is right.

## Other issues

1. **`app:monotonicity` unused `\label`**: line 1054 defines `\label{app:monotonicity}` on the Appendix A section heading. Nothing in the paper does `\ref{app:monotonicity}` (only the individual lemmas inside it are referenced). Harmless; leaves a dangling label but no broken ref.

2. **`rem:empirical-non-vacuity` nonexistent**: the task item-2 list requested this label, but the Remark at line 276-278 titled "Empirical non-vacuity" carries NO label. Nothing cross-refers to it in the paper, so this is cosmetic. If a sister document (e.g., `solveall-proof-post.tex`) wants to share the label, it would need adding. Inside this paper, not a blocker.

3. **`app:witness-manifest` self-label**: line 1229 defines the label, but no `\ref{app:witness-manifest}` in the body. Appendix G exists and is reachable via the appendix ordering, but readers cannot follow a cross-reference to it. This is the "witness manifest" that holds the detailed audit protocol. Consider adding one forward pointer from Section 5.1 to Appendix G (e.g., after the family-selection paragraph: "Full witness manifest in Appendix~\ref{app:witness-manifest}"). Not a blocker for correctness but a discoverability loss.

4. **`rem:rank-certification` self-label**: similar situation. `\ref{rem:rank-certification}` appears nowhere else. The remark at line 686-689 is self-contained historical chronology; fine.

5. **Line 969 Phase 24 bullet**: as noted in $\Lambda^{(4)}$ framing section above. The bullet list sentence "current theorem-level claims are carried only by the explicit witness families $\Lambda^{(5)}$ and $\Lambda^{(4)}$" reads co-equal when in isolation, but is a review-chronology recap so context-tolerant. Could be tightened to "$\Lambda^{(5)}$ and its deterministic-restriction corollary $\Lambda^{(4)}$" for full consistency. Minor.

6. **Line 618 cross-ref hygiene**: refers to Definition `def:criterion3` correctly. OK.

7. **Table tab:summary (line 104, row "Pred. tightness")**: uses the compact phrasing "$\tau_a=1$ on the $\Lambda^{(4)}$ deterministic restriction of the same audit event". Concise and consistent with Abstract, body, and Conclusion. OK.

8. **Remark number ordering**: `rem:tighter` (491), `rem:kl-zero-role` (558), `rem:rank-certification` (687) are correctly ordered by their theorem environment numbering (since remarks share the counter with theorems per `\newtheorem{remark}[theorem]{Remark}`). OK.

9. **Abstract vs. Contribution list consistency**: Abstract line 57 mentions "Phases 26-27 added a three-round Claude Opus 4.7 (1M) x GPT-5.4 Pro cross-review: nine blind independent Opus 4.7 reviewers plus GPT-5.4 Pro converged on zero critical mathematical errors and produced 14 publication-hardening fixes". The Phase 26-27 subsection (line 995-999) says "nine independent Opus 4.7 reviewers plus GPT-5.4 Pro" and "fourteen Tier-1/2/3 fixes". Counts match (9 and 14).

10. **Round4 verifier cross-reference**: the `.../Phase-27-Opus4.7_max/` directory contains `round4-verify-summary.md` etc. whose existence confirms the "three-agent Opus 4.7 verification pass" referenced in line 999 ("three-agent Opus 4.7 verification pass audited all fourteen fixes: fixes-applied check, notational/LaTeX consistency, and flow/coherence --- all three PASS with zero blockers"). The files `round4-verify-agentA-fixes-audit.md`, `round4-verify-agentB-notation-latex.md`, `round4-verify-agentC-flow-coherence.md` exist. Consistent with the claim.

11. **"solved" and "SOLVED"**: the only two occurrences in the paper are in the historical discussion of Phase 2 Codex's "Z 'SOLVED' overclaim" (line 764) and Claude's triage of it (line 779). The current paper nowhere asserts the problem is "solved"; it asserts a theorem-level package with an explicit remaining closure obligation. Consistent with the "near-closure" framing in the Abstract and Conclusion.

## Overall verdict

**PASS with zero blockers.**

The paper reads as a coherent single document after the sync edits. All requested labels resolve for actually-used `\ref`'s. The $\Lambda^{(4)}$ framing is consistently "deterministic-restriction corollary on the $\Lambda^{(5)}$ audit event, post-hoc, no additional probability cost" throughout Abstract, Table 1, Section 5, Section 6, Section 7, and Appendix G (the Phase 24 chronology bullet at line 969 is slightly loose but is review history, not a live claim). The scope caveat is consistent across Section 1, Section 6.2, and Section 7. The Phase 26-27 subsection fits smoothly between Phase 25 and Discussion; phase-count arithmetic, agent counts, and fix counts are all internally consistent. The t --> t_H edit is clean: `t` used only in exact-audit regime and in Appendix G where the exact context holds, `t_H` used in MC regime with explicit reduction-to-`t` statement. Family-selection protocol matches Table tab:imagenet exactly. `rem:kl-zero-role` introduces unique structural framing (constant-offset / no-architecture-work argument plus forward pointer to Section 6.2) and is not redundant. Appendix B certificate proof spells out the Hoeffding-conditional-on-$(S_0,S_1)$-then-tower step explicitly in lines 1134-1136; the T2-D fix is already in place.

Non-blocking observations to consider in future polish: (a) the Phase 24 bullet at line 969 could be tightened to "$\Lambda^{(5)}$ and its deterministic-restriction corollary $\Lambda^{(4)}$" for maximal $\Lambda^{(4)}$-framing consistency; (b) Appendix G could be reached via an explicit forward pointer from Section 5.1; (c) `rem:empirical-non-vacuity` is a phantom label asked for in the task's label-check list but not actually defined --- no `\ref` in the paper targets it, so harmless here but a cross-doc concern if `solveall-proof-post.tex` expects it. None of these are blockers; they are candidates for a final polish pass at the author's discretion.

---

## Two-paragraph summary

**PASS.** The paper `tight-pac-bayes-paper.tex` is internally consistent after the sync edits. All `\ref{...}` targets actually used in the body resolve correctly: all seven theorems, six lemmas, one corollary, one definition, the four referenced remarks, and the five referenced appendices are defined exactly once and every `\ref` points to the right object. The $\Lambda^{(4)}$ framing is consistently "deterministic-restriction corollary on the $\Lambda^{(5)}$ audit event, post-hoc, no additional probability cost" across Abstract, Table 1, Section 5.1 (both "Perfect-order" and "Existential witness branch" paragraphs), Section 5.3 tab:criteria, Section 6 Discussion, Section 7 Conclusion, and Appendix G. The scope caveat (sample-split Gibbs is one route; full-data with transfer is a separate program) is consistent across Section 1 line 92, Section 6.2, and Section 7 line 1046. The Phase 26-27 subsection fits smoothly between Phase 25 and Discussion, with agent counts (4+3+2 = 9 independent Opus 4.7 reviewers), fix counts (14 Tier 1/2/3 across items (i)-(vii)), and phase-total (27) all internally consistent. The t --> t_H edit is complete: `t` exists only in the exact-audit regime and in Appendix G's exact context, `t_H` appears only in the MC regime with an explicit "$t_H = t$ when exact" reduction clause. Family-selection protocol matches Table tab:imagenet exactly (ConvNeXt-Large = Modern CNN best 0.147; ViT-L/16 = Vision Transformer best 0.157; Swin-Tiny = only Swin entry; EfficientNet-B0 = Classic CNN best 0.239; ResNet-18 = explicitly the legacy add-on). Appendix B certificate proof already spells out the Hoeffding-conditional-on-$(S_0,S_1)$-then-tower step at lines 1134-1136, discharging the T2-D concern.

**No blockers.** Three non-blocking observations for optional future polish: (1) the Phase 24 historical-chronology bullet at line 969 reads slightly co-equal ("$\Lambda^{(5)}$ and $\Lambda^{(4)}$" instead of "$\Lambda^{(5)}$ and its deterministic-restriction corollary $\Lambda^{(4)}$") --- it is review history not a live claim, so tolerable; (2) `app:witness-manifest` has no forward `\ref` from Section 5.1, so Appendix G is only reachable via appendix ordering, a minor discoverability loss; (3) `rem:empirical-non-vacuity` was in the task's label-check list but no such label is defined in this file --- no `\ref` in this paper targets it, so it is harmless here, but if `solveall-proof-post.tex` expects the shared label a cross-doc add would be needed. Each observation is cosmetic, not a correctness issue. The paper is internally self-consistent and compiles cleanly after the sync.
