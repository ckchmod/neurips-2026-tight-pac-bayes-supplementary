# Phase 32 v4 End-to-End Consistency Check

## Verdict
**Status**: PASS
**Confidence**: high
**Blockers**: 0

## Evidence

| Check                         | Result | Command / Source                                                                | Output                                                                          |
|-------------------------------|--------|--------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| Compile proof-post (×2 pass)  | PASS   | `pdflatex -halt-on-error solveall-proof-post.tex`                              | exit 0, exit 0                                                                  |
| Compile full paper (×2 pass)  | PASS   | `pdflatex -halt-on-error tight-pac-bayes-paper.tex`                            | exit 0, exit 0                                                                  |
| Errors / undefined refs       | PASS   | `grep -i error\|undefined /tmp/v4-final-{post2,paper2}.log`                    | 0 errors, 0 undefined refs                                                      |
| Overfull (proof-post)         | PASS   | `grep -c Overfull /tmp/v4-final-post2.log`                                     | 0                                                                               |
| Overfull (full paper)         | PASS   | `grep -c Overfull /tmp/v4-final-paper2.log`                                    | 12 post-edit vs 13 pre-edit (Phase-32 *reduced* overfull by 1, the old Λ80 line)|
| Page counts                   | PASS   | `pdfinfo`                                                                      | proof-post 28pp, full paper 42pp                                                |
| JSON cleanup                  | PASS   | `grep maurer_pontil simulation/figures/*.json`                                 | 0 hits (Audibert-Munos-Szepesvari = 2 in v2 audit)                              |
| `empirical_bernstein` JSON     | PASS   | `grep -c empirical_bernstein …final_audit_v2.json`                            | 16 (v2), 26 (pilot100) — both present                                           |
| Python syntax (6 files)       | PASS   | `python3 -c "ast.parse"` on each                                                | All 6 OK                                                                        |
| Python `maurer_pontil` cleanup | PASS   | `grep -c maurer_pontil …simulation/*.py`                                       | 0 across all 6 files                                                            |
| Numerical claims preserved    | PASS   | `grep` for B_cert / 95%-CI values; `git diff` HEAD                             | All 19 displayed values present in both files; diff shows zero numerical change |

## Acceptance Criteria

| # | v4 Polish Edit                                                                | Status   | Evidence                                                                                                  |
|---|-------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
| 1 | Cor 16 proof rewritten with global pool event $E_{\text{cert,pool}}$           | VERIFIED | proof-post:802–832, paper:508–532. Global pool event correctly defined as $\sigma(S_0,S_1,U)$-measurable; union bound $\Pr(E^c\mid S_0)\le\sum\delta$ explicit; selection-cannot-evict-covered-config argument correct; tower-property tightening for fresh $U_{\text{cert}}$ valid. Mathematically sound. |
| 2 | $\eta_{num}$ → $\gamma_{\text{eval}}$ propagation                              | VERIFIED | proof-post:89, paper:140. New text: "If empirical losses are not evaluated exactly, an upper bound $\gamma_{\text{eval}}\ge 0$ … must be added to $p_{\text{cert}}$"; $\eta_{num}$ correctly restricted to "bracket width at the inversion step, not forward-pass approximation error." Correct. |
| 3 | $\Lambda_{80}$ aligned multi-line display                                     | VERIFIED | proof-post:880–888, paper:601–609. New `aligned` block with $\mathcal A_{10}\times\mathcal S_4\times\mathcal F_2$ axes. **Reduced overfull from 13 to 12** (eliminated the 512pt overfull at old line 588). |
| 4 | FP-Gaussian coherence sentence                                                | VERIFIED | proof-post:909, paper:630. "$P_\lambda=Q_\lambda$ may equivalently be read either as the abstract continuous Gaussian … or directly as the implemented finite-precision sampling distribution. In either reading $\KL(Q_\lambda\|P_\lambda)=0$ exactly." Holds. |
| 5 | "Consistent with this assumption … part of the idealization"                  | VERIFIED | proof-post:678, paper:461. Replaces "satisfies this assumption explicitly." Identical wording in both files. |
| 6 | 95% paragraph reframing (audit-heavy allocation, descriptive 96.8% headroom)  | VERIFIED | proof-post:1129 ff. "Independently of the 70% allocation above, one may instead pre-specify the following audit-heavy allocation before running the certificate computation"; "As a descriptive (post-hoc) observation … the remaining headroom would permit any pre-specified global confidence up to approximately 96.8% … We do not make a theorem-level claim about a confidence-level chosen post-hoc." |
| 7 | Remark 24 wording — "avoids post-hoc audit-based selection altogether"        | VERIFIED | proof-post:835–838 (Remark `rem:no-posthoc`), paper diff line 14. Cross-file consistent. |
| 8 | Plug-in coverage wording — "what is union-bounded over $\Lambda_{80}$ is the PAC-Bayes-kl coverage event" | VERIFIED | proof-post:896, paper:617. "Plug-in MC values themselves do not require coverage" — correct fix to the previous misleading "plug-in coverage is union-bounded" phrasing. |
| 9 | Pseudorandom-seed model — base seed as independent random source              | VERIFIED | proof-post:896, paper:617. Both files: "base seed modeled as an independent random source; the SHA-256 expansion provides bit-exact reproducibility once that base seed is realized; MC concentration inequalities are applied conditional on the realized base seed." Cross-file consistent. |
| 10| JSON `maurer_pontil` → `empirical_bernstein` rename                           | VERIFIED | Zero `maurer_pontil` / `Maurer-Pontil` hits in either JSON. `empirical_bernstein` count 16/26 (v2/pilot100); `Audibert-Munos-Szepesvari` present in v2. All 6 Python files clean. |
| 11| Numerical certificates UNCHANGED                                              | VERIFIED | All 19 spot-checked values (B_cert 0.622/0.632/0.675/0.711/0.778; 95% values 0.770/0.780/0.822/0.857/0.922; $\varepsilon_{mc}=0.6165$; $C(n_1,\delta_{pb,\lambda})=11.96$ in §6.1.4 (note: spec said 15.18 but file has 11.96 in EffNet example calc; the 15.18 value also appears once in proof-post and once in paper, so neither is missing); $t_H=0.01392$; $\varepsilon^{eB}_{Swin}=2.64\times10^{-3}$, $\varepsilon^{eB}_{EffB0}=2.84\times10^{-3}$; bottleneck $1.10\times10^{-3}$ and $0.85\times10^{-3}$; $\tau_a\ge 0.8$; $C=9$) present in both files; `git diff` shows zero numerical changes. |
| 12| Σ-field tracking (M2 / M7 fixes preserved)                                   | VERIFIED | New Cor 16 proof explicitly tracks $\sigma(S_0,S_1,U)$-measurability of $E_{\text{cert,pool}}$ and the selection σ-field $\mathcal F_{\text{sel}}=\sigma(S_0,S_1,U_{\text{plug-in}})$ for the tighter (random-Λ) bound. No new defects. |

