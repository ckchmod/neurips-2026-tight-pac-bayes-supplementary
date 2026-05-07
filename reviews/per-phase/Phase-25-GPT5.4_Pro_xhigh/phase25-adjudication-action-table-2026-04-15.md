# Phase 25 adjudication action table — 2026-04-15

This is a Sisyphus-created adjudication note for the Phase 25 review:

- source review: `chatgptpro-5.4-4-14-2026.md`
- current proof note under audit: `../../solveall-proof-post.tex`

This note is based on a fresh second-pass comparison of the review against the
current TeX plus the current Route-A status notes.

## Overall adjudication

The Phase 25 review is directionally strong. Its most important theorem/proof
and empirical/theorem-interface criticisms were mostly correct for the reviewed
version of `solveall-proof-post.tex`.

At the time of that review, the proof note was therefore best viewed as:

- close to repairable,
- still carrying several real theorem/text mismatches,
- and still overclaiming solved-status at theorem level until the audit-side
  Route-A closure was completed and those manuscript mismatches were repaired.

## Update after the initial easy-fix pass

After the first easy/high-confidence repair pass on `../../solveall-proof-post.tex`,
the following items from the table below have been fixed or substantially reduced:

- Theorem 5 clamp-step proof bug,
- Theorem 14(II) `B_{\mathrm{cert}}` vs `B_{\mathrm{cert}}^{num}` mismatch,
- the incorrect printed `0.0102` threshold,
- the strongest incorrect claims in Remark 17,
- and the strongest conclusion overclaim.

The most important issues still open after that pass are:

- explicit audit-MC accounting/writing once the final theorem-level audit artifact exists,
- and the pending ARC audit-side closure itself.

## Update after the theorem-text consistency pass

After the subsequent theorem-text consistency pass across the proof note and the
full paper, the following previously open manuscript issues are now fixed in the
current TeX sources:

- Theorem 12 randomness/measurability scope is broadened to auxiliary
  certificate-side and audit-side randomness,
- Theorem 13 no longer relies on hidden common-budget/common-`\eta_{num}`
  assumptions; it is now stated directly in terms of `p_{cert}`,
  `\varepsilon_{pb}^{cert}`, and `\eta_{num}` ordering,
- the theorem-level witness section now spells out the no-fine-tuning
  prior/posterior construction explicitly, including `Q_\lambda = P_\lambda`
  and `\KL(Q_\lambda\|P_\lambda)=0`,
- and the criterion-3 closure wording now points explicitly to the exact-audit
  regime or the certified padded unrounded pairwise-separation check.

Accordingly, the main remaining Route-A issue is now the audit-side closure
artifact itself plus the final audit-accounting writeup that depends on that
artifact.

The table below should therefore be read historically: rows marked `FIXED IN
CURRENT SOURCES` were accurate Phase 25 criticisms of the pre-repair manuscript,
but they are no longer open after the later repair passes.

## Theorem-level rigor vs ordinary ML-paper empirical sufficiency

This distinction matters.

### Theorem-level rigor

At theorem level, the Phase 25 empirical concerns are real.

The current theorem-level witness still depends on the unresolved fork:

- exact audit Gibbs-risk evaluation, or
- Monte Carlo audit evaluation with sufficiently small certified audit-side
  padding.

The pending ARC high-precision audit is aimed exactly at this theorem-level
criterion-3 closure issue.

### Ordinary ML-paper empirical sufficiency

At ordinary ML-paper empirical-review level, the concern is much weaker.

The broader plug-in sweeps, non-vacuous results, and strong observed rank
structure already provide substantial empirical evidence in the normal ML-paper
sense. The pending ARC audit matters much more for proof-grade certification
than for ordinary empirical plausibility.

So:

- at ordinary ML-paper level, the empirical story is already much closer to
  acceptable,
- at theorem/proof level, the pending ARC audit still matters substantially.

## Action table

