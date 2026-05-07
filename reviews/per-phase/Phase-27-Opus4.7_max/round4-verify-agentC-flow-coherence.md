# Round 4 Agent C -- Flow and coherence review

**Document reviewed.** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (1149 lines, 20 pp. PDF).

**Reviewer role.** Fresh-reader pass focused exclusively on flow, coherence, framing consistency, and transition quality. No mathematical re-derivation. Issues labelled MAJOR / MINOR / COSMETIC per the task brief.

---

## Reader's Guide alignment

The Reader's Guide (lines 49-50) is a single dense paragraph. I compared it item-by-item against the section list and the actual content:

- "monotonicity properties of the kl-inverse function (Theorems 1--3)" -- matches Section 3 exactly.
- "PAC-Bayes-kl inequality (Theorem 4, cited)" -- matches Section 4.
- "analytic certificate envelope together with its numerical certified output for posterior-selection rules" -- matches the upgraded Section 5 framing (now covering both `B_ana` and `B_cert^num`).
- "polynomial-time certificate evaluation" -- matches Section 6.
- "Pinsker-based comparison inequality (Lemmas 6--7 and Theorem 8)" -- matches Section 7. Numbering is clean.
- "criterion 3 as a thresholded Kendall tau_a property (Definition)" -- matches Definition `def:criterion3` which now appears inside Section 8.
- "theorem-level predictive-tightness guarantee via an audit-certified Kendall tau lower bound (Theorem 9) together with a direct monotonicity lemma (Theorem 10)" -- matches Sections 8-9.
- "Master Theorem (Theorem 11)" -- matches Section 10.
- "explicit pre-registered witness family Lambda_Img^(5), together with its deterministic-restriction corollary Lambda_Img^(4) on the same audit event" -- matches Section 11.1 precisely, including the new "pre-registered" and "deterministic-restriction corollary" language.
- "Appendix A records the concrete witness manifest and the remaining audit-side closure dependency" -- matches the appendix title.

**Verdict.** The Reader's Guide is accurate, current, and correctly foreshadows the Lambda^(5) + Lambda^(4) two-family structure with the audit-side closure flagged. One gentle structural observation (COSMETIC, not a required fix): the guide is one long run-on sentence; a careful reader can parse it, but bullet form would reduce cognitive load. This is pure form, not correctness.

---

## Narrative flow (per-section assessment)

### Section 1 (Open Problem)

- The boxed open-problem statement, the "Prior work" sentence, the "Our answer is yes in the following precise conditional sense" pivot, and the three-ingredient enumeration all remain smooth.
- The new **Scope caveat** paragraph (line 78) lands at the right altitude. It is placed immediately after the ingredient list and before Section 2, so the reader enters Setup already knowing the package is Gibbs-with-sample-split rather than full-data deterministic. The caveat cross-references the Conclusion, which does correctly discuss the stronger program.
- Item 3 in the enumeration ("Scope of the present theorem package: sample splitting for Gibbs predictors...") slightly overlaps with the following Scope caveat paragraph. Both state that sample splitting is the setting. See MINOR-1.

### Section 2 (Setup and Notation)

- The new sentence declaring that certificate-side MC randomness is independent of T conditional on (S_0, S_1) (lines 84ff) integrates naturally: it follows the definition of T, motivates itself ("This convention discharges the U-independent-of-T hypothesis of Theorem kendall..."), and forward-references Section 10 where it is used.
- The forward reference is precisely the right strength: not a surprise at Theorem kendall, but not over-sold here either.
- "Certificate parameters" paragraph reads linearly; no issue.

### Section 3 (Monotonicity Properties)

