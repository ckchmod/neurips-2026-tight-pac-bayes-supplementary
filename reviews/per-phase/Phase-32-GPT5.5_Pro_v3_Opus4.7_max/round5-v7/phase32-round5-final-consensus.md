# Phase 32 round 5 — 4-agent consensus on GPT 5.5 Pro v7 review

**Date:** 2026-04-25 (post-commit `529c22f` → next commit).
**Status:** All 4 Opus 4.7 agents (analyst / critic / verifier / scientist) completed. **4/4 unanimous on classifications.**

## Bottom line

v7 is the **strongest endorsement** so far: *"close to coherent under the paper's explicit idealizations"*; central PAC-Bayes/audit chain is sound; remaining objections are statement hygiene, artifact consistency, and presentation. Scientist projects v8 endorsement of solved-status at **85%** (range [78%, 91%]). Critic projects v8 retraction rate at **75-85%** assuming Issues 1, 3, 7 fixed.

## Consensus classification

| # | Issue | Class | Self-introduced? | Action |
|---|---|---|---|---|
| 1 | Cor 16 statement uses ambiguous `(S_0,S_1,U)` | **GENUINE** / MAJOR | YES (r3-r4 polish drift) | post.tex L802 + paper.tex L508 + Remark `rem:no-posthoc` |
| 2 | Cor 16 statement omits explicit audit-hypothesis clause | **GENUINE** / MINOR | partly | one-clause add to Cor 16 statement |
| 3 | `\delta_{num,\lambda}\equiv 10^{-10}` (should be `\eta_{num}=10^{-10}, \delta_{num}=0`) | **GENUINE** / MAJOR | YES (r3 polish) | post.tex L845 + paper.tex L529 |
| 4a | JSON Maurer-Pontil labels | **FALSE POSITIVE (4th time)** | n/a | grep -c maurer = 0; document |
| 4b | JSON has no salt/plugin/U_cert/U_audit fields | **GENUINE** / MINOR | YES (line 940 over-claim survives r4) | drop "cf. Appendix salt structure" |
| 5 | Selection rule per-arch plug-in values | **GENUINE PARTIAL** / MINOR | partly | paper.tex already has Table 5; cross-reference from post.tex |
| 6 | Line 954 disjointness → independence overreach | **POLISH** / MINOR | partly | one-sentence rewrite |
| 7 | Overfull boxes at L895, L1151, L1266 | **GENUINE** / MINOR-presentation | YES (r3 reintroduced family-set displays; r4 verifier wrongly claimed clean) | wrap displays |
| GAP-A | Line 51 introduction `(S_0,S_1,U_plug-in)`-measurable wording | n/a (consistent with line 910) | n/a | no change needed |
| GAP-B | Line 940 "salt structure" over-claim | **GENUINE** / MINOR (own-gap) | YES (r3 r4 polish drift) | combined with 4b |

**Tally:** 6 genuine defects to fix, 1 polish, 1 confirmed false positive (4th time), 1 own-gap (combined with 4b).

## Self-introduced rate

