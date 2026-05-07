# Phase 32 Round 5 (v7) — Verifier Ground-Truth Report

**Verifier:** Claude Opus 4.7 (1M)
**Mode:** Exhaustive ground-truth verification of GPT 5.5 Pro v7 review claims
**Sources verified against:**
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (114,173 B, mtime 2026-04-25 09:38)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` (166,477 B, mtime 2026-04-25 09:38)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/figures/sisyphus_route_a_final_audit_v2.json` (1,896,477 B, mtime 2026-04-25 06:41)
- Fresh build log `/tmp/build3.log` (3 pdflatex passes, 30-page PDF, 508,453 B, generated 2026-04-25 10:21)

---

## Verdict at a glance

| # | v7 issue | v7 says | ground truth | verdict |
|---|----------|---------|--------------|---------|
| 1 | Cor 16 statement uses ambiguous $U$ | open | post.tex L802 + paper.tex L508 still write `(S_0,S_1,U)`, not `(S_0,S_1,U_{\mathrm{plug-in}})` | **CONFIRMED** |
| 2 | Cor 16 statement omits explicit audit hypothesis | open | Cor 16 statement (post 800–811, paper 506–517) does **not** restate the audit hypothesis; proof body invokes it (post 831, paper 525) | **CONFIRMED** |
| 3 | $\delta_{num,\lambda}\equiv 10^{-10}$ confused with $\eta_{num}$ | open | post.tex L845 and paper.tex L529 both write `δ_{num,λ}≡10^{-10}` and `D_mc=5(0.025+10^{-10})≈0.125` | **CONFIRMED** |
| 4a | JSON has stale Maurer-Pontil labels | claim: yes | actually 0 occurrences of "maurer/pontil"; the artifact uses "Audibert-Munos-Szepesvari" / `empirical_bernstein` consistently | **FALSIFIED (artifact already clean)** |
| 4b | JSON missing salt/plugin/U_cert/U_audit fields | claim: yes | confirmed: 0 occurrences of `salt`, `plugin`, `U_cert`, `U_audit`, `master.seed`; logs `b_0=123` as `seed` and per-shard derived seeds — but no per-stream domain-separation field | **CONFIRMED (partial)** |
| 5 | Selection rule not fully reproducible from text | open | architecture-family map present in 2 spots in each .tex; JSON logs 5 `"family"` entries on output but no per-architecture plug-in $B_{\kl}^{\mathrm{Ma}}$ inspection table | **CONFIRMED (partial)** |
| 6 | Line 954 hard fact-claim re checkpoint independence | open | post.tex L954 still asserts "trained exclusively on the disjoint ImageNet-1K training split, with no validation-set leakage and no validation-trained distillation" with idealization caveat; not yet softened to assumption | **CONFIRMED (partially mitigated by Assumption 21 idealization clause at L678)** |
| 7 | Overfull boxes still around L895/1151/1266 | open | 10 overfull boxes, exactly at 133/670/878/**895**/915/1097/**1151**/1184/**1266**/1270 | **CONFIRMED** |
| 9 | Numerical reverification | claim: matches | computed from p_cert table → 5/5 endpoints exact at 70%, 5/5 endpoints exact at 95% | **CONFIRMED** |

---

## Item 1 — Cor 16 statement uses ambiguous $U$

**v7 claim (lines 101–115):** Cor 16 still says the rule is measurable w.r.t. `(S_0,S_1,U)`; should say `σ(S_0,S_1,U_plug-in)`.

**Check command:** `grep -F "(S_0,S_1,U)" solveall-proof-post.tex proof/tight-pac-bayes-paper.tex`

**Output (relevant hits):**
- `solveall-proof-post.tex:802` (Cor 16 statement): "selected by a rule measurable with respect to $(S_0,S_1,U)$"
- `proof/tight-pac-bayes-paper.tex:508` (Cor 16 statement): same
- `solveall-proof-post.tex:743` (Master Theorem trailing remark): "selected by a rule measurable with respect to $(S_0,S_1,U)$"
- `proof/tight-pac-bayes-paper.tex:503` (Master Theorem trailing remark): same
- `solveall-proof-post.tex:850` (Remark `no-posthoc`): "$(S_0,S_1,U)$-measurable rule"
- `proof/tight-pac-bayes-paper.tex:534` (Remark `no-posthoc`): same

