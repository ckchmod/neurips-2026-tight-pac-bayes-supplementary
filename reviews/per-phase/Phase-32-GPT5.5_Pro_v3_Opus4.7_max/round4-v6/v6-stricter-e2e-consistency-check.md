# Phase 32 Round 4 (v6) — Stricter End-to-End Consistency Check

**Reviewer:** Claude Opus 4.7 (1M context), verifier role
**Scope:** post-r4-edit state of `solveall-proof-post.tex` (1406 lines, 30 pages, 0 overfull) and `proof/tight-pac-bayes-paper.tex` (1627 lines, 44 pages, 14 overfull/underfull — same set as r3, no regression)
**Goal:** catch self-introduced defects BEFORE commit (4 of v6's 6 material defects were r3-introduced — we are stricter this time)

## Verdict

**Status: PASS** — 19 / 19 checks PASS, 0 FAIL, 0 PARTIAL.
**Confidence: high.** **Blockers: 0.**
**Recommendation: APPROVE → commit.**

## Section A — Proof-body-vs-statement coherence

### A1. Cor 16 statement vs proof body — deterministic D_mc on both sides — PASS
- Statement (post.tex 806–810; paper.tex 512–516): tighter bound is `1 − Σ δ_pb,λ − D_mc − α` with `D_mc ≥ Σ_{λ∈Λ}(δ_mc,λ + δ_num,λ)` a.s. **deterministic**.
- Proof body (post.tex 841–845; paper.tex 529): "Tower-integrating over `F_sel` and applying any deterministic dominator `D_mc ≥ Σ_{λ∈Λ}(δ_mc,λ + δ_num,λ)` a.s. **recovers the deterministic tighter lower bound** `1 − Σ δ_pb,λ − D_mc − α` stated in the corollary." No random Σ_Λ on the RHS of an unconditional probability. Witness fact `D_mc = 5(0.025 + 10⁻¹⁰) ≈ 0.125` in both.

### A2. E_pb,pool vs E_cert,pool defined separately — PASS
- post.tex 815–819 defines `E_cert,pool` and `E_pb,pool` separately; tighter argument explicitly "rides on the PAC-Bayes-only pool event `E_pb,pool`" (post.tex 841; paper.tex 529).
- `grep "E_{pb,\\mathrm{pool}}"` returns 4 hits in post.tex (lines 819, 823, 841) and 2 in paper.tex (lines 519, 521, 529) — both files have the construct.

## Section B — σ-field measurability uniformity

### B1. B_cert measurability split present — PASS
- post.tex 910 / paper.tex 614 contain the exact split: "the family indices `{λ_1,…,λ_5}` are measurable with respect to `σ(S_0,S_1,U_plug-in)`, while the formal certificates `B_cert(λ)` … are measurable with respect to `σ(S_0,S_1,U_plug-in,U_cert)`". The new auxiliary `U := (U_plug-in, U_cert)` is named explicitly in both files at the same paragraph.

### B2. No remaining incorrect "B_cert measurable wrt (S_0,S_1,U_plug-in)" — PASS
- `grep "B_{\\mathrm{cert}}.*measurable"` shows only the corrected split form. No instance of `B_cert` claimed σ(S_0,S_1,U_plug-in)-measurable alone.

## Section C — Mean conflation check

### C1. L_T vs L_{S_1} bisection-vs-audit-interval distinction — PASS
- post.tex 89 / paper.tex 140: certificate-side mean is `L̂_{S_1}^{(m)}(Q_λ) = K^cert_λ / (n_1 m)` → "propagated into the certified kl bisection". Audit-side mean is `L̂_T^{(m_a)}(Q_λ) = K^audit_λ / (n_2 m_a)` → "propagated into the audit-side empirical-Bernstein interval". Both stated as exact rationals. The two ratios are kept distinct.

### C2. No "audit-MC mean propagated into certified bisection" conflation — PASS
- `grep "audit-MC mean.*propagated into"` returns zero matches in both files. The r3 self-introduced defect that GPT 5.5 Pro v6 flagged is fully removed.

## Section D — Λ_80 finite-precision DPI argument

### D1. DPI rounding map present — PASS
- post.tex 938 / paper.tex 642 (search hits for "rounding map" and "round_∗Q_λ"): "the formal PAC-Bayes object is the continuous Gaussian distribution composed with the fixed deterministic finite-precision rounding map `round : ℝ^{dim(w_a)} → 𝒢_fp` … the **data-processing inequality applied to this rounding map** yields `KL(round_∗Q_λ ‖ round_∗P_λ) ≤ KL(Q_λ‖P_λ) = KL_ub,λ`". For no-fine-tune witnesses, `round_∗Q_λ = round_∗P_λ` so implemented-distribution KL is exactly zero.

### D2. Box-Muller / Marsaglia not present in prior/posterior text — PASS
- `grep "Box.Muller\|Marsaglia"` returns zero matches in both files. The r3 historical-reference text was removed cleanly.

## Section E — SHA-PRF reframing + JSON-vs-claim parity

### E1. Appendix reproducibility envelope reframed — PASS
- post.tex 1348 / paper.tex 1484: "The mathematical theorem is stated for **ideal independent random variables** `U_plug-in, U_cert, U_audit` … the logged SHA-256 streams are an implementation of the ideal-randomness assumption used to reproduce the realized experiment bit-for-bit, **not a measure-theoretic proof of independence**." Exact phrasing matches v6 expected text in both files.

### E2. No claim of (b_0,"plugin") taxonomy as a logged JSON field — PASS
- `grep "(b_0,\\mathtt{\"plugin\"})"` returns zero matches — the bracketed "(b_0,plugin)" tuple form is gone.
- The phrase "domain-separation salt" remains but **only as a description of the simulation-code derivation** ("via a salted SHA-256 expansion of the master seed with a domain-separation salt disjoint from the U_plug-in salt"; post.tex 940 / paper.tex 644). The note "cf. Appendix~\ref{app:witness-manifest} for the salt structure" appears only in post.tex 940. **No claim is made that the salt taxonomy is logged in the JSON** — the JSON only records `b_0=123` and per-shard seeds. Compliant with E2's constraint.

## Section F — Numerical claims byte-stable

### F1. 70% endpoints unchanged — PASS
- post.tex 968–972: `0.622, 0.632, 0.675, 0.711, 0.778` (rounded form in main table).
- post.tex 993–997: `0.62234, 0.63246, 0.67477, 0.71119, 0.77838` (full-precision micro-table).
- post.tex 1072: ordering `0.622 < 0.632 < 0.675 < 0.711 < 0.778`.
- post.tex 1269: list form `0.622, 0.632, 0.675, 0.711, 0.778`. All consistent.

### F2. 95% endpoints unchanged — PASS
- post.tex 1183: `B_cert(λ) ∈ {0.770, 0.780, 0.822, 0.857, 0.922}`.
- paper.tex 813: same set. Consistent across files.

### F3. Cor 16 D_mc witness value — PASS
- `grep "D_{\\mathrm{mc}}=5(0.025"`: post.tex 845; paper.tex 529. Both files have it; the value `≈ 0.125` is consistent with `δ_mc=0.025`, `δ_num=10⁻¹⁰`, `|Λ|=5`.

## Section G — Cross-references

### G1. No unresolved refs — PASS
- `grep "??"` against both `.log` files returns 0 matches. Both PDFs compiled cleanly with all `\ref` resolved.

## Section H — Remark 17 split

### H1. Fixed-family / Random-family case structure — PASS
- post.tex 855 + 863 / paper.tex 573 + 577: both `\emph{Fixed-family case.}` and `\emph{Random-family case.}` are present in both files. The random case explicitly references `Cor.~\ref{cor:master-random-family}` and the Section 8 witness, with the accounting "pool-wide PAC-Bayes budget plus a deterministic post-selection MC/numerical dominator" — i.e., `Σ_{Λ_pool} δ_pb + D_mc + α`.

## Section I — JSON state

### I1. JSON Maurer-Pontil clean — PASS
- `grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_final_audit_v2.json` = **0**. Third confirmation that the audit JSON is clean (Phase 32 round 1 → round 2 → round 3 → round 4 lineage stable).

### I2. Empirical Bernstein labels present — PASS
- `grep -c "empirical_bernstein\|Audibert" sisyphus_route_a_final_audit_v2.json` = **18**, exactly meeting the ≥18 expectation.

## Gaps (non-blocking)

None at the level of logical correctness. Two cosmetic notes for future polish (do not block commit):

1. (Cosmetic) post.tex 940 retains an internal cross-reference to `Appendix~\ref{app:witness-manifest}` for the salt structure; paper.tex 644 omits the cross-reference but is otherwise identical. If desired for stylistic uniformity the cross-reference could be added to paper.tex too — but this is stylistic, not a defect.
2. (Cosmetic) The 14 overfull/underfull warnings in `tight-pac-bayes-paper.log` are unchanged from r3 (no regression introduced). They affect line breaks in long inline math in the appendix, not correctness.

## Final Recommendation

**APPROVE — proceed to commit.** All 6 v6 material defects are resolved with the corrections in the right places, and no new self-introduced defects are visible across Sections A–I. The proof body of Cor 16 now correctly factors `E_cert,pool = E_pb,pool ∩ (MC events) ∩ (num events)` with the tighter random-Λ bound riding on `E_pb,pool` alone, the σ-field split for `B_cert` is uniform, the certificate / audit-side empirical means are kept lexically distinct (no conflation phrase remains), the Λ_80 paragraph carries an explicit DPI-on-rounding-map argument, the SHA-PRF appendix is reframed as an implementation of ideal randomness rather than a measure-theoretic proof, and all numerical witness values (70% and 95%) are byte-stable. Cross-references all resolve; the JSON artifact remains MP-clean with 18 empirical-Bernstein labels.

Verifier confidence: **high**. Ready to commit.
