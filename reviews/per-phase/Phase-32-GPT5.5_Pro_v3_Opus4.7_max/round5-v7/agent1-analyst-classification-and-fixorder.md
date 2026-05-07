# Phase 32 round 5 — Analyst classification of GPT 5.5 Pro v7 review

**Date:** 2026-04-25
**Reviewer:** GPT 5.5 Pro v7 (fifth pass, post-commit `529c22f` / r4 closure of v6)
**Reviewer bottom line:** *"close to coherent under the paper's explicit idealizations"*; central theorem chain works; "remaining objections are polishing, statement hygiene, and artifact consistency rather than fatal flaws."
**Files in scope:** `solveall-proof-post.tex` (post(12), 30pp), `proof/tight-pac-bayes-paper.tex` (44pp), `simulation/figures/sisyphus_route_a_final_audit_v2.json`.

---

## v7 explicit retractions vs r4 closure

v7 explicitly **endorses** the following r4 fixes (these now read as solved):

| r4 issue | r4 fix | v7 status |
|---|---|---|
| Cor 16 random-Λ in proof tail | D_mc deterministic dominator | **endorsed** ("largely fixed") |
| E_cert,pool overload | E_pb,pool factored separately | **endorsed** ("That fixes the earlier overloading problem") |
| B_cert measurability | σ-field split on line 910 | **endorsed** ("That is the right formulation") |
| Λ_80 finite-precision | continuous Gaussian + DPI | **endorsed** ("much better"; "resolves the earlier mismatch") |
| Cert/audit IEEE-754 | rational counting K/(nm) | **endorsed** ("That removes the false IEEE-754 claim") |
| SHA-256-as-PRF | reproducibility framing | **endorsed** ("That is the right distinction") |
| 70%/95% arithmetic | unchanged | **endorsed** ("matches the table"; "matches the displayed rounded values") |
| Audit bottleneck | 0.85e-3 margin | **endorsed** ("matches the manuscript's claim") |

Net: 8 of v6's items now retracted by v7; r4 closure landed cleanly.

---

## Classification table for v7's 7 remaining issues