The proof body at L841 (post) / L529 (paper) does say `F_sel = σ(S_0,S_1,U_plug-in)`, but the **statement** of Cor 16 keeps the ambiguous $U$.

**Verdict: CONFIRMED.** All three statement-level mentions still say $U$, not $U_{\mathrm{plug-in}}$. The empirical instantiation (post L910, paper L614) **does** use $U_{\mathrm{plug-in}}$, so the inconsistency is statement-vs-instantiation.

---

## Item 2 — Cor 16 statement omits explicit audit hypothesis

**v7 claim (lines 117–125):** Cor 16 invokes the audit-event hypothesis at proof L831–833 but the statement does not say it must hold for the realized random Λ.

**Check command:** Read post.tex 800–811 (Cor 16 statement) and paper.tex 506–517.

**Output (statement, post.tex 800–811):**
> Let $\Lambda_{\mathrm{pool}}$ be a deterministic finite candidate family with simultaneous PAC-Bayes coverage…  Let $\Lambda \subseteq \Lambda_{\mathrm{pool}}$ be a (possibly random) finite subfamily selected by a rule measurable with respect to $(S_0,S_1,U)$, applied before the audit sample $T$ is inspected. Assume further that the certificate-side Monte Carlo randomness $U_{\mathrm{cert}}$ used to compute $\{B_{\mathrm{cert}}(\lambda):\lambda\in\Lambda\}$ is generated independently of the selection-rule randomness $U_{\mathrm{plug-in}}$ … Then the conclusions of Theorem~\ref{thm:master} hold for $\Lambda$ with probability at least 1 − Σ … − α.

There is **no** explicit clause "and assume the audit-event hypothesis of Thm 15 holds for the realized Λ uniformly over the selection σ-field." The proof body (L831 post, L525 paper) silently inherits it from the Master Theorem.

**Proof tail (post 829–845, paper 525–529):** rigorously discharges via tower property
> "the hypothesis of Theorem~\ref{thm:master} gives $\Pr(E_{\mathrm{audit}}\mid S_0,S_1,U)\ge 1-\alpha$ uniformly in the realization of $(S_0,S_1,U)$. By the tower property, $\Pr(E_{\mathrm{audit}}^c\mid S_0)\le\alpha$."

The mathematical argument is correct (uniform-in-$(S_0,S_1,U)$ ⇒ tower works for any random Λ), but the **statement** does not call out this requirement. v7 is asking for it to be explicit at statement level.

**Verdict: CONFIRMED.** Statement is silent; proof is OK.

---

## Item 3 — $\delta_{num,\lambda}\equiv 10^{-10}$ typo at L845/L529

**v7 claim (lines 127–151):** $\eta_{num}=10^{-10}$ (bisection tolerance) is conflated with $\delta_{num,\lambda}=10^{-10}$ (failure probability), which should be $\delta_{num,\lambda}=0$ for deterministic bisection.

**Check command:**
- `grep -nF "10^{-10}" solveall-proof-post.tex proof/tight-pac-bayes-paper.tex`
- `grep -nF "D_{\\mathrm{mc}}=5" solveall-proof-post.tex proof/tight-pac-bayes-paper.tex`

**Output:**
- `solveall-proof-post.tex:845`: "$|\Lambda|=5$, $\delta_{mc,\lambda}\equiv 0.025$, and $\delta_{num,\lambda}\equiv 10^{-10}$, so $D_{\mathrm{mc}}=5(0.025+10^{-10})\approx 0.125$ is admissible."
- `proof/tight-pac-bayes-paper.tex:529`: identical content "$D_{\mathrm{mc}}=5(0.025+10^{-10})\approx 0.125$"
- post.tex L139 correctly states: "For the deterministic bisection used here, $\delta_{num}=0$ suffices."

So the manuscript itself contradicts the L845/L529 line: setup says $\delta_{num}=0$ for the deterministic bisection, but L845 plugs $10^{-10}$ in as the failure-probability dominator.

Numerically harmless (the extra $5\times 10^{-10}$ is negligible against $D_{\mathrm{mc}}=0.125$) but conceptually incoherent.

