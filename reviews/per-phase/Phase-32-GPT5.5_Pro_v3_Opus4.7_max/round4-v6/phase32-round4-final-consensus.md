# Phase 32 round 4 — 4-agent consensus on GPT 5.5 Pro v6 review

**Date:** 2026-04-25 (post-commit `cb5678c` → next commit).
**Status:** All 4 Opus 4.7 agents completed. 4/4 unanimous on classifications, with full alignment on which 4 defects are self-introduced by our r3 polish.

## Consensus classification

| # | Issue | Class | Self-introduced (r3)? | Action |
|---|---|---|---|---|
| 1 | Cor 16 proof tail random-Λ | **GENUINE DEFECT** | YES | Apply analyst's D_mc dominator + E_pb,pool decomposition |
| 2 | E_cert,pool overloaded | **GENUINE DEFECT** | YES | Same as #1 (factor E_cert,λ = E_pb,λ ∩ E_mc,λ ∩ E_num,λ) |
| 3 | B_cert measurability missing U_cert | **GENUINE DEFECT** | YES | Apply critic's σ-field split |
| 4 | Λ_80 finite-precision Gaussian model | **GENUINE DEFECT** | partly | Apply critic's DPI argument + remove Box-Muller alt-reading |
| 5 | SHA-256-as-PRF vs measure-theoretic independence | **GENUINE DEFECT** | partly | Apply verifier's "ideal random variables" reframing |
| 6 | line 89 audit-MC mean → kl bisection | **GENUINE DEFECT** | YES | Apply verifier's symmetric cert/audit-mean rewrite |
| 7a | JSON Maurer-Pontil labels | **FALSE POSITIVE (3rd time)** | n/a | grep -c maurer = 0 (stale upload); document |
| 7b | JSON plugin/salt fields not literally logged | **GENUINE DEFECT (overclaim)** | YES | Apply verifier's truthful downscope (combined with #5) |
| 8 | Remark 17 fixed-vs-random family | **POLISH** | pre-existing | Apply verifier's fixed/random split |
| s | Title narrowing | **POLISH (DEFER)** | pre-existing | Defer; current title defensible (discharges Tight-PAC-Bayes open problem) |

**Tally:** 7 genuine defects fixed, 1 polish applied, 1 confirmed-clean false positive, 1 deferred.

## Self-introduced rate

**4 of 7 = 57% genuine defects are self-introduced by our r3 polish** (Issues 1, 2, 3, 6 unambiguously; Issues 4, 5, 7b partly self-introduced via wording the r3 polish added). Confirms the project-memory pattern: "GPT raises issues that polish-text we ourselves added introduces (don't write polish that drifts from the existing math; if you must, run an extra round of E2E consistency checking before commit)." Lesson for future polish rounds: stricter self-consistency checks are needed (e.g., proof-body-vs-statement coherence, σ-field decomposition uniformity, mean-conflation checks).

## Predicted v7 retraction (scientist agent)

**70-80% point estimate** (vs 50% v3→v4, 70% v4→v5, 60% v5→v6). v6's bottom line is already the strongest endorsement so far ("close to correct under stated idealizations"), with 5 explicit retractions. After r4 fixes, individual issue retraction probability >85% for items 1, 2, 3, 5, 6, 7b.

**v7 endorsement probability of the narrow scoped claim:** **85-90%**.

## Numerical reverification (scientist)

5 scalar checks + 10 endpoint values reproduce. C(15000, 6.25e-5) ≈ 15.18139 (matches), ε_mc at 95% ≈ 0.616478 (matches), 70% witnesses {0.62234, 0.63246, 0.67477, 0.71119, 0.77838} (klinv match), 95% witnesses {0.7704, 0.7803, 0.8218, 0.8573, 0.9224} (klinv match). Max deviation 4.2e-5 (display rounding only).

## Issue 7a false-positive evidence

```
$ grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_final_audit_v2.json
0
$ grep -c "empirical_bernstein\|Audibert" sisyphus_route_a_final_audit_v2.json
18
```

Third confirmation of clean state; v6 looking at v3-state stale upload.

## Issue 7b genuine overclaim

```
$ grep -c "plugin\|salt\|domain.separation" sisyphus_route_a_final_audit_v2.json
0
```

The JSON has master seed b_0=123 + per-shard 32-bit integer audit seeds, NOT explicit `(b_0, "plugin")` / `(b_0, "cert")` salt fields as our r3 appendix claimed. **Honest fix:** rewrite the appendix to describe what the artifact actually logs and frame the plug-in/cert/audit *separation* as the proof's modeling abstraction (per Issue 5 reframing), not a logged JSON field. Combined with Issue 5 fix into a single appendix paragraph rewrite.

## Edit application order (analyst priority)

1. **Issue 2** (event decomposition E_pb,pool / E_cert,pool factoring) — must precede Issue 1.
2. **Issue 1** (Cor 16 proof body D_mc) — depends on E_pb,pool.
3. **Issue 3** (B_cert σ-field split).
4. **Issue 4** (Λ_80 finite-precision DPI; 2 edits per file — main paragraph + Box-Muller deletion).
5. **Issues 5 + 7b combined** (single appendix paragraph rewrite — "ideal random variables" + JSON-truth downscope).
6. **Issue 6** (audit-vs-cert mean rewrite at Setup line 89/140).
7. **Issue 8** (Remark 17 split into fixed/random cases).

Total: 14 LaTeX edits across 2 files (7 in each), 0 numerical changes.

## Title narrowing — DEFER

Current title "Tight PAC-Bayes Bounds for Deep Neural Networks" is defensible because the paper IS discharging the Tight-PAC-Bayes open-problem family from solveall.org via the Gibbs-witness route allowed by Dziugaite-Roy / Pérez-Ortiz et al. Subtitle option: "...A Sample-Split Gibbs Witness" if pressed. Verifier and scientist both recommend DEFER.