| # | Issue (one-line) | Class | Self-introduced? | Action |
|---|---|---|---|---|
| 1 | Cor 16 **statement** uses `(S_0,S_1,U)` not `(S_0,S_1,U_{plug-in})`; ambiguous because `U` includes `U_{cert}` | **GENUINE** (statement-level cleanup; reviewer himself flags it as "mostly statement-level") | YES — pre-r3 phrasing the r3 + r4 polish failed to update | Replace "$U$" → "$U_{\mathrm{plug-in}}$" in Cor 16 statement (both .tex) and in `\begin{remark}{No post-hoc audit-based family selection}` |
| 2 | Cor 16 statement does not explicitly carry the audit-event hypothesis (uniformly over selection σ-field) | **GENUINE** (statement hygiene; proof body already does this at post.tex line 831–833 / paper.tex 525) | partly — Master-Theorem hypothesis is there but Cor 16 inherits implicitly | Add one sentence to Cor 16 statement: "Assume that, conditional on the selected family and on $(S_0,S_1,U_{\mathrm{plug-in}},U_{\mathrm{cert}})$, the audit event $E_{\mathrm{audit}}$ of Theorem~\ref{thm:master} satisfies $\Pr(E_{\mathrm{audit}}\mid \cdot)\ge 1-\alpha$ uniformly over realizations of the selection $\sigma$-field." |
| 3 | Line 845 says `\delta_{num,\lambda}\equiv 10^{-10}`; should be `\delta_{num,\lambda}\equiv 0, \eta_{num,\lambda}\equiv 10^{-10}`, hence `D_{mc}=5(0.025)=0.125` | **GENUINE** (notation conflation; Setup §2 already says `\delta_{num}=0`) | YES — r3 wording (we even repeated it in r4); reviewer's "this does not materially affect the probability accounting, since the current erroneous addition is only 5×10^{-10}, but it is conceptually wrong" | Replace at post.tex line 845 and paper.tex line 529: `$\delta_{mc,\lambda}\equiv 0.025$, and $\delta_{num,\lambda}\equiv 10^{-10}$, so $D_{\mathrm{mc}}=5(0.025+10^{-10})\approx 0.125$ is admissible.` → `$\delta_{mc,\lambda}\equiv 0.025$, $\delta_{num,\lambda}\equiv 0$, and $\eta_{num,\lambda}\equiv 10^{-10}$, so $D_{\mathrm{mc}}=5(0.025)=0.125$ is admissible (the deterministic numerical bracket envelope $\eta_{num,\lambda}$ enters $B_{\mathrm{env}}$, not the failure budget).` |
| 4 | Artifact JSON labels: `Maurer-Pontil` strings and missing `salt`/`plugin`/`U_cert`/`U_audit` fields | **FALSE POSITIVE (4th confirmation)** for Maurer-Pontil + **GENUINE artifact-vs-text consistency** for missing salt/stream fields | n/a for FP; YES for stream-fields (we know r4 already downscoped the appendix language but the JSON does not carry the per-stream salt fields — the appendix Reproducibility paragraph still mentions "salt structure" while the JSON doesn't have a `salt` key) | (4a, FP): document via `grep -c "maurer\|Maurer\|pontil\|Pontil" → 0`; reviewer is reading the v3-state stale upload again. (4b, GENUINE): two equally good options — **(option A, recommended)** add a small JSON sidecar `sisyphus_route_a_final_audit_v2_streams.json` containing `{master_seed: 123, plug_in_salt: <bytes>, cert_salt: <bytes>, audit_salt: <bytes>, derivation: "SHA-256(b_0 \|\| salt)"}` derived from the existing per-shard audit seeds; **(option B, lower-disruption)** do not regenerate JSON, instead retitle the appendix paragraph "Reproducibility envelope (master-seed only)" and remove the per-stream-salt language entirely, so .tex no longer claims fields the JSON doesn't carry. We recommend option B for r5: the math doesn't depend on it (per Issue 5 reframing), and option A risks regenerating a 6+MB artifact for a non-mathematical fix |
| 5 | Selection rule not fully reproducible from proof text alone (architecture-family map and plug-in values) | **POLISH** (partially false positive: post.tex line 910 already lists `ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for Swin, EfficientNet-B0 for Classic CNN`, and JSON has 5 `"family"` fields with `Modern CNN/Vision Transformer/Swin/Classic CNN` values — full inspection trail is recoverable; reviewer asks for the *plug-in values* in the proof itself) | partly — r3 wording said "by inspection" without displaying values | **(option A, recommended)** add a one-row footnote to the Family-selection protocol paragraph: "The realized plug-in $B_{\kl}^{\mathrm{Ma}}$ values that drive step (i) are recorded in Table~\ref{tab:imagenet} (Phase 22 Λ★ supplementary table)" + cross-reference to JSON `family` field; **(option B)** add a 4-line `tabular` listing the per-family argmin plug-in values inside Section 11 (post.tex around line 910). Recommend option A: doesn't grow the post.tex; option B grows post.tex by ~6 lines |
| 6 | Line 954: "trained exclusively on the disjoint ImageNet-1K training split, no validation-set leakage, no distillation" reads as an internal claim rather than as Assumption 21 | **POLISH** (cosmetic/framing; Assumption 21 at line 677–678 already does this correctly with the idealization, and post.tex line 954 cites Assumption 21 implicitly through "PAC-Bayes prior independence convention"; v7 wants explicit reference) | partly — pre-r3 wording survives; r4 didn't touch this paragraph | Two-sentence rewrite of post.tex line 954 / paper.tex line 1484: `Pretrained reference weights $w_\lambda^{\mathrm{ref}}$ are publicly distributed checkpoints, **treated under Assumption~\ref{ass:prior-independence} as measurable with respect to a $\sigma$-field independent of $(S_0,S_1,T)$.**` (replace "trained exclusively..." factual claim with assumption-level language; keep the factual provenance description in the Reproducibility appendix as supporting commentary, not as the proof's measurability premise) |
| 7 | Overfull boxes near lines 895/1151/1266; harmless `hyperref` warnings for "Kendall $\tau$ Lower Bound" | **POLISH** | partly — r1 polish round identified some of these; later edits introduced new ones | (7a) Add `\sloppy` or break the long `\Lambda_{80}` displays at lines 895/1151/1266 (mathematical content unchanged). (7b) Add `\texorpdfstring{$\tau$}{tau}` to the Kendall section title to silence the bookmark warning. **DEFER if r5 has time pressure** — v7 explicitly says "These are not mathematical problems" |

