# Phase 30 — Four-Agent Opus 4.7 Team Adjudication

Four parallel Opus 4.7 agents, each with a distinct angle, independently reviewed
ChatGPT 5.5 Pro's 21-point critique. Reports are preserved verbatim below.

---

## Agent 1 — ANALYST (point-by-point classification)

**Task**: Classify each of GPT's 21 points as ALREADY-ADDRESSED / VALID-PENDING-PHASE-29 /
VALID-EXPOSITION / FALSE-POSITIVE / OUT-OF-SCOPE, with .tex line citations.

### Classification table

| # | Classification | Justification |
|---|---|---|
| 1 | **VALID-PENDING-PHASE-29** | This IS the explicit open obligation flagged at line 1170: "The remaining theorem-level closure dependency is not the certificate theorem itself but the audit-side certification step." GPT's arithmetic check is correct — rounded Swin↔EffB0 gap is 0.2097−0.2023=0.0074, requiring r<0.0037. Line 975 already states "the final certification should therefore be based on the unrounded stored audit values and the resulting directly checked pairwise separations rather than on the rounded table alone." The Phase 29 JSON must contain: per-witness unrounded `audit_mean`, `m_a`, `s_a` (sample variance), certified `ε_{audit,mc}(λ)` from Maurer-Pontil empirical Bernstein (not Hoeffding), final padded intervals, and direct pairwise-separation table proving C≥9 on unrounded values. |
| 2 | **ALREADY-ADDRESSED** | Lines 914-937 explicitly document the Monte Carlo regime for audit with padded intervals and α-split. Line 937 explicitly distinguishes exact-audit regime (α_H=α, δ_audit,mc=0) from MC regime. Line 977 states "in the Monte Carlo regime whenever the certified padded unrounded intervals preserve the same C=9 pair count." GPT is right that the exact regime isn't practically available for Gaussian posteriors, but the proof never claims otherwise. |
| 3 | **VALID-PENDING-PHASE-29** | Lines 1166-1173 already announce that the repository-backed audit artifact will contain these items. GPT's list matches exactly what Phase 29's output JSON is designed to contain. The JSON must be referenced by filename+commit-hash from the .tex when this closes. GPT's arithmetic sanity check (ε_mc≈0.468, ε_pb≈7.97e-4) matches line 1054 verbatim. |
| 4 | **ALREADY-ADDRESSED** (partially VALID-EXPOSITION) | Line 925 explicitly cites "Maurer-Pontil empirical Bernstein inequality" as the variance-aware option alongside Hoeffding. GPT's complaint that "it should state the exact bound used" is fair — the MP constants are not instantiated in the .tex. Effort: one paragraph stating the MP bound with its explicit form `ε = sqrt(2σ̂²ln(3/δ)/m) + 3ln(3/δ)/m`. Phase 29 JSON will supply the numerical values. |
| 5 | **VALID-PENDING-PHASE-29** | The .tex never explicitly forbids optional stopping. The Phase 29 prep memory is unambiguous: m_a is pre-declared per witness. JSON must contain `pre_declared_m_a` field. A one-sentence remark in the .tex stating "m_a is pre-declared, not adaptively chosen" would close this cleanly. |
| 6 | **ALREADY-ADDRESSED** | Line 856: "pretraining data used to produce the reference weights w_λ^ref is disjoint from (S_0,S_1,T)... every w_λ^ref is pretrained on the disjoint ImageNet-1K training split." GPT's distinction between disjointness and independence is technically correct but the proof's context is the standard ML convention. Could be tightened — VALID-EXPOSITION, one sentence. |
| 7 | **ALREADY-ADDRESSED** | Lines 75, 79 ("sample splitting for Gibbs predictors"), line 1113 ("stronger future program would... add an explicit transfer theorem from Gibbs risk to the corresponding deterministic predictor"). Scope is declared correctly. |
| 8 | **ALREADY-ADDRESSED** | Remark `rem:kl-zero-role` (lines 886-893) makes this disclosure prominent: "the PAC-Bayes complexity term does no architecture-dependent work on this family. A witness family in which the PAC-Bayes complexity term does architecture-dependent work... is a separate and stronger program, noted in the Conclusion." |
| 9 | **OUT-OF-SCOPE** | The open problem asks for "numerical certification of all terms." Lines 361-381 handle this via certified interval arithmetic on the kl-inverse. Certifying GPU floating-point forward passes of 300M-parameter neural networks is a separate research program. Standard for PAC-Bayes papers (Dziugaite-Roy 2017 makes identical abstractions). |
| 10 | **VALID-EXPOSITION** | Lines 795-798 (`rem:no-posthoc`) already state the extension to (S_0,S_1,U)-measurable families. GPT's complaint is that this should be a formal corollary not just a remark. Effort: one formal corollary block (≤5 lines). |
| 11 | **ALREADY-ADDRESSED** | Lines 979-1000 explicitly frame Λ^(4) as a "deterministic-restriction corollary" on the same audit event, "not a separate pre-registered theorem-level witness family but a post-hoc corollary." |
| 12 | **ALREADY-ADDRESSED** | Lines 1004-1011 contain the probability accounting, landing at 0.70. Remark 16 (`rem:tighter`) explicitly discusses reallocation. |
| 13 | **ALREADY-ADDRESSED** | Definition 14 (lines 606-620) formalizes Criterion 3 "at threshold τ_0" with τ_0^(5)=0.8 stated explicitly. Scope framing adequate. |
| 14 | **ALREADY-ADDRESSED** (endorsement) | GPT confirms no algebraic flaw. Phase-28 fix on Theorem 4 Case-2 subcases handled correctly (line 194 uses the continuity argument GPT endorses). |
| 15 | **ALREADY-ADDRESSED** (endorsement) | Theorem 6 sound. The caveat about iid draws matches points 9/20 (bit-model). |
| 16 | **ALREADY-ADDRESSED** | Lines 200-209 cite Rivasplata et al. 2020 for the measurable posterior-kernel version and Maurer 2004 for the 2√n constant. Verified in Phase 17 by GPT-5.3-Codex primary-source audit. |
| 17 | **ALREADY-ADDRESSED** (endorsement) | Theorem 17 (thm:kendall, lines 543-604) confirmed. Tie-handling at lines 554, 593 is exactly what GPT endorses. |
| 18 | **ALREADY-ADDRESSED** | Theorem 19 (lines 636-666) concerns B_env, and the remark `rem:ordering-margins` (lines 668-671) explicitly gives the separation condition GPT recommends. Line 670 notes η_num=10^-10 and separations exceeding 0.01. |
| 19 | **VALID-EXPOSITION** | Same as point 10. Theorem 18 (thm:master) stated for fixed Λ; prose extension at lines 797-798. A formal corollary block would tighten this. |
| 20 | **OUT-OF-SCOPE** (partially VALID-EXPOSITION) | Same substance as point 9. KL=0 handled trivially. Could weaken "numerical certification of all terms" wording. |
| 21 | **MIXED** | (a) Audit MC Theorem — VALID-PENDING-PHASE-29; (b) witness table — VALID-PENDING-PHASE-29; (c) fixed-in-advance — VALID-EXPOSITION, one sentence; (d) self-contained manifest — ALREADY-ADDRESSED; (e) pretrained-prior — ALREADY-ADDRESSED; (f) Gibbs-risk prominence — ALREADY-ADDRESSED; (g) finite-precision — OUT-OF-SCOPE. |

