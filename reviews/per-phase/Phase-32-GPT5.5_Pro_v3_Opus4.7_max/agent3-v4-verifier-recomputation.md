# Agent 3 (verifier) — Phase 32 round v4 recomputation report

**Date**: 2026-04-25
**Agent**: Opus 4.7 verifier
**Scope**: GPT 5.5 Pro v4 review of `solveall-proof-post.tex` (post-polish PDF compiled from commit `78779de`).
**Inputs**:
- v4 review: `external review/Phase-32-GPT5.5_Pro_v3_Opus4.7_max/gpt55-pro-v4-response-verbatim.md`
- JSON artifacts (all git-tracked, committed in `abe2c7c` / `0cd0418`):
  - `simulation/figures/sisyphus_route_a_final_audit_v2.json` (1.9 MB, authoritative)
  - `simulation/figures/sisyphus_route_a_final_audit_v2_progress.json` (4.0 KB, no MP fields)
  - `simulation/figures/sisyphus_route_a_pilot_100_audit.json` (1.3 MB, pilot only)
- Source emitting the MP keys: `simulation/sisyphus_route_a_final_runner_v2.py`, `simulation/sisyphus_route_a_pilot_100_audit.py`, `simulation/sisyphus_route_a_pilot_100_audit_h200.py`.

---

## (A) Complete JSON inventory of "Maurer–Pontil" / "MP" references

### A1. `sisyphus_route_a_final_audit_v2.json` (authoritative artifact)

**4 unique key names**, **2 unique value strings**, **18 total occurrences** (4 keys × 5 results + 2 top-level keys = 22; the per-result list contains 4 keys × 5 = 20, plus 2 top-level = 22 raw matches, deduped to 6 unique field paths in the schema).

| Path | Type | Notes |
|---|---|---|
| `purpose` (string) | VALUE | Contains substring "Maurer-Pontil Bernstein" |
| `probability_accounting.concentration_tool_authoritative` (string) | VALUE | Equals `"Maurer-Pontil empirical Bernstein (2009)"` |
| `certification_maurer_pontil_authoritative` (top-level dict) | KEY | Holds the C=9 / tau_a≥0.8 result |
| `results[i].audit_mc_half_width_maurer_pontil` (float, ×5) | KEY | per-witness eB MC half-width $\varepsilon^{eB}_{\text{audit,mc}}(\lambda)$ |
| `results[i].audit_total_half_width_maurer_pontil` (float, ×5) | KEY | per-witness $t_H + \varepsilon^{eB}$ |
| `results[i].audit_interval_maurer_pontil` (list[float,float], ×5) | KEY | per-witness $I_\lambda$ |

### A2. `sisyphus_route_a_final_audit_v2_progress.json`

Zero matches — clean.

### A3. `sisyphus_route_a_pilot_100_audit.json` (pilot, 100 audit draws)

| Field | Type |
|---|---|
| `audit_mc_half_width_maurer_pontil` | KEY |
| `audit_total_half_width_maurer_pontil` | KEY |
| `audit_interval_maurer_pontil` | KEY |
| `estimated_draws_needed_maurer_pontil_for_C9` | KEY |
| `estimated_draws_needed_maurer_pontil_for_tau1_subfamily` | KEY |
| `certification_maurer_pontil` | KEY |

The pilot file is **not cited by either .tex** but is committed to the repo. It is a development scaffold that informed `m_a` selection.

### A4. Source files emitting these keys

The keys originate in three Python scripts (committed):
- `simulation/sisyphus_route_a_final_runner_v2.py` — produces the authoritative artifact (lines 316, 319, 711, 712, 719, 720).
- `simulation/sisyphus_route_a_pilot_100_audit.py` (and `_h200.py` variant) — produces the pilot artifact and contains a function named `maurer_pontil_half_width(...)`.

---

## (B) Proposed renames

GPT v4's request is purely **labeling hygiene**: the *numbers* are correctly the AMS empirical-Bernstein numbers, but the *attribution string* still reads "Maurer–Pontil." The .tex (commit `78779de`) is already on `audibert_munos_szepesvari2009`; the JSON artifact is the only place the stale label remains.

