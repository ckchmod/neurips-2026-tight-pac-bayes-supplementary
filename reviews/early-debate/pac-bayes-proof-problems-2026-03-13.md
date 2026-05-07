# PAC-Bayes Proof Problems (Audit)

Date: 2026-03-13  
Scope: `Tight-PAC-Bayes/proof/pac-bayes-ai-assisted-proof.tex` (line-referenced issues)

## Executive Summary

The file is **not yet self-contained publication-grade complete** as a standalone formal proof.  
Main blockers are missing dependency/proof content, incomplete theorem proofs, and unresolved justification bridges for key claims.

---

## Blocking Issues

| ID | Location | Problem | Why Blocking | Minimum Fix |
|---|---|---|---|---|
| B1 | `pac-bayes-ai-assisted-proof.tex:221` | Uses “gap theorem (see full document)” | Core Kendall result depends on an absent theorem/definition in this file | Inline the gap theorem statement/proof (or include precise internal appendix reference in this same artifact) |
| B2 | `:160-170` (Thm 3.1) | Certificate theorem stated without full proof details | Central correctness theorem not fully discharged in-file | Add full proof with explicit events and union-bound chain |
| B3 | `:174-185` (Thm 3.2) | Poly-time claim lacks full assumptions/proof details | Complexity claim relies on unspecified primitives/covering assumptions | State full computational model and prove runtime bound step-by-step |
| B4 | `:189-196` (Thm 3.3) | Non-vacuity chain relies on compressed implication not fully derived in this file | Main closure criterion depends on chain details not fully proved here | Add complete derivation for the full inequality chain and assumptions |
| B5 | `:219-226`, `:228-230` (Thm 3.4) | Only a proof sketch for Kendall-τ theorem | Rank-consistency theorem is central and currently sketch-level | Replace sketch with full proof and fully defined variables/events |
| B6 | `:232-238` (Thm 3.5) | Monotonicity theorem asserted without proof | Needed for ranking/tightness argument | Add proof (or explicit lemma + proof) of strict/weak monotonicity conditions |
| B7 | `:126` vs `:146-149` | Notation mismatch (`S ~ D^n` vs PAC-Bayes on `S_1 ~ D^{n_1}` without explicit bridge in this file) | Probability/sample bookkeeping ambiguity undermines theorem rigor | Explicitly define relationship between `S` and `S_1` (or unify notation) |
| B8 | `:162`, `:166` | Uses `δ = δ_pb + δ_mc + δ_num` without explicit event formalization in this file | Confidence composition is essential to correctness guarantee | Define `E_pb`, `E_mc`, `E_num` and complete union-bound proof chain |
| B9 | `:164` | `klinv(\hat L^{(m)} + ε_mc, ...)` without explicit domain clamp to `[0,1]` | `klinv` definition requires valid first argument domain | Add clipping (`min(1, ...)`) or prove domain safety conditions |
| B10 | `:195` | Uses Zhou-2019 implication chain as if fully bridged | External-result translation into your exact bound notation is under-justified in this file | Add explicit bridge lemma/assumptions for Zhou compression result → your bound chain |
| B11 | `:221-224` | Kendall bound uses `k_max` directly (no domain guard clamp) | Can produce invalid/out-of-range lower bound in edge regimes | Use `\tilde{k}=\min(k_{max}, M-1)` in formula/counting argument |

---

## Non-Blocking / Quality Issues

| ID | Location | Problem | Suggested Fix |
|---|---|---|---|
| N1 | `:410-414` | Bibliography key/year mismatch style (`mcallester1998` entry is a 1999 paper) | Normalize bib keys/years for consistency |
| N2 | `:252` | `δ_stat`, `R_L` used in caption context without local definitions | Define symbols locally or reference definition line/theorem |
| N3 | Cross-file (`proof/*.tex, *.md`) | Conflicting solved-status messaging across artifacts (older markdown says not solved; newer tex says solved) | Mark older draft as superseded or harmonize status statements |

---

## Note on Updated File

Several blockers above are addressed more fully in:

- `Tight-PAC-Bayes/proof/pac-bayes-ai-assisted-proof-updated-3-12-2026.tex`

If final submission target is the updated file, use that as canonical and treat this older file as archival.