**Verdict: CONFIRMED.** v7 is right and the fix is the trivial substitution `δ_{num,λ}≡0, η_{num,λ}≡10^{-10}, D_mc=5·0.025=0.125`.

---

## Item 4a — JSON Maurer-Pontil staleness

**v7 claim (lines 154–171):** JSON `sisyphus_route_a_final_audit_v2.json` "still contains stale labels" — quote: `"purpose": "Proof-correct Route-A Lambda^(5) audit closure with Maurer-Pontil Bernstein"`, `"concentration_tool_authoritative": "Maurer-Pontil empirical Bernstein (2009)"`, `"audit_mc_half_width_maurer_pontil"`, `"audit_interval_maurer_pontil"`, `"certification_maurer_pontil_authoritative"`.

**Check commands:**
- `grep -ic "maurer\|pontil" simulation/figures/sisyphus_route_a_final_audit_v2.json` → **0**
- `grep -ic "empirical_bernstein\|audibert" simulation/figures/sisyphus_route_a_final_audit_v2.json` → **18**
- Inspected `purpose`/`concentration_tool` fields directly:

```json
"purpose": "Proof-correct Route-A Lambda^(5) audit closure with Audibert-Munos-Szepesvari Bernstein",
"concentration_tool_authoritative": "Audibert-Munos-Szepesvari empirical Bernstein (2009, Theorem 1, eq. 7)",
"concentration_tool_comparison": "Hoeffding (reported but not authoritative)",
```

Half-width fields: `audit_mc_half_width_empirical_bernstein`, `audit_total_half_width_empirical_bernstein`, `audit_interval_empirical_bernstein`, `certification_empirical_bernstein_authoritative`. **No** `_maurer_pontil` suffix anywhere.

**Verdict: FALSIFIED.** v7 is wrong. The JSON was already cleaned (Phase 32 r2 commit `1d54889` did the global rename). v7's quoted strings literally do not exist in the artifact. This is exactly the same stale-label false positive that v4 made and that r2 ground-truth-verified — **v7 has repeated v4's error**.

---

## Item 4b — JSON salt/plugin/U_cert/U_audit fields

**v7 claim:** "I also do not see `salt`, `plugin`, `U_cert`, `U_audit`, or explicit per-stream domain-separation fields in the uploaded JSON."

**Check commands (case-insensitive):**
- `grep -ic "salt"` → **0**
- `grep -ic "plug.\?in"` → **0**
- `grep -ic "U_cert\|U_audit\|domain.\?separation"` → **0**
- `grep -ic "master.\?seed\|base.\?seed"` → **0**

**What the JSON does log:**
- `"seed": 123` (master)
- per-shard `"seed"` integers (e.g. 2606300848 for ConvNeXt shard 0, 42401006 for shard 1, 1314453031 for shard 2)
- SHA-256 hashes of each split: `permutation_sha256`, `s0_sha256`, `s1_sha256`, `audit_sha256`

**TeX text vs artifact:**
- post.tex L1348: "A single master base seed $b_0=123$ is logged in the run artifact `sisyphus_route_a_final_audit_v2.json`. The artifact records $b_0$ together with the realized per-shard audit seeds (e.g., \texttt{2606300848}, \texttt{42401006}, \texttt{1314453031} for ConvNeXt-Large shards 0, 1, 2)…"
- This is **factually true** of the JSON.
- post.tex L1348 also says: "the logged SHA-256 streams are an implementation of the ideal-randomness assumption used to reproduce the realized experiment bit-for-bit, not a measure-theoretic proof of independence. In the simulation code the three streams are realized by deterministic SHA-256-truncated hashing of $b_0$ with disjoint per-stream tags…"
- The **JSON itself does not** record per-stream tags / domain-separation strings; that is in the simulation source code, not the artifact.
- post.tex L940 asserts the artifact records `salt structure`: "via a salted SHA-256 expansion of the master seed with a domain-separation salt … cf.\ Appendix~\ref{app:witness-manifest} for the salt structure". The JSON does **not** contain the words `salt` or `domain-separation`.