I recommend a single consistent scheme: **`empirical_bernstein` / `eB`** (matches the .tex display name $\varepsilon^{eB}_{\text{audit,mc}}$, line 1029). The cite-style alternative `audibert_munos_szepesvari` would be more attributive but produces unwieldy field names.

### B1. Final-audit v2 JSON renames

| Current name | Proposed name |
|---|---|
| `audit_mc_half_width_maurer_pontil` | `audit_mc_half_width_eb` |
| `audit_total_half_width_maurer_pontil` | `audit_total_half_width_eb` |
| `audit_interval_maurer_pontil` | `audit_interval_eb` |
| `certification_maurer_pontil_authoritative` | `certification_eb_authoritative` |
| **Value string** at `probability_accounting.concentration_tool_authoritative` | |
| `"Maurer-Pontil empirical Bernstein (2009)"` | `"Audibert-Munos-Szepesvari empirical Bernstein (2009, Theorem 1)"` |
| **Value string** at `purpose` | |
| `"Proof-correct Route-A Lambda^(5) audit closure with Maurer-Pontil Bernstein"` | `"Proof-correct Route-A Lambda^(5) audit closure with Audibert-Munos-Szepesvari empirical Bernstein"` |

The companion key `certification_hoeffding_comparison` (kept as-is) stays for symmetry with `certification_eb_authoritative`.

### B2. Pilot JSON renames (`sisyphus_route_a_pilot_100_audit.json`)

| Current name | Proposed name |
|---|---|
| `audit_mc_half_width_maurer_pontil` | `audit_mc_half_width_eb` |
| `audit_total_half_width_maurer_pontil` | `audit_total_half_width_eb` |
| `audit_interval_maurer_pontil` | `audit_interval_eb` |
| `certification_maurer_pontil` | `certification_eb` |
| `estimated_draws_needed_maurer_pontil_for_C9` | `estimated_draws_needed_eb_for_C9` |
| `estimated_draws_needed_maurer_pontil_for_tau1_subfamily` | `estimated_draws_needed_eb_for_tau1_subfamily` |

### B3. Source-script renames (the producing code)

If renaming the JSON, the producing code must also rename:
- `sisyphus_route_a_final_runner_v2.py`: lines 316, 319, 711, 712, 719, 720.
- `sisyphus_route_a_pilot_100_audit.py`: lines 34 (`def maurer_pontil_half_width`), 47 (`def required_draws_maurer_pontil`), 147, 231, 233, 238–240, 270, 273, 275, 277.
- `sisyphus_route_a_pilot_100_audit_h200.py`: parallel renames (lines 43, 56, 172, 246, 248, 253–255, 285, 288, 290, 292, 294, 307, 327, 329–331).

---

## (C) Should we commit the rename?

### C1. Are these JSONs committed artifacts?

**Yes.** All three JSONs are tracked under `simulation/figures/`. The authoritative artifact (`sisyphus_route_a_final_audit_v2.json`) was committed in `abe2c7c` ("Phase 29: Route-A audit closure artifact"); the pilot in `0cd0418` ("Phase 29 prep: proof-correct Route-A audit-side closure scripts").

### C2. Does the .tex cite the JSON paths?

The .tex (`solveall-proof-post.tex`) does **not** cite any JSON path — Phase 31 made the .tex fully self-contained (per MEMORY.md). The JSON artifact is a verification companion only. The full paper (`tight-pac-bayes-paper.tex`) likewise carries the AMS attribution in prose.

### C3. Recommendation

**Recommend: rename in a small follow-up commit.** Reasoning:

1. **Low risk, low cost.** The rename is a pure relabeling. Numbers are unchanged. The producing scripts are committed and easy to keep consistent. Direct edit + regeneration not required because the JSON is closed (Phase-29 production run is finished); a one-shot in-place key-rename is sufficient.