| Priority | Issue | Verdict | Severity | Main evidence | Would successful ARC audit resolve it? | Low-hanging? | Notes |
|---|---|---|---|---|---|---|---|
| P0 | Audit-side theorem-level criterion-3 closure is still pending | CORRECT | Critical | `../../solveall-proof-post.tex:900-916`; `../../route-a-audit-status-2026-04-08.md`; `../../route-a-crc-h100-setup-status-2026-04-09.md` | FULLY (if rerun succeeds) | No | This is the main remaining proof-side empirical/audit item. |
| P1 | Theorem 5 proof contains a false clamp inequality | FIXED IN CURRENT SOURCES | Closed | `../../solveall-proof-post.tex:177-182, 242-245` | NOT AT ALL | Yes | Accurate criticism of the pre-repair manuscript; repaired in the easy-fix pass. |
| P1 | Theorem 12 is too narrow about what randomness certificate values may depend on | FIXED IN CURRENT SOURCES | Closed | `../../solveall-proof-post.tex:417-426`; Theorem 5 uses MC randomness at `184, 225-229`; Theorem 14 uses Theorem 12 at `597-602` | NOT AT ALL | No | Accurate criticism of the pre-repair manuscript; theorem statement broadened to auxiliary non-audit and audit-side randomness. |
| P1 | Theorem 13 has hidden assumptions about common `\delta_{pb}` and common `\eta_{num}` | FIXED IN CURRENT SOURCES | Closed | `../../solveall-proof-post.tex:485-509`; especially `498` and `509` | NOT AT ALL | Medium | Accurate criticism of the pre-repair manuscript; theorem restated directly in terms of `p_{cert}`, `\varepsilon_{pb}^{cert}`, and `\eta_{num}` ordering. |
| P1 | Theorem 14(II) overstates polytime computation of `B_{\mathrm{cert}}` instead of `B_{\mathrm{cert}}^{num}` | FIXED IN CURRENT SOURCES | Closed | `../../solveall-proof-post.tex:552-553` vs `277-280, 290, 263-269` | NOT AT ALL | Yes | Accurate criticism of the pre-repair manuscript; repaired in the easy-fix pass. |
| P1 | Theorem 7 omits an explicit efficient-sampling assumption for `Q` | PARTIALLY CORRECT | Medium | `../../solveall-proof-post.tex:277-286, 294-300` | NOT AT ALL | Medium | Real algorithmic omission if one wants a truly general posterior-representation theorem. Less central than Theorems 5/12/13/14. |
| P1 | The `0.0102` five-witness padding threshold is wrong | FIXED IN CURRENT SOURCES | Closed | `../../solveall-proof-post.tex:717-719, 747-749`; printed Swin/EffB0 gap gives bottleneck `r < 0.0037` from rounded values | PARTIALLY | Yes | Accurate criticism of the pre-repair manuscript; text corrected. ARC can still certify pair counts directly from the rerun artifact. |
| P1 | The theorem-level witness section is under-specified about prior construction from `S_0` only | FIXED IN CURRENT SOURCES | Closed | `../../solveall-proof-post.tex:80, 519, 651-665` | NOT AT ALL | No | Accurate criticism of the pre-repair manuscript; the no-fine-tuning witness prior/posterior construction is now stated explicitly. |
| P1 | The theorem-level witness section is under-specified about exact-vs-MC audit Gibbs losses and resulting accounting | PARTIALLY FIXED / REMAINS OPEN AT AUDIT WRITEUP LEVEL | Medium | `../../solveall-proof-post.tex:700-709, 711-747, 771-778` | PARTIALLY / largely | Medium | The closure condition is now stated explicitly, but the final written accounting still depends on the rerun artifact if the audit remains MC-based. |
| P2 | The theorem-level probability accounting omits explicit audit-MC failure if audit losses are MC-approximated | REMAINS OPEN AT AUDIT WRITEUP LEVEL | Medium | `../../solveall-proof-post.tex:771-778` together with `700-709` | PARTIALLY | Medium | This is now mainly a final writeup/accounting item tied to the rerun artifact rather than a broad theorem-chain defect. |
| P2 | The witness values are not fully reconstructible/self-contained from the paper alone | PARTIALLY CORRECT | Medium | `../../solveall-proof-post.tex:665-678, 819-821`; no seeds/full-precision log in note | PARTIALLY / largely | Medium | ARC rerun plus saved artifacts helps a lot, but the note itself is still not fully self-contained. |
| P2 | The empirical section blurs `B_{\mathrm{cert}}` vs `B_{\mathrm{cert}}^{num}` | PARTIALLY CORRECT | Medium | `../../solveall-proof-post.tex:107, 261-269, 667-678` | NOT AT ALL | Yes | Real notation/communication issue, though the distinction is present elsewhere in the note. |
| P2 | Remark 17 uses the wrong certificate variable (`\hat L` instead of `\hat L^{(m)}`) and treats `L_\mathcal D` as if directly observable | FIXED IN CURRENT SOURCES | Closed | `../../solveall-proof-post.tex:857-864` | NOT AT ALL | Yes | Accurate criticism of the pre-repair manuscript; repaired in the easy-fix pass. |
| P2 | Possible family-selection / post-hoc search issue for the 5-model witness family | PARTIALLY CORRECT | Medium | `../../solveall-proof-post.tex:651-665, 812-815` | NOT AT ALL | No | Real concern unless the selection protocol is clarified; conditional rather than directly contradicted by current text. |
| P2 | The conclusion still overclaims solved-status | FIXED IN CURRENT SOURCES | Closed at manuscript-text level | `../../solveall-proof-post.tex:872-920`; compare `../../route-a-audit-status-2026-04-08.md` and `../../route-a-crc-h100-setup-status-2026-04-09.md` | PARTIALLY | Yes | Accurate criticism of the pre-repair manuscript; the remaining open item is now the explicit audit-side closure condition itself, not the old conclusion wording. |
| P3 | The final displayed simultaneous confidence is only `0.70` | CORRECT but non-fatal | Low-Medium | `../../solveall-proof-post.tex:771-778` | NOT AT ALL | Yes | Mathematically valid, but presentation should be calibrated carefully. |
| P3 | Theorem 10 strictness / wording points are small but real polish items | PARTIALLY CORRECT | Low | `../../solveall-proof-post.tex:353-364, 378-390` | NOT AT ALL | Yes | Worth cleaning, but not the main blocker. |

