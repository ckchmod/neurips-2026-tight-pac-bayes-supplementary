# Agent 4 — Scientist independent cross-check + JSON salt-structure investigation

**Phase 32 round 4 (v6 review of `solveall-proof-post(11).tex` at commit `cb5678c`).**
**Agent:** scientist (Opus 4.7, 1M context).
**Scope:** all 8 v6 issues + smaller, JSON salt investigation, numerical reverification, v7 prediction, severity ranking.

---

## 1. Independent classification of all 8 v6 issues + smaller

| # | v6 issue | Class | Self-inflicted by r3 polish? |
|---|---|---|---|
| 1 | Cor 16 proof tail concludes with random `\sum_{Λ}(δ_mc+δ_num)` "recovered" by tower | **GENUINE (self-introduced by r3)** | **Yes.** r3 fixed the *statement* (deterministic `D_mc`) but the proof body (post.tex 833–836) still concludes with the random RHS. Tower of a random sum gives an *expectation*, not the random sum itself. |
| 2 | `E_{cert,pool}` overloaded (PAC+MC+num bundled, then later cited as if PAC-only) | **GENUINE (self-introduced by r3)** | **Yes.** r3 (post.tex 813–815) defined `E_{cert,pool}` with all three failure modes; line 833 then uses it with cost `\sum δ_{pb,λ}` only. Right object: a separate `E_{pb,pool}`. |
| 3 | `B_cert(λ)` measurability claim at line 893 omits `U_cert` | **GENUINE (self-introduced by r3)** | **Yes.** r3 introduced the `U_plug-in`/`U_cert`/`U_audit` triple but missed the selection-rule paragraph's tail. Indices are `(S_0,S_1,U_plug-in)`-measurable; `B_cert` is `(S_0,S_1,U_plug-in,U_cert)`-measurable. |
| 4 | FP-Gaussian for full Λ_80 fine-tune entries lacks DPI argument | **POLISH** (pre-existing imprecision) | No. Strictly formalization tightening; does not affect the no-fine-tune witness where `KL=0` exactly. |
| 5 | Appendix A still reads as if SHA-256-PRF *itself* discharges concentration | **GENUINE (pre-existing, partially addressed)** | Partial. Body 923 has correct framing; appendix 1331 still says PRF-induced disjointness "is treated as independent random sources for the concentration inequalities." Body and appendix conflict. |
| 6 | Setup line 89 names audit-MC mean for kl bisection (wrong mean) | **GENUINE (self-introduced by r3)** | **Yes.** r3's IEEE-754 polish replaced float-representability with exact-rational propagation but named `\hat L_T^{(m_a)}=K_λ/(n_2 m_a)` (audit) and said "*propagated into the certified bisection*." Bisection uses `\hat L_{S_1}^{(m)}=K_λ/(n_1 m)` (cert-side). |
| 7 | JSON has stale `maurer_pontil` labels and lacks plugin/salt fields | **MIXED** | (a) Maurer sub-claim **FALSE** — `grep -c "maurer\|Maurer\|pontil\|Pontil"` returns 0 (v6 inspecting stale upload, same as v5 #6). (b) Plugin/salt sub-claim **TRUE** — see §4. |
| 8 | Remark 17 should distinguish fixed vs random family | **POLISH** | No. Random-family form is implicitly Cor 16; making the dichotomy explicit is wording. |
| Smaller-1 | Same as #3 | **GENUINE (dup)** | One fix covers both. |
| Smaller-2 | "SHA-256-as-PRF idealization" wording | **POLISH** (overlaps #5) | Body OK; appendix loose. |
| Smaller-3 | Overfull boxes near `Λ_Img^(5)` and conclusion | **FALSE POSITIVE** | Phase-32 r3 verifier confirmed 0 overfull on fresh build (identical to v5 #8). |
| Smaller-4 | Title broader than theorem proves | **POLISH** | Pre-existing rhetorical, not a math defect. |

**Counts:** 6 GENUINE (4 self-introduced: #1, #2, #3, #6; 1 pre-existing: #5; 1 mixed: #7), 4 POLISH (#4, #8, smaller-2/-4), 1 FALSE POSITIVE (smaller-3 + Maurer half of #7).

---

## 2. Self-inflicted vs pre-existing — polish-drift confirmed

The Phase-32 memory pattern — *"GPT raises issues that polish-text we ourselves added introduces"* — holds emphatically for v6.

- r3 polished Cor 16 *statement* with `D_mc` but left the *proof body* random → defects **#1, #2**.
- r3 introduced the `U_plug-in`/`U_cert`/`U_audit` triple but missed line 893's tail → defect **#3**.
- r3's IEEE-754 fix named the AUDIT mean instead of the CERT mean → defect **#6**.

**4 of 6 v6 genuine defects are self-induced by r3 polish.** The remaining 2 (#5, #7) are artifact-side / pre-existing. The math core is unchanged across r1–r3 and v6 explicitly accepts it as "close to correct under stated idealizations."

---

## 3. Numerical reverification

Independent Python reproduction of v6's spot-checks against `solveall-proof-post.tex`:

| Spot-check | v6 claim | Independent | Match | Tex line |
|---|---|---|---|---|
| `C(15000, 0.0015625)` | 11.962518 | **11.962518** | ✓ exact | 968 |
| `ε_pb` (70%) | 7.9750e-4 | **7.975012e-4** | ✓ exact | 968 |
| `ε_mc` (70%) `=√(ln(2/0.025)/(2·10))` | 0.468083 | **0.468083** | ✓ exact | 968, 1215 |
| `C(15000, 6.25e-5)` | 15.18139 | **15.181394** | ✓ exact | 1164 |
| `ε_mc` (95%, m=10, δ=0.001) | 0.616478 | **0.616478** | ✓ exact | 1164 |
| 70% endpoints | {0.62234, 0.63246, 0.67477, 0.71119, 0.77838} | reproduced via klinv (max diff 7.7e-6) | ✓ to 4 dp | 976–980 |
| 95% endpoints | {0.7704, 0.7803, 0.8218, 0.8573, 0.9224} | reproduced (max diff 4.2e-5) | ✓ to 3 dp | 1166 |

v6's `√(ln(2/0.025)/20)` form equates to `√(ln(2/δ)/(2m))` with m=10 (the .tex form). 100% numerical agreement; no numerical change required by any of the 6 genuine defects (all wording/formalization).

---

## 4. JSON salt-structure investigation (sub-issue 7)

### Empirical findings (`sisyphus_route_a_final_audit_v2.json`, 1.9 MB)

```
grep -c "plugin|salt|domain.separation"  →  0
grep -c "maurer|Maurer|pontil|Pontil"    →  0   (✓ post-r1 clean)
grep -c "empirical_bernstein|Audibert"   → 18   (clean labels present)
```

### Top-level structure

```
parameters{ seed=123, cert_mc_draws=10, per_witness_audit_mc_draws{...},
            delta_pb=0.0015625, delta_cert_mc=0.025, eta_num=1e-10 }
split{ n_total, n_s0=20000, n_s1=15000, n_audit=15000, seed=123,
       permutation_sha256, s0_sha256, s1_sha256, audit_sha256, ... }
results[5]{ ..., audit_shards, audit_loss_draws, cert_empirical_risk_draws, ... }
```

### Reality vs appendix claim

The JSON contains:
1. ONE master seed at `parameters.seed=123`.
2. Per-shard audit seeds inside `results[i].audit_shards` — the `(b_0,"audit",witness,shard,draw)` stream IS realized (e.g., `2606300848, 42401006, 1314453031` for ConvNeXt-Large).
3. Cert-side draws at `cert_empirical_risk_draws` (10 per witness) but **no per-stream salt label**.
4. **Plug-in stream is not in this artifact** — it lives in `experiment_results.json`.

The appendix claims (post.tex 1331) "per-stream seeds derived ... with disjoint domain-separation salts `(b_0,"plugin")`, `(b_0,"cert")`, and `(b_0,"audit",witness,shard,draw)` ... Distinct salts induce stream-disjoint pseudorandom outputs." The literal JSON has NO `"plugin"` salt, NO `"cert"` salt, only audit-stream per-shard salts. **v6 is correct that the artifact does not literally implement the three-stream salt taxonomy** — only the audit stream is realized in this JSON.

### Recommended honest rewrite

> "A single master base seed `b_0=123` is logged in `sisyphus_route_a_final_audit_v2.json`. In the formal probability model the three streams `U_plug-in`, `U_cert`, `U_audit` are independent ideal random variables; the implementation realizes them via deterministic SHA-256 expansion of `b_0`. The audit stream is logged in the artifact via per-shard derived seeds (e.g., `2606300848, 42401006, 1314453031` for ConvNeXt-Large); the cert-side MC transcript appears as `cert_empirical_risk_draws` in the same artifact; the plug-in MC stream is logged separately in `experiment_results.json`. Domain separation between the three streams is asserted as a property of the deterministic runner script `sisyphus_route_a_final_runner_v2.py`, not as an explicit salt field in the JSON."

This removes the overclaim, points to the runner script as ground truth, and preserves the underlying mathematical idealization (which v6 already accepts in body 923).

---

## 5. v7 retraction prediction

### Trajectory

| v3→v4 | v4→v5 | v5→v6 |
|---|---|---|
| 6/12 retracted (50%) | 4 large + several small (70%) | 5+ explicit retractions, "close to correct under stated idealizations" (~60% observed) |

### v6→v7 prediction

GPT v6 has already conceded: Λ_80 spec, `(S_0,S_1,U_plug-in)`-measurable selection, exact-rational FP, body-paragraph seed framing, audit eB attribution, and all numerical arithmetic.

The 6 remaining defects are wording/formalization/artifact, not math. Defects #1, #2, #3, #6 are local edits with high clean-retraction probability; #5 needs the appendix sentence rewritten to match body 923; #7 needs the §4 downscope OR a JSON update. If the JSON path is left inconsistent, v7 will reraise it.

**Predicted v7 retraction rate of v6 material issues: 70–80%**, with 1–2 surviving as restated wording quibbles. Consistent with the v4→v5 70% rate once the reviewer became discriminating.

### v7 endorsement of the narrow scoped claim

> *Under the explicit sample-split, Gibbs-predictor, prior-independence, ideal-randomness, finite-precision/rational-counting, and pre-specified-budget assumptions, the displayed five ImageNet configurations give non-vacuous PAC-Bayes-kl certificates and an audit-certified Kendall lower bound τ_a ≥ 0.8.*

GPT v6 already states verbatim: *"After those changes, I would be comfortable saying the proof supports the precise claim ..."* and quotes essentially this same narrow claim. v6 has pre-committed to endorsement conditional on the 7 listed fixes (= our 6 + JSON).

**Predicted v7 endorsement probability: 85–90%.**

The residual 10–15% covers (i) r4 introducing new polish-drift defects, (ii) v7 regressing to v3-style nitpicking, (iii) the JSON fix not satisfying v7 if the appendix is downscoped without an artifact update.

---

## 6. Severity scoring

| # | Defect | Leverage if fixed | If NOT fixed | v7 reraise risk |
|---|---|---|---|---|
| 1 | Cor 16 random-Λ proof tail | HIGH | **Blocking** — random RHS without `D_mc` | LOW after `D_mc` fix |
| 2 | `E_{cert,pool}` overload | HIGH | **Blocking** — same name for two distinct events | LOW after introducing `E_{pb,pool}` |
| 3 | `B_cert` measurability omits `U_cert` | HIGH | **Blocking** — written claim literally false | LOW after one-line correction |
| 6 | Setup line 89 wrong mean | MED-HIGH | Visible typo near revised paragraph | LOW after naming both means |
| 7 | JSON salt structure | MED | Tolerable but reraised | **HIGH** unless downscoped or JSON updated |
| 5 | Appendix random-seed wording | MED | Tolerable — body OK | MED — v7 may pick at residual phrasing |
| 4 | FP-Gaussian for Λ_80 | MED | Tolerable — affects only abstract pool | MED — v7 might want explicit DPI citation |

**Defects whose absence would block v7 endorsement:** #1, #2, #3 (any one unfixed prevents endorsement, since each is a literal proof-body inaccuracy).

**Defects likely to reraise even if "fixed":** #4, #5, #7 (formalization or artifact-side, where reviewer language can shift).

**Recommended r4 priority:** #1 → #2 → #3 → #6 → #7 → #5 → #4. The first four are zero-risk text edits; #7 needs the §4 honesty rewrite; #4 and #5 are formalization tightenings.

---

## Final summary

- **6 GENUINE DEFECTS** (4 self-introduced by r3, 1 pre-existing partial, 1 artifact mismatch), **4 POLISH**, **1 FALSE POSITIVE** (overfull boxes again).
- **All numerical claims independently reverified** (max deviation 4.2e-5 from displayed-decimal rounding). No numerical change in r4.
- **JSON salt finding (critical):** Appendix A overclaims the literal salt structure. Plug-in/cert salts are NOT in `sisyphus_route_a_final_audit_v2.json`; only audit salts are realized. Recommended honest rewrite given in §4.
- **Polish-drift confirmed:** 4 of 6 genuine v6 defects originate in r3 polish text we ourselves added.
- **v7 prediction:** 70–80% retraction; 85–90% endorsement probability of the narrow scoped claim conditional on r4 fixing all 6 + JSON.
- **Blocking for v7 endorsement:** #1, #2, #3 (any one unfixed prevents endorsement).
- **Lesson for r4:** before commit, run an extra E2E pass on (a) sentences with `\sum` whose RHS got rewritten, (b) sentences naming `U_*` or specific empirical means, (c) appendix-vs-body and appendix-vs-artifact concordance — those three checks would have caught all 4 self-induced r3 defects.

