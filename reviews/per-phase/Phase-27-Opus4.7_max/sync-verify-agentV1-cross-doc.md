# Sync Verify Agent V1 — Cross-document sync verification

**Scope.** Verify that all 14 Tier-1/2/3 fixes + 8 cascade updates listed in the
sync prompt have been applied correctly to the FULL PAPER
(`proof/tight-pac-bayes-paper.tex`, 35 pages) and are consistent with the
already-revised PROOF NOTE (`solveall-proof-post.tex`, 20 pages).
Reference line numbers below are against the current state of each file
(`tight-pac-bayes-paper.tex` has 1421 lines; `solveall-proof-post.tex` has 1149 lines).

**Out of scope (per prompt):**
- The audit-side Monte Carlo closure step (deferred).
- Pre-existing typos.
- Styling preferences.

---

## Per-fix applied check (14 Tier 1/2/3 fixes + 8 cascades)

### TIER 1

#### T1-A: Per-link strict inequality (Thm comparison / non-vacuity)

**FULL PAPER** (`tight-pac-bayes-paper.tex` lines 268–273, in Theorem 3.3
`thm:non-vacuity`):
> "Consequently, for $\varepsilon > 0$ the kl-inversion bound is strictly tighter
> than the square-root relaxation:
> $B_{\kl}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Ma}} \le B_{\sqrt{}}^{\mathrm{Mc}}$,
> **with strict first inequality for all $n_1\ge 1$** (by
> Lemma~\ref{lem:strict-pinsker}, since
> $C_{\mathrm{Ma}}(n_1,\delta)=\ln(2\sqrt{n_1}/\delta)>0$ for all
> $\delta\in(0,1)$ and $n_1\ge 1$, hence $\varepsilon_{\mathrm{Ma}}>0$), **and
> strict second inequality for $n_1\ge 2$** (by Maurer vs.\ McAllester
> constants; see Lemma~\ref{lem:maurer-dominance})."

**PROOF NOTE** (`solveall-proof-post.tex` line 436, in Theorem 7
`thm:comparison`):
> "...with strict first inequality for all $n_1\ge 1$ (by
> Lemma~\ref{lem:strict-pinsker}, ...), and strict second inequality for
> $n_1\ge 2$ (by Lemma~\ref{lem:maurer})."

**Verdict:** APPLIED & CONSISTENT. Both files split strict inequality per-link
with the same conditions $(n_1\ge 1$ / $n_1\ge 2)$ and identical justifications,
up to label rename (`lem:maurer-dominance` vs `lem:maurer`).

---

#### T1-B: Pretraining-sample disjointness for $P_\lambda$

**FULL PAPER** (lines 522–531, §5.1):
> "Thus $P_\lambda$ is independent of $(S_1,T)$ --- indeed it may be regarded as
> the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$,
> **provided the pretraining data used to produce the reference weights
> $w_\lambda^{\mathrm{ref}}$ is disjoint from $(S_0,S_1,T)$**. In our
> experiments, $(S_0,S_1,T)$ is the seed-$123$ partition of the ImageNet-1K
> validation split ($20{,}000/15{,}000/15{,}000$ of the $50{,}000$ images),
> while every $w_\lambda^{\mathrm{ref}}$ is pretrained on the disjoint
> ImageNet-1K training split ($\sim 1.28$M images), so this convention holds."

**PROOF NOTE** (lines 771–781, §11 witness-family construction):
> Same paragraph verbatim with identical content.

**Verdict:** APPLIED & CONSISTENT. Identical disjointness statement and
experimental concrete-ification.

---

#### T1-C: Certificate-side MC ⊥ T convention in Setup