## What the ARC audit would actually fix

If the pending high-precision ARC audit succeeds, it should directly resolve the
main theorem-level empirical/audit concern by providing:

- explicit audit-side Monte Carlo uncertainty accounting,
- saved draw-level audit losses,
- a reproducible artifact for the five-witness rerun,
- and a direct answer as to whether the theorem-level five-witness Kendall claim
  survives proper audit padding.

What it would not solve by itself in the pre-repair manuscript:

- any future mismatch between the rerun artifact and the manuscript writeup,
- final explicit audit-side Monte Carlo accounting if the rerun remains MC-based,
- and any packaging/exposition work still needed to present the rerun results cleanly.

So ARC remains necessary for full theorem-level closure, but many of the independent manuscript-side defects identified by Phase 25 have already been repaired.

## Most defensible current one-sentence status statement

After the later repair passes, the current proof note is substantially more rigorous than the reviewed Phase 25 version: the main remaining Route-A issue is the theorem-level audit-side closure artifact together with the final audit-accounting writeup that depends on that artifact.

## Suggested order of work

1. keep the pending ARC audit on the list as the main empirical/theorem-interface
   closure task,
2. preserve the theorem-text repairs already made,
3. update the final audit-accounting wording once the rerun artifact exists,
4. then run an end-to-end math consistency pass again.