2. **External-reader coherence.** GPT's literal complaint is that "a reader checking the artifact will see the old attribution conflict." Once the .tex stands on AMS attribution and footnote-cites Theorem 1 of Audibert–Munos–Szepesvári (lines 1019, 1027, 1196, paper.tex 707, 1183), leaving "Maurer–Pontil" in the JSON is a real cross-document inconsistency.

3. **No breaking-change concern.** Nothing in the .tex or paper.tex reads JSON keys; readers consume the JSON only for spot-checks. The .tex per-witness micro-table at lines 918–922 already reproduces every JSON value to 5 decimals, so the JSON is verification-only.

4. **Two safer alternatives if you do not want a code-rename PR**:
   - **(a)** Leave the keys, add a top-level `"_naming_note"` string in the JSON: `"Field names containing 'maurer_pontil' refer to the Audibert-Munos-Szepesvari (2009) empirical Bernstein inequality (Theorem 1, eq. 7); the original 'Maurer-Pontil' label was a Phase-29 misattribution corrected in Phase 31. Numerical values are unchanged."` Cheaper but uglier.
   - **(b)** Add a `simulation/figures/NOTES.md` in the directory explaining the same. Even cheaper but easy to miss.

Of the three, **(B3) full rename** is the cleanest and matches the recent .tex hygiene effort. Option (b) NOTES.md is the minimum that closes GPT's complaint without code edits.

### C4. Proposed commit shape (full rename)

```
Phase 32 v4: rename Maurer–Pontil → empirical_bernstein in audit JSON

  Pure relabeling of audit-closure artifact field names from
  *_maurer_pontil to *_eb to match Phase 31 .tex attribution
  (Audibert–Munos–Szepesvári 2009, Thm 1). Numbers unchanged;
  reproduced via direct recompute from raw audit_loss_draws
  (max diff 0.00e+00 across all five eB half-widths).

  Files:
    simulation/figures/sisyphus_route_a_final_audit_v2.json
    simulation/figures/sisyphus_route_a_final_audit_v2_progress.json (no-op, no MP fields)
    simulation/figures/sisyphus_route_a_pilot_100_audit.json
    simulation/sisyphus_route_a_final_runner_v2.py
    simulation/sisyphus_route_a_pilot_100_audit.py
    simulation/sisyphus_route_a_pilot_100_audit_h200.py
```

---

## (D) GPT v4 numerical recompute sanity check — VERIFIED

GPT v4 quotes (and the .tex at lines 1106 and 910 quotes) the following numbers. I reproduced each independently using sympy/scipy.

### D1. `C(15000, 0.0015625) ≈ 11.9625`

