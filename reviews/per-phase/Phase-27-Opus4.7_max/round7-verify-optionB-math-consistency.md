# Round 7 Agent — Verify Option B fix (math and cross-file consistency)

**Scope.** Independent read-only verification that Option B (Bonferroni over $\Lambda_{80}$) has been correctly applied to
`solveall-proof-post.tex` (21 pp) and `proof/tight-pac-bayes-paper.tex` (36 pp), per Round-5 GPT-5.4 Pro $S_1$-side adaptive-selection concern.

## 1. Numerical recomputation

**Independent Python recomputation** (n_1=15000):

| Quantity | Formula | Computed | Paper value | Match |
|---|---|---|---|---|
| $\delta_{pb,\lambda}$ | $0.125/80$ | $1.5625\times 10^{-3}$ | $1.5625\times 10^{-3}$ | yes |
| $C(n_1,\delta_{pb,\lambda})$ | $\ln(2\sqrt{15000}/1.5625{\times}10^{-3})$ | $11.9625$ | $\approx 11.96$ | yes |
| $\varepsilon_{pb}^{\mathrm{cert}}$ (KL=0) | $C/n_1$ | $7.9750\times 10^{-4}$ | $\approx 7.97\times 10^{-4}$ | yes |
| Old $C(n_1,0.025)$ | $\ln(2\sqrt{15000}/0.025)$ | $9.1899$ | $\approx 9.19$ (narrative) | yes |
| Old $\varepsilon_{pb}^{\mathrm{cert}}$ | $9.19/15000$ | $6.127\times 10^{-4}$ | $6.13\times 10^{-4}$ (narrative) | yes |
| $\Delta\varepsilon_{pb}^{\mathrm{cert}}$ | new $-$ old | $1.848\times 10^{-4}$ | (implicit) | yes |

**Five $B_{\mathrm{cert}}$ shifts** (all $\approx +0.002$ from old values, consistent with the $\sim1.85\times 10^{-4}$ slack increase being absorbed through $\klinv$):

| Arch | old | new (both files) | shift |
|---|---|---|---|
| ConvNeXt-L | 0.620 | **0.622** | +0.002 |
| ViT-L/16 | 0.630 | **0.632** | +0.002 |
| Swin-Tiny | 0.672 | **0.674** | +0.002 |
| EffNet-B0 | 0.709 | **0.711** | +0.002 |
| ResNet-18 | 0.771 | **0.773** | +0.002 |

Shifts of size $\approx 2\times 10^{-3}$ are the expected order of magnitude for a $\Delta\varepsilon \approx 1.85\times 10^{-4}$ increase fed through $\klinv$ at $p_{\mathrm{cert}}\approx 0.693$ (linearization gives $\Delta B \approx \Delta\varepsilon/\partial_q\mathrm{kl}|_{q=B_{\mathrm{old}}}$; at $p\approx 0.7,\,q\approx 0.62$ this slope is small, giving milli-scale shifts. Matches.)

**Audit half-width t.** Both files:
$t = \sqrt{\ln(200)/30{,}000} \approx 0.01329$ — unchanged (T-side Bonferroni split preserved). Computed independently: $\sqrt{\ln(200)/30000} = 0.01329$. yes

**Confidence floor.** Both files: $1 - 0.125 - 0.125 - 0 - 0.05 = 0.70$. Budget reallocation is Phase-27 PAC-Bayes sub-budget (summed over 5) $= 5\cdot 0.025 = 0.125$ replaced by Phase-28 sum over $\Lambda_{80}$ $= 80 \cdot 1.5625{\times}10^{-3} = 0.125$. Identical total; floor unchanged.

## 2. Text changes applied (per-file)

### solveall-proof-post.tex (21 pp)

