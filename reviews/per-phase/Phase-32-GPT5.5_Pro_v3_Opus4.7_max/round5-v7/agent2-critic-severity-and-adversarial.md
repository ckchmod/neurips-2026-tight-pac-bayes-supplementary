# Agent 2 — Critic / Adversarial Severity Assessment (Phase 32 round 5, v7)

**Verdict:** REVISE.
**Pre-commitment hit rate:** 6.5/7 of v7's directions predicted before reading.
**Bottom line:** v7's "close to coherent under stated idealizations" endorsement is *warranted*. Of v7's 7 issues: 4 GENUINE, 1 FALSE-POSITIVE (4th confirmation), 1 POLISH, 1 GENUINE-MINOR. Plus 2 v7-missed own-gaps. After fixing Issues 1, 3, 7, the only remaining "mostly" hedge in v7's bottom line can be dropped.

---

## Issue-by-issue adjudication

### Issue 1 — Cor 16 statement `(S_0,S_1,U)` ambiguity → **GENUINE / MAJOR / r3-r4 polish-drift**

- Line 802 statement: `selected by a rule measurable with respect to $(S_0,S_1,U)$` — ambiguous because Master Theorem (line 692) defines `U` as the aggregate certificate-computation randomness which absorbs $U_{\mathrm{cert}}$.
- Line 841 proof body: `\mathcal F_{\mathrm{sel}}=\sigma(S_0,S_1,U_{\mathrm{plug-in}})` — already correct.
- The deterministic worst-case branch is unharmed by broad `U` (it union-bounds over $\Lambda_{\mathrm{pool}}$); the tighter $D_{mc}$ branch is the one that needs `U_{plug-in}`-only freshness, and that conditioning IS already explicit on line 802 itself — but the statement clause is sloppy.
- Real severity: MAJOR not CRITICAL. Mechanical 1-line fix per file.
- Self-introduced via r3-r4 polish: confirms the project-memory pattern.

### Issue 2 — Cor 16 audit hypothesis explicit → **GENUINE / MINOR / hygiene**

- Cor 16 statement says "the conclusions of Theorem 15 hold for $\Lambda$" — defensible reading of inheritance.
- Tower step `\Pr(E_{audit}^c\mid S_0)\le\alpha` (line 833) uses uniform-in-$U$ hypothesis non-trivially.
- Math is sound; v7 wants explicitness. r3 audit construction guarantees uniformity ($U_{\mathrm{audit}}\perp T\mid (S_0,S_1)$, line 940).
- One-clause add to Cor 16 statement.

### Issue 3 — `\delta_{num,\lambda}\equiv 10^{-10}` typo → **GENUINE / MAJOR / two-char fix in two places**

- Proof note line 845: `\delta_{num,\lambda}\equiv 10^{-10}, so D_{mc}=5(0.025+10^{-10})\approx 0.125`
- Main paper line 529: `for the witness, D_{mc}=5(0.025+10^{-10})\approx 0.125`
- Setup §2 line 139 (post) / line 188 (paper) already says `\delta_{num}=0` for deterministic bisection.
- $5\times 10^{-10}$ is numerically inconsequential, but $\delta_{num}$-as-probability vs $\eta_{num}$-as-tolerance is a real semantic conflation.
- Budget table line 1170 already uses `\delta_{num,\lambda}=0` correctly.
- $D_{mc}=0.125$ exactly with the corrected $\delta_{num}=0$, so the 70% floor $1-0.125-0.125-0-0.05=0.70$ reproduces.
- Two-line fix per file.

### Issue 4a — JSON Maurer-Pontil → **FALSE POSITIVE / 4th confirmation**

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

ZERO Maurer-Pontil tokens. v7 is reading either a cached copy from an earlier round, a pre-r1 stale upload, or confabulating from v6 conversation history. The labels v7 quotes (`audit_mc_half_width_maurer_pontil`, `audit_interval_maurer_pontil`, `certification_maurer_pontil_authoritative`) DO NOT EXIST in our actual file in any commit since r1.

**Defensive options:** rename JSON + add `created_at_utc` header (forces v8 to re-fetch). Recommend: keep filename for proof-text reproducibility, just add `created_at_utc` and write a one-paragraph diagnostic in the v7 response.

### Issue 4b — JSON salt/plugin/U_cert/U_audit fields not literally logged → **GENUINE / MINOR / .tex over-claim survives r4**

- v7 is right that JSON has `b_0=123` master + per-shard 32-bit integer audit seeds, NOT explicit `salt`/`plugin`/`U_cert`/`U_audit` keys.
- r4 *partially* downscoped this in the appendix at line 1348: "the logged SHA-256 streams are an implementation of the ideal-randomness assumption used to reproduce the realized experiment bit-for-bit, not a measure-theoretic proof of independence."
- BUT line 940 still says: `"cf.\ Appendix~\ref{app:witness-manifest} for the salt structure"` — appendix does not log a salt structure.
- Fix: drop "cf. Appendix for the salt structure" or weaken to "see Appendix for master seed and per-shard seed log".

### Issue 5 — Selection-rule reproducibility → **GENUINE / MINOR-to-MAJOR / one-table fix**