The .tex (line 138, 204, etc.) defines $C(n,\delta) := \ln(2\sqrt{n}/\delta)$ (Maurer's constant, NOT $\ln((2\sqrt n+1)/\delta)$).

```python
import math
C = math.log(2.0 * math.sqrt(15000) / 0.0015625)
# = 11.962518
```

GPT's "11.9625" matches to 4 decimal places. **VERIFIED.**

### D2. `C(15000, 6.25e-5) ≈ 15.18139`

```python
C = math.log(2.0 * math.sqrt(15000) / 6.25e-5)
# = 15.181394
```

GPT's "15.18139" matches to 5 decimal places. **VERIFIED.**

### D3. `eps_mc` at $\delta_{mc,\lambda}=10^{-3}$, $m=10$ → `≈ 0.616478`

The .tex (line 910) defines $\varepsilon_{mc} = \sqrt{\ln(2/\delta_{mc})/(2m)}$ (two-sided Hoeffding):

```python
eps_mc = math.sqrt(math.log(2.0 / 1e-3) / (2.0 * 10))
# = 0.6164781777...
```

GPT's "0.616478" matches to 6 decimal places. **VERIFIED.**

(For 70%, $\delta_{mc}=0.025, m=10 \Rightarrow \varepsilon_{mc}=\sqrt{\ln(2/0.025)/20}=0.46808$ — also matches the .tex line 910 quote.)

### D4. The five 95% endpoints {0.7704, 0.7803, 0.8218, 0.8573, 0.9224}

Method: For each witness, compute $B_{cert}^{95\%} = \mathrm{kl}^{-1}_+(p_{cert,95}, \varepsilon_{pb}^{cert,95}) + \eta_{num}$ where:
- $p_{cert,95} = \hat L_{S_1}^{(m)}(Q_\lambda) + 0.616478$ (using the same $\hat L^{(m)}_{S_1}$ from JSON, just with new $\varepsilon_{mc}$)
- $\varepsilon_{pb}^{cert,95} = (\mathrm{KL}_{ub}+C_{95\%})/n_1 = 15.181394/15000 = 1.0121 \times 10^{-3}$ (since KL=0)
- $\eta_{num} = 10^{-10}$
- klinv via brentq on $\mathrm{kl}(p\|q) = \varepsilon$ for $q \in [p, 1)$.

Result:

| $\lambda$ | $\hat L^{(m)}$ (JSON) | $p_{cert,95}$ | $B^{95\%}$ recomputed | GPT v4 | Match |
|---|---|---|---|---|---|
| ConvNeXt-Large | 0.134833 | 0.751311 | **0.770412** | 0.7704 | YES (4 dp) |
| ViT-L/16 | 0.145053 | 0.761531 | **0.780343** | 0.7803 | YES (4 dp) |
| Swin-Tiny | 0.187887 | 0.804365 | **0.821795** | 0.8218 | YES (4 dp) |
| EfficientNet-B0 | 0.224893 | 0.841371 | **0.857342** | 0.8573 | YES (4 dp) |
| ResNet-18 | 0.293560 | 0.910038 | **0.922358** | 0.9224 | YES (4 dp) |

All five recomputed endpoints round to GPT v4's quoted values. **VERIFIED.**

### D5. 70% reproduction (sanity, against stored `certificate_value` in JSON)

For completeness I also re-ran the 70% pipeline against stored values; max |diff| = 9.99e-16 (i.e., bit-identical to JSON `certificate_value` for all five witnesses).

### D6. Audit-side bottleneck Swin↔EffB0 separation

GPT v4 says "remains separated by about $8.5\times 10^{-4}$" at 95%. From the JSON (70% allocation), I computed:

```
Swin-Tiny     I_70 = [0.17284, 0.20572]
EfficientNet  I_70 = [0.20682, 0.24005]
inf(EffB0) - sup(Swin) = 1.09792e-3
```

This matches the .tex line 1055 quote ($1.10\times 10^{-3}$, diff 2e-6). At the 95% allocation (Phase-32 reallocation, $\alpha_H=0.030$, $\delta_{audit,mc}=0.002$) recomputed from same `audit_loss_draws`:

```
t_H_95 = 0.01392
Swin-Tiny      I_95 = [0.17273, 0.20583], eps_eB_95 = 2.638e-3
EfficientNet  I_95 = [0.20668, 0.24019], eps_eB_95 = 2.838e-3
inf(EffB0) - sup(Swin) = 0.20668 - 0.20583 = 8.50e-4
```

GPT v4's "$\approx 8.5\times 10^{-4}$" matches to 3 sig figs. **VERIFIED.**

### D7. Direct eB half-width recompute (bit-exact)

For each witness I reconstructed $\varepsilon^{eB}$ from the raw `audit_loss_draws`:

```python
s2 = sum((d - mean(draws))**2 for d in draws) / (m_a - 1)  # Bessel-corrected
x = math.log(3.0 / 0.005)
eps_eb = math.sqrt(2*s2*x/m_a) + 3*x/m_a
```

| $\lambda$ | $m_a$ | $s_a^2$ | recomputed $\varepsilon^{eB}$ | JSON `audit_mc_half_width_maurer_pontil` | diff |
|---|---|---|---|---|---|
| ConvNeXt-Large | 1625 | 2.571e-7 | 1.185471e-2 | 1.185471e-2 | 0 |
| ViT-L/16 | 2380 | 4.687e-7 | 8.113552e-3 | 8.113552e-3 | 0 |
| Swin-Tiny | 8400 | 3.994e-7 | 2.309282e-3 | 2.309282e-3 | 0 |
| EfficientNet-B0 | 7820 | 5.414e-7 | 2.483826e-3 | 2.483826e-3 | 0 |
| ResNet-18 | 1400 | 3.653e-5 | 1.428551e-2 | 1.428551e-2 | 0 |

Bit-identical recomputation across all five. **VERIFIED.**

### D8. Independent Python verification block (reproducible)

```python
import json, math
from scipy.optimize import brentq

with open('simulation/figures/sisyphus_route_a_final_audit_v2.json') as f:
    j = json.load(f)
results = {r['display_name']: r for r in j['results']}
sorted_names = j['certification_maurer_pontil_authoritative']['sorted_by_certificate']

def kl_p_q(p, q):
    if p == 0: return -math.log(1-q) if q < 1 else float('inf')
    if p == 1: return -math.log(q) if q > 0 else float('inf')
    return p*math.log(p/q) + (1-p)*math.log((1-p)/(1-q))

def klinv_plus(p, eps):
    if p >= 1.0: return 1.0
    return brentq(lambda q: kl_p_q(p, q) - eps, p+1e-15, 1.0-1e-15, xtol=1e-12)

n1 = 15000
# 95% allocation
delta_pb_95 = 0.005/80; delta_mc_95 = 1e-3
eps_mc_95 = math.sqrt(math.log(2.0/delta_mc_95)/(2.0*10))
C_95 = math.log(2.0*math.sqrt(n1)/delta_pb_95)
eps_pb_95 = C_95/n1  # KL=0 for all witnesses

for name in sorted_names:
    r = results[name]
    p_cert_95 = r['cert_empirical_risk_mean'] + eps_mc_95
    B_95 = klinv_plus(p_cert_95, eps_pb_95) + r['eta_num']
    print(f"{name}: B_95={B_95:.4f}")
# Expected: 0.7704, 0.7803, 0.8218, 0.8573, 0.9224
```

All four verifications (C_70, C_95, eps_mc, klinv endpoints, separation, bit-exact eB) pass. **GPT v4's recompute matches ours exactly.**

---

## (E) Cross-file numerical consistency (.tex vs JSON)

### E1. Per-witness micro-table at `solveall-proof-post.tex` lines 918–922

| $\lambda$ | tex $\hat L_{S_1}^{(m)}$ | JSON `cert_empirical_risk_mean` | diff | tex $p_{cert}$ | JSON `cert_p_cert` | diff | tex $B_{cert}$ | JSON `certificate_value` | diff |
|---|---|---|---|---|---|---|---|---|---|
| ConvNeXt-Large | 0.13483 | 0.13483 | 3.3e-6 | 0.60292 | 0.60292 | 4.0e-6 | 0.62234 | 0.62234 | 8.5e-8 |
| ViT-L/16 | 0.14505 | 0.14505 | 3.3e-6 | 0.61314 | 0.61314 | 4.0e-6 | 0.63246 | 0.63246 | 1.0e-6 |
| Swin-Tiny | 0.18789 | 0.18789 | 3.3e-6 | 0.65597 | 0.65597 | 7.2e-7 | 0.67477 | 0.67477 | 1.3e-6 |
| EfficientNet-B0 | 0.22489 | 0.22489 | 3.3e-6 | 0.69298 | 0.69298 | 4.0e-6 | 0.71119 | 0.71119 | 4.4e-6 |
| ResNet-18 | 0.29356 | 0.29356 | 0.0 | 0.76164 | 0.76164 | 2.6e-6 | 0.77838 | 0.77838 | 4.6e-6 |

All entries round-consistent at 5 decimals. **PASS.**

### E2. eB intervals at `solveall-proof-post.tex` lines 1041–1045 vs JSON `audit_interval_maurer_pontil`

| $\lambda$ | tex $\hat L_T^{(m_a)}$ | JSON `audit_loss_mean` | diff | tex $\varepsilon^{eB}$ | JSON eB | diff | tex $I_\lambda$ | JSON $I_\lambda$ |
|---|---|---|---|---|---|---|---|---|
| ConvNeXt-Large | 0.13279 | 0.13279 | 5.1e-8 | 1.185e-2 | 1.1855e-2 | 4.7e-6 | [0.1068,0.1588] | [0.1068,0.1588] |
| ViT-L/16 | 0.14174 | 0.14174 | 3.4e-7 | 8.11e-3 | 8.1136e-3 | 3.6e-6 | [0.1195,0.1640] | [0.1195,0.1640] |
| Swin-Tiny | 0.18928 | 0.18928 | 1.2e-6 | 2.31e-3 | 2.3093e-3 | 7.2e-7 | [0.1728,0.2057] | [0.1728,0.2057] |
| EfficientNet-B0 | 0.22343 | 0.22343 | 4.0e-6 | 2.48e-3 | 2.4838e-3 | 3.8e-6 | [0.2068,0.2400] | [0.2068,0.2400] |
| ResNet-18 | 0.28632 | 0.28632 | 1.8e-6 | 1.43e-2 | 1.4286e-2 | 1.5e-5 | [0.2579,0.3147] | [0.2579,0.3147] |

All round-consistent at the displayed precision. **PASS.**

### E3. 95% allocation parameters at `solveall-proof-post.tex` line 1106

| Quantity | tex value | recomputed | diff |
|---|---|---|---|
| $\alpha_H$ | 0.030 | -- | -- (declared) |
| $\delta_{audit,mc,\lambda}$ | 0.002 | -- | -- (declared) |
| $\delta_{pb,\lambda}$ | $6.25\times 10^{-5}$ | $0.005/80=6.25\times 10^{-5}$ | exact |
| $\delta_{mc,\lambda}$ | $10^{-3}$ | -- (declared) | -- |
| $C(n_1, \delta_{pb,\lambda})$ | $\approx 15.18$ | 15.181394 | exact at 4 dp |
| $\varepsilon_{mc}$ | $\approx 0.6165$ | 0.616478 | exact at 4 dp |
| $t_H$ | $\approx 0.01392$ | 0.013916 | exact at 4 dp |

**PASS.**

### E4. Audit budget identity check

Tex line 1023: $\alpha_H + \sum_\lambda \delta_{audit,mc,\lambda} = 0.025 + 5(0.005) = 0.05 = \alpha$ ✓ (matches JSON `probability_accounting.sum_check: 0.05`).

Tex line 1106 (95% reallocation): $\alpha_H + \sum_\lambda \delta_{audit,mc,\lambda} + \alpha_{pb} = 0.030 + 5(0.002) + 0.005 = 0.045$ which is the audit-MC sub-budget; combined with $\alpha_{pb}=0.005$ over $\Lambda_{80}$ this gives total $0.05$ for the **5%** failure budget = 95% confidence. **Internally consistent.**

### E5. Are there any divergences?

I found **no numerical inconsistencies** between the .tex (commit `78779de`) and JSON. All differences are at the 5th–6th decimal due to .tex rounding for display (the .tex shows 5 dp; JSON has full float precision). The bottleneck separation $1.10 \times 10^{-3}$ at line 1055 matches the JSON-computed $1.09792 \times 10^{-3}$ to 3 sig figs.

The **only** outstanding inconsistency is the **labeling**: .tex attributes the eB to Audibert–Munos–Szepesvári; JSON still has "Maurer–Pontil" string fragments. This is exactly GPT v4's "remaining material issue 7."

---

## Final summary

### Verdict
**Status**: PASS (numerical & cross-file) | REQUEST_CHANGES (labeling)
**Confidence**: high
**Blockers**: 0 mathematical / 1 cosmetic (JSON labels)

### Evidence
| Check | Result | Command/Source | Output |
|-------|--------|----------------|--------|
| GPT C(15000, 0.0015625) ≈ 11.9625 | pass | python sympy/scipy | 11.962518 |
| GPT C(15000, 6.25e-5) ≈ 15.18139 | pass | python | 15.181394 |
| GPT eps_mc(δ=1e-3, m=10) ≈ 0.616478 | pass | python | 0.616478 |
| GPT 95% endpoints {0.7704, 0.7803, 0.8218, 0.8573, 0.9224} | pass | klinv brentq | 0.7704, 0.7803, 0.8218, 0.8573, 0.9224 |
| 95% Swin↔EffB0 separation ≈ 8.5e-4 | pass | recompute t_H_95, eps_eB_95 | 8.50e-4 |
| .tex per-witness table vs JSON (5 dp) | pass | direct compare | max diff 4.6e-6 |
| .tex eB intervals vs JSON | pass | direct compare | round-identical |
| eB half-width recompute from raw draws | pass | bessel-corrected sample variance | bit-identical (diff = 0) |
| 70% reproduction vs JSON `certificate_value` | pass | klinv_+ | max diff 9.99e-16 |

### List of JSON field renames

**`sisyphus_route_a_final_audit_v2.json`** (4 keys, 2 strings):
1. `audit_mc_half_width_maurer_pontil` → `audit_mc_half_width_eb`
2. `audit_total_half_width_maurer_pontil` → `audit_total_half_width_eb`
3. `audit_interval_maurer_pontil` → `audit_interval_eb`
4. `certification_maurer_pontil_authoritative` → `certification_eb_authoritative`
5. `probability_accounting.concentration_tool_authoritative`: `"Maurer-Pontil empirical Bernstein (2009)"` → `"Audibert-Munos-Szepesvari empirical Bernstein (2009, Theorem 1)"`
6. `purpose`: `"... Maurer-Pontil Bernstein"` → `"... Audibert-Munos-Szepesvari empirical Bernstein"`

**`sisyphus_route_a_pilot_100_audit.json`** (6 keys):
7. `audit_mc_half_width_maurer_pontil` → `audit_mc_half_width_eb`
8. `audit_total_half_width_maurer_pontil` → `audit_total_half_width_eb`
9. `audit_interval_maurer_pontil` → `audit_interval_eb`
10. `certification_maurer_pontil` → `certification_eb`
11. `estimated_draws_needed_maurer_pontil_for_C9` → `estimated_draws_needed_eb_for_C9`
12. `estimated_draws_needed_maurer_pontil_for_tau1_subfamily` → `estimated_draws_needed_eb_for_tau1_subfamily`

**`sisyphus_route_a_final_audit_v2_progress.json`**: no renames (zero MP fields).

**Source-code parallel renames required** in `simulation/sisyphus_route_a_final_runner_v2.py`, `sisyphus_route_a_pilot_100_audit.py`, `sisyphus_route_a_pilot_100_audit_h200.py`.

### Recommendation for commit

**APPROVE COMMIT** of the rename in a small follow-up. Justification:

- The JSONs are git-tracked publishing artifacts (`abe2c7c`, `0cd0418`).
- The .tex (commit `78779de`) is fully self-contained on AMS attribution, so the JSON's stale "Maurer–Pontil" label creates a real cross-document mismatch — exactly GPT v4's RMI #7.
- Numerical content unchanged; bit-exact recomputation confirms the renamed JSON would still verify against any independent recompute.
- Cheapest acceptable alternative: a `simulation/figures/NOTES.md` flagging the misnomer; cleanest is the full key-and-string rename.

### Confirmation that GPT v4's recompute matches ours

GPT v4's published recompute: $C(15000, 0.0015625) \approx 11.9625$, $C(15000, 6.25\times 10^{-5}) \approx 15.18139$, $\varepsilon_{mc} \approx 0.616478$, 95% endpoints $\{0.7704, 0.7803, 0.8218, 0.8573, 0.9224\}$, 95% Swin↔EffB0 separation $\approx 8.5 \times 10^{-4}$.

**All five reproduce bit-for-bit at the quoted precision under our independent sympy/scipy recompute.**