**Verdict: CONFIRMED (partial).** v7 is correct that the artifact lacks `salt`/`U_cert`/`U_audit` field names. Whether this is a TeX overclaim depends on interpretation: post.tex L1348 is more cautious (says "salted SHA-256" only as paragraph (b)/(c) framing in L940 and refers to Appendix; L1348 itself is truthful about what is logged). The L940 reference to "Appendix~\ref{app:witness-manifest} for the salt structure" promises more than the artifact contains.

---

## Item 5 — Selection-rule reproducibility

**v7 claim (lines 173–183):** Architecture-family map should be specified as $\mathcal A_{10}\to\{\text{Modern CNN, Vision Transformer, Swin, Classic CNN}\}$ with plug-in values verifying outcome.

**Check commands:**
- `grep -n "Modern CNN\|Vision Transformer\|Swin\|Classic CNN" *.tex`:
  - post.tex L968–972 (output table): `ConvNeXt-Large & Modern CNN`, `ViT-L/16 & Vision Transformer`, `Swin-Tiny & Swin`, `EfficientNet-B0 & Classic CNN`, `ResNet-18 & Classic CNN` — these are the **outputs** not the map
  - post.tex L910 (selection rule): "yielding ConvNeXt-Large for Modern CNN, ViT-L/16 for Vision Transformer, Swin-Tiny for Swin, and EfficientNet-B0 for Classic CNN" — outputs only
  - Same in paper.tex L614, L673–675
- `grep -c "\"family\"" sisyphus_route_a_final_audit_v2.json` → **5** (one entry per output witness):
  - `"family": "Modern CNN"` (ConvNeXt-Large)
  - `"family": "Vision Transformer"` (ViT-L/16)
  - `"family": "Swin"` (Swin-Tiny)
  - `"family": "Classic CNN"` (EfficientNet-B0)
  - `"family": "Classic CNN"` (ResNet-18)

What the document does **not** show: the per-architecture plug-in $B_{\kl}^{\mathrm{Ma}}$ values for all 10 architectures × 4 σ × 2 fine-tune flags = 80 configs. The selection rule is described but the selection input (the 80-row table) is not displayed; only the 5 outputs and the 10 architecture names (in the `\Lambda_{80}` definition at L901–906).

paper.tex does reference a full Table 5 (`Table~\ref{tab:imagenet}`) at L614 and L837 that "shows the best certificate per architecture", which is the per-row data. So paper.tex provides reproducibility; post.tex does not include this table inline.

**Verdict: CONFIRMED (partial).** post.tex is not fully self-contained for reproducing the selection step (the paper.tex companion has Table 5). For paper.tex it is essentially closeable; for post.tex the inspection step is asserted as "by inspection" without the inspection table.

---

## Item 6 — Checkpoint-independence framing at L954

**v7 claim (lines 185–193):** L954 still says checkpoints are trained on disjoint training split; should be framed as assumption.

**Check command:** Read post.tex 944–960.

**Output (post.tex L954):**
> "Thus $P_\lambda$ is independent of $(S_1,T)$ — indeed it may be regarded as the measurable map $S_0 \mapsto P_\lambda$ that simply ignores $S_0$, **provided the pretraining data used to produce the reference weights $w_\lambda^{\mathrm{ref}}$ is disjoint from $(S_0,S_1,T)$.** In our experiments, $(S_0,S_1,T)$ is the seed-$123$ partition of the ImageNet-1K validation split (20,000/15,000/15,000 of the 50,000 images), while every $w_\lambda^{\mathrm{ref}}$ is pretrained on the disjoint ImageNet-1K training split (~1.28M images). **Under the standard ML-theory idealization that ImageNet-1K is a sample from a population distribution, disjointness of the train/val realized index sets is taken under this idealization to yield independence of the corresponding random variables;** hence $w_\lambda^{\mathrm{ref}}$ is measurable with respect to a $\sigma$-field independent of $(S_0,S_1,T)$, as required by the PAC-Bayes prior independence convention."

**Comparison to L678 (Assumption 21):**
> "Throughout, we adopt the standard ML-theory idealization that the available labeled data are i.i.d.\ draws from a population distribution $\cD$ … publicly distributed pretrained checkpoints whose training data are disjoint from $(S_1,T)$. … the assumption itself is what the theorem requires, and we do not separately establish that every public-checkpoint engineering choice (architecture, preprocessing, hyperparameter grid) is uninfluenced by ImageNet-1K validation performance --- that condition is part of the idealization."

