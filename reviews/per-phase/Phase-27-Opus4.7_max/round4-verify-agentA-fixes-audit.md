# Round 4 Agent A — Fixes-applied audit

**Date:** 2026-04-16
**Scope:** Verification-only audit of `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` against the 14 Round-3 action items (T1-A ... T1-G, T2-A ... T2-F, T2-H, T2-I, T3-A) plus global-coherence checks.
**Mode:** ANALYSIS ONLY — no edits made.

---

## Per-item verification table

### Tier 1

| Item | Status | Location | Correctness verdict |
|---|---|---|---|
| **T1-A** — split `n_1 >= 2` strict-inequality conditions in Theorem `thm:comparison` | **APPLIED** | Line 436: *"with strict first inequality for all $n_1\ge 1$ (by Lemma~\ref{lem:strict-pinsker}, since $C_{\mathrm{Ma}}(n_1,\delta)=\ln(2\sqrt{n_1}/\delta)>0$ for all $\delta\in(0,1)$ and $n_1\ge 1$, hence $\varepsilon_{\mathrm{Ma}}>0$), and strict second inequality for $n_1\ge 2$ (by Lemma~\ref{lem:maurer})."* | **Correct.** The two strict inequalities are now properly separated. First strict inequality (kl vs sqrt on the `Ma` branch) is strict for all $n_1\ge 1$ because $C_{\mathrm{Ma}}(n_1,\delta) = \ln(2\sqrt{n_1}/\delta) > 0$ holds for all $\delta\in(0,1)$ and $n_1\ge 1$ (at $n_1=1,\delta\to 1^-$: $\ln 2 > 0$ — checks out). Second strict inequality (sqrt Ma vs sqrt Mc) requires $n_1\ge 2$ via Lemma `lem:maurer`, which states equality iff $n=1$. Both attributions are consistent with the cited lemmas. |
| **T1-B** — state pretraining-sample disjointness explicitly for $P_\lambda$ witnesses in §9.1 | **APPLIED** | Line 780: *"indeed it may be regarded as the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$, provided the pretraining data used to produce the reference weights $w_\lambda^{\mathrm{ref}}$ is disjoint from $(S_0,S_1,T)$. In our experiments, $(S_0,S_1,T)$ is the seed-$123$ partition of the ImageNet-1K validation split ($20{,}000/15{,}000/15{,}000$ of the $50{,}000$ images), while every $w_\lambda^{\mathrm{ref}}$ is pretrained on the disjoint ImageNet-1K training split ($\sim 1.28$M images), so this convention holds."* | **Correct.** The missing-hypothesis stipulation is now discharged with a concrete, data-level disjointness statement (validation 50k vs training 1.28M partitioned into disjoint subsets). This is the Round-3 "Scenario B" choice — `P_\lambda` is a measurable map of $S_0$ that happens to ignore $S_0$, with disjoint pretraining data — and is internally consistent with the Master Theorem hypothesis "prior independent of $(S_1,T)$." |
| **T1-C** — declare certificate-side Monte Carlo randomness independent of $T$ in Setup §2 | **APPLIED** | Line 84 (Setup): *"All certificate-side Monte Carlo randomness (the i.i.d.\ draws $\theta_{\lambda,j}\sim Q_\lambda$ used to form $\hat L_{S_1}^{(m)}$, and any other randomness appearing in the computation of $B_{\mathrm{cert}}$) is generated independently of the audit sample $T$ conditional on $(S_0,S_1)$. This convention discharges the `$U$ independent of $T$ conditional on $(S_0,S_1)$' hypothesis of Theorem~\ref{thm:kendall} when applied in the Master Theorem."* | **Correct.** The stipulation is front-loaded in the Setup section (not buried in a side remark), names the specific randomness sources, and explicitly points to the Theorem `thm:kendall` hypothesis being discharged. This is the cleanest possible patch. |
| **T1-D** — add Monte Carlo audit Bonferroni α-split in §9.1 | **APPLIED** | Lines 838–861 (`\paragraph{Monte Carlo audit Bonferroni split.}`): *"Choose $\alpha_H>0$ and $\{\delta_{\mathrm{audit,mc},\lambda}\}_{\lambda\in\Lambda}$ with $\alpha_H+\sum_{\lambda\in\Lambda}\delta_{\mathrm{audit,mc},\lambda}\le \alpha$, and replace the Hoeffding radius by $t_H=\sqrt{\ln(2M/\alpha_H)/(2n_2)}$."* Plus: *"By union bound over the $M$ Hoeffding events and the $M$ Monte Carlo events, the simultaneous audit event has failure probability at most $\alpha_H+\sum_\lambda \delta_{\mathrm{audit,mc},\lambda}\le\alpha$."* Plus exact-audit reduction sentence (line 861). | **Correct protocol.** The α-split is stated as the Bonferroni decomposition $\alpha_H + \sum_\lambda \delta_{\mathrm{audit,mc},\lambda} \le \alpha$, the Hoeffding radius is correctly rebuilt at level $\alpha_H$ rather than $\alpha$, and the exact-audit reduction ($\alpha_H=\alpha, \delta_{\mathrm{audit,mc},\lambda}=0 \Rightarrow t_H=t$) is explicitly stated. This is the stipulated-protocol form; the explicit numerical $(m_a, \delta_{\mathrm{audit,mc}})$ closure is the deferred item that the task brief says to not flag. |
| **T1-E** — bridging sentence at Theorem `thm:comparison` Step 1 showing $q^* > p$ when $\varepsilon > 0$ | **APPLIED** | Line 451 (proof of `thm:comparison`, Equality analysis): *"For $\varepsilon > 0$ and $p \in (0,1)$: Pinsker's inequality is strict when $q^* > p$, which holds because $\varepsilon > 0$ and the unique solution of $\kl(p\|q^*)=\varepsilon$ on $[p,1)$ (established in the proof of Theorem~\ref{thm:mono-eps}) is strictly above $p$."* | **Correct.** The bridging derivation explicitly invokes the unique-solution fact from the `thm:mono-eps` proof, which itself rests on continuity + strict monotonicity + $\kl(p\|p)=0 < \varepsilon$. This is the correct logical chain and is no longer a "gap-fill by appeal." |
| **T1-F** — pre-register family-selection protocol + reframe $\Lambda^{(4)}$ as deterministic-restriction corollary | **APPLIED (protocol); APPLIED (reframe)** | Protocol: Lines 766–767 (`\paragraph{Family-selection protocol.}`): *"(i)~take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per architecture family over the larger $\Lambda_{80}$ sweep (yielding ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for Swin, and EfficientNet-B0 for Classic CNN); (ii)~add ResNet-18 as a legacy Classic-CNN depth comparison. Step~(i) is measurable with respect to $(S_0,S_1)$ only ... step~(ii) is a fixed architectural choice independent of all data."* Reframe: Lines 903–921 (`\paragraph{Perfect-order deterministic-restriction corollary.}`): *"This is a deterministic restriction of the $\Lambda_{\mathrm{Img}}^{(5)}$ audit conclusion (the choice of subset is deterministic once the audit intervals have been observed) and inherits the familywise confidence $1-\alpha$ without additional probability cost; it is not a separate pre-registered theorem-level witness family but a post-hoc corollary on the already-covered event."* | **Correct.** The family-selection rule exactly matches Round-3 SC1 ("best plug-in per architecture family" over $\Lambda_{80}$, plus ResNet-18 legacy), the 1-Classic-CNN vs 2-Classic-CNN inconsistency is resolved (ResNet-18 is explicitly the legacy add-on), and the $S_0,S_1$-measurability argument correctly routes the selected indices into Theorem `thm:kendall`'s auxiliary randomness $U$. The $\Lambda^{(4)}$ reframe is mathematically sound: the audit event $E_{\mathrm{audit}}$ is the same one that already gives $1-\alpha$ for $\Lambda^{(5)}$, and restriction to a deterministic subset preserves the event. |
| **T1-G** — surface sample-split Gibbs scope caveat earlier in §1 | **APPLIED** | Line 78 (end of §1 "Open Problem"): *"\emph{Scope caveat.} The present package resolves the three criteria within the sample-split Gibbs-predictor setting. A stronger program would replace the sample-split with a full-data PAC-Bayes regime and add an explicit transfer theorem from Gibbs risk to the corresponding deterministic predictor; this is separate from the theorem chain established here and is discussed only briefly in the Conclusion."* | **Correct placement.** The caveat now sits in §1 (Open Problem) at the top of the document rather than being delayed to the Conclusion, matching the Round-3 directive ("surface earlier"). The Conclusion echo at lines 1037 is consistent. |