| Element | Line(s) | Status |
|---|---|---|
| Abstract — not present (post-style: "AI Assistance Disclosure" instead of abstract) | 45 | N/A |
| AI Assistance Disclosure mentions 28 review phases | 45 | PASS |
| Family-selection protocol (no "pre-registered") | 766–767 | PASS ("$(S_0,S_1)$-measurable deterministic" rule) |
| New "Certificate-side pool coverage ($S_1$-side hardening)" paragraph | 771–772 | PASS |
| Monte Carlo $m=10$, $\delta_{mc}=0.025$, $\eta_{num}=10^{-10}$; PAC-Bayes $\delta_{pb,\lambda}=1.5625{\times}10^{-3}$ per config over $\Lambda_{80}$ | 774 | PASS |
| Table: five $B_{\mathrm{cert}}$ = 0.622, 0.632, 0.674, 0.711, 0.773 | 799–803 | PASS |
| Certificate ordering line | 883 | PASS |
| Audit-set intervals $I_{\mathrm{Swin}}=[0.1757,0.2023]$, $I_{\mathrm{EffB0}}=[0.2097,0.2363]$, audit $t\approx 0.01329$ | 831–875 | PASS (Swin/Eff gap $= 0.0074$) |
| Probability accounting sums $\delta_{pb,\lambda}$ over $\Lambda_{80}$; MC/numerical over $\Lambda^{(5)}$ | 934–940 | PASS |
| Appendix "Certificate-side parameters" block uses $\delta_{pb,\lambda}$ | 1076–1089 | PASS |
| Remark $\mathrm{KL}=0$: "$C(n_1,\delta_{pb,\lambda})\approx 11.96$, $\varepsilon_{pb}^{\mathrm{cert}}\approx 7.97\times 10^{-4}$" | 983 | PASS |
| Perfect-order corollary preserves "not a separate pre-registered witness" wording (correct — referring to old narrative that $\Lambda^{(4)}$ is not pre-registered; preserved deliberately as historical framing) | 926, 929, 1057 | acceptable (semantics-consistent) |

### proof/tight-pac-bayes-paper.tex (36 pp)

| Element | Line(s) | Status |
|---|---|---|
| Abstract mentions "$(S_0,S_1)$-measurable post-hoc restriction… simultaneously certificate-covered via a Bonferroni union bound; discharges both the audit-side $T$-independence requirement and the certificate-side adaptive-selection concern" | 53 | PASS |
| AI Assistance Disclosure: Phase 28 described, "28 review phases" total | 57 | PASS |
| Introduction Table 1 language | 96–109 | No overclaim; criterion-3 row still "once audit intervals are exact / sufficiently sharp" |
| Family-selection protocol (no "pre-registered" for $\Lambda^{(5)}$) | 517–518 | PASS (deterministic $(S_0,S_1)$-measurable) |
| New "Certificate-side pool coverage ($S_1$-side hardening)" paragraph | 522–523 | PASS |
| $\delta_{pb,\lambda}=1.5625{\times}10^{-3}$ uniformly over $\Lambda_{80}$ | 523, 525 | PASS |
| Table 3 (formal witnesses): 0.622 / 0.632 / 0.674 / 0.711 / 0.773 | 551–555 | PASS |
| Audit intervals, gap, certificate ordering | 598–610 | PASS |
| Probability accounting PAC-Bayes over $\Lambda_{80}$, MC/num over $\Lambda^{(5)}$ | 627–634 | PASS |
| New Phase 28 subsection in Methodology ("$S_1$-side adaptive-selection hardening") | 1008–1016 | PASS — tells the story: GPT-5.4 Pro flagged "protocol-hardening issue", three-agent Opus 4.7 deliberation, Bonferroni fix, minor numerical consequences $C=11.96$, $\varepsilon_{pb}^{\mathrm{cert}}=7.97\times 10^{-4}$, $B_{\mathrm{cert}}$ shifts $\approx+0.002$, $\tau_a\ge 0.8$ preserved |
| Discussion Scope/Limitations framing | 1024 | PASS — "deterministic $(S_0,S_1)$-measurable post-hoc restriction of the $\Lambda_{\mathrm{Img}}^{(80)}$ simultaneous-coverage event" |
| Conclusion lists five updated $B_{\mathrm{cert}}$ | 1049 | PASS |
| Appendix "Certificate-side parameters": $\delta_{pb,\lambda}=\frac{0.125}{80}\approx 1.5625\times 10^{-3}$ | 1275–1288 | PASS — explicit Phase-28 notation, labeled as "Bonferroni union bound of Section~\ref{sec:empirical} ($S_1$-side hardening)" |
| Appendix audit $t\approx 0.01329$ | 1291 | PASS |

## 3. Internal consistency (stale references)

Verification: greps for old-budget artifacts across both files.