**Analysis:** L954 chains the disjointness fact with the population idealization explicitly ("Under the standard ML-theory idealization … is taken under this idealization to yield"). The sentence v7 quoted from L1348 ("trained exclusively on the disjoint ImageNet-1K training split, with no validation-set leakage and no validation-trained distillation") is a stronger fact-claim — but L1348 is at the appendix reproducibility envelope, distinct from L954.

**Verdict: PARTIALLY CONFIRMED.** L954 already softens the claim through "Under the standard ML-theory idealization" / "is taken under this idealization to yield"; this reads like a softer conditional, consistent with Assumption 21 framing. The harder fact-claim is at L1348 (post) / L1484 (paper) in the reproducibility envelope, which says "trained exclusively on the disjoint ImageNet-1K training split, with no validation-set leakage and no distillation from validation-trained models". v7 line-numbered "954" and the L954 sentence is in fact already conditioned on the idealization. v7's substantive concern (factual claim presented as proved) is only marginally present — the language is a "we treat each $w_\lambda^{\mathrm{ref}}$ as a deterministic constant chosen prior to drawing $(S_0,S_1,T)$" idealization, with no formal derivation.

---

## Item 7 — Overfull boxes (presentation)

**v7 claim (lines 195–199):** TeX compiles but "still overfull boxes around the family displays, especially near lines 895, 1151, and 1266."

**Check command:**
1. Fresh build: `pdflatex × 3` → exit 0, output `solveall-proof-post.pdf` (30 pages, 508,453 B).
2. `grep -aF Overfull /tmp/build3.log | wc -l` → **10**.
3. `grep -aF Underfull /tmp/build3.log | wc -l` → **0**.
4. `grep -aF "LaTeX Warning" /tmp/build3.log | wc -l` → **0**.

**Output (overfull box list, three passes consistent):**

```
Overfull \hbox (2.88669pt too wide) in paragraph at lines 133--134
Overfull \hbox (10.55284pt too wide) in paragraph at lines 670--671
Overfull \hbox (8.4885pt too wide) in paragraph at lines 878--879
Overfull \hbox (66.85378pt too wide) detected at line 895
Overfull \hbox (4.28781pt too wide) in paragraph at lines 915--916
Overfull \hbox (1.14632pt too wide) in paragraph at lines 1097--1099
Overfull \hbox (13.13171pt too wide) detected at line 1151
Overfull \hbox (28.6393pt too wide) in paragraph at lines 1184--1186
Overfull \hbox (60.77043pt too wide) detected at line 1266
Overfull \hbox (1.42136pt too wide) in paragraph at lines 1270--1272
```

**Inspection of the three v7-named lines:**
- L893–897: `\Lambda_{\mathrm{Img}}^{(5)}` set display → too-wide curly-brace family list (66.85pt overfull)
- L1149–1153: `\Lambda_{\mathrm{Img}}^{(4)}` similar set display (13.13pt)
- L1264–1268: another `\Lambda_{\mathrm{Img}}^{(5)}` display (60.77pt)

Three of the ten boxes are explicitly the family-set displays v7 named. The other seven are smaller (≤ 30pt) and are paragraph-level box-too-wide warnings, which are cosmetic only.

**Verdict: CONFIRMED.** v7 was correct: 10 overfull boxes total, 3 of them at exactly the lines v7 named. The earlier r3 v5 ground-truth report saying "0 overfull boxes" appears to have used a build with different paragraph-flow (likely before re-introducing the explicit `\Lambda_{\mathrm{Img}}` $\sqcup$-style displays during r3 polish). Phase 32 r4 did not re-verify.

---

## Item 9 — Numerical reverification

### 70% allocation

`C(15000, 1.5625e-3) = ln(2·sqrt(15000)/1.5625e-3) = 11.962518` ✓ (v7: 11.962518)
`ε_pb_cert = C/n_1 = 7.97501×10⁻⁴` ✓ (v7: ~7.9750×10⁻⁴)
`ε_mc = sqrt(ln(2/0.025)/(2·10)) = 0.468083` ✓ (v7: 0.468083)