- Theorem mono-p's Case 2 boundary treatment at p=0 reads as a compact continuity-plus-monotonicity combination (line 156). The text "At p = 0 the conclusion ... follows from continuity of p \mapsto kl(p||q) on [0,q) combined with this strict decrease: letting p \downarrow 0 in kl(p||q) >= kl(p'||q) for p \in (0, p')" is terse but correct. The previous separate-case framing has been subsumed into a single monotonicity argument.
- The strict-monotonicity branch (line 158) then handles p'=1 separately, which is appropriate. No flow break.

### Section 4 (PAC-Bayes-kl inequality)

- Cited theorem + short sourcing paragraph. No changes; no flow issue.

### Section 5 (Certificate Correctness)

- Theorem statement, Corollary, proof, and Remark `rem:numerical` form a clean block.
- The **Hoeffding-conditional-on-(S_0, S_1) + tower** fix in the proof (line 254) now reads: "$\Pr(E_{mc}^c \mid S_0) \le \delta_{mc}$ by Hoeffding conditional on $(S_0, S_1)$ --- since the $m$ draws $\theta_j$ are i.i.d. from $Q = \mathcal Q(S_0,S_1)$ given $(S_0,S_1)$ --- followed by the tower property to marginalize over $S_1$." This is a parenthetical inside a proof paragraph. It integrates smoothly; a fresh reader would read "since...given..." as the natural justification for Hoeffding here. No bolted-on feel.
- Remark `rem:numerical` gives a half-paragraph preview of how ranking statements (`thm:kendall`, `thm:monotonicity`) relate B_cert and B_cert^num. This is a forward reference done well.

### Section 6 (Polynomial-Time Computability)

- No changes touched this section. Flows fine.

### Section 7 (Comparison Theorem and Non-Vacuity)

- Strict Pinsker lemma (Lemma 7) now explicitly handles q=1 as a separate sentence (line 397) and the vacuous p=1 case: "For q=1 and p<1, kl(p||1) = +infty > 2(1-p)^2 directly. The case p=1 is vacuous because q \in [p,1] forces q=1." Clean.
- Theorem comparison's strict-inequality statement (line 436) now says "with strict first inequality for all n_1 >= 1 (by Lemma `lem:strict-pinsker`, since ... > 0 ..., hence epsilon_Ma > 0), and strict second inequality for n_1 >= 2 (by Lemma `lem:maurer`)." The split is precise and well-integrated.
- The bridging sentence in the equality analysis, "Pinsker's inequality is strict when $q^* > p$, which holds because $\varepsilon > 0$ and the unique solution of $\kl(p\|q^*)=\varepsilon$ on $[p,1)$ (established in the proof of Theorem mono-eps) is strictly above $p$" (line 451), replaces what used to feel hand-wavy with a crisp cross-reference. Reads fluidly.
- Remark `rem:empirical-non-vacuity` (line 439) now correctly frames the theorem-level carrier of non-vacuity (Lambda^(5), all five B_cert < 1) and clearly separates it from the larger plug-in sweep. This replaces the older conflated framing. No bolted-on feel.
- Step 3 (Non-Vacuity) in the Comparison Theorem proof echoes the remark -- see MINOR-2 on light repetition.

### Section 8 (Kendall tau Lower Bound)

- Theorem kendall is stated under the (U, V)-independence-from-T-conditional-on-(S_0, S_1) convention. This matches the Section 2 preparation exactly.
- The new "pessimize to discordant" wording (line 538) flows naturally from the preceding "Hence at least C pairs are concordant." sentence. It makes explicit what was previously a slightly terse worst-case step and reads like one natural paragraph, not an insert.
- Definition `def:criterion3` lists both thresholds (tau_0^(5) = 0.8 for Lambda^(5), tau_0^(4) = 1 for Lambda^(4)) up-front. This is a good flow move: when Section 11.1 later uses both thresholds, nothing is imported without precedent.

### Section 9 (Direct Monotonicity)

- Theorem monotonicity's proof now derives `\varepsilon_pb^cert(Q_\lambda) > 0` explicitly from `KL_ub >= 0` and `C(n_1, delta_pb) > 0` (line 594-595). The derivation is one short sentence and leads cleanly into the appeal to Theorem mono-p.
- The final "Adding eta_num(lambda) to the left and eta_num(lambda') to the right preserves the strict inequality because eta_num(lambda) <= eta_num(lambda')" (line 609) wraps the proof without any abruptness.

### Section 10 (Master Theorem)

- Theorem master's statement introduces the family setup `{(P_lambda, Q_lambda, KL_ub(lambda), B_cert(lambda), I_lambda)}` and `Delta = sum(delta_pb + delta_mc + delta_num) + alpha`. The proof constructs per-lambda events, intersects them, applies Theorem kendall on E_audit, and closes with a tower-plus-union-bound line. This is one of the smoothest sections in the document.
- The three criteria (I), (II), (III) map 1:1 onto the three criteria of the Open Problem. The "pre-registered finite family" reading is implicit here (the family Lambda = {lambda_1, ..., lambda_M} is fixed in the hypotheses), and the Section 11.1 family-selection protocol is what discharges that hypothesis in the witness. This is internally consistent; see MINOR-3 for a small forward-reference suggestion.
- Remark `rem:tighter` adds the familywise reallocation remark as a short follow-on. Flow is fine.

### Section 11 (Empirical Verification) / 11.1 (Five-configuration family)

Detailed assessment in the "Witness family introduction" section below. In summary: reads coherently.

### Section 12 (Conclusion)

- The conclusion now lists the four theorem ingredients (PAC-Bayes-kl, certified kl-inverse, polynomial-time, audit-based Kendall lower bound), then exhibits Lambda^(5) as the witness with the five B_cert values, then the audit-side closure condition, then the deterministic restriction to Lambda^(4), then the three target criteria, then the "stronger future program" paragraph that echoes the Scope caveat in Section 1.
- The "post-hoc observation without additional probability cost" phrasing for Lambda^(4) is the same phrase used in Section 11.1 and Appendix A. See "Claim scope consistency" below.

### Appendix A (Witness manifest)

- "not a separate pre-registered witness family but a post-hoc restriction on the Lambda^(5) audit event" (line 1052) is verbatim the same move as Section 11.1's "not a separate pre-registered witness" and the Conclusion's "post-hoc observation." Triple consistency is good (not over-qualified).
- The new **Stored Monte Carlo realizations** paragraph (line 1089) reads as "here is why a reader needs the repo-backed stored realizations if they want bit-exact B_cert reproduction, and here is the envelope if they can only use the hat L_T proxy." This motivates the "Repository-backed audit artifact" paragraph that follows, which now (line 1092-1093) cleanly states "The remaining theorem-level closure dependency is not the certificate theorem itself but the audit-side certification step." The sequencing is good.

---

## Claim scope consistency

I searched for `SOLVED`, `solved`, `pending`, `PENDING`, and found **zero hits** in the .tex file. The proof note correctly does not self-label as SOLVED in the body -- it uses "conditional sense" in the open-problem answer (Section 1, line 69) and "reduces to an explicit closure condition" / "once the audit-side condition is met" in the Conclusion. This is consistent with the project's SOLVED-in-principle-modulo-audit-closure stance recorded in the review phases, and it avoids the failure mode of self-advertising internal soundness as publication-readiness. Good.

### Criterion 3 framing (rank vs value)

- Section 1 Open Problem item 3: "strongly track true test risks (for example, high rank correlation), not merely be non-vacuous." -- rank-friendly.
- Section 8 Definition `def:criterion3`: `tau_a(B_cert, L_D) >= tau_0`. -- rank, explicit.
- Section 11.1 existential branch (line 926): "Here 'predictive tightness' is interpreted in the rank-correlation sense permitted by the open problem..." -- rank, explicit.
- Section 12 Conclusion: "certified predictive tightness" and `tau_a >= 0.8` / `tau_a|Lambda^(4) = 1`. -- rank, explicit.
- Legacy Remark `rem:rank-certification` uses rank language ("the formal certificate ranking ... remains highly aligned with the true-risk ordering"). -- rank, explicit.

Rank framing is **consistent throughout**. I did not find any passage that silently slips into a value-tightness reading. Remark `rem:formal-witness` mentions the absolute-magnitude B_cert - L_D gap but correctly labels that as the "absolute magnitude gap" (line 926), cleanly distinguished from the rank claim.

### Audit-side closure scoping in Section 1, Section 11.1, Section 12, Appendix A

- Section 1 line 70: "we reduce the remaining witness-side closure to an explicit audit-certification step on a finite ImageNet family."
- Section 11.1 line 901: "This gives the theorem-level criterion 3 conclusion for the explicit witness family Lambda^(5) in the exact-audit regime, and in the Monte Carlo regime whenever the certified padded unrounded intervals preserve the same C=9 pair count."
- Section 11.1 line 924: "...once the corresponding audit-side separation condition is discharged..."
- Section 12 Conclusion line 1017: "...reduces to an explicit closure condition: either the audit Gibbs risks are evaluated exactly, or the certified padded audit intervals computed from the unrounded stored audit outputs still separate the same nine unordered pairs."
- Appendix A line 1092-1093: "The remaining theorem-level closure dependency is not the certificate theorem itself but the audit-side certification step. In exact-loss form, the five-witness family yields C=9 and the four-witness subfamily yields C=6. In Monte Carlo form, theorem-level use requires the stored unrounded audit outputs together with certified audit Monte Carlo half-widths small enough that the same pairwise separations remain valid. This is the explicit and only remaining theorem-level closure obligation referenced throughout the manuscript."

These four locations **use the same scope** (audit-side separation step, either exact loss or padded-unrounded MC with preserved pair count). The "this is the explicit and only remaining theorem-level closure obligation" sentence in Appendix A plays a welcome consolidating role. I see no drift or silent expansion of scope.

### Theorem-package internal soundness vs publication-readiness

The phrase "theorem-level" (used 12 times in the document) consistently marks the internal-soundness claim. The audit-side step is the only gap between "theorem-level" and the full witness. This is coherent.

---

## Witness family introduction (Section 11.1 story)

I traced the story as a linear narrative, checking that each stage prepares the next:

(a) **Existential open problem --> choose family by pre-registered rule.**
Paragraph 1 (lines 748-764) states the open problem is existential and introduces Lambda^(5) as the displayed family. The **Family-selection protocol** paragraph (lines 766-767) then explains the pre-registered rule: (i) best plug-in per architecture family from the Lambda_80 sweep, (ii) add ResNet-18 as a legacy Classic-CNN depth comparison. The last sentence of this paragraph discharges the Theorem kendall measurability requirement: "{lambda_1, ..., lambda_5} and hence B_cert(lambda) are measurable with respect to (S_0, S_1, U) ... Theorem kendall's 'fixed finite family' clause is to be read conditional on (S_0, S_1, U), under which Lambda^(5) is deterministic." This sentence is both technically necessary and narratively smooth. (a) works.

(b) **Family satisfies formal non-vacuity (table).**
Paragraphs after the protocol describe prior/posterior construction, `KL(Q_lambda || P_lambda) = 0`, and then the explicit table with 5 B_cert values. The table is placed where the reader would expect it. (b) works.

(c) **KL=0 structural role acknowledged.**
Remark `rem:kl-zero-role` immediately follows the table (lines 810-817). It states:
- KL=0 for every lambda in Lambda^(5) because no fine-tuning.
- PAC-Bayes complexity slack reduces to the architecture-independent constant `C(n_1, delta_pb)/n_1`.
- Ranking preservation on Lambda^(5) is therefore a monotone consequence of a constant offset.
- The theorem-level witness satisfies Criterion 3 in the existential sense.
- A witness family with architecture-dependent KL/risk tradeoff is "a separate and stronger program, noted in the Conclusion."

This remark is a major clarification and is well-placed -- it acknowledges the structural fact without downplaying it. (c) works.

(d) **Audit intervals + alpha-split --> pair count --> tau_a lower bound.**
`Audit-set intervals` (exact-audit case with Hoeffding + Bonferroni, t = 0.01329), then `Monte Carlo audit Bonferroni split` (the new `alpha_H + sum delta_audit,mc,lambda <= alpha` split with padded intervals t_H + epsilon_audit,mc), then the displayed intervals `I_CXL = [0.1207, 0.1473]` etc., then C = 9 (ConvNeXt-Large / ViT-L/16 overlap), then `tau_a >= 2C/N - 1 = 0.8`. Finally, a careful disclaimer: "the final certification should therefore be based on the unrounded stored audit values and the resulting directly checked pairwise separations rather than on the rounded table alone." This is conservative and correct. (d) works.

(e) **Lambda^(4) as deterministic-restriction corollary.**
`Perfect-order deterministic-restriction corollary` (lines 903-921) is clear about three things simultaneously: (1) Lambda^(4) is a deterministic subset of Lambda^(5) on the same audit event; (2) it inherits the 1-alpha confidence at no additional probability cost; (3) it is "not a separate pre-registered witness family but a post-hoc corollary on the already-covered event." The rounded-vs-unrounded caveat is repeated here, consistent with (d). (e) works.

(f) **Probability accounting + polynomial time.**
`Probability accounting` (lines 928-935) computes the 0.70 simultaneous confidence from the displayed budgets. `Polynomial-time computation` (lines 937-938) points back to Theorem polytime and cites the <= 1347s empirical timing as implementation evidence only. (f) works.

**Overall verdict on Section 11.1.** The story is coherent and well-ordered. Each stage uses only material that has been prepared (either earlier in Section 11.1 or earlier in the document). See MINOR-4 below on one small friction point with the "Existential witness branch" paragraph inserted between (e) and (f).

---

## Mathematical-narrative consistency

### Master Theorem and the pre-registered-family framing

Theorem master hypothesizes `Lambda = {lambda_1, ..., lambda_M}` as a "fixed finite family with M >= 2". The theorem does not itself impose a pre-registration requirement -- it just requires that Lambda be fixed and that the hypotheses of Theorem kendall hold. The pre-registered-rule language lives in Section 11.1 as the specific mechanism that discharges the "fixed finite family" hypothesis for Lambda^(5). This is clean: Theorem master remains general, and the witness discharges the hypotheses. I see no inconsistency.

### Theorem kendall's "U independent of T given (S_0, S_1)" hypothesis

Theorem kendall (Section 8) requires (U, V)-independence-from-T-conditional-on-(S_0, S_1). This is discharged in two places:
- Section 2, line 84: "All certificate-side Monte Carlo randomness ... is generated independently of the audit sample T conditional on (S_0, S_1). This convention discharges the 'U independent of T conditional on (S_0, S_1)' hypothesis of Theorem kendall when applied in the Master Theorem."
- Section 11.1 Family-selection protocol, line 767: "the family indices {lambda_1, ..., lambda_5} and hence the certificates B_cert(lambda) are measurable with respect to (S_0, S_1, U) (absorbed into the auxiliary non-audit randomness U of Theorem kendall) and independent of the audit sample T".

These two are **complementary**: Section 2 covers the Monte Carlo randomness inside B_cert, Section 11.1 covers the family-selection measurability. Together they cover everything the U-independence hypothesis asks for. The discharge is complete and the cross-references are legible.

### Pretraining-disjointness convention

Section 11.1, line 780: "it may be regarded as the measurable map S_0 \mapsto P_\lambda that simply ignores S_0, provided the pretraining data used to produce the reference weights w_\lambda^ref is disjoint from (S_0, S_1, T). In our experiments, (S_0, S_1, T) is the seed-123 partition of the ImageNet-1K validation split (20,000/15,000/15,000 of the 50,000 images), while every w_\lambda^ref is pretrained on the disjoint ImageNet-1K training split (~1.28M images), so this convention holds."

This is introduced **only in Section 11.1**, where it is needed. It is not referenced in Section 2 (Setup) or the Master Theorem, which is arguably correct: the convention is a property of the specific witness, not a global hypothesis of the theorem chain. Appendix A (Concrete protocol, line 1054ff) restates the split sizes with the same seed-123 partition, so the convention implicitly persists. I think this placement is right -- no need to force it into Section 2. See MINOR-5 for one small light-touch suggestion.

---

## Transitions

### Section 1 Open Problem --> Section 2 Setup

The Scope caveat paragraph ends with "this is separate from the theorem chain established here and is discussed only briefly in the Conclusion." Then Section 2 begins "Let cX be an input space...". The transition is neutral. **Smooth.** The caveat does not bleed into Setup; Setup opens on a clean notation note.

### Section 7 Comparison Theorem --> Section 8 Kendall tau

Section 7 closes with the proof of Theorem comparison (which ends with the comparison chain and the explicit plug-in non-vacuity cross-reference to Lambda^(5)). Section 8 then opens with Theorem kendall. The pivot from "inequality chain between certificate variants" to "Kendall tau lower bound on a finite family" is not obvious on its face -- they are adjacent subjects in the PAC-Bayes literature, but Section 8 does not contain a one-sentence bridge explaining "now we step from per-configuration certification to family-level rank certification." This is MINOR-6.

### Section 10 Master Theorem --> Section 11 Empirical

Section 10 ends with Remark `rem:tighter`, then Section 11 opens with "This section separates theorem-level claims from supplementary plug-in experiments." The one-sentence transition is adequate. The reader understands that Section 11 is going to discharge the abstract hypotheses of Section 10 with concrete numbers. **Smooth enough.**

### Section 11 --> Section 12 Conclusion --> Appendix A

Section 11 ends with the `Interpretation` paragraph summarizing the audit-side closure story. Section 12 then restates the theorem ingredients and the witness. Appendix A then details the manifest. Each transition is clean, with mild repetition (see MINOR-7 on the repetition). The overall narrative arc from Section 11 --> 12 --> Appendix A is coherent.

---

## Rank-vs-value framing

The added rank-vs-m-convergence sentence in Section 11.1 "Existential witness branch" (line 926): *"Here 'predictive tightness' is interpreted in the rank-correlation sense permitted by the open problem ('for example, high rank correlation'); the absolute magnitude gap B_cert - L_D is dominated by epsilon_mc at m=10 and tightens toward the plug-in value as m -> infty, as documented in Remark `rem:formal-witness`."*

**Assessment.** This sentence does two jobs in one: (1) confirms rank-correlation framing is the intended reading for Criterion 3, (2) acknowledges the absolute-magnitude gap at small m and forward-references the convergence discussion. Both jobs are needed.

**Integration.** It sits inside a 2-sentence "Existential witness branch" paragraph, which is itself sandwiched between "Perfect-order deterministic-restriction corollary" and "Probability accounting". The first sentence of the paragraph says "Because the open problem is existential, Lambda^(5) serves as the theorem-level witness..." and the second sentence is the rank-vs-value one. The two sentences do different things: the first re-frames Lambda^(5) as the existential witness, the second disambiguates rank from value.

**Does it sit awkwardly?** Only mildly. The paragraph is short (2 sentences, both doing distinct jobs) and the rank-vs-value sentence is a natural extension of the existential-witness idea. It does not feel bolted-on.

**Does it repeat `rem:formal-witness` unnecessarily?** Remark `rem:formal-witness` gives the full m=10/100/1000 convergence table and explains why the formal certificate is looser than the plug-in value when m=10. The Section 11.1 sentence only says "dominated by epsilon_mc at m=10 and tightens toward the plug-in value as m -> infty, as documented in Remark `rem:formal-witness`." This is a one-sentence forward reference, not a duplication of the remark's numerical content. **Not unnecessary repetition.** The two passages complement each other.

---

## Scope caveat placement

The Scope caveat in Section 1 (line 78) is placed immediately after the three-ingredient enumeration, before Section 2. At that altitude, the reader has just learned:
- The answer is yes "in a precise conditional sense."
- The package uses PAC-Bayes-kl for measurable posterior kernels, kl-inverse certificate computation, and sample-split Gibbs predictors with an independent audit set.
- Validity is universal, polynomial-time requires sampling/KL upper-bounding assumptions.

The Scope caveat then says: "The present package resolves the three criteria within the sample-split Gibbs-predictor setting. A stronger program would replace the sample-split with a full-data PAC-Bayes regime and add an explicit transfer theorem from Gibbs risk to the corresponding deterministic predictor; this is separate from the theorem chain established here and is discussed only briefly in the Conclusion."

**Assessment.** This is the right altitude: not buried in the Conclusion, not overclaimed in the abstract. A reader who stops reading at Section 1 still walks away knowing the package is Gibbs-sample-split rather than full-data deterministic. The cross-reference to the Conclusion ("discussed only briefly in the Conclusion") is accurate -- the Conclusion does have exactly that paragraph (lines 1037-1038). No over-qualification; no under-disclosure.

One small observation: item 3 of the three-ingredient list ("Scope of the present theorem package: sample splitting for Gibbs predictors together with an independent audit set for predictive-tightness certification") is close in content to the Scope caveat. They are not duplicates -- item 3 is a positive scope statement, the caveat is a negative scope statement (what is *not* addressed). The distinction is real, but the adjacency may read as light redundancy. See MINOR-1.

---

## Issues

### MINOR-1: Light redundancy between Section 1 item 3 and Scope caveat

**Location:** Section 1, lines 74 (item 3 of ingredient list) and 78 (Scope caveat).

**Description:** Item 3 "Scope of the present theorem package: sample splitting for Gibbs predictors together with an independent audit set for predictive-tightness certification" and the Scope caveat "The present package resolves the three criteria within the sample-split Gibbs-predictor setting" say essentially the same positive thing, about four lines apart.

**Severity:** MINOR -- no correctness issue, slight redundancy only.

**Suggestion:** Consider either (a) dropping "sample splitting for Gibbs predictors" from item 3 and leaving only the audit-set half, or (b) absorbing item 3's scope language into the caveat paragraph and letting the enumeration focus purely on the technical ingredients (PAC-Bayes-kl, kl-inverse bisection). Either preserves the negative-scope half of the caveat, which is the important one.

---

### MINOR-2: Light duplication between Remark `rem:empirical-non-vacuity` and Theorem comparison Step 3

**Location:** Section 7, Remark `rem:empirical-non-vacuity` (lines 439-441) and the Step 3 paragraph in the Theorem comparison proof (line 482).

**Description:** Both passages make the same observation: the comparison chain is purely analytic, non-vacuity requires a concrete witness, Lambda^(5) is that witness, and the 80-configuration sweep is supplementary with tightest plug-in B = 0.147.

**Severity:** MINOR -- no incorrectness; both placements are defensible (remark as summary, proof step as closure). The duplication is minor and could even be viewed as helpful signposting.

**Suggestion:** Optionally trim Step 3 to a single sentence: "The comparison chain is purely analytic; non-vacuity is carried by the explicit witness family in Section `sec:empirical` (see Remark `rem:empirical-non-vacuity`)." This keeps the proof tight and lets the remark be the primary place the Lambda^(5) values are cited in Section 7.

---

### MINOR-3: Master Theorem could briefly flag the pre-registered-family hypothesis discharge

**Location:** Theorem master (Section 10, line 615ff), specifically the `Lambda = {lambda_1, ..., lambda_M}` hypothesis.

**Description:** Theorem master requires Lambda to be "a fixed finite family with M >= 2." The mechanism by which Lambda^(5) satisfies this in Section 11.1 is the pre-registered family-selection protocol (with measurability w.r.t. (S_0, S_1, U) only). A fresh reader arriving at Theorem master might wonder: "fixed how? by who? before or after data?" The Section 11.1 protocol answers this cleanly, but a single-sentence forward reference inside Theorem master's hypothesis list would make the round-trip smoother.

**Severity:** MINOR -- not an error; the theorem is correct as stated, and the witness section discharges the hypothesis. Suggestion is purely for reader-experience improvement.

**Suggestion:** Add one sentence inside or right after the Theorem master statement, e.g.: "The family Lambda must be fixed in a manner that is measurable with respect to (S_0, S_1) and all certificate-side randomness -- see Section `sec:empirical` for the pre-registered selection rule used in the displayed witness." Optional.

---

### MINOR-4: "Existential witness branch" paragraph placement inside Section 11.1

**Location:** Section 11.1, lines 923-926 (`Existential witness branch` paragraph), sandwiched between `Perfect-order deterministic-restriction corollary` (lines 903-921) and `Probability accounting` (lines 928-935).

**Description:** The narrative order runs: intervals + C=9 --> tau_a >= 0.8 --> deterministic-restriction corollary --> **existential witness branch** --> probability accounting --> polynomial time. The "Existential witness branch" paragraph reasserts that Lambda^(5) is the existential witness and interprets predictive tightness in the rank-correlation sense. This is all correct content, but its placement **between** the deterministic-restriction corollary and the probability accounting interrupts what is otherwise a linear flow (intervals --> restriction --> probability --> polynomial time).

**Severity:** MINOR -- no correctness issue; mild flow friction.

**Suggestion:** Consider one of:
- Move the "Existential witness branch" paragraph to earlier in Section 11.1, e.g., immediately after the family-selection protocol paragraph (line 767), where the existential-sense framing would naturally accompany the choice of displayed family.
- Or keep the current placement and rename the paragraph heading to "Rank-correlation reading of Criterion 3" -- this would advertise the paragraph's primary purpose (rank-vs-value disambiguation) rather than re-advertising the existential framing that was already established at Section 1 line 70 and again at Section 11.1 line 748.

Either change improves local flow. The current version is readable; the suggestion is an optimization, not a required fix.

---

### MINOR-5: Pretraining-disjointness convention could get a brief nod in Appendix A

**Location:** Appendix A `Concrete protocol` paragraph (lines 1054-1062).

**Description:** Appendix A restates the split sizes (|S_0|=20,000, |S_1|=15,000, |T|=15,000) and the prior/posterior pair, but does not restate the pretraining-disjointness convention (ImageNet-1K training split disjoint from the seed-123 partition of the validation split) that lives only in Section 11.1. For a reader who reads Appendix A as a standalone reference card, this convention is load-bearing but not visible.

**Severity:** MINOR -- a thoughtful reader will navigate back to Section 11.1. But Appendix A bills itself as the witness manifest and is thin on this point.

**Suggestion:** Add one sentence to Appendix A `Concrete protocol`, e.g., "The pretraining data used to produce the reference weights w_lambda^ref is the ImageNet-1K training split (~1.28M images), disjoint from the seed-123 partition of the validation split used for (S_0, S_1, T); see Section `sec:empirical` for the full statement of this convention." Optional; purely for manifest self-containedness.

---

### MINOR-6: Missing one-sentence bridge between Section 7 (Comparison Theorem) and Section 8 (Kendall tau)

**Location:** End of Section 7 / start of Section 8, around line 486.

**Description:** Section 7 proves the comparison chain for a single posterior Q. Section 8 then pivots to a finite family Lambda and a Kendall tau lower bound. The transition is abrupt: the reader just finished digesting `B_kl^Ma <= B_sqrt^Ma <= B_sqrt^Mc` and is immediately dropped into Theorem kendall's family-level statement.

**Severity:** MINOR -- the Reader's Guide does foreshadow that Section 8 formalizes Criterion 3, so an attentive reader is not surprised. But the section-level prose could use one bridging sentence.

**Suggestion:** Add a one-sentence preamble to Section 8, e.g.: "The comparison theorem above certifies non-vacuity for a single posterior. We now upgrade from per-configuration non-vacuity to family-level rank certification, which is what Criterion 3 asks for: an audit-certified lower bound on the Kendall tau_a between certificate values and true risks over a finite family Lambda." This three-clause sentence would smooth the pivot.

---

### MINOR-7: Mild repetition of the Lambda^(5) witness summary across Sections 11.1, 12, and Appendix A

**Location:** Sections 11.1 (lines 749-764, 787-801), 12 (lines 998-1015), Appendix A (lines 1044-1046).

**Description:** The five-configuration witness family list + B_cert table appears in Section 11.1, is restated in the Conclusion with the same five numbers, and is restated again in Appendix A (without the table but with the family list). This is a deliberate design choice -- the Conclusion is meant to be standalone, the appendix is a manifest -- but it does create mild repetition.

**Severity:** MINOR -- repetition here is mostly functional (standalone-ness of each document segment). Only flag because the task brief asks for "over-qualified / repetitive" instances.

**Suggestion:** None strictly required. If trimming for concision, the Appendix A repetition is the most trimmable (a cross-reference could suffice). But keeping all three is defensible and none of the repetitions contradict each other.

---

### COSMETIC: Reader's Guide is one very long sentence

**Location:** Line 50, "Reader's Guide" paragraph.

**Description:** Single ~420-word run-on sentence with a long chain of `and`, `We then`, and theorem references. Content is accurate (see Reader's Guide alignment section above); readability would benefit from 3-4 short sentences.

**Severity:** COSMETIC -- no correctness or coherence issue; pure form.

**Suggestion:** Break into: (i) one sentence on the monotonicity foundation, (ii) one on the certificate envelope + polynomial time + comparison chain, (iii) one on Criterion 3 + Kendall tau + direct monotonicity, (iv) one on the Master Theorem + Section 11.1 witness + Appendix A. Optional; no urgency.

---

## Overall verdict

The proof note reads as a coherent, publication-shape document. The 14 action items from the three review rounds have been integrated cleanly into the surrounding prose: none of the edited paragraphs feel like inserts. The two most load-bearing new pieces -- the Section 2 declaration that certificate-side Monte Carlo randomness is independent of the audit sample T, and the Section 11.1 family-selection protocol -- both discharge hypotheses of Theorem kendall, and both are referenced where they are used.

The Reader's Guide accurately roadmaps the document. Claim scope is consistent: the document does not self-label as SOLVED, Criterion 3 is framed as rank (Kendall tau_a) throughout, and the audit-side closure step is described identically in Section 1, Section 11.1, Section 12, and Appendix A. The Lambda^(5) + Lambda^(4) two-family story works: Lambda^(5) is the pre-registered theorem-level witness with `tau_a >= 0.8`, and Lambda^(4) is a deterministic post-hoc restriction with `tau_a = 1` on the same audit event at no additional probability cost. The narrative is clear that the 80-configuration sweep is supplementary plug-in evidence and not part of the theorem-level claim.

**No MAJOR issues identified.** Seven MINOR suggestions and one COSMETIC suggestion, all optional and all improvements to flow rather than fixes to broken prose. The three most worthwhile to consider are MINOR-4 (relocating or retitling the "Existential witness branch" paragraph to reduce the interruption between the deterministic-restriction corollary and probability accounting), MINOR-6 (adding a one-sentence bridge from Section 7 to Section 8), and MINOR-3 (a one-sentence forward reference inside Theorem master about the pre-registered family-selection discharge in Section 11.1). Each would take about a line of text.

**Publication-readiness on flow:** yes, subject to the standing audit-side closure obligation (which is out of scope for this flow review). The document tells one story, from the open problem to the concrete witness, without contradictions, undischarged forward references, or claim-scope drift.

---

## Two-paragraph executive summary

**Is the document publication-ready in flow?** Yes. The 14 action items across the three review rounds have been integrated smoothly. The Reader's Guide accurately roadmaps the document. Claim scope is consistent: Criterion 3 is framed as rank (Kendall `tau_a`) throughout; the audit-side closure step is described identically in Section 1, Section 11.1, Section 12, and Appendix A; and the document avoids self-labelling as SOLVED, correctly distinguishing internal theorem-package soundness from the standing audit-side obligation. The two most load-bearing new pieces -- the Section 2 declaration of certificate-side MC independence from `T`, and the Section 11.1 pre-registered family-selection protocol -- both discharge specific hypotheses of Theorem kendall, and both are referenced at the points of use. The Lambda^(5) witness + Lambda^(4) deterministic-restriction corollary story is internally consistent and the rank-vs-value disambiguation (`B_cert - L_D` gap dominated by `epsilon_mc` at `m=10`, tightening as `m -> infty`) is handled once in Remark `rem:formal-witness` and cross-referenced from Section 11.1 without duplicating the numerical content.

**Any awkward transitions or outstanding issues?** No MAJOR issues. Seven MINOR flow suggestions and one COSMETIC suggestion, all optional: the most impactful three are (1) the "Existential witness branch" paragraph in Section 11.1 interrupts the linear flow between the deterministic-restriction corollary and probability accounting and could be relocated or retitled; (2) the pivot from Section 7 (Comparison Theorem, per-configuration) to Section 8 (Kendall tau, family-level) is abrupt and would benefit from a one-sentence bridge; (3) Theorem master could briefly forward-reference the Section 11.1 pre-registered selection rule as the mechanism that discharges its "fixed finite family" hypothesis. None of these block publication; all are reader-experience optimizations measured in single lines of text. Overall verdict: **the document is flow-coherent and ready for publication conditional on the standing audit-side closure step.**
