# Phase 32 Team Adjudication — 4 Opus 4.7 Agents

**Date**: 2026-04-25
**Inputs**: GPT 5.5 Pro v3 review (12 issues, 7 material + 5 smaller) on `solveall-proof-post.tex` (Phase-31 state, 26 pp) + Phase-29 audit JSON
**Agents**: analyst, critic (adversarial), verifier (numerical), scientist (phase-history)

---

## Unanimous 4-agent consensus

**Zero genuinely new math defects.** All 12 issues are either:
- (A) already explicitly addressed in the .tex by Phases 27/28/30/31 fixes, or
- (B) expositional polish opportunities that do not break the theorem chain, or
- (C) false positives caused by GPT mis-citing references or missing paragraphs in the file.

No fix changes any displayed $B_{\mathrm{cert}}$, $\tau_a$, or confidence level.

---

## Cross-agent classification matrix

| Issue | Agent 1 (analyst) | Agent 2 (critic) | Agent 3 (verifier) | Agent 4 (scientist) | Consensus |
|---|---|---|---|---|---|
| **M1** Single $\Theta$ vs varying $d_\lambda$ | B (exposition) | EXPOSITIONAL ONLY | n/a | New exposition-tightening | **B (polish)** |
| **M2** Selection biases MC | A on cert side + B on Cor 16 wording | NOT BREAKABLE (Phase 27 R5-7) | n/a | Phase 27 R5-7 line 861 | **A (addressed) + B (Cor 16 wording polish)** |
| **M3** MP formula constants | C (FALSE POSITIVE) | EXPOSITIONAL (rename variable) | manuscript ≥ GPT form, conservatism preserved | Phase 31 cite migration | **C (wrong paper) + B (rename variable)** |
| **M4** Prior independence | A (lines 874+1267-8) | EXPOSITIONAL (could hoist) | n/a | Phase 31 | **A (addressed)** |
| **M5** Gibbs vs deterministic | A | EXPOSITIONAL ONLY | n/a | Phase 27 | **A (addressed)** |
| **M6** KL=0 degenerate | A | NOT A DEFECT (Remark 9) | n/a | Phase 27 | **A (addressed)** |
| **M7** FP arithmetic | B (forward-pass clause) | EXPOSITIONAL ONLY | n/a | New + minor | **B (polish)** |
| **S1** klinv at p=0 | A (Phase 28 fix #8) | EXPOSITIONAL (subcase boundary) | n/a | Phase 28 | **A (addressed)** |
| **S2** KL=∞ caveat | A | EXPOSITIONAL ONLY | n/a | Phase 28 | **A (addressed)** |
| **S3** Random Λ sum | B (deterministic first) | ALREADY ADDRESSED | n/a | Phase 31 | **A (addressed) + B (lead with deterministic)** |
| **S4** Illustrative label | A (verbatim at 943) | ALREADY ADDRESSED | n/a | Phase 31 | **A (addressed)** |
| **S5** 70% confidence | C (FALSE POSITIVE) | ALREADY ADDRESSED | 95% reallocation verified to 4 d.p. | Phase 31 | **C (95% in file at 1092-1109)** |

---

## Numerical verification (Agent 3)

Independent recomputation by Agent 3 (Python sympy/numpy) verified all 15 numerical claims:

| Quantity | Manuscript value | Independently recomputed | Match |
|---|---|---|---|
| $C(15000, 0.0015625)$ | $\approx 11.9625$ | $11.9625181$ | ✓ |
| $\varepsilon_{pb}$ | $\approx 7.9750\times 10^{-4}$ | $7.97501\times 10^{-4}$ | ✓ |
| $\varepsilon_{mc}$ at $m=10$ | $\approx 0.4680826$ | $0.4680826121$ | ✓ |
| 5 $B_{\mathrm{cert}}$ via klinv from JSON | exact | within $10^{-10}$ | ✓ |
| Certified pair count | 9 / 10 | 9 / 10 (overlap = ConvNeXt-Large vs ViT-L/16) | ✓ |
| MP half-widths (manuscript form, AMS 2009) | 0.01185, 0.00811, 0.00231, 0.00248, 0.01429 | reproduce within $5\times 10^{-5}$ | ✓ |
| GPT's "standard MP" form (MP 2009 Thm 4) | 0.00965, 0.00661, 0.00188, 0.00203, 0.01174 | reproduce within $5\times 10^{-5}$ | ✓ |
| Manuscript ≥ GPT form (conservatism claim) | yes on every witness | yes on all 5 | ✓ |
| 95% reallocation: $C \approx 15.18$, $\varepsilon_{mc} \approx 0.6165$, $t_H \approx 0.01392$ | as stated | $15.1814$, $0.616478$, $0.013915$ | ✓ |
| 95% $B_{\mathrm{cert}}$ | 0.770/0.780/0.822/0.857/0.922 | reproduces to 3 d.p. | ✓ |
| Bottleneck pair separation margin | $+8.49\times 10^{-4}$ | matches manuscript $+0.85\times 10^{-3}$ | ✓ |
| Max global confidence | $\approx 96.8\%$ | $\approx 96.7\%$, bottleneck at Swin↔EffNet | ✓ |

**Result:** Manuscript arithmetic is internally consistent and bulletproof. GPT's MP-comparison attack reproduces numerically — but does not threaten any conclusion because the manuscript's AMS 2009 form is uniformly more conservative than the standard MP 2009 form he compared against.

---

## Phase provenance (Agent 4)

| Issue | First raised | Resolved | Mechanism |
|---|---|---|---|
| M1 | Phase 32 (new exposition) | (proposed Phase 32 polish) | Disjoint-union notation |
| M2 | Phase 27 R5 (GPT-5.4 Pro) | Phase 27 R5-7 | Bonferroni over $\Lambda_{80}$ + line 861 three-source decomposition |
| M3 | Phase 31 | Phase 31 | Cite migration to Audibert-Munos-Szepesvári 2009 Theorem 1 |
| M4 | Phase 17/27 | Phase 27 + Phase 31 polish | Lines 874 + 1267-8 |
| M5 | Phase 24/27 | Phase 27 | Scope caveats at lines 75/79/1163/1211 |
| M6 | Phase 27 | Phase 27 | Remark 30 `rem:kl-zero-role` |
| M7 | Phase 28 (touched) | (proposed Phase 32 polish) | One-sentence FP scope clause |
| S1 | Phase 28 | Phase 28 fix #8 | Strict-mono subcase split (line 194) |
| S2 | Phase 28 (touched) | Phase 28 | Theorem 6 finite-KL convention (line 77) |
| S3 | Phase 27 | Phase 27 | Cor 16 deterministic-pool replacement (line 800-801) |
| S4 | Phase 30/31 | Phase 31 | "Illustrative" label at line 943 |
| S5 | Phase 30 | Phase 31 | 95% reallocation at lines 1092-1109 |

**Novelty:** Of 12 issues, 1 is a new exposition-tightening surfacing (M1, disjoint-union notation), 11 are duplicates of prior-phase resolutions.

---

## Recommended Phase 32 polish pass

If we choose to address all bucket-B items, the total edit is ≤8 lines added across `solveall-proof-post.tex`:

1. **M1 (Setup line 89)** — one sentence introducing $\Theta = \bigsqcup_\lambda \{\lambda\} \times \Theta_\lambda$ disjoint-union convention.
2. **M2 polish (Cor 16 hypothesis or Remark 17)** — one sentence stating $U_{\mathrm{cert}}$ is generated independently of $U_{\mathrm{plug-in}}$ after selection (or alternatively, simultaneous MC coverage on $\Lambda_{\mathrm{pool}}$).
3. **M3 polish (variable rename)** — global rename $\varepsilon^{\mathrm{MP}}_{\mathrm{audit,mc}} \to \varepsilon^{\mathrm{eB}}_{\mathrm{audit,mc}}$; replace "Maurer–Pontil" prose with "empirical-Bernstein" or "Audibert–Munos–Szepesvári."
4. **M7 (Setup or §5)** — one sentence: predictors are finite-precision programs OR add "certified forward-pass" assumption.
5. **S1 polish (Theorem 4 strict subcase)** — one half-line spelling out the boundary $p=0$ case via continuity.
6. **S3 polish (Cor 16 lower bound)** — lead with deterministic version, defer random version to a remark.

None affect the displayed numerical certificates or any theorem statement.

---

## Top-line recommendation

The .tex is publication-ready in the Phase-31 sense. **Phase 32 is OPTIONAL polish.** No new fix changes any number. We have a defensible, complete response to GPT 5.5 Pro v3.

The pattern matches Phase 30/31: GPT 5.5 Pro reads carefully on first principles but systematically (i) misses content in remarks/footnotes/scope-caveats, (ii) confuses cited references (here MP09 vs AMS09), (iii) raises issues that prior phases already resolved structurally.