**FULL PAPER** (line 139, §2.1 "Setup and Notation"):
> "All certificate-side Monte Carlo randomness (the i.i.d.\ draws
> $\theta_{\lambda,j}\sim Q_\lambda$ used to form $\hat{L}_{S_1}^{(m)}$, and any
> other randomness appearing in the computation of $B_{\mathrm{cert}}$) is
> generated independently of the audit sample $T$ conditional on $(S_0,S_1)$.
> This convention discharges the ``$U$ independent of $T$ conditional on
> $(S_0,S_1)$'' hypothesis of Theorem~\ref{thm:kendall} when applied in the
> Master Theorem."

**PROOF NOTE** (line 84, §3 "Setup and Notation"):
> Same sentence verbatim.

**Verdict:** APPLIED & CONSISTENT. Identical MC ⊥ T declarations are present
in both Setup sections.

---

#### T1-D: MC-audit Bonferroni α-split with $t_H$

**FULL PAPER** (lines 572–591, §5.1 "Monte Carlo audit Bonferroni split"):
> "When the audit Gibbs losses are Monte Carlo approximated, the total audit
> failure budget $\alpha$ must be split between the Hoeffding concentration of
> the $n_2$ audit samples ... and the Monte Carlo concentration of the $m_a$
> posterior samples .... Choose $\alpha_H>0$ and
> $\{\delta_{\mathrm{audit,mc},\lambda}\}_{\lambda\in\Lambda}$ with
> $\alpha_H+\sum_{\lambda\in\Lambda}\delta_{\mathrm{audit,mc},\lambda}\le \alpha$,
> and replace the Hoeffding radius by
> $t_H=\sqrt{\ln(2M/\alpha_H)/(2n_2)}$."
> ... padded intervals use $t_H + \varepsilon_{\mathrm{audit,mc}}(\lambda)$.
> "(In the exact-audit regime, $\alpha_H=\alpha$ and
> $\delta_{\mathrm{audit,mc},\lambda}=0$, so $t_H=t$ and the padded intervals
> reduce to the unpadded Hoeffding intervals above.)"

**PROOF NOTE** (lines 838–861, §11):
> Same full paragraph with the same $t_H$ definition, same Bonferroni
> constraint, and same exact-audit reduction clause.

**Verdict:** APPLIED & CONSISTENT. The padded intervals, $t_H$ definition, and
failure-budget bookkeeping match token-for-token up to line-break/formatting.

---

#### T1-E: Bridging sentence at equality analysis

**FULL PAPER** (line 273, §3.3):
> "The proof chains Pinsker's inequality, a Maurer-vs-McAllester constant
> comparison, and the strict comparison inequality (proof in
> Appendix~\ref{app:comparison})."

Full Appendix proof (line 1204): "For $\varepsilon > 0$ and $p \in [0,1)$, we
have $q^*>p$, so Lemma~\ref{lem:strict-pinsker} makes the Pinsker step strict."

**PROOF NOTE** (line 451, §9 Theorem 7 proof):
> "\emph{Equality analysis.} If $\varepsilon = 0$, then $\kl(p\|q^*) = 0$ forces
> $q^* = p$, giving equality. For $\varepsilon > 0$ and $p \in (0,1)$: Pinsker's
> inequality is strict when $q^* > p$, which holds because $\varepsilon > 0$
> and the unique solution of $\kl(p\|q^*)=\varepsilon$ on $[p,1)$ (established
> in the proof of Theorem~\ref{thm:mono-eps}) is strictly above $p$."

**Verdict:** APPLIED & CONSISTENT. The full paper adds the bridging sentence
to the appendix proof and a summary sentence to the body statement. Both files
correctly invoke `lem:strict-pinsker` (or the theorem-environment equivalent)
and the $\varepsilon > 0 \Rightarrow q^* > p$ uniqueness argument.

---

#### T1-F: Pre-registered family-selection rule & $\Lambda^{(4)}$ reframing