| witness | $\hat L_{S_1}^{(m)}$ | $p_{\mathrm{cert}}$ | klinv computed | post.tex displayed | v7 expected | match |
|---|---|---|---|---|---|---|
| ConvNeXt-Large  | 0.13483 | 0.60292 | 0.62234 | 0.62234 | 0.62234 | ✓ |
| ViT-L/16        | 0.14505 | 0.61314 | 0.63246 | 0.63246 | 0.63246 | ✓ |
| Swin-Tiny       | 0.18789 | 0.65597 | 0.67477 | 0.67477 | 0.67477 | ✓ |
| EfficientNet-B0 | 0.22489 | 0.69298 | 0.71119 | 0.71119 | 0.71119 | ✓ |
| ResNet-18       | 0.29356 | 0.76164 | 0.77837 | 0.77838 | 0.77837 | ✓ (last digit displayed-rounded) |

All five 70% endpoints match to 5 decimal places.

### 95% allocation

`C(15000, 6.25e-5) = 15.18139` ✓ (v7: 15.18139)
`ε_mc = sqrt(ln(2/1e-3)/20) = 0.616478` ✓ (v7: 0.616478)

| witness | $p_{\mathrm{cert}}$ at 95% | klinv computed | v7 expected | match |
|---|---|---|---|---|
| ConvNeXt-Large  | 0.75131 | 0.7704 | 0.7704 | ✓ |
| ViT-L/16        | 0.76153 | 0.7803 | 0.7803 | ✓ |
| Swin-Tiny       | 0.80437 | 0.8218 | 0.8218 | ✓ |
| EfficientNet-B0 | 0.84137 | 0.8573 | 0.8573 | ✓ |
| ResNet-18       | 0.91004 | 0.9224 | 0.9224 | ✓ |

All five 95% endpoints match to 4 decimal places.

**Audit-bottleneck arithmetic (v7 lines 77–97):** v7 reports
- $t_H=\sqrt{\ln(10/0.030)/30000}\approx 0.0139154$
- $\varepsilon_{\mathrm{eB}}(\text{Swin})\approx 0.002638$
- $\varepsilon_{\mathrm{eB}}(\text{EffB0})\approx 0.002837$
- $2t_H+\varepsilon_{\mathrm{eB}}(\text{Swin})+\varepsilon_{\mathrm{eB}}(\text{EffB0})\approx 0.033306$
- raw audit-mean gap $0.0341553$, margin $\approx 8.49\times 10^{-4}$

post.tex L1187–L1189 reads:
> $\varepsilon^{\mathrm{eB}}_{\mathrm{audit,mc}}(\text{Swin-Tiny})\approx 2.64\times 10^{-3}$ and $\varepsilon^{\mathrm{eB}}_{\mathrm{audit,mc}}(\text{EfficientNet-B0})\approx 2.84\times 10^{-3}$… 0.03330… below the unrounded raw audit-mean gap 0.03415 between Swin-Tiny and EfficientNet-B0 by margin $+0.85\times 10^{-3}$.

v7's 0.033306 vs manuscript's 0.03330 ✓; v7's $8.49\times 10^{-4}$ vs manuscript's $0.85\times 10^{-3}$ ✓.

**Verdict: CONFIRMED.** All numerical claims in v7 match the post.tex per-witness micro-table (L989–999) and the 95%-allocation paragraph (L1183–1189).

---

## Summary