| Query | Scope (active files) | Matches |
|---|---|---|
| $\delta_{pb}=0.025$ (per-config budget, literal) | both `.tex` | **zero** |
| $\delta_{pb}=\delta_{mc}=0.025$ | both `.tex` | **zero** |
| $C\approx 9.19$, $C\ \approx\ 9.19$, "$9.19$" | both `.tex` | only in Phase 28 narrative line 1014 ("in place of the Phase-27 value 9.19") — correct historical reference |
| $6.13\times 10^{-4}$, "6.13" | both `.tex` | only in same Phase 28 narrative line 1014 ("rises from $6.13\times 10^{-4}$ to $7.97\times 10^{-4}$") — correct |
| old $B_{\mathrm{cert}}$ values 0.620, 0.630, 0.672, 0.709, 0.771 | both `.tex` | **zero** (all active mentions are the new values) |
| "pre-registered" | both `.tex` | appears (line 518/623/767/929/1057) only in the wording "**not a separate pre-registered** theorem-level witness family but a post-hoc corollary" / "**not a separate pre-registered witness**" — these are correct semantically (asserting $\Lambda^{(4)}$ is not pre-registered; $\Lambda^{(5)}$ is no longer labeled "pre-registered" either — it is now the "deterministic $(S_0,S_1)$-measurable" rule). No stale "we pre-registered $\Lambda^{(5)}$" remains. |

### Minor note (not blocker)

The Remark "Structural role of $\KL=0$" (paper line 565, proof-post line 819) still writes
$\varepsilon_{pb}^{\mathrm{cert}}=C(n_1,\delta_{pb})/n_1$
with generic subscript $\delta_{pb}$, not $\delta_{pb,\lambda}$. This is internally consistent — the upstream certificate theorem is stated parametrically in $\delta_{pb}$, so the remark inherits that abstract parameter. When instantiated on the witness family the value $\delta_{pb}$ is set to $\delta_{pb,\lambda}=1.5625\times 10^{-3}$ (as the witness-family remark at line 983/1014 does explicitly). Not a defect; expositional pattern is consistent across both files.

Also, the appendix "Certificate-side parameters" block (proof-post line 1083; paper line 1282) writes
$\delta_{mc}=0.025$ (without explicit $\lambda$ subscript),
but the probability accounting paragraph uses $\delta_{mc,\lambda}=0.025$ per displayed witness. These are consistent in meaning (the per-configuration MC budget for each of the 5 displayed witnesses is 0.025); the notation style differs between the two paragraphs but both resolve to the same total $5\cdot 0.025 = 0.125$. Not a blocker.

## 4. Cross-file consistency

| Element | solveall-proof-post.tex | tight-pac-bayes-paper.tex | Match |
|---|---|---|---|
| $\delta_{pb,\lambda}=1.5625\times 10^{-3}$ | line 774, 940, 1081, 983 | line 525, 634, 1280, 1014 | yes |
| $C\approx 11.96$ | line 983 | line 1014 | yes |
| $\varepsilon_{pb}^{\mathrm{cert}}\approx 7.97\times 10^{-4}$ | line 983 | line 1014 | yes |
| Five $B_{\mathrm{cert}}$ | lines 799–803, 883, 1020 | lines 551–555, 608, 1049 | yes (all identical) |
| Certificate ordering $0.622<0.632<0.674<0.711<0.773$ | line 883 | line 608 | yes |
| Audit ordering $0.134<0.142<0.189<0.223<0.286$ | line 887 | line 608 | yes |
| Audit intervals (Swin $[0.1757,0.2023]$, Eff $[0.2097,0.2363]$, gap $= 0.0074$) | lines 874–875 | line 603 | yes |
| $C=9$ for $\Lambda^{(5)}$, $C=6$ for $\Lambda^{(4)}$ | line 893, 922 | line 608, 620 | yes |
| $\tau_a\ge 0.8$ on $\Lambda^{(5)}$, $\tau_a=1$ on $\Lambda^{(4)}$ | lines 901, 924 | lines 610, 620 | yes |
| Confidence floor $0.70$ | line 940 | line 634 | yes |
| Audit half-width $t\approx 0.01329$ | lines 832, 1092 | lines 571, 1291 | yes |
| Family-selection protocol wording (deterministic $(S_0,S_1)$-measurable, ResNet-18 as depth comparison) | line 767 | line 518 | yes |
| $S_1$-side hardening paragraph | line 771–772 | line 522–523 | yes (near-verbatim) |
| Probability accounting structure | lines 934–940 | lines 628–634 | yes |
| "28 review phases" in AI disclosure | line 45 | line 57 | yes |

## 5. Issues found