**FULL PAPER** (lines 517–518, §5.1 "Family-selection protocol"):
> "The displayed family $\Lambda_{\mathrm{Img}}^{(5)}$ was fixed by the
> following pre-registered selection rule, applied before any audit computation
> on $T$: (i)~take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per
> architecture family over the larger $\Lambda_{80}$ sweep (yielding
> ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for
> Swin, and EfficientNet-B0 for Classic CNN), as read off
> Table~\ref{tab:imagenet}; (ii)~add ResNet-18 as a legacy Classic-CNN depth
> comparison. ..."

$\Lambda^{(4)}$ reframed (lines 609–615, "Perfect-order deterministic-restriction
corollary"):
> "This is a deterministic restriction of the $\Lambda_{\mathrm{Img}}^{(5)}$
> audit conclusion (the choice of subset is deterministic once the audit
> intervals have been observed) and inherits the familywise confidence
> $1-\alpha$ without additional probability cost; it is not a separate
> pre-registered theorem-level witness family but a post-hoc corollary on the
> already-covered event."

**PROOF NOTE** (lines 766–767 and 903–921):
> Same family-selection protocol and same post-hoc corollary framing;
> difference is the proof note's step~(i) does not cite `Table~\ref{tab:imagenet}`
> (since the proof note lacks that table), which is a legitimate label-level
> difference.

**Verdict:** APPLIED & CONSISTENT. Both documents disclose the pre-registered
selection rule and frame $\Lambda^{(4)}$ as a deterministic-restriction
corollary. No residual "pre-registered subfamily" or "four-configuration
subfamily" language appears in either document (confirmed by Grep for
`perfect-order subfamily|four-configuration subfamily`: zero hits in both
files).

---

#### T1-G: Scope caveat about sample-split Gibbs limitation

**FULL PAPER** (line 92, Introduction "Scope caveat"):
> "The present package resolves the three criteria within the sample-split
> Gibbs-predictor setting. A stronger program would replace the sample-split
> with a full-data PAC-Bayes regime and add an explicit transfer theorem from
> Gibbs risk to the corresponding deterministic predictor; this is separate
> from the theorem chain established here and is discussed only briefly in
> Section~\ref{sec:discussion}."

**PROOF NOTE** (line 78, following "Our answer is yes..."):
> Same paragraph verbatim except "discussed only briefly in the Conclusion"
> instead of pointing to `sec:discussion`.

**Verdict:** APPLIED & CONSISTENT. The caveat appears in the intro of both
documents with the same content and only an appropriate cross-reference
difference.

---

### TIER 2

#### T2-A: Lemma strict-pinsker, $q=1$ case

**FULL PAPER** (line 329, Lemma 3.5 `lem:strict-pinsker` proof):
> "For $q=1$ and $p<1$, $\kl(p\|1)=+\infty>2(1-p)^2$ directly. The case $p=1$ is
> vacuous because $q\in[p,1]$ forces $q=1$."

**PROOF NOTE** (line 397, Lemma 9 `lem:strict-pinsker` proof):
> "For $q=1$ and $p<1$, $\kl(p\|1)=+\infty > 2(1-p)^2$ directly. The case $p=1$
> is vacuous because $q\in[p,1]$ forces $q=1$."

**Verdict:** APPLIED & CONSISTENT (identical handling of $q=1$ branch).

---

#### T2-B: Lemma Pinsker, boundary extension

**FULL PAPER** (line 303, Lemma 3.4 `lem:pinsker` proof):
> "For $p\in\{0,1\}$ with $q\in(0,1)$, continuity of $p\mapsto\kl(p\|q)$ on
> $[0,1]$ gives the inequality by limits. For $q\in\{0,1\}$ with $p\neq q$,
> $\kl(p\|q)=+\infty$ and the inequality is immediate; for $p=q\in\{0,1\}$,
> both sides vanish."

**PROOF NOTE** (line 371, Lemma 8 `lem:pinsker` proof):
> Same boundary-case paragraph verbatim.

**Verdict:** APPLIED & CONSISTENT.

---

#### T2-C: Appendix A `lem:klinv-mono-p` Case 2 at $p=0$