| v7 issue | label | evidence-based status |
|---|---|---|
| 1 — Cor 16 statement uses $U$ | open | **CONFIRMED** (3 hits in each .tex; trivial polish) |
| 2 — Cor 16 statement omits audit hyp | open | **CONFIRMED** (statement silent; proof OK; polish) |
| 3 — $\delta_{num}=10^{-10}$ typo | open | **CONFIRMED** (mathematically harmless typo; trivial fix) |
| 4a — JSON Maurer-Pontil staleness | claim of staleness | **FALSIFIED** (v7 quoted strings literally absent; artifact uses `Audibert-Munos-Szepesvari`/`empirical_bernstein` consistently — same false positive pattern v4 made) |
| 4b — JSON missing salt/U_cert/U_audit fields | claim | **CONFIRMED partial** (literal field names absent; tex L1348 truthful, L940 over-promises a "salt structure" appendix entry that JSON does not contain) |
| 5 — Selection rule not fully reproducible | open | **CONFIRMED partial** (post.tex omits the $\Lambda_{80}$ plug-in inspection table; paper.tex has Table 5; both .tex name the family map at L910/L614) |
| 6 — L954 hard fact-claim | open | **PARTIALLY CONFIRMED** (L954 already conditions on "standard ML-theory idealization"; the harder claim is at L1348 reproducibility envelope) |
| 7 — Overfull boxes at L895/1151/1266 | open | **CONFIRMED** (10 overfull total, 3 at exactly v7's named lines; r3 must have lost an earlier fix) |
| 9 — Numerical reverification | match | **CONFIRMED** (all 10 endpoints match to displayed precision; bottleneck arithmetic matches) |

### Material defect fix list (in priority order)

**Genuine material defects (3):**
1. Issue 1: Replace `(S_0,S_1,U)` with `\sigma(S_0,S_1,U_{\mathrm{plug-in}})` in Cor 16 statement at post.tex L802 and paper.tex L508; coordinate updates at post L743/850 and paper L503/534 if desired (Master Theorem corollary remark and `rem:no-posthoc` reference).
2. Issue 2: Add an explicit audit-hypothesis clause in Cor 16 statement (post L800–811, paper L506–517): "and assume the audit-event hypothesis of Theorem 15 holds for the realized $\Lambda$ uniformly over the selection $\sigma$-field $\sigma(S_0,S_1,U_{\mathrm{plug-in}})$."
3. Issue 3: Fix typo at post.tex L845 / paper.tex L529 by writing `\delta_{num,\lambda}\equiv 0`, `\eta_{num,\lambda}\equiv 10^{-10}`, `D_{\mathrm{mc}}=5\cdot 0.025=0.125`.

**Genuine partial issues (3):**
4. Issue 4b: Either downscope post.tex L940 / paper.tex L644 to remove "salt structure" reference to Appendix (the JSON does not log salt strings), or add a salt/domain-separation section to the appendix that documents the per-stream tag scheme used in the simulation code.
5. Issue 5: For self-containment of post.tex, either add a per-architecture plug-in $B_{\kl}^{\mathrm{Ma}}$ table (10 rows) to post.tex similar to paper.tex Table 5, or explicitly cite the companion paper for that lookup.
6. Issue 7: Fix the 10 overfull hboxes (3 are critical-named: L895, L1151, L1266 family-set displays; reformat the `\Lambda_{\mathrm{Img}}^{(5)}` and `\Lambda_{\mathrm{Img}}^{(4)}` displays to break across lines).

**Optional (1):**
7. Issue 6 (L954): Already softened via Assumption 21 / "standard ML-theory idealization" idiom; consider tightening L1348 wording from "trained exclusively on the disjoint ImageNet-1K training split, with no validation-set leakage and no validation-trained distillation" to "we treat … as a fixed deterministic constant under Assumption 21 (population idealization)".

**False positives that should be retracted from v7 review tracking (1):**
8. Issue 4a (Maurer-Pontil JSON staleness): same false positive as v4 round-2 commit `1d54889` already cleaned; v7 appears to be reading a stale cached copy or pasting v4-era quotes verbatim.

### Verifier verdict

**Status: REQUEST_CHANGES**
**Confidence: high**
**Blockers: 0 (no math-coherence defects); 6 polish/statement-hygiene fixes; 1 false-positive retraction.**

All numerical claims in the manuscript reverify. The proof body and theorem chain are mathematically intact, consistent with v7's bottom line ("close to coherent under stated idealizations"). The remaining issues are statement-hygiene (1, 2, 3), artifact-hygiene (4b), reproducibility-completeness (5), and presentation (7). Issue 4a is a falsified v7 claim and the JSON should not be regenerated to "fix" non-existent stale labels.

Recommended: apply the 6 confirmed polish fixes in a single Phase 32 r5 commit, retract issue 4a in the response document, then send to GPT 5.5 Pro v8 with the fixed PDF + a verbatim ground-truth pointer to the JSON's actual labels.