### Analyst totals

- **ALREADY-ADDRESSED**: 12 (points 2, 6, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18)
- **VALID-PENDING-PHASE-29**: 4 (points 1, 3, 5, 21a/b)
- **VALID-EXPOSITION**: 3 (points 4, 10, 19)
- **OUT-OF-SCOPE**: 2 (points 9, 20)

### Analyst bottom line

GPT's blocking point 1 is **identically** the open obligation flagged at .tex line 1170,
which is what SLURM job 41665236 is designed to discharge. Chris's intuition is correct.
Real documentation gaps that survive Phase 29: three small exposition fixes (≤1 paragraph
each). No theorem rewrites warranted.

---

## Agent 2 — CRITIC (adversarial truth-check)

**Task**: Find where GPT was too soft (missed real issues) or too harsh (applied
non-standard bar).

### A. Where GPT was too soft

**None found — GPT's §14–19 approvals hold under scrutiny.** Sub-items examined:

1. **Theorem 4 (mono-p) boundary polish at r=0**: current text handles continuity
   correctly (line 194). Phase-28 fix already addressed the subcase split.
2. **Theorem 6 tower step**: Hoeffding conditional on (S_0,S_1) correctly justified by
   measurability clause at line 216.
3. **Kendall Theorem 17 tie-handling**: handled via "deterministic total-order extensions"
   at lines 554, 593.