---

## Priority-ordered fix sequence

**Wave 1 — Mathematical / statement-level (must precede 4–7)**

1. **Issue 1** — `(S_0,S_1,U)` → `(S_0,S_1,U_{\mathrm{plug-in}})` at:
   - `solveall-proof-post.tex` line 802 (Cor 16 statement, single occurrence)
   - `solveall-proof-post.tex` line 850 (Remark `rem:no-posthoc`, single occurrence)
   - `proof/tight-pac-bayes-paper.tex` line 508 (Cor 16 statement)
   - `proof/tight-pac-bayes-paper.tex` line 534 (Remark `rem:no-posthoc`)
   - **4 LaTeX edits**, mechanical, zero numerical change.

2. **Issue 2** — Add one-sentence audit-hypothesis carry-over to Cor 16 statement at:
   - `solveall-proof-post.tex` ~line 802–810 (after the "selected by a rule measurable" sentence, before "Then the conclusions of Theorem~\ref{thm:master}")
   - `proof/tight-pac-bayes-paper.tex` ~line 508–516 (same location)
   - **2 LaTeX edits**, single sentence each, zero numerical change.

3. **Issue 3** — `\delta_{num,\lambda}\equiv 10^{-10}` → `\delta_{num,\lambda}\equiv 0`, `\eta_{num,\lambda}\equiv 10^{-10}`, `D_{mc}=5(0.025)=0.125` at:
   - `solveall-proof-post.tex` line 845
   - `proof/tight-pac-bayes-paper.tex` line 529
   - **2 LaTeX edits**, zero numerical change at the certificate level (the displayed witness endpoints {0.622, 0.632, 0.675, 0.711, 0.778} and {0.770, 0.780, 0.822, 0.857, 0.922} are computed using `\eta_{num,\lambda}` already, not `\delta_{num,\lambda}`; the budget arithmetic D_mc value 0.125 is unchanged because we are removing `5×10^{-10}` which was below display precision).

**Wave 2 — Artifact / appendix consistency**

4. **Issue 4b** — appendix Reproducibility paragraph downscope (combined with Issue 6 below into a single appendix rewrite) at:
   - `solveall-proof-post.tex` line 1331 (witness manifest paragraph; check exact label `app:witness-manifest`)
   - `proof/tight-pac-bayes-paper.tex` line 1484 (witness manifest paragraph)
   - **2 LaTeX edits**, remove "salt structure" / "domain-separation salt" phrases that the JSON does not literally implement; retain "ideal i.i.d. random variables modeled as random base seed" framing from r4 (line 940 / 644).

   **Issue 4a (FP):** document the `grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_final_audit_v2.json → 0` as 4th-time confirmation in the response document; do not edit JSON; do not edit .tex.

**Wave 3 — Polish (cosmetic, defensible)**

5. **Issue 5** — option A (add one cross-reference sentence) at post.tex line 911 / paper.tex line 614 in the Family-selection protocol paragraph: "(per-family argmin plug-in $B_{\kl}^{\mathrm{Ma}}$ values are listed in Table~\ref{tab:imagenet} Phase 22 column and recorded in the run artifact's `family` JSON field)". **2 LaTeX edits**.

6. **Issue 6** — Assumption-21 framing rewrite at:
   - `solveall-proof-post.tex` line 954 (and possibly line 1348 if the same wording recurs)
   - `proof/tight-pac-bayes-paper.tex` line 1484
   - **2 LaTeX edits** (already partially aligned; the change is to lead with "under Assumption 21" rather than with the factual "trained exclusively..." claim).