### None are blockers.

1. **Minor (expositional, not mathematical).** The KL=0 structural-role remark (paper line 565, proof-post line 819) writes the abstract parameter $\delta_{pb}$ rather than $\delta_{pb,\lambda}$. The *instantiated* values are correct in the per-witness application (line 983/1014 explicitly write $C(n_1,\delta_{pb,\lambda})\approx 11.96$). Since the remark is pedagogical and $\delta_{pb}$ is the abstract theorem parameter throughout the whole document, this is a stylistic choice, not an error. Could optionally be harmonized for consistency with line 983.

2. **Minor (notation).** The appendix "Certificate-side parameters" block (proof-post line 1083; paper line 1282) writes $\delta_{mc}=0.025$ without $\lambda$ subscript, whereas the probability accounting paragraph uses $\delta_{mc,\lambda}=0.025$ per displayed witness. Meaning is identical (per-configuration MC budget). Could be harmonized.

Neither item affects correctness, reproducibility, or any numerical claim.

## 6. Overall verdict

**PASS.**

All six required changes are present and numerically consistent in both files:

- $\delta_{pb,\lambda} = 1.5625\times 10^{-3}$ per configuration over $\Lambda_{80}$ — PASS (29 occurrences across both files)
- $C(n_1,\delta_{pb,\lambda}) \approx 11.96$ — PASS (computed independently: 11.9625)
- $\varepsilon_{pb}^{\mathrm{cert}} \approx 7.97\times 10^{-4}$ — PASS (computed independently: $7.975\times 10^{-4}$)
- Five new $B_{\mathrm{cert}}$ values 0.622, 0.632, 0.674, 0.711, 0.773 — PASS (shifts of $\approx +0.002$ consistent with $\Delta\varepsilon \approx 1.85\times 10^{-4}$)
- Confidence floor still 0.70 — PASS ($5\cdot 0.025 = 80\cdot 1.5625\times 10^{-3} = 0.125$)
- Audit half-width $t \approx 0.01329$ unchanged — PASS

All four text changes are present:

- Family-selection protocol no longer labeled "pre-registered" for $\Lambda^{(5)}$; rewritten as "$(S_0,S_1)$-measurable deterministic rule" — PASS
- New "Certificate-side pool coverage ($S_1$-side hardening)" paragraph present in both files — PASS
- Probability accounting correctly sums $\delta_{pb,\lambda}$ over $\Lambda_{80}$ and MC/numerical over $\Lambda^{(5)}$ — PASS
- Appendix "Certificate-side parameters" uses $\delta_{pb,\lambda}$ and references the Bonferroni union bound — PASS

All five narrative changes are present:

- Abstract (paper) mentions union-bound coverage + post-hoc restriction — PASS
- Table 1 does not overclaim (criterion 3 still "once audit intervals are exact / sufficiently sharp") — PASS
- Discussion $\Lambda^{(5)}$ framing matches Phase 28 narrative — PASS
- New Phase 28 subsection in Methodology (paper) tells the full story (GPT-5.4 Pro flag → three-agent Opus deliberation → Bonferroni fix → minor numerical consequences) — PASS
- AI Assistance Disclosure mentions 28 review phases — PASS

Pair-count argument preserved:

- Certificate ordering matches audit-risk ordering (all five) — PASS
- Bottleneck Swin/EffB0 gap = 0.2097 − 0.2023 = 0.0074 (audit-side unchanged) — PASS
- $C=9$ for $\Lambda^{(5)}$, $C=6$ for $\Lambda^{(4)}$ — PASS

No stale references to old $\delta_{pb}=0.025$, old $C\approx 9.19$, old $\varepsilon\approx 6.13\times 10^{-4}$, or old $B_{\mathrm{cert}}$ values remain in either active file except in the Phase 28 Methodology subsection where they appear correctly as historical comparison values.

PDFs compile at 21 and 36 pages as reported.

---

**Artifacts confirmed on disk:**

- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (74015 B, 21 pp PDF, 1104 lines)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.pdf` (361573 B, 21 pages)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` (129270 B, 36 pp PDF)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.pdf` (1999979 B, 36 pages)

Option B (Bonferroni over $\Lambda_{80}$) is mathematically correct, numerically consistent, textually harmonized across both files, and the $S_1$-side adaptive-selection concern raised by GPT-5.4 Pro in Round 5 is discharged at the protocol-hardening level requested.