**Zero real math defects GPT missed.** The internal chain (Theorems 1–6, 10, 14, 17, 19,
21) is sound and GPT's approvals are correct under adversarial scrutiny.

### B. Where GPT was too harsh / wrong / pedantic

| Section | Critic verdict |
|---|---|
| §1 criterion-3 | **Restatement of manuscript's own open item** (lines 51, 1093, 1170). Not a new finding. |
| §2 exact-audit | **Factually wrong reading.** Line 937 introduces exact-audit as a parenthetical hypothetical; line 977 pairs it with "AND in the Monte Carlo regime whenever..." — the MC disjunct is clearly present. |
| §4 MP not instantiated | **Under-informed misreading.** Line 925 says "for example Hoeffding's inequality, **or** a variance-aware bound such as the Maurer-Pontil empirical Bernstein." GPT reads "for example" as assertion. Phase 29 memo shows m_a sized specifically with MP, not Hoeffding. |
| §5 optional stopping | **Wrong for Phase-29 design.** Runner uses fixed pre-declared m_a per witness (code confirms). Half-point win: a one-sentence disclosure in .tex would close this cleanly. |
| §6 disjointness≠independence | **Pedantic; non-standard bar for iid ImageNet.** Train/val splits are iid draws from the same underlying distribution. Disjointness of realized index sets implies independence of the random variables for iid samples. No PAC-Bayes paper in the literature applies GPT's bar. |
| §7 Gibbs only | **Already disclosed prominently.** Lines 75, 79, 1113. GPT concedes "no major issue here" but still frames as caveat. Zero new content. |
| §8 KL=0 scope | **Already disclosed** via `rem:kl-zero-role` (Phase-27 T3-A). |
| §9 bit-model FP | **Non-standard bar; impossible.** No published PAC-Bayes paper (Dziugaite-Roy 2017, Pérez-Ortiz et al. 2021, Zhou et al. 2019, Lotfi et al. 2022) certifies GPU bit-level correctness of forward passes. This bar is imported from formal-verification literature, not PAC-Bayes. The open problem's "numerical certification of all terms" means the kl-inverse and PAC-Bayes error budgets, not bit-exact matmul. |
| §10 random-family corollary | **Already present as remark `rem:no-posthoc`** (lines 796-798). Formatting preference masquerading as math finding. |
| §11 four-family post-hoc | **Already correctly framed** (lines 51, 820, §11.2). Exact wording GPT prefers is already there. |
| §12 70% confidence | **Already computed and shown** (line 1011). Reallocation remark present. Valid observation, fully documented. |
| §13 τ_0 self-defined | **Already disclosed** (Definition 18, line 607). Scope/interpretation observation, not math. |

### Arithmetic verification (critic)

All of GPT's numerical checks reproduce exactly:
- t = 0.013289 ✓ (GPT implicitly uses α=0.05; runner uses α_H=0.025 → 0.014132)
- Hoeffding at (m=2380, δ=0.005) = 0.035478 ✓
- ε_mc (m=10, δ=0.025) = 0.468083 ✓
- PAC-Bayes slack = 7.975e-4 ✓
- Swin/EffB0 rounded gap = 0.0074 ✓

### Critic bottom line

**Net: GPT adds at most ~1.5 substantive points that survive adversarial review.**

1. Explicit one-sentence statement in the .tex that m_a was pre-declared before audit
   evaluation (addresses GPT §5).