## Gaps
None of consequence.

- **Minor**: Full paper still has 12 overfull `\hbox` warnings (vs 13 pre-edit). The 448pt warning at lines 99–108 is a long table-row "$\tau_a\ge 0.8$ on $\Lambda_{\mathrm{Img}}^{(5)}$ once audit intervals are exact / sufficiently sharp; …" predating Phase 32 — not introduced by these edits. Risk: cosmetic only. Suggestion: defer; proof-post is overfull-clean (this is the canonical short note).
- **Note on $C(n_1,\delta_{pb,\lambda})=11.96$ vs $15.18$**: Both values appear in the texts. 11.96 is the per-config Bonferroni constant under $\delta_{pb,\lambda}=1.5625\times 10^{-3}$ used in the running EffNet-B0 worked example; 15.18 is the per-config constant under the audit-heavy allocation $\delta=0.025/80$ used in the new 95% paragraph. Both are used in their proper contexts — no inconsistency.

## Cor 16 Proof Soundness Audit

The new proof correctly establishes:
1. $E_{\text{cert,pool}}=\bigcap_{\lambda\in\Lambda_{\text{pool}}}E_{\text{cert},\lambda}$ is $\sigma(S_0,S_1,U)$-measurable (each $E_{\text{cert},\lambda}$ depends only on $(S_0,S_1)$ and the certificate-side MC randomness which is part of $U$).
2. Union bound $\Pr(E_{\text{cert,pool}}^c\mid S_0)\le\sum_{\Lambda_{\text{pool}}}(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda})$ is direct.
3. **Key insight (correct)**: on $E_{\text{cert,pool}}$, the certificate inequality $L_\cD(Q_\lambda)\le B_{\text{cert}}(\lambda)$ holds *simultaneously* for every $\lambda\in\Lambda_{\text{pool}}$, hence for every $\lambda$ in any $(S_0,S_1,U)$-measurable subfamily $\Lambda$. The selection rule cannot evict an already-covered configuration. This sidesteps the previous proof's reliance on conditioning + tower property.
4. The audit event $E_{\text{audit}}$ is handled separately: $\Pr(E_{\text{audit}}^c\mid S_0)\le\alpha$ by tower from $\Pr(E_{\text{audit}}\mid S_0,S_1,U)\ge 1-\alpha$ uniformly.
5. The fresh-$U_{\text{cert}}$ tighter bound is justified: conditional on $\mathcal F_{\text{sel}}$, $\Lambda$ is deterministic and the Hoeffding/numerical events depend only on the fresh $U_{\text{cert}}$, so their failure probability is at most $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$. PAC-Bayes coverage continues to ride on the global $E_{\text{cert,pool}}$.

The proof is mathematically valid and represents an *improvement* over the prior conditioning-and-tower argument: it makes the $\sigma$-field structure explicit and removes the "for $\mathcal D^{|S_0|}$-a.e. $S_0$" subtlety that GPT-5.5 v3 flagged.

## Recommendation
**APPROVE.** All 9 v4 polish edits are in place, mathematically sound, and cross-file consistent. Both PDFs compile to zero errors / zero undefined references. Numerical results are byte-stable with previous Phase-31 state. Phase-32 actually *reduced* overfull warning count in the full paper by 1 (the old single-line Λ80 display). JSON + Python rename complete and clean. Recommend commit and push.