### Tier 2

| Item | Status | Location | Correctness verdict |
|---|---|---|---|
| **T2-A** — handle $q=1$ case in Lemma `strict-pinsker` | **APPLIED** | Line 397 (last sentence of proof): *"For $q=1$ and $p<1$, $\kl(p\|1)=+\infty > 2(1-p)^2$ directly. The case $p=1$ is vacuous because $q\in[p,1]$ forces $q=1$."* | **Correct.** The $q=1$ branch is handled with the infinity argument. Note the statement of `lem:strict-pinsker` has $q \ne p$, and the proof treats (a) $p<1, q\in(p,1)$ via integration of $h'_p$; (b) $p<1, q=1$ via the infinity argument; (c) $p=1$ — vacuous because the only $q\in[1,1]$ is $q=1=p$, excluded by $q\ne p$. All three branches of the statement are now covered. |
| **T2-B** — expand "by continuity" boundary extension in Lemma `pinsker` | **APPLIED** | Line 371 (end of `pinsker` proof): *"For $p\in\{0,1\}$ with $q\in(0,1)$, continuity of $p\mapsto\kl(p\|q)$ on $[0,1]$ gives the inequality by limits. For $q\in\{0,1\}$ with $p\ne q$, $\kl(p\|q)=+\infty$ and the inequality is immediate; for $p=q\in\{0,1\}$, both sides vanish."* | **Correct.** All four boundary regimes are enumerated: (a) $p\in\{0,1\}, q\in(0,1)$ by continuity; (b) $q\in\{0,1\}, p\ne q$ by infinity; (c) $p=q\in\{0,1\}$ both sides zero. The convex–quadratic bulk argument on $(0,1)$ combined with these four cases exhausts $[0,1]\times[0,1]$. |
| **T2-C** — expand Theorem `mono-p` Case 2 at $p=0$ argument | **APPLIED** | Line 156 (Case 2 of `thm:mono-p`): *"At $p = 0$ the conclusion $\kl(0\|q) \ge \kl(p'\|q)$ follows from continuity of $p\mapsto \kl(p\|q)$ on $[0,q)$ combined with this strict decrease: letting $p\downarrow 0$ in $\kl(p\|q)\ge \kl(p'\|q)$ for $p\in(0,p')$."* | **Correct.** The $p=0$ boundary is now justified by a continuity-of-$p\mapsto\kl(p\|q)$ argument (valid since $\kl(0\|q)=-\ln(1-q)$ is finite for $q<1$) combined with the already-established strict decrease on $(0,q)$. The limit is taken inside a weak inequality, so the passage $p\downarrow 0$ preserves $\ge$. |
| **T2-D** — expand "by Hoeffding and tower property" in Theorem `certificate` proof to show conditional-on-$(S_0,S_1)$ step | **APPLIED** | Line 254: *"Then $\Pr(E_{mc}^c\mid S_0)\le \delta_{mc}$ by Hoeffding conditional on $(S_0,S_1)$ --- since the $m$ draws $\theta_j$ are i.i.d.\ from $Q=\mathcal Q(S_0,S_1)$ given $(S_0,S_1)$ --- followed by the tower property to marginalize over $S_1$."* | **Correct.** The expansion correctly distinguishes the two steps: (i) Hoeffding on the $m$ i.i.d. draws $\theta_j\sim Q$ is performed *conditional on $(S_0,S_1)$*, because $Q=\mathcal Q(S_0,S_1)$ is determined by that conditioning and the $\theta_j$ are i.i.d.\ from it (this also depends implicitly on T1-C's declaration that the MC randomness is independent of $T$, which is consistent). (ii) The tower property then integrates out $S_1$ to give the statement conditional on $S_0$ alone. This is the correct chain of reasoning. |
| **T2-E** — reword Theorem `kendall` proof: "every uncounted pair contributes $-1$" → "pessimize to discordant" | **APPLIED** | Line 538: *"Hence at least $C$ pairs are concordant. In the worst case, we pessimize every uncounted pair to discordant (contribution $-1$) after the fixed deterministic tie-breaking; counted pairs contribute $+1$. This gives $\#\mathrm{concordant}\ge C$ and $\#\mathrm{discordant}\le N-C$."* | **Correct.** The language now correctly states that we pessimize (upper-bound the loss) rather than claim every uncounted pair *is* discordant. The two counting bounds $\#\mathrm{concordant}\ge C$ and $\#\mathrm{discordant}\le N-C$ are explicit, closing the apparent over-claim in the previous version. |
| **T2-F** — add $\varepsilon_{pb}^{\mathrm{cert}} > 0$ bridging derivation in Theorem `monotonicity` proof | **APPLIED** | Line 594 (Step 1 of `thm:monotonicity` proof): *"Since $\KL_{ub}(\lambda)\ge 0$ and $C(n_1,\delta_{pb})=\ln(2\sqrt{n_1}/\delta_{pb})>0$ for all $n_1\ge 1$ and $\delta_{pb}\in(0,1)$, we have $\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)=(\KL_{ub}(\lambda)+C(n_1,\delta_{pb}))/n_1>0$. Theorem~\ref{thm:mono-p} therefore gives ..."* | **Correct.** The one-sentence bridging derivation is exactly the form Round 3 requested (per GPT P1 reclassification): $\mathrm{KL}_{ub}\ge 0$ (by definition), $C = \ln(2\sqrt{n_1}/\delta_{pb}) > 0$ for $n_1\ge 1, \delta_{pb}\in(0,1)$, hence $\varepsilon_{pb}^{\mathrm{cert}} > 0$. This unlocks the strict-monotonicity clause of `thm:mono-p` which requires $\varepsilon > 0$. |
| **T2-H (optional)** — rank vs value tightness framing | **APPLIED** | Line 926: *"Here ``predictive tightness'' is interpreted in the rank-correlation sense permitted by the open problem (``for example, high rank correlation''); the absolute magnitude gap $B_{\mathrm{cert}}-L_\cD$ is dominated by $\varepsilon_{mc}$ at $m=10$ and tightens toward the plug-in value as $m\to\infty$, as documented in Remark~\ref{rem:formal-witness}."* | **Correct.** The framing note distinguishes rank-tightness (the criterion-3 claim) from magnitude-tightness (the $\varepsilon_{mc}$-dominated gap), and correctly cites the open-problem language permitting high rank correlation. This is the optional Round-3 polish and is cleanly integrated. |
| **T2-I (optional)** — note about stored Monte Carlo realizations in Appendix A | **APPLIED** | Lines 1089–1090 (`\paragraph{Stored Monte Carlo realizations.}`): *"The displayed $B_{\mathrm{cert}}$ values in Section~\ref{sec:empirical} depend on the actual Monte Carlo draws $\{\theta_{\lambda,j}\}_{j=1}^{m}\sim Q_\lambda$ used to form $\hat L_{S_1}^{(m)}(Q_\lambda)$. The repository-backed audit artifact archives these realized per-architecture values of $\hat L_{S_1}^{(m)}(Q_\lambda)$ together with the RNG seed $123$ used to generate them, enabling external bit-exact reproduction of the displayed $B_{\mathrm{cert}}$ table; without access to these stored realizations, external reconstruction via the $\hat L_T$ proxy is accurate only within the i.i.d.\ sampling-noise envelope between $S_1$ and $T$ (approximately $0.003$ per architecture at $n_1=n_2=15{,}000$)."* | **Correct.** The note explicitly addresses the "numerically consistent given hidden inputs" framing from Round-3 GPT P2 / SC closing wording: it identifies the MC realizations as the un-tabulated input, states that the repository-backed audit artifact archives them with RNG seed 123, and states the $\sim 0.003$ noise envelope that governs $\hat L_T$-proxy reconstruction. |

### Tier 3

| Item | Status | Location | Correctness verdict |
|---|---|---|---|
| **T3-A** — add explicit KL=0 structural-role remark in §9.1 | **APPLIED** | Lines 810–817 (`\begin{remark}[Structural role of $\KL=0$ on this witness family]\label{rem:kl-zero-role}`): *"Because the witness family uses no fine-tuning ($Q_\lambda=P_\lambda$), $\KL(Q_\lambda\|P_\lambda)=0$ for every $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$, and the PAC-Bayes complexity slack reduces to the architecture-independent constant $\varepsilon_{pb}^{\mathrm{cert}}=C(n_1,\delta_{pb})/n_1$. Ranking preservation on $\Lambda_{\mathrm{Img}}^{(5)}$ is therefore a monotone consequence of a constant offset applied to the $p_{\mathrm{cert}}$-induced ordering; the PAC-Bayes complexity term does no architecture-dependent work on this family. The theorem-level witness satisfies Criterion~3 in the existential sense asked by the open problem. A witness family in which the PAC-Bayes complexity term does architecture-dependent work (finite-KL fine-tuning, with a genuine KL/risk tradeoff across $\lambda$) is a separate and stronger program, noted in the Conclusion."* | **Correct and well-calibrated.** The remark correctly identifies KL=0 as the structural reason ranking is preserved, pre-empts the "this is a degenerate criterion 3" critique by acknowledging the constant-offset structure, and flags the finite-KL fine-tuning program as a stronger separate question. This exactly matches the Phase-23 MEMORY.md insight about KL=0 making ranking a mathematical proof via monotonicity. |

---

## Global coherence check

### (a) Reader's Guide

**Line 50 (Reader's Guide):** *"Section~\ref{sec:empirical} exhibits the explicit pre-registered witness family $\Lambda_{\mathrm{Img}}^{(5)}$, together with its deterministic-restriction corollary $\Lambda_{\mathrm{Img}}^{(4)}$ on the same audit event; Appendix~\ref{app:witness-manifest} records the concrete witness manifest and the remaining audit-side closure dependency."*

**Verdict:** Consistent. The Reader's Guide now explicitly uses the "deterministic-restriction corollary ... on the same audit event" language matching §9.1 and Appendix A. The phrase "pre-registered" applies to $\Lambda^{(5)}$ only (correct, per the T1-F pre-registration protocol), and $\Lambda^{(4)}$ is correctly described as a corollary. No dangling references.

### (b) Conclusion reflecting new Λ^(4) framing

**Lines 1021–1025 (Conclusion):** *"On the same audit event, the deterministic-restriction corollary to the four-configuration subset $\Lambda_{\mathrm{Img}}^{(4)}$ (Section~\ref{sec:empirical}) further yields perfect certified rank agreement, $\tau_a(B_{\mathrm{cert}},L_{\mathcal D})\big|_{\Lambda_{\mathrm{Img}}^{(4)}} = 1$, as a post-hoc observation without additional probability cost."*

**Verdict:** Correct. The Conclusion uses the "deterministic-restriction corollary ... post-hoc observation without additional probability cost" phrasing, consistent with §9.1 and App A. The 0.8 bound is attributed to $\Lambda^{(5)}$ (correct) and the $\tau=1$ to the $\Lambda^{(4)}$ corollary (correct). No "separate witness family" language remains.

### (c) Appendix A

**Lines 1048–1052:** *"The deterministic-restriction corollary uses the four-element subset $\Lambda_{\mathrm{Img}}^{(4)}=\{...\}\times\{\sigma=0.001\}$, which is not a separate pre-registered witness family but a post-hoc restriction on the $\Lambda_{\mathrm{Img}}^{(5)}$ audit event."*

**Verdict:** Consistent. Appendix A explicitly reframes $\Lambda^{(4)}$ as a post-hoc restriction and echoes the "not a separate pre-registered witness family" disavowal. The remaining audit-side closure dependency in Appendix A correctly distinguishes the exact-loss case ($C=9$ for $\Lambda^{(5)}$, $C=6$ for $\Lambda^{(4)}$) from the Monte Carlo case requiring the stored unrounded audit outputs.

### (d) Dangling references to "perfect-order subfamily" language

**Search results:** `\paragraph{Perfect-order deterministic-restriction corollary.}` at line 903 — this is the only occurrence of "Perfect-order" as a paragraph header. It is used only once and is explicitly paired with the new "deterministic-restriction corollary" wording. No other dangling "perfect-order subfamily" / "separate witness" phrasing found. The usage is fine: "perfect-order" here is short-hand for $\tau_a = 1$ (all 6 of 6 pairs certified concordant), not for a separate family.

**Definition `def:criterion3` (lines 551–565)** still defines two thresholds, $\tau_0^{(5)}=0.8$ and $\tau_0^{(4)}=1$. Given that $\Lambda^{(4)}$ is now a corollary rather than a separate pre-registered family, the definition is best read as: Criterion 3 is parametric in $(\Lambda, \tau_0)$, and the manuscript instantiates it twice — once for the theorem-level family at threshold 0.8, and once for the deterministic-restriction subset at threshold 1. The definition itself doesn't assert that both are independently pre-registered — it just names the thresholds. Consistent, but a reader might want an explicit note that $\tau_0^{(4)}$ is the threshold verified by the corollary rather than by a standalone witness. (Minor expositional observation, not a logical defect.)

### (e) Monte Carlo audit α-split notation (t_H vs t) consistency

**Line 820–828 (exact-audit paragraph):** uses unpadded $t = \sqrt{\ln(2M/\alpha)/(2n_2)} \approx 0.01329$.

**Line 843 (MC audit paragraph):** introduces $t_H = \sqrt{\ln(2M/\alpha_H)/(2n_2)}$ and the per-$\lambda$ Monte Carlo half-width $\varepsilon_{\mathrm{audit,mc}}(\lambda)$.

**Line 861:** reduction note: *"(In the exact-audit regime, $\alpha_H=\alpha$ and $\delta_{\mathrm{audit,mc},\lambda}=0$, so $t_H=t$ and the padded intervals reduce to the unpadded Hoeffding intervals above.)"*

**Line 1086 (Appendix A certificate-side parameters):** *"For the audit intervals in the exact-loss regime, $t=\sqrt{\ln(200)/30{,}000}\approx 0.01329$."*

**Verdict:** Consistent. The exposition correctly layers the two cases: `t` is reserved for exact-audit, `t_H` for the MC-audit Bonferroni split, and the reduction $\alpha_H = \alpha \Rightarrow t_H = t$ is stated. Appendix A only mentions `t` (exact regime) — correctly matching the "exact-loss regime" qualifier. No notational clash.

---

## Issues found

### Minor observations (not logical defects, but worth noting)

1. **Line 395 (proof of `lem:strict-pinsker`):** the derivative computation shows $h'_p(q) = \frac{(q-p)(2q-1)^2}{q(1-q)}$. A more careful reader will notice that $h'_p(\tfrac12) = 0$ (because of the $(2q-1)^2$ factor at $q=\tfrac12$), so the "equality only at $q=\tfrac12$" remark is correct. But the inequality $h'_p(q) \ge 0$ on $(p, 1)$ is only non-strict at that single point — the integrand is positive almost everywhere, so the integral is strictly positive for any $q > p$. The proof says this explicitly ("positive except at the isolated point $t=\tfrac12$"). **Status: correct as written.** (Flagged only as confirmation that the integral-over-isolated-zero argument is stated, not just implied.)

2. **Definition `def:criterion3` thresholds $\tau_0^{(5)}$ and $\tau_0^{(4)}$:** as noted in coherence-check (d), the definition names both thresholds without explicitly stating which is verified by the pre-registered witness vs the deterministic-restriction corollary. This is a very minor expositional clarification — the downstream text (§9.1 and Conclusion) makes the distinction crystal-clear, so readers aren't misled. **Not a logical defect.**

3. **Line 499 (Theorem `thm:kendall`, tie-breaking clause):** *"If ties occur among the certificate values or among the true risks, fix any deterministic tie-breaking rule independent of $T$ and use the resulting strict total orders when defining Kendall's $\tau_a$."* This is appropriate but note that "independent of $T$" is the right requirement, matching T1-C's MC-randomness stipulation. **Consistent.**

4. **Remark `rem:rank-certification` (lines 981–984):** refers to "before the Phase~24 theorem-level rewrite" and keeps the 40-configuration statistical-certification argument as "supplementary historical context." This is consistent with the Round-3 verdict (a) PASS / (b) UNCHANGED — the Phase-23 material is framed as legacy rather than the primary theorem-level witness, which avoids the overreach flagged in Round 3. **Correct framing.**

### No critical defects found

- All 14 Tier-1/2/3 items land correctly.
- Both optional items (T2-H, T2-I) are applied with substance (not just labeling).
- Reader's Guide, Conclusion, and Appendix A are all internally consistent with the Λ^(4) corollary reframe.
- t/t_H notation is consistent throughout.
- No dangling "perfect-order subfamily" / "separate witness" language.
- No newly introduced logical slips from the edits.

---

## Overall verdict

| Dimension | Status |
|---|---|
| Tier 1 items (T1-A ... T1-G) | **7 of 7 APPLIED** |
| Tier 2 items (T2-A ... T2-F, T2-H, T2-I) | **8 of 8 APPLIED** |
| Tier 3 item (T3-A) | **1 of 1 APPLIED** |
| Reader's Guide coherence | **Consistent** |
| Conclusion coherence | **Consistent** |
| Appendix A coherence | **Consistent** |
| Notation consistency (t vs t_H) | **Consistent** |
| Logical slips introduced by edits | **None identified** |

**Overall:** The revised proof note faithfully implements all 14 action items (plus the two optional ones) and is internally coherent. The only explicitly deferred item — closure of concrete $(m_a, \delta_{\mathrm{audit,mc}})$ values for the audit-side Monte Carlo certification — is excluded from this audit by the task brief.

---

## Summary

**Items fully applied:** **16 of 16** (all 7 Tier-1, all 6 Tier-2 mandatory + 2 optional, 1 Tier-3). Each fix lands at the location Round 3 specified, uses the correct mathematical content, and integrates coherently with neighboring statements. No logical defects were introduced by the edits: the strict-inequality split in `thm:comparison` correctly attributes the first strict step to $C_{\mathrm{Ma}}>0$ for all $n_1\ge 1$ and the second to Lemma `lem:maurer` for $n_1\ge 2$; the pretraining-disjointness and MC ⊥ T stipulations are front-loaded at the right scope; the Bonferroni α-split correctly rebuilds $t_H$ at level $\alpha_H$ and reduces to the unpadded form when MC padding is zero; the Λ^(4) reframe is stated as a deterministic restriction of the Λ^(5) audit event with no additional probability cost, and the Reader's Guide / Conclusion / Appendix A all echo this framing consistently; the KL=0 structural remark correctly identifies ranking preservation as a constant-offset consequence on this family while explicitly flagging finite-KL as the stronger separate program.

**Logical defects:** None. The items flagged as minor observations (definition `def:criterion3` naming both thresholds, the isolated-zero integration step in `lem:strict-pinsker`) are expositional polish points, not mathematical problems — each is already handled correctly in the surrounding prose. The single explicitly deferred item (concrete $m_a$, $\delta_{\mathrm{audit,mc}}$ values for audit-side MC closure) is outside the scope of this audit per the task brief. **Overall verdict: FIXES-APPLIED AUDIT PASS.** The proof note is ready for the next review round.