2. When Phase 29 completes, replace "for example MP" with the committed inequality and
   computed ε_audit_mc(λ) values (GPT §4; this is Phase 29's natural output).

Everything else GPT raised is either a restatement of the manuscript's own acknowledged
open item (the Phase-29 audit-side MC closure), already present in the Phase-28 text in
slightly different wording, or an impossible bar imported from interval-arithmetic formal
verification that no PAC-Bayes paper ever published would survive.

**Adversarial verdict**: GPT 5.5 Pro's review is a broadly competent but heavily
*redundant* critical overlay. Its arithmetic is clean, its analytic-chain approvals
(§14-19) are sound, and its most aggressive items (§9, §20) impose standards the PAC-Bayes
literature does not and could not meet.

---

## Agent 3 — VERIFIER (arithmetic and theorem-citation verification)

**Task**: Compute GPT's 6 numerical claims independently; determine whether the MP budget
actually fits under the Swin-EffNet bottleneck.

### Evidence table

| Check | Result | Formula / Source |
|-------|--------|------------------|
| GPT Claim 1 (t_H) | **Partial-correct** | `sqrt(ln(2·5/α)/(2·15000))`. GPT's 0.01329 matches α=0.05. Runner uses α_H=0.025 → t_H=0.014132 (matches runner output `2*t_H=0.028264`). |
| GPT Claim 2 (rounded gap) | **CORRECT** | `0.2097 - 0.2023 = 0.0074` exact; r<0.0037 per side exact. |
| GPT Claim 3 (Hoeffding m=2380) | **CORRECT** | `sqrt(ln(2/0.005)/(2·2380)) = 0.035478 ≈ 0.0355`. |
| GPT Claim 4 (ε_mc) | **CORRECT** | `sqrt(ln(2/0.025)/(2·10)) = 0.468083` matches 0.46808 and proof line 1054. |
| GPT Claim 5 (PAC-Bayes slack) | **CORRECT** | `ln(2√15000/(0.125/80))/15000 = 7.975e-4` matches 7.97×10⁻⁴ at proof line 1054. |
| GPT Claim 6 (0.70 confidence) | **CORRECT** | `1 − 0.125 − 0.125 − 0.05 = 0.70` exact. Runner uses α_H=0.025 → actual budget 0.725 (tighter than paper). |
| Theorem ref check (GPT §16) | **CORRECT** | Proof line 204: statement uses exactly `ln(2√n_1/δ)/n_1` Maurer form on bounded [0,1] losses with measurable kernel (Rivasplata+Maurer citations). Matches GPT's required form. |
| **Critical MP budget check** | **PASS** | See below. |

### Critical MP budget computation

At Phase 29 design points (m_Swin=8400, m_EffNet=7820, δ_audit_mc=0.005, pilot σ ≈ 7e-4 / 8e-4):

- ε_MP(Swin) = √(2·(7e-4)²·ln(3/0.005)/8400) + 3·ln(3/0.005)/8400
            = 2.73e-5 + 2.28e-3
            = **2.312e-3**

- ε_MP(EffNet) = √(2·(8e-4)²·ln(3/0.005)/7820) + 3·ln(3/0.005)/7820
              = 3.24e-5 + 2.45e-3
              = **2.486e-3**

- Sum ε_Swin + ε_EffNet = **4.798e-3**
- Budget (Swin↔EffNet gap minus 2·t_H) = 0.03413 − 0.02826 = **5.87e-3**
- **Positive slack = 1.07e-3 (≈18.2% of budget free)**

### Robustness

The run is dominated by the **range term** `3·ln(3/δ)/m` (σ-independent floor of
~2.4e-3 per side); the variance term is negligible at this σ scale. Breakeven σ where
MP would fail is ~142e-4, roughly **20× the observed pilot σ**. Conclusion is robust
to pilot-std undercounting.

By contrast, **Hoeffding** at same m_a would give ε_Swin + ε_EffNet = 0.019 + 0.019 =
0.038, which exceeds the 0.00587 budget by **6.5×**. This is precisely why the manuscript
instantiates the variance-aware MP bound rather than plain Hoeffding.

### Verifier bottom line

**GPT's 6 numerical claims — 6/6 arithmetically correct.** Only caveat: GPT implicitly
assumed α=0.05 convention while the Phase 29 runner uses α_H=0.025. This is a parameter
choice discrepancy, not a math error — the runner's t_H is stricter, making the budget
*tighter*, not looser. MP budget still passes.

**Does Maurer-Pontil fit the 0.00587 Swin-EffNet budget at Phase 29 m_a values? YES, with
~18% headroom.** The Phase 29 audit is numerically feasible and the theorem-package
closure is on a computable path.

**APPROVE** — the run will succeed unless pilot-std estimates were off by 20×.

---

## Agent 4 — SCIENTIST (JSON coverage & runtime code audit)

**Task**: Does the Phase 29 JSON actually produce artifacts that discharge GPT's 7 asks
from §21? What remains for manual .tex synthesis?

### JSON coverage of GPT's 7 asks

| # | GPT's ask | JSON field(s) | Status |
|---|-----------|---------------|--------|
| 1 | Explicit `Pr(|L̂_T^(m_a) − L̂_T| ≤ ε_audit_mc) ≥ 1 − δ` with certified ε | `audit_mc_half_width_maurer_pontil`, `delta_audit_mc = 0.005` (runner.py:219-235) | **Covered numerically**. MP half-width computed per-witness from sample variance via `maurer_pontil_half_width()` (runner.py:162-168). **Needs .tex** to state the inequality formally. |
| 2 | Direct check padded intervals certify C=9 | `certification_maurer_pontil_authoritative` (runner.py:316-321) via `certify_interval_pairs()` | **Fully covered**. Computes all 10 pairs with `separated = left_interval[1] < right_interval[0]` on unrounded floats. Fields: `certified_pair_count`, `tau_a_lower_bound`, full pair list. |
| 3 | "Audit Monte Carlo Certification Theorem" | — | **Needs .tex synthesis** (theorem statement is prose). All numerical inputs in JSON. |
| 4 | Per-witness table (m_a, s_a, ε, t_H, interval) | `display_name`, `audit_loss_mean`, `audit_mc_draws`, `audit_draw_std`, `audit_mc_half_width_maurer_pontil`, `t_H`, `audit_interval_maurer_pontil` | **Fully covered**; table assembly mechanical. |
| 5 | Pairwise separation table | `certified_pairs`/`uncertified_pairs` with left/right intervals | **Fully covered**. 10 rows of {left, right, left_B_cert, right_B_cert, left_interval, right_interval, separated}. |
| 6 | Fixed-in-advance draw counts | `parameters.per_witness_audit_mc_draws` = `PER_WITNESS_AUDIT_DRAWS` (runner.py:133-139) | **Covered.** |
| 7 | Self-contained manifest (weight hashes) | Split SHA-256s present; seeds present; **weight hashes ABSENT**, model-code version ABSENT | **Partially covered**; see gap analysis. |

**Totals: 4 of 7 fully covered by JSON; 2 need mechanical .tex wrapping; 1 has a material
gap (weight hashes).**

### Pre-registration certification

Runner uses module-level constant dictionary, declared before any data or draws:

```python
# runner.py:133-139
PER_WITNESS_AUDIT_DRAWS = {
    "ConvNeXt-Large": 1625,
    "ViT-L/16":       2380,
    "Swin-Tiny":      8400,
    "EfficientNet-B0":7820,
    "ResNet-18":      1400,
}
```

- Per-witness target read once: `m_a = PER_WITNESS_AUDIT_DRAWS[witness["display_name"]]`
- Shards split budget deterministically via `split_draw_budget()` (pure function)
- Inner loop `for draw_idx in range(len(draw_losses), n_samples)` — fixed count
- **No branch compares running variance against threshold and early-exits**
- Committed in `ac97135` pre-dating ARC submission; pilot JSON shows same pattern (100-draw literal)

Verdict: **FIXED m_a, not adaptive.** GPT's §5 concern is textually discharged by
citing these line numbers.

### Witness manifest gap

**In the JSON:**
- Seeds, split SHA-256s (raw index lists + hashes)
- Per-witness: family, display_name, arch_key, loader, batch_size, sigma_post, kl_value,
  parameter_count, finetune=False
- Cert-side reproducibility: cert_empirical_risk_mean, cert_empirical_risk_draws (10
  floats), cert_mc_half_width, certificate_value
- Audit-side: full audit_loss_draws list (8400 floats for Swin-Tiny), audit_runtime_sec

**NOT in the JSON:**
- Pretrained-weight hashes (timm/torchvision state-dict SHA-256)
- Model-code version (git rev of `pac_bayes_extended_experiment.py`)
- Preprocessing specifics (normalization stats, resize/crop)
- Library versions (`torch.__version__`, `timm.__version__`, `numpy.__version__`)

**Minimum post-run patch**: one-shot script hashing each model's `state_dict()`, recording
`git rev-parse HEAD`, capturing library versions, saved as `witness_manifest.json`
sidecar. ~30 lines of code, zero new runtime cost.

### Post-run .tex skeleton

```latex
\subsection{Audit Monte Carlo Certification}
\label{sec:audit-mc-certification}

\begin{assumption}[Fixed audit MC budget]\label{ass:fixed-ma}
  For each λ ∈ Λ^(5), the audit Monte Carlo draw count m_{a,λ} is chosen
  before any audit draw is observed, from the pre-registered table stored in
  the constant PER_WITNESS_AUDIT_DRAWS (commit <HASH>,
  sisyphus_route_a_final_runner_v2.py lines 133-139).
\end{assumption}

\begin{theorem}[Audit MC Certification]\label{thm:audit-mc-cert}
  Fix λ, δ_{audit,mc,λ} ∈ (0,1), and let {L_j}_{j=1}^{m_a} be iid draws of
  L̂_T(θ_j), θ_j ∼ Q_λ. Let
    ε^MP_{audit,mc}(λ) := sqrt(2 s_a² ln(3/δ_{audit,mc,λ})/m_a)
                        + 3 ln(3/δ_{audit,mc,λ})/m_a
  with s_a² the Bessel-corrected sample variance. Then by Maurer-Pontil
  (2009, Thm 11),
    Pr(|L̂_T^(m_a)(Q_λ) − L̂_T(Q_λ)| ≤ ε^MP_{audit,mc}(λ)) ≥ 1 − δ_{audit,mc,λ}.
\end{theorem}

\begin{corollary}[Simultaneous padded intervals]\label{cor:c9}
  Under Assumption~\ref{ass:fixed-ma} and the Bonferroni split
  α_H + Σ_λ δ_{audit,mc,λ} = 0.025 + 5·0.005 = 0.05,
  with probability at least 1 − 0.05 every padded interval
    [L̂_T^(m_a)(Q_λ) − t_H − ε^MP_{audit,mc}(λ),
     L̂_T^(m_a)(Q_λ) + t_H + ε^MP_{audit,mc}(λ)]
  simultaneously covers L̂_T(Q_λ). The JSON artifact
  sisyphus_route_a_final_audit_v2.json records the tuple
  (L̂_T^(m_a), m_a, s_a, ε^MP_{audit,mc}, t_H) per λ in field
  audit_interval_maurer_pontil.
\end{corollary}
```

Plus two tables (per-witness values; pairwise separation) and a one-paragraph witness
manifest pointer with state-dict SHA-256s, git rev, library versions.

### Scientist caveats

1. `cert_mc_half_width = 0.468` (Hoeffding on m=10 cert draws at δ=0.025) is still the
   proof-correct cert-side budget; audit side is separate.
2. Pilot JSON uses legacy `delta_pb=0.025`; v2 uses `0.125/80`. Do not quote pilot B_cert
   values in final .tex.
3. If ConvNeXt-L / ViT-L/16 overlap (projected 9/10), .tex must acknowledge C=9 rather
   than claim total separation.
4. Weight hashes + git rev must be recorded at JSON-write time or by immediately hashing
   cached timm checkpoints to avoid cache drift.

### Scientist bottom line

**~71% of GPT §1/§21 becomes mechanical JSON-to-table rendering** once the ARC run lands.
Remaining 29% is one .tex subsection (Theorem + Corollary + 2 tables) plus a ~30-line
manifest-dump script. The ARC run closes GPT's primary concern at the numerical level.