**FULL PAPER** (line 1092, App. A Lemma A.3 `lem:klinv-mono-p`):
> "\emph{Case 2:} $q^* \ge p'$. For $q \ge p' \ge p$, we claim $\kl(p'\|q) \le
> \kl(p\|q)$. Indeed, for $p \in (0,q)$ the partial derivative ... is strictly
> negative ..., so $p\mapsto \kl(p\|q)$ is strictly decreasing on $(0,q)$. At
> $p = 0$ the conclusion $\kl(0\|q) \ge \kl(p'\|q)$ follows from continuity of
> $p\mapsto \kl(p\|q)$ on $[0,q)$ combined with this strict decrease: letting
> $p\downarrow 0$ in $\kl(p\|q)\ge \kl(p'\|q)$ for $p\in(0,p')$. ..."

**PROOF NOTE** (line 156, Theorem 3 `thm:mono-p` proof):
> Same Case 2 prose verbatim.

**Verdict:** APPLIED & CONSISTENT. Continuity+monotonicity at $p=0$ argument
matches in both.

---

#### T2-D: Tower property in Appendix B certificate proof

**FULL PAPER** (line 1136, App. B certificate proof):
> "where the $E_{mc}$ bound uses the tower property: $\Pr(E_{mc}^c \mid S_0) =
> \E[\Pr(E_{mc}^c \mid S_1, Q) \mid S_0] \le \delta_{mc}$, since $\Pr(E_{mc}^c
> \mid S_1, Q) \le 2e^{-2m\varepsilon_{mc}^2} \le \delta_{mc}$ by Hoeffding's
> inequality ..."

**PROOF NOTE** (line 254, §7 certificate proof):
> "Then $\Pr(E_{mc}^c\mid S_0)\le \delta_{mc}$ by Hoeffding conditional on
> $(S_0,S_1)$ --- since the $m$ draws $\theta_j$ are i.i.d.\ from
> $Q=\mathcal Q(S_0,S_1)$ given $(S_0,S_1)$ --- followed by the tower property
> to marginalize over $S_1$."

**Verdict:** APPLIED & CONSISTENT. Both make the Hoeffding-conditional-on-
$(S_0,S_1)$-then-tower step explicit. (Prompt noted T2-D was "already in the
full paper", and this is confirmed.)

---

#### T2-E: Kendall proof "pessimize" wording

**FULL PAPER** (body sketch, line 386): "In the worst case, we pessimize every
uncounted pair to discordant (contribution $-1$) after deterministic
tie-breaking, yielding $\#\mathrm{concordant}\ge C$, $\#\mathrm{discordant}\le
N-C$, and thus $\tau_a(B,L_{\mathcal D}) \ge (2C/N)-1$."

App. E full proof (line 1304): "In the worst case, we pessimize every
uncounted pair to discordant (contribution $-1$) after the fixed deterministic
tie-breaking; counted pairs contribute $+1$."

**PROOF NOTE** (line 538, §10 Theorem 6 proof):
> Same "pessimize every uncounted pair to discordant" wording verbatim in the
> single-location proof.

**Verdict:** APPLIED & CONSISTENT. Both the body sketch and the appendix proof
of the full paper use the corrected pessimization wording; proof note matches.

---

#### T2-F: Appendix F direct monotonicity $\varepsilon_{pb}^{\mathrm{cert}}>0$

**FULL PAPER** (line 1322, App. F `thm:monotonicity` proof):
> "\emph{Step 1 (Strict monotonicity in the first argument).} Since
> $\KL_{ub}(\lambda)\ge 0$ and
> $C(n_1,\delta_{pb})=\ln(2\sqrt{n_1}/\delta_{pb})>0$ for all $n_1\ge 1$ and
> $\delta_{pb}\in(0,1)$, we have
> $\varepsilon_{pb}^{\mathrm{cert}}(Q_\lambda)=(\KL_{ub}(\lambda)+C(n_1,\delta_{pb}))/n_1>0$.
> Lemma~\ref{lem:klinv-mono-p} therefore gives ..."

**PROOF NOTE** (line 594, §14 `thm:monotonicity` proof): same derivation
verbatim, pointing to `Theorem~\ref{thm:mono-p}` instead of
`Lemma~\ref{lem:klinv-mono-p}` (legitimate label rename because the proof note
states the monotonicity result as a theorem).

**Verdict:** APPLIED & CONSISTENT.

---

#### T2-H (optional): Rank-vs-value framing sentence

**FULL PAPER** (line 620, §5.1):
> "Here ``predictive tightness'' is interpreted in the rank-correlation sense
> permitted by the open problem (``for example, high rank correlation''); the
> absolute magnitude gap $B_{\mathrm{cert}}-L_\cD$ is dominated by
> $\varepsilon_{mc}$ at $m=10$ and tightens toward the plug-in value as
> $m\to\infty$ (Table~\ref{tab:imagenet} plug-in column)."

**PROOF NOTE** (line 926): same sentence, with the concrete reference replaced
by `Remark~\ref{rem:formal-witness}` (legitimate — the proof note's
convergence detail lives in a remark, not a table).

**Verdict:** APPLIED & CONSISTENT.

---

#### T2-I (optional): Stored Monte Carlo realizations paragraph

**FULL PAPER** (line 1276, App. G witness-manifest):
> "\paragraph{Stored Monte Carlo realizations.}
> The displayed $B_{\mathrm{cert}}$ values in Section~\ref{sec:empirical}
> depend on the actual Monte Carlo draws $\{\theta_{\lambda,j}\}_{j=1}^{m}\sim
> Q_\lambda$ used to form $\hat L_{S_1}^{(m)}(Q_\lambda)$. The
> repository-backed audit artifact archives these realized per-architecture
> values of $\hat L_{S_1}^{(m)}(Q_\lambda)$ together with the RNG seed $123$
> used to generate them, enabling external bit-exact reproduction ...;
> without access to these stored realizations, external reconstruction via the
> $\hat L_T$ proxy is accurate only within the i.i.d.\ sampling-noise envelope
> between $S_1$ and $T$ (approximately $0.003$ per architecture at
> $n_1=n_2=15{,}000$)."

**PROOF NOTE** (line 1089, App. witness-manifest):
> Same paragraph verbatim.

**Verdict:** APPLIED & CONSISTENT.

---

### TIER 3

#### T3-A: Remark `rem:kl-zero-role` in §5.1

**FULL PAPER** (lines 557–561):
> "\begin{remark}[Structural role of $\KL=0$ on this witness family]
> \label{rem:kl-zero-role}
> Because the witness family uses no fine-tuning ($Q_\lambda=P_\lambda$),
> $\KL(Q_\lambda\|P_\lambda)=0$ for every $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$,
> and the PAC-Bayes complexity slack reduces to the architecture-independent
> constant $\varepsilon_{pb}^{\mathrm{cert}}=C(n_1,\delta_{pb})/n_1$. Ranking
> preservation on $\Lambda_{\mathrm{Img}}^{(5)}$ is therefore a monotone
> consequence of a constant offset applied to the $p_{\mathrm{cert}}$-induced
> ordering; the PAC-Bayes complexity term does no architecture-dependent work
> on this family. ... A witness family in which the PAC-Bayes complexity term
> does architecture-dependent work ... is a separate and stronger program,
> noted in Section~\ref{sec:discussion}."
> \end{remark}

**PROOF NOTE** (lines 810–817):
> Same remark, with the final "noted in ..." cross-reference pointing to the
> Conclusion instead of `sec:discussion`. Same label `rem:kl-zero-role`, same
> theorem-environment number/convention (a Remark).

**Verdict:** APPLIED & CONSISTENT.

---

### CASCADE UPDATES (8)

#### Cascade 1 — Abstract $\Lambda^{(4)}$ language

**FULL PAPER** (line 53, Abstract):
> "Using an independent audit set of $15{,}000$ images, ... $9$ of the $10$
> unordered pairs are certified concordant, yielding the lower bound $\tau_a
> \ge 0.8$; **a deterministic-restriction corollary on the same audit event to
> a four-configuration subset attains $\tau_a = 1$ as an observational
> refinement without additional probability cost**."

**PROOF NOTE:** has no abstract (only `\textbf{AI Assistance Disclosure}` and
Reader's Guide), but the Reader's Guide (line 50) frames
$\Lambda_{\mathrm{Img}}^{(4)}$ as "its deterministic-restriction corollary ...
on the same audit event." Conclusion (line 1021) uses the same language.

**Verdict:** APPLIED. The full paper's abstract cleanly matches the
deterministic-restriction framing used throughout; the proof note's
outward-facing summary (Reader's Guide) uses consistent language.

---

#### Cascade 2 — Table 1 (`tab:summary`) in Introduction

**FULL PAPER** (lines 96–109, §1.1 `tab:summary`):
> "Pred.\ tightness & Audit Kendall theorem & $\tau_a\ge 0.8$ on
> $\Lambda_{\mathrm{Img}}^{(5)}$ once audit intervals are exact / sufficiently
> sharp; **$\tau_a=1$ on the $\Lambda_{\mathrm{Img}}^{(4)}$
> deterministic restriction of the same audit event**"

**Verdict:** APPLIED. Table 1 clearly frames $\Lambda^{(4)}$ as a
deterministic restriction of the same audit event, not a separate witness.
(The proof note has no equivalent `tab:summary` table; not required.)

---

#### Cascade 3 — §5.3 `tab:criteria`

**FULL PAPER** (line 701, `tab:criteria`):
> "3. Pred.\ tightness & Theorem-level / supplementary & $+1.0$ within-group
> plug-in & $\tau_a\ge 0.8$ on $\Lambda_{\mathrm{Img}}^{(5)}$; **$\tau_a=1$ on
> the $\Lambda_{\mathrm{Img}}^{(4)}$ deterministic restriction of the same
> audit event**; overall plug-in $+0.450$"

**Verdict:** APPLIED & CONSISTENT with `tab:summary`. The criterion-summary
table uses the same deterministic-restriction framing.

---

#### Cascade 4 — Discussion §6.1

**FULL PAPER** (line 1007, §6.1 "Scope and Limitations"):
> "The current theorem-level criterion~3 guarantee is intentionally based on
> observable audit intervals on the pre-registered witness family
> $\Lambda_{\mathrm{Img}}^{(5)}$, with a **deterministic-restriction corollary
> to $\Lambda_{\mathrm{Img}}^{(4)}$ on the same audit event**."

**Verdict:** APPLIED. Discussion uses consistent $\Lambda^{(4)}$-as-corollary
language.

---

#### Cascade 5 — Conclusion

**FULL PAPER** (lines 1038–1042, §7 Conclusion):
> "On the same audit event, the **deterministic-restriction corollary** to the
> four-configuration subset $\Lambda_{\mathrm{Img}}^{(4)}$ further yields
> perfect certified rank agreement, $\tau_a(B_{\mathrm{cert}},L_{\mathcal
> D})\big|_{\Lambda_{\mathrm{Img}}^{(4)}} = 1$, **as a post-hoc observation
> without additional probability cost**."

**PROOF NOTE** (lines 1021–1025, Conclusion): same framing verbatim.

**Verdict:** APPLIED & CONSISTENT.

---

#### Cascade 6 — Appendix G witness manifest

**FULL PAPER** (line 1235, App. G):
> "The deterministic-restriction corollary uses the four-element subset
> $\Lambda_{\mathrm{Img}}^{(4)}=...$, which **is not a separate pre-registered
> witness family but a post-hoc restriction on the
> $\Lambda_{\mathrm{Img}}^{(5)}$ audit event**."

**PROOF NOTE** (line 1052, App. witness-manifest):
> Same paragraph verbatim.

**Verdict:** APPLIED & CONSISTENT.

---

#### Cascade 7 — Phase 26–27 new subsection in Methodology

**FULL PAPER** (line 995, §5.4 methodology subsection):
> "\subsection{Phase 26--27: Opus 4.7 × GPT-5.4 Pro tripartite cross-review}"

Full subsection (lines 995–999) documents the three-round cross-review, the
fourteen Tier-1/2/3 fixes, and the single remaining open item (audit-side MC
certification).

**PROOF NOTE:** the proof note's AI Assistance Disclosure (line 45) is a
short one-paragraph disclosure that says "multi-LLM adversarial verification
across 25 review phases" — see Issue A below.

**Verdict:** APPLIED in full paper; the short proof-note disclosure is not
required to expand into a subsection but the phase count is inconsistent
between the two documents (see Issues).

---

#### Cascade 8 — AI Assistance Disclosure phase count (25 → 27)

**FULL PAPER** (line 57, AI Assistance Disclosure in abstract block):
> "In total, the project has now undergone **27 review phases**."

**PROOF NOTE** (line 45, AI Assistance Disclosure):
> "...using multi-LLM adversarial verification **across 25 review phases**."

**Verdict:** PARTIALLY APPLIED. Full paper uses 27; proof note still says 25.
See Issue A (MINOR) below.

---

## Cross-document consistency summary

Quick mapping of the checklist items in the prompt:

| Consistency check | Full paper | Proof note | Consistent? |
|---|---|---|---|
| MC ⊥ T declaration in Setup | line 139 | line 84 | YES — identical verbatim sentence |
| Pretraining disjointness in witness family | lines 531, 522–531 | lines 780, 771–781 | YES — identical paragraph |
| Per-link strict inequality in comparison theorem | line 272 | line 436 | YES — same $(n_1\ge 1$ / $n_1\ge 2)$ split |
| $\Lambda^{(4)}$ as deterministic-restriction corollary | lines 53, 104, 609–615, 701, 1038–1042, 1235 | lines 50, 903–921, 1021, 1052 | YES — consistent in all six/four locations |
| Structural KL=0 remark | lines 557–561 (rem:kl-zero-role) | lines 810–817 (rem:kl-zero-role) | YES — same label, same content, appropriate cross-reference difference |
| Family-selection protocol | lines 517–518 | lines 766–767 | YES — same two-step protocol (with/without `tab:imagenet` citation) |
| $t_H$ (not $t$) in MC-audit padded intervals | lines 577, 589 | lines 843, 857–858 | YES — identical $t_H$ definition and padded-interval construction |

All seven key cross-document consistency checks pass.

---

## Issues found

### Issue A — Proof-note phase count not synced to 27 (MINOR)

**Location.** `solveall-proof-post.tex` line 45 (AI Assistance Disclosure):

> "using multi-LLM adversarial verification across 25 review phases."

**Severity.** MINOR — cosmetic inconsistency with the full paper (which says 27)
and with the newly-added Phase 26–27 subsection in the full paper's
methodology. Does not affect any theorem-level claim.

**Suggested fix.** Change "25 review phases" → "27 review phases" in the proof
note's AI Assistance Disclosure. No other changes required.

---

### Issue B — Full paper still retains Phase~10–14 Methodology subsections (MINOR)

**Location.** `tight-pac-bayes-paper.tex` §§5.9 onwards, for example line 876
("Phase 10: External Review Round"), line 884 ("Phase 11: Deep Review Round"),
line 920 ("Phase 13: Comprehensive LaTeX Review"), etc.

**Severity.** MINOR — NOT a sync issue per se (both documents acknowledge the
historical phases). The full paper is simply much more expansive here, as
expected given that the paper is the long-form companion. The chronology flows
coherently into the new Phase 26–27 subsection at line 995. No suggested fix.

---

### Issue C — Bound variants paragraph in §3.3 appears before
Theorem~\ref{thm:non-vacuity} (OBSERVATION, not a BLOCKER)

**Location.** `tight-pac-bayes-paper.tex` lines 246–257 (paragraph "Bound
variants.") precedes the Theorem 3.3 `thm:non-vacuity` statement at line 262.
This matches the proof-note ordering (lines 413–424 precede Theorem 7 at line
426).

**Severity.** Not an issue. Both files place the bound-variant definitions
before the comparison theorem, which is consistent and allows the theorem to
reference $B_{\kl}^{\mathrm{Ma}}$, $B_{\sqrt{}}^{\mathrm{Mc}}$ without
forward reference. No fix required.

---

### Issue D — Master Theorem (III) wording divergence (MINOR, not BLOCKER)

**Location.** Full paper `thm:master` part (III) (line 453):

> "In particular, if every pair is certified concordant, then
> $\tau_a(B_{\mathrm{cert}},L_{\mathcal D})=1$."

Then the closing sentence (line 456):
> "Consequently, any explicit realized family $\Lambda$ for which all computed
> formal certificates are strictly below $1$ and for which the audit-certified
> Kendall lower bound meets the chosen threshold $\tau_0$ is a rigorous witness
> family for the three closure criteria."

Proof note `thm:master` part (III) (lines 664–668) is slightly more verbose:

> "...In particular, if every pair is certified concordant, then
> $\tau_a(B_{\mathrm{cert}},L_{\mathcal D})=1$. Therefore the realized family
> satisfies Criterion~3 at every threshold $\tau_0$ with $\tau_0\le
> 2C/\binom{|\Lambda|}{2}-1$ in the sense of Definition~\ref{def:criterion3}."

**Severity.** MINOR. Both files correctly prove the same result; the proof
note has an extra sentence connecting to `def:criterion3`. Not load-bearing.

**Suggested fix (optional):** If strict parity is desired, add the same
"Therefore the realized family satisfies Criterion~3 at every threshold..."
sentence to the full paper's `thm:master`. Not required.

---

### No BLOCKERS and no MAJOR issues found.

No dangling references to the old "perfect-order subfamily" or
"four-configuration subfamily" language that would contradict the new
deterministic-restriction framing. Grep for `perfect-order subfamily`,
`four-configuration subfamily`: zero hits in either file.

No remaining "pre-registered witness" language applied to
$\Lambda^{(4)}$ in either file. All three of Abstract, Table 1
(`tab:summary`), Criterion summary (`tab:criteria`), and Conclusion use
consistent "$\Lambda^{(4)}$-as-deterministic-restriction-corollary" language.

---

## Overall verdict

**PASS.** All 14 Tier-1/2/3 fixes and 7 of 8 cascade updates are applied
correctly and are consistent between the full paper and the proof note. One
cosmetic inconsistency remains (Issue A: proof-note phase count "25" should be
"27"). No blockers, no major issues.

All seven declared cross-document consistency checks pass:
(1) MC ⊥ T declarations in Setup match;
(2) pretraining-disjointness language for $P_\lambda$ matches;
(3) comparison-theorem strict inequalities are per-link in both;
(4) $\Lambda^{(4)}$ is reframed as a deterministic-restriction corollary in
every summary location of both;
(5) the KL=0 structural remark (`rem:kl-zero-role`) is present with the same
label and content in both;
(6) the family-selection protocol is pre-registered and
$(S_0,S_1)$-measurable in both;
(7) the MC-audit padded intervals use $t_H$ (not $t$) in both.

The only remaining explicitly-open item in the manuscript — the audit-side
Monte Carlo certification step — is out of scope for this sync verification
and already acknowledged in both documents as the sole remaining theorem-level
closure obligation.
