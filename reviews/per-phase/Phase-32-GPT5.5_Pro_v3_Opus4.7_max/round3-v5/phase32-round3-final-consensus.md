# Phase 32 round 3 — 4-agent consensus on GPT 5.5 Pro v5 review

**Date:** 2026-04-25 (post-commit `1d54889`).
**Status:** All 4 Opus 4.7 agents (analyst, critic, verifier, scientist) completed.
**Convergence:** 4/4 agents agree on every issue's classification with one minor disagreement (Issue 3: critic ranks as **DEFECT**, scientist ranks as **POLISH** — both agree it should be applied; we follow critic's framing as the more conservative choice).

## Consensus classification

| # | Issue | Class | Action |
|---|---|---|---|
| 1 | Random-Λ lower bound has random RHS in Cor 16 | **GENUINE DEFECT** (formalization) | Apply analyst's `D_mc` deterministic-dominator rewrite |
| 2 | Selection rule "deterministic (S_0,S_1)-measurable" vs uses U_plug-in | **GENUINE DEFECT** (wording) | Apply analyst's `(S_0,S_1,U_plug-in)`-uniform wording |
| 3 | Λ_80 PAC-Bayes objects (P_λ, Q_λ, KL_ub) not fully specified | **GENUINE DEFECT** (formalization) | Apply critic's full-pool spec paragraph |
| 4 | Pseudorandom-seed conditioning direction wrong | **GENUINE DEFECT** (wording) | Apply critic's "applied over the law of U" rewrite |
| 5 | IEEE-754 exact-representability claim false | **GENUINE DEFECT** (technical accuracy) | Apply verifier's exact-integer-counting / exact-rational rewrite |
| 6 | JSONs still have stale Maurer-Pontil labels | **FALSE POSITIVE** | Document via `grep -c maurer = 0` evidence |
| 7 | Appendix doesn't log U_plug-in/U_cert/U_audit base seeds | **GENUINE DEFECT** (artifact-vs-text mismatch) | Apply verifier's option-A truthful-repair: salt structure |
| 8 | Overfull boxes (line 874 / 1140-1142 / 1222) | **FALSE POSITIVE** | Verifier ran fresh `pdflatex` post-aux-clear → 0 overfull warnings |
| s1 | Line 910 "implies independence" | POLISH | Apply verifier's "is taken under this idealization to yield" |
| s2 | Line 958 absolute-error |B_cert - B_ana| ≤ η_num | **GENUINE DEFECT** (certificate safety) | Apply verifier's one-sided B_ana ≤ B_cert ≤ B_ana + η_num |

**Tally:** 7 genuine defects (+ 1 polish s1 = 8 fixes), 2 confirmed false positives.

## Predicted v6 retraction (scientist agent)

**60% point estimate** (range 50-70%). v5→v6 is the first round where GPT is *discriminating fixed-vs-open* rather than re-listing prior issues. Of the 7 genuine defects, ≥5 (1, 2, 4, 5, s2) have textual fixes whose replacement text v5 itself supplied; these are >80% retraction-rate individually. Issue 6 retracts on JSON re-upload. Issues 3, 7 may persist as soft residuals if v6 prefers different wording.

**v6 endorsement probability of the narrow scoped claim** (sample-split, Gibbs, KL-zero, ideal-randomness, prior-independence, finite-precision/rational-counting): **~60–75%**.

## Numerical reverification (scientist)

| Quantity | v5 claim | Computed | .tex | Status |
|---|---|---|---|---|
| C(15000, 6.25e-5) | 15.18139 | 15.181394 | 15.18 (line 1137) | MATCH |
| ε_mc at 95% | 0.616478 | 0.616478 | 0.6165 (line 1137) | MATCH |
| 95% B_cert vector | {0.770, 0.780, 0.822, 0.857, 0.922} | (verbatim from .tex) | lines 1138-1140 | MATCH |
| 70% allocation total | 0.30 → 0.70 conf | 0.300 | line 1126 | MATCH |
| 95% allocation total | 0.05 → 0.95 conf | 0.0500 | lines 1131-1135 | MATCH |

5/5 numerical claims spot-verified.

## Issue 6 false-positive evidence (scientist + assistant)

```
$ grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_final_audit_v2.json
0
$ grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_pilot_100_audit.json
0
$ grep -c "empirical_bernstein\|Audibert" sisyphus_route_a_final_audit_v2.json
18
```

JSONs are clean. v5 was looking at a stale upload, or the upload was the v3-state JSON before our commit `1d54889`. No on-disk defect.

## Issue 8 false-positive evidence (verifier)

Fresh `pdflatex` build after `rm -f *.aux *.log`, two passes:

```
$ grep -ni "Overfull\|Underfull" /tmp/build1.txt /tmp/build2.txt
(no matches)
```

Zero overfull/underfull warnings. v5 was reading a stale .log file from before commit `1d54889`. The displays at lines 862-874, 1138-1144, 1208-1222 already use explicit `\\` line breaks inside `\{...\}` listings; each row fits in `\linewidth` without overflow.

## Edit application order

To minimize line-number drift while applying:

1. Issue 5 (line 89) — long Setup paragraph; touches first.
2. Issue 1 (lines 803-806) — Cor 16 statement.
3. Issue 2 + line-894 polish (lines 889 + 894) — selection-rule wording.
4. Issue 3 — new paragraph inserted between lines 894 and 896.
5. Issue 4 (line 896 — modified by Issue 3 insertion) — seed wording.
6. Issue 7 companion (line 896) — soften "logged in Appendix" to "documented in Appendix".
7. s1 (line 910) — implies → "is taken under this idealization to yield".
8. s2 (line 958) — |B_cert - B_ana| → one-sided.
9. Issue 7 main (line 1304) — appendix Reproducibility envelope expansion.

Then mirror all 9 in the parallel locations of the full paper (lines 140, 510-512, 610, 615, 617, 631, 662, 1457; new Λ_80 paragraph between 615 and 617).

Total: 18 edits across 2 files (9 in each), 0 numerical changes.