7. **Issue 7** — overfull-box `\sloppy` + `\texorpdfstring` polish at lines 895/1151/1266 + Kendall section title; **6 LaTeX edits, optional / DEFER**.

---

## Total edit budget

- **Wave 1 (mathematical):** 4 + 2 + 2 = **8 LaTeX edits** (3 issues × 2 files; one extra for the no-posthoc remark in post.tex). Mandatory.
- **Wave 2 (artifact):** **2 LaTeX edits** (1 paragraph × 2 files). Mandatory.
- **Wave 3 (polish):** 2 + 2 + 6 = **10 LaTeX edits**. Recommended for issues 5, 6; defer issue 7.
- **Grand total if all fixed:** **20 LaTeX edits across 2 files**.
- **Grand total if Issue 7 deferred:** **14 LaTeX edits**.
- **Numerical changes:** **0** (witness endpoints, τ_a ≥ 0.8, C=9, audit margin 8.49×10⁻⁴, ε_mc, D_mc, all unchanged).

---

## Self-introduced rate

**4 of 7 issues are unambiguously self-introduced by our own polish (r3 or earlier polish that r3/r4 failed to update):**
- Issue 1: r3 polish replaced narrow-tail `(S_0,S_1,U_{\mathrm{plug-in}})` with the broader `(S_0,S_1,U)` in the Cor 16 statement when consolidating with the Master Theorem's `U` notation; the proof body got it right at line 841 but the corollary statement and the no-posthoc remark didn't.
- Issue 3: r3 polish wrote `\delta_{num}=10^{-10}` confusing the failure-probability `\delta_{num}` with the analytic envelope tolerance `\eta_{num}`; the Setup §2 paragraph at post.tex line 139 / paper.tex line 188 already correctly said `\delta_{num}=0` for deterministic certified bisection.
- Issue 4b (artifact): r3 + r4 appendix polish committed to "per-stream salt structure" language despite the actual JSON only logging master seed + per-shard audit seeds; r4 downscoped this to "ideal random variables" but left residual "salt" phrasing.
- Issue 6: r3/r4 left line 954 in the pre-Assumption-21 factual-claim style instead of Assumption-21-citing style.

**Partly self-introduced (cosmetic):**
- Issue 5: r3 wrote "by inspection" without displaying the inspection values; v7 wants the inspection trail explicit. The trail is recoverable from the artifact, but the proof text is briefer than ideal.
- Issue 7: overfull boxes near long `\Lambda_{80}` displays are a typesetting consequence of expanding the architecture set in Phase 28+; pre-existing.

**Genuine but not self-introduced:**
- Issue 2: Cor 16 implicitly inherited the audit hypothesis from the Master Theorem; making the inheritance explicit is a hygiene fix that v7 is the first reviewer to ask for.

**Self-introduced rate this round: 4/7 ≈ 57% (genuine defects)** + 1/7 partial (Issue 5) ≈ **5/7 ≈ 71% if including partials**. **The polish-drift pattern from r2-r4 (where 4-of-6 v6 defects were r3-self-introduced) continues: r4 introduced 4-of-7 fresh issues by failing to update the Cor 16 statement / Remark `rem:no-posthoc` / line 845 / line 954 wording when refactoring the proof body and family-selection paragraph.** The remediation pattern is now well-rehearsed: stricter post-edit consistency check across all occurrences of `(S_0,S_1,U)` / `\delta_{num}` / "trained exclusively" / "salt" before commit.

---

## Predicted v8 retraction-rate

**Calibration trajectory:**

| Round | Genuine defects flagged | Retracted next round | Retraction % |
|---|---|---|---|
| v3→v4 | 12 | 6 | 50% |
| v4→v5 | 7+1+2 | 7 | 70% |
| v5→v6 | 7+1 | 5 (explicit) | 60% |
| v6→v7 | 6 (after r4 fixes) | 8 (explicit) | 80%+ |