**4 of 6 genuine defects unambiguously self-introduced** (Issues 1, 3, 4b/GAP-B, 7) — confirms the project-memory pattern: "GPT raises issues that polish-text we ourselves added introduces." r4 explicitly claimed Issue 7 was clean; that claim was false (r3 reintroduced the long family-set displays at L895, L1151, L1266 and r4 didn't re-verify).

**Pattern across rounds:**
- v3 → v4: 2 self-introduced of 7 = 29%
- v4 → v5: 4 self-introduced of 7 = 57%
- v5 → v6: 4 self-introduced of 6 = 67%
- v6 → v7: 4 self-introduced of 6 = 67%

Mitigation for r5: add 3 specific pre-commit grep checks:
1. `grep -nE '\(S_0,S_1,U\)' --include='*.tex'` (without `_{plug-in}` suffix → must hit only Master Theorem context)
2. `grep -nE '\\delta_{num.*10\^\{-10\}'` (must return zero)
3. `grep -nE 'salt structure' --include='*.tex'` (must return zero)
Plus: re-run fresh `pdflatex` and grep `Overfull \\hbox` count (must equal target, not "0 claimed").

## Numerical reverification (scientist)

All 14 v7 quantitative claims reproduce to displayed precision:
- 70% allocation: C(15000, 1.5625e-3) = 11.962518; ε_mc = 0.468083; B_cert = {0.62234, 0.63246, 0.67477, 0.71119, 0.77838}
- 95% allocation: C(15000, 6.25e-5) = 15.18139; ε_mc(δ_mc=10⁻³) = 0.616478; B_cert = {0.77041, 0.78034, 0.82179, 0.85734, 0.92236}
- Audit bottleneck: t_H = 0.0139154; ε_eB(Swin)=0.002638, ε_eB(EffB0)=0.002837; margin = 8.49e-4 (matches "+0.85e-3")

Issue 3 has **zero numerical impact**: setting δ_num=0 exactly preserves D_mc = 5×0.025 = 0.125 and both 70%/95% confidence floors.

## Issue 4a false-positive evidence (4th time)

```
$ grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_final_audit_v2.json
0
$ grep -ic "audibert" sisyphus_route_a_final_audit_v2.json
2
$ head -5 sisyphus_route_a_final_audit_v2.json
{
  "created_by": "Sisyphus Route-A final-audit v2",
  "script": "sisyphus_route_a_final_runner_v2.py",
  "purpose": "Proof-correct Route-A Lambda^(5) audit closure with Audibert-Munos-Szepesvari Bernstein",
```

v7's quoted strings (`audit_mc_half_width_maurer_pontil`, etc.) **do not exist** in our actual JSON in any commit since r1. v7 is reading either a cached artifact, a pre-r1 stale upload, or confabulating from v6 conversation history. Document as 4th-time confirmed FP; no JSON action needed.

## Edit application order (analyst priority + critic severity)

### Wave 1 — mandatory (all 4 agents agree)

1. **Issue 3** — δ_num/η_num typo (post.tex L845 + paper.tex L529). Two-line edit per file.
2. **Issue 1** — Cor 16 `U` → `U_plug-in` (post.tex L802 + paper.tex L508 + Remark no-posthoc post L850 + paper L534). Four edits total.
3. **Issue 2** — Cor 16 audit-hypothesis clause (post.tex L802 area + paper.tex L508 area). Two edits.
4. **Issue 4b/GAP-B** — drop "salt structure" over-claim at line 940 (both files). Two edits.

### Wave 2 — recommended (3-4 agents agree)

5. **Issue 7** — wrap or restructure overfull display equations at L895, L1151, L1266 + smaller boxes (post.tex). ~10 lines.
6. **Issue 6** — one-sentence rewrite at line 954 (post.tex; mirror in paper.tex if applicable).
7. **Issue 5** — add cross-reference from post.tex to paper.tex Table 5 (or include a brief table in post.tex). ~3-15 lines depending on choice.

### Wave 3 — defer / no-action

- **Issue 4a** — false positive 4th time; document but no edit.

**Total mandatory:** 10 LaTeX edits across 2 files. **Total recommended:** ~20 edits. **Numerical changes:** 0.

## v8 forecast (scientist)

| Outcome | P |
|---|---|
| Endorse + ≤ 2 cosmetic nits | 0.55 |
| Endorse + 1 self-introduced wording defect | 0.25 |
| Endorse + 1 new substantive objection | 0.10 |
| Hedge: "close to coherent" without explicit endorsement | 0.08 |
| New structural objection | 0.02 |

**Endorsement-class outcomes sum: 0.90**. v8 is plausibly the closure round.

Per-issue v8 retraction probabilities (scientist):
- Issue 1: 0.92 — Issue 2: 0.78 — Issue 3: 0.95 — Issue 4: 0.97 — Issue 5: 0.55 — Issue 6: 0.70 — Issue 7: 0.90.
- Σ P = 5.77 / 7.

## Action plan summary

1. Apply Wave 1 (Issues 1, 2, 3, 4b/GAP-B) — 10 LaTeX edits.
2. Apply Wave 2 (Issues 5, 6, 7) — selectively; 7 is highest-value polish.
3. Recompile both PDFs; verify zero unresolved refs AND that overfull-box count actually decreases.
4. Run stricter 18-section E2E (with the 3 new pre-commit grep checks added).
5. Commit + push.
6. Update memory with r5 closure facts.

Total expected: 14-20 LaTeX edits, 0 numerical changes, 0 structural changes.