- Line 910 names the outcome (ConvNeXt-Large, ViT-L/16, Swin-Tiny, EfficientNet-B0) but doesn't show the architecture-family map $\mathcal A_{10}\to\{4 families\}$ or per-architecture plug-in $B_{\kl}^{\mathrm{Ma}}$ values.
- JSON has 5 `family` fields; reproducibility IS in the artifact.
- Fix: add a 10-row architecture-table to Appendix~\ref{app:witness-manifest} with plug-in values from JSON. ~12-15 LaTeX lines.
- MAJOR for self-contained-document standards, MINOR for existential closure. Worth doing.

### Issue 6 — Line 954 disjointness phrasing → **POLISH / NOT-MAJOR**

- Line 678 already says: "we do not separately establish that every public-checkpoint engineering choice ... is uninfluenced by ImageNet-1K validation performance --- that condition is part of the idealization."
- Line 954: "Under the standard ML-theory idealization that ImageNet-1K is a sample from a population distribution, disjointness of the train/val realized index sets is taken under this idealization to yield independence" — slight overreach; disjointness alone does NOT yield independence.
- One-sentence fix: replace "disjointness of the train/val realized index sets is taken under this idealization to yield independence" with "Assumption~\ref{ass:prior-independence} renders the corresponding random variables independent under the population idealization; we do not separately argue independence from disjointness alone."

### Issue 7 — Overfull boxes → **GENUINE / MINOR / r4 verifier was wrong**

I just compiled `solveall-proof-post.tex` from the current commit. Log shows 11 overfull boxes including:

```
Overfull \hbox (66.85378pt too wide) detected at line 895
Overfull \hbox (13.13171pt too wide) detected at line 1151
Overfull \hbox (60.77043pt too wide) detected at line 1266
```

EXACTLY at the lines v7 cited. r4's "overfull-free" claim was false; r4 verifier read a stale log. v7 is observing real defects.

Other overfull boxes:
- 2.88pt at lines 133-134
- 10.55pt at lines 670-671
- 8.49pt at lines 878-879
- 4.29pt at lines 915-916
- 1.15pt at lines 1097-1099
- 28.64pt at lines 1184-1186
- 1.42pt at lines 1270-1272

Fix: wrap long display equations in `\resizebox` or restructure. ~30 minutes of LaTeX hygiene.

---

## v7-missed own-gaps

### Gap A — Line 51 introduction `(S_0,S_1,U_plug-in)`-measurable restriction
States $\Lambda_{\mathrm{Img}}^{(5)}$ is `(S_0,S_1,U_{plug-in})`-measurable — true for *indices*, but the *ranking values* $B_{\mathrm{cert}}(\lambda)$ are $\sigma(S_0,S_1,U_{plug-in},U_{cert})$-measurable per line 910. Statement-level micro-mismatch v7 should have caught.

### Gap B — Line 940 `salt structure` claim
"cf. Appendix~\ref{app:witness-manifest} for the salt structure" — appendix does NOT log salts as JSON fields. r3 over-claim survives r4. Same family of fix as Issue 4b.

---

## Severity-prioritized fix list

| # | Issue | Class | Severity | Files | LoC |
|---|-------|-------|----------|-------|-----|
| 3 | `\delta_{num,\lambda}\equiv 10^{-10}` typo | GENUINE | MAJOR | both .tex (lines 845/529) | 1 line each |
| 1 | Cor 16 `U` → `U_{plug-in}` | GENUINE | MAJOR | both .tex (Cor 16 statement + Remark no-posthoc) | 2 lines each |
| 7 | 11 overfull boxes incl. lines 895, 1151, 1266 | GENUINE | MINOR-presentation | post.tex | ~10 lines |
| Gap-A | Line 51 intro `(S_0,S_1,U_plug-in)`-measurable | OWN-GAP | MINOR | both .tex | 1 line each |
| Gap-B | Line 940 `salt structure` over-claim | OWN-GAP | MINOR | both .tex | 1 line each |
| 4b | Appendix (already partially fixed) | GENUINE | MINOR | both .tex | 1 line each |
| 5 | Architecture-to-family table | GENUINE | MINOR-MAJOR | post.tex / paper.tex | ~12-15 lines |
| 2 | Cor 16 audit hypothesis explicit | GENUINE | MINOR | both .tex line 802 | 1 clause each |
| 6 | Line 954 disjointness phrasing | POLISH | MINOR | both .tex | 1 sentence each |
| 4a | JSON Maurer-Pontil | FALSE-POSITIVE | n/a | n/a | 0 |

**Mandatory:** Issues 1, 3, 7 → 6 LaTeX edits + ~10 lines overfull-fixing.
**Recommended:** Issues 2, 4b, 5, 6, Gap-A, Gap-B → ~25 LaTeX lines.
**Total:** ~30 lines + 1 optional table. Zero numerical changes.

---

## v8 forecast

- v7 retraction probability for v8: **75-85%** assuming Issues 1, 3, 7 fixed.
- v8 endorsement of solved-status (narrow scope): **88-92%**.
- v8 may be the closure round.
- Pattern: every round catches new self-introduced polish defects. v8 will likely catch 1-2 fresh ones from r5 polish; recommend pre-commit grep checks on `(S_0,S_1,U)` without `_{plug-in}` suffix, `\delta_{num}.*10^{-10}`, `\bsalt\b` in `.tex`.