**v7→v8 prediction after r5 fixes:**

- Issues 1, 2, 3, 6 — r5 textual remedies are exactly what v7 asked for verbatim. **Retraction probability ≥ 90% each.**
- Issue 4b — appendix downscope to remove "salt" language is exactly v7's fallback path ("the JSON should be regenerated **or renamed fields should be added**"). **Retraction probability ≥ 80%.**
- Issue 4a (Maurer-Pontil FP) — 5th confirmation; reviewer is consistently reading stale upload. **Retraction probability ≥ 60%** (v7 will likely retract once the response document points to the fresh artifact; failure mode is reviewer reads stale upload again).
- Issue 5 — option A cross-reference satisfies "self-contained audit trail" if reviewer accepts cross-reference. **Retraction probability ≥ 70%** (mild risk that v8 wants the values inline, not by cross-reference).
- Issue 7 — if deferred, will not retract; if applied, mechanical retraction. **Retraction probability ≥ 95% if applied; 0% if deferred (but won't be flagged again as "fatal").**

**Aggregate v7→v8 retraction-rate point estimate: 80%** (matching v6→v7 trajectory; the polish-drift defects we self-introduced have textbook fixes).

**v8 endorsement probability of the narrow scoped claim** (post-r5):
- Lower bound: **88%** (if reviewer reads stale JSON again; remaining residual on Issues 4a/5 only)
- Upper bound: **95%** (if reviewer reads the response carefully; central claim is now exactly what v7 enumerated as "the precise theorem-level claim it now mostly states")
- **Point estimate: 92%.**

This is the strongest-trajectory closure path of the project. v7's bottom-line list of 6 remaining items maps 1-1 onto our r5 edit list, and v7 has stopped flagging conceptual defects in the central PAC-Bayes/audit chain.

---

## Recommendations to lead

1. **Do not regenerate the JSON.** Reviewer's option B (rename / clarify .tex) is strictly cheaper, mathematically equivalent, and avoids 6+MB artifact churn. r5 should follow the appendix-downscope path.
2. **Do all of Wave 1 + Wave 2.** These are 10 mechanical edits; they directly address every defect v7 enumerated in its bullet list at "Bottom line".
3. **Do Issues 5 and 6 in Wave 3** (option A for Issue 5, single-sentence Assumption-21 framing for Issue 6). Cheap, satisfies remaining v7 polish requests.
4. **Defer Issue 7** (overfull boxes / `hyperref` polish) unless lead has bandwidth — v7 explicitly classifies these as non-mathematical.
5. **Pre-commit consistency check** for r5: grep for `(S_0,S_1,U)` not preceded by `_{\mathrm{plug-in}}` or `_{\mathrm{cert}}`; grep for `\delta_{num}.*10^{-10}`; grep for `\bsalt\b` in `.tex`. Three greps catch the entire polish-drift class identified in this round.
6. **Anticipate v8 only weakly.** v7's bottom-line is already strong; v8 is more likely to converge than to find a new conceptual issue. If v8 flags new conceptual issues at this stage, that itself is informative (e.g., reviewer drift / model variance) and not necessarily indicative of a defect.

---

## Open Questions

- [ ] Is the appendix-downscope path (option B for Issue 4) preferred over JSON regeneration? — Affects whether r5 is .tex-only (10 edits) or includes a JSON sidecar (10 + 1 file). Recommendation: option B.
- [ ] Should Issue 5 be addressed by cross-reference (option A) or by inline tabular (option B)? — Affects post.tex page count by ~6 lines if option B. Recommendation: option A.
- [ ] Should Issue 7 (overfull boxes + hyperref) be addressed in r5 or deferred? — v7 says "not mathematical problems"; defer is defensible. Recommendation: defer if time-pressured, otherwise apply for completeness.
- [ ] Should the response document include the 4-greps pre-commit consistency check as part of the project-memory pattern record? — Useful for future polish rounds. Recommendation: yes, add to `feedback_*.md` + project memory.
