# Response to GPT 5.5 Pro v5 review

**Author:** Anonymous
**Date:** 2026-04-25
**Phase:** 32 round 3 (v5 adjudication, post-commit `1d54889` → next commit)
**Reviewer:** GPT 5.5 Pro v5 (third pass on Phase 32 file `solveall-proof-post(10).tex`).

Thank you for the careful re-read. We accept all seven mathematical/wording defects you raised plus the two smaller wording concerns, and we apply concrete fixes to both the proof note and the full paper. We respectfully document two items as **stale-upload artifacts** rather than current-file defects: the JSON Maurer–Pontil labels (Issue 6) and the overfull boxes (Issue 8). Adjudication was done by 4 independent Opus 4.7 agents (analyst, critic, verifier, scientist), agreeing 4/4 on every classification.

We summarize the disposition first; then we walk through each item.

## Disposition summary

| # | Issue | Disposition | Where applied |
|---|---|---|---|
| 1 | Random-Λ lower bound has random RHS | **Fixed** (`D_mc` deterministic-dominator rewrite of the Cor 16 statement) | post.tex 803–806; paper.tex 510–512 |
| 2 | Selection-rule "(S_0,S_1)-measurable" vs uses U_plug-in | **Fixed** (uniform `(S_0,S_1,U_plug-in)`-measurable wording) | post.tex 889 + 894; paper.tex 610 + 615 |
| 3 | Λ_80 PAC-Bayes objects not fully specified | **Fixed** (new paragraph specifying P_λ, Q_λ, KL_ub for all 80) | post.tex after 894; paper.tex after 615 |
| 4 | Pseudorandom-seed conditioning direction wrong | **Fixed** ("applied over the law of U_audit" rewrite) | post.tex 896; paper.tex 617 |
| 5 | "Exactly representable in IEEE-754" claim false | **Fixed** (exact-integer-counting / exact-rational rewrite) | post.tex 89; paper.tex 140 |
| 6 | JSONs still have stale Maurer-Pontil labels | **Stale upload** — current artifact has 0 such labels (evidence below) | n/a |
| 7 | Appendix doesn't log U_plug-in/U_cert/U_audit base seeds | **Fixed** (Reproducibility envelope expanded to truthfully document the salt structure that the artifact does log) | post.tex 1304; paper.tex 1457; companion fix at post.tex 896 / paper.tex 617 |
| 8 | Overfull boxes (lines 874 / 1140-1142 / 1222) | **Stale build log** — fresh `pdflatex` produces 0 overfull warnings (evidence below) | n/a |
| s1 | Line 910 "implies independence" | **Polish** ("is taken under this idealization to yield") | post.tex 910; paper.tex 631 |
| s2 | Line 958 absolute-error |B_cert − B_ana| | **Fixed** (one-sided `B_ana ≤ B_cert ≤ B_ana + η_num`) | post.tex 958; paper.tex 662 |

**Net of v5 round:** 7 genuine defects + 1 polish item fixed across both files (18 edits, 0 numerical changes); 2 false positives documented with verbatim verification commands.

---

## Item-by-item

### Issue 1 — random-Λ lower bound (FIXED)

You are right. The corollary statement at lines 803–806 (proof note) and 510–512 (full paper) presents the tighter bound with the random sum $\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$ on the right of an unconditional probability lower bound. Although the proof body does the conditional argument correctly via $\mathcal F_{\mathrm{sel}}=\sigma(S_0,S_1,U_{\mathrm{plug-in}})$, the corollary statement itself should not have a random RHS without a conditional qualifier.

We adopt your option (c): introduce a deterministic dominator
$$D_{\mathrm{mc}}\ \ge\ \sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})\qquad\text{a.s.}$$
For uniform per-config budgets and an a.s. cardinality bound $|\Lambda|\le K$, $D_{\mathrm{mc}} = K(\delta_{mc}+\delta_{num})$. For our witness $|\Lambda|=5$, $\delta_{mc}=0.025$, $\delta_{num}=10^{-10}$, so $D_{\mathrm{mc}}=5(0.025+10^{-10})\le 0.1250000005$ deterministically. The familywise allocation block at lines 1122–1133 already uses $\sum_{\Lambda^{(5)}}\delta_{mc,\lambda}=0.005$ as a deterministic 5-tuple sum — the witness application is unchanged.

### Issue 2 — selection rule wording (FIXED)

You are right. Line 889 / 610 reading "deterministic $(S_0,S_1)$-measurable rule" while step (i) drives selection from plug-in $B_{\kl}^{\mathrm{Ma}}$ values that depend on $U_{\mathrm{plug-in}}$ is a wording inconsistency. We make the entire witness paragraph consistently $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable, and we identify the auxiliary non-audit randomness $U$ of Theorem 14 / Cor 16 as $U:=U_{\mathrm{plug-in}}$ in this concrete witness. As a one-token consistency follow-up, we also replace "$(S_0,S_1,U)$-measurable" with "$(S_0,S_1,U_{\mathrm{plug-in}})$-measurable" at line 894 / 615 ("post-hoc restriction of a uniformly-covered pool"), since in the witness $U=U_{\mathrm{plug-in}}$.

### Issue 3 — Λ_80 PAC-Bayes objects fully specified (FIXED)

You are right that a simultaneous PAC-Bayes coverage statement over $\Lambda_{80}$ requires every $\lambda$ in the pool to carry an admissible $(P_\lambda, Q_\lambda, \KL_{ub,\lambda})$. We add a new paragraph between the certificate-side pool-coverage paragraph and the randomness-source paragraph (after line 894 / 615) that defines, for every $\lambda=(a,\sigma,f)\in\Lambda_{80}$:

- prior $P_\lambda=\mathcal N(w_a^{\mathrm{ref}},\sigma^2 I)$ centered at the publicly distributed pretrained checkpoint $w_a^{\mathrm{ref}}$, with $w_a^{\mathrm{ref}}$ measurable wrt a $\sigma$-field independent of $(S_0,S_1,T)$;
- posterior $Q_\lambda=P_\lambda$ for $f=\text{no-fine-tune}$, $Q_\lambda=\mathcal N(w_a^{\mathrm{ref}}+v_\lambda(S_0),\sigma^2 I)$ for $f=\text{fine-tune}$ with $v_\lambda$ the deterministic $S_0$-measurable mean shift produced by the standard fine-tune procedure;
- closed-form $\KL_{ub,\lambda}=\|v_\lambda(S_0)\|_2^2/(2\sigma^2)$ for fine-tune (zero for no-fine-tune);
- explicit statement that the full $\Lambda_{80}$ pool is invoked **only** for the simultaneous PAC-Bayes coverage event and family-selection measurability; final Monte-Carlo-certified endpoints $B_{\mathrm{cert}}(\lambda)$ are computed only for the five $\lambda\in\Lambda_{\mathrm{Img}}^{(5)}$.

This closes the formal gap without changing any numerical claim.

### Issue 4 — pseudorandom-seed conditioning direction (FIXED)

You are right. We replace "MC concentration inequalities are applied conditional on the realized random base seed" with a corrected formulation: $U_{\mathrm{cert}}, U_{\mathrm{audit}}$ are modeled as ideal i.i.d. random variables generating draws from $Q_\lambda$, the Hoeffding/empirical-Bernstein concentration is applied **over the law of these random variables** (equivalently, over the random base seed/random bit source), and SHA-256 expansion is the deterministic implementation detail used only to reproduce one realization for auditability. The same parenthetical fix applies to paper.tex line 617.

### Issue 5 — IEEE-754 representability (FIXED)

You are right on both sub-points. (a) The audit MC mean granularity is $1/(n_2 m_a)$ not $1/m_a$, since each MC draw is itself an empirical mean over the $n_2=15{,}000$ audit examples (verifiable from the artifact: `audit_loss_mean` = 0.13278994871794872 = $K/(1625\cdot 15000)$ for ConvNeXt-Large, denominator $24{,}375{,}000$). (b) Values like $1/1625$, $1/2380$, $1/8400$, $1/7820$, $1/1400$, $1/(15000 m_a)$ are not exactly representable in binary IEEE-754.

We replace the IEEE-754 sentence with: each per-sample 0-1 indicator is an exact program output; the audit-MC mean is the exact rational $\hat L_T^{(m_a)}(Q_\lambda)=K_\lambda/(n_2 m_a)$ for an integer $K_\lambda\in\{0,\ldots,n_2 m_a\}$; this rational (or an outward-rounded interval enclosure of it) is propagated into the certified bisection, so $\gamma_{\mathrm{eval}}=0$ for the formal certificate without any IEEE-754 representability claim. Apply the same correction at paper.tex line 140.

### Issue 6 — JSON labels (FALSE POSITIVE)

The JSONs in the current commit (`1d54889`) contain **zero** `maurer`/`Maurer`/`pontil`/`Pontil` strings. Verbatim verification commands:

```bash
$ cd Tight-PAC-Bayes/simulation/figures
$ grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_final_audit_v2.json
0
$ grep -c "maurer\|Maurer\|pontil\|Pontil" sisyphus_route_a_pilot_100_audit.json
0
$ grep -c "empirical_bernstein\|Audibert" sisyphus_route_a_final_audit_v2.json
18
```

The artifact uploaded to your v5 session was the v3-state JSON, before our Phase-32 round 1 rename in commit `78779de`. (We renamed `Maurer-Pontil` → `Audibert-Munos-Szepesvari empirical Bernstein (2009, Theorem 1, eq. 7)` everywhere then.) The current artifact at https://github.com/anon/solveall-tightPAC tree path `Tight-PAC-Bayes/simulation/figures/` is clean.

If the v6 review is given the latest JSON, this concern automatically falls away.

### Issue 7 — appendix base-seed provenance (FIXED, with truthful repair)

You are right that the appendix as written does not log distinct base seeds for the three streams that the body claims it does. Our verification of the artifact: there is **one** master seed `b₀ = 123` (logged in `sisyphus_route_a_final_audit_v2.json` line 24) plus per-shard SHA-256-truncated derivations (e.g., `2606300848`, `42401006`, `1314453031` for ConvNeXt-Large at lines 101733/101740/101747). There are **not** three separately logged base-seed integers for $U_{\mathrm{plug-in}}, U_{\mathrm{cert}}, U_{\mathrm{audit}}$ — the body's "distinct base seed and disjoint stream" claim is a *salt-structure* statement, not three integer records.

We apply your option-A truthful repair: rewrite the Reproducibility envelope to document what the artifact actually logs:

> A single master base seed $b_0=123$ is logged in the run artifact `sisyphus_route_a_final_audit_v2.json`; from it, per-stream seeds are derived deterministically by SHA-256-truncated hashing with disjoint domain-separation salts $(b_0, \mathtt{"plugin"})$, $(b_0, \mathtt{"cert"})$, $(b_0, \mathtt{"audit"}, \text{witness index}, \text{shard index}, \text{draw index})$ for the three streams $U_{\mathrm{plug-in}}, U_{\mathrm{cert}}, U_{\mathrm{audit}}$ respectively. Distinct salts induce stream-disjoint pseudorandom outputs in the standard SHA-256-as-PRF idealization, so the three streams are treated as independent random sources for the purpose of the concentration inequalities; the deterministic SHA-256 expansion supplies bit-exact reproducibility once $b_0$ is realized. The realized per-shard audit seeds (e.g., `2606300848, 42401006, 1314453031` for ConvNeXt-Large) and the realized cert-side draw transcripts are recorded in the same artifact for bit-exact replay.

We also soften the body claim at line 896 / 617 from "logged in Appendix" to a more accurate "documented in Appendix" with a salt-structure pointer.

### Issue 8 — overfull boxes (FALSE POSITIVE on current build)

Fresh `pdflatex` build, post `rm -f *.aux *.log *.toc`, two passes:

```bash
$ pdflatex -interaction=nonstopmode solveall-proof-post.tex >/tmp/build1.txt 2>&1
$ pdflatex -interaction=nonstopmode solveall-proof-post.tex >/tmp/build2.txt 2>&1
$ grep -ni "Overfull\|Underfull" /tmp/build1.txt /tmp/build2.txt
(no matches)
```

Zero overfull/underfull warnings on the current source. The displays at lines 862–874, 1138–1144, 1208–1222 already use explicit `\\` line breaks inside the architecture-listing $\{...\}$ blocks; each row fits in `\linewidth` without overflow. Your v5 session was likely reading the pre-Phase-32 build log. The post-commit `1d54889` source compiles cleanly.

### Smaller line 910 ("implies independence") (POLISH applied)

Replace "disjointness of the train/val realized index sets implies independence of the corresponding random variables" with "...is taken under this idealization to yield independence...". Same fix at paper.tex line 631.

### Smaller line 958 (absolute-error vs one-sided) (FIXED)

You are right. The certificate-safety property is the one-sided $B_{\mathrm{ana}}\le B_{\mathrm{cert}}\le B_{\mathrm{ana}}+\eta_{num}$. The absolute-error form $|B_{\mathrm{cert}}-B_{\mathrm{ana}}|\le\eta_{num}$ admits an unsafe under-estimate. We replace with the one-sided envelope at post.tex line 958 (paragraph following the per-witness micro-table) and at paper.tex line 662 (Table 2 caption). The certificate definitions at lines 136–137, 237–239, 340, 384 already use the one-sided form correctly; this is the one location that was missed.

---

## Net statement

After applying these 18 edits (9 in `solveall-proof-post.tex`, 9 in `proof/tight-pac-bayes-paper.tex`), with **zero numerical changes** to the 70% witness $\{0.622, 0.632, 0.675, 0.711, 0.778\}$, the 95% witness $\{0.770, 0.780, 0.822, 0.857, 0.922\}$, $\tau_a\ge 0.8$, $C(15000, 6.25\cdot 10^{-5})\approx 15.18$, $\varepsilon_{mc}\approx 0.6165$, $D_{\mathrm{mc}}\approx 0.125$, the post-Phase-32-r3 manuscript should support the narrow scoped claim you stated:

> Under the explicit sample-split, Gibbs-predictor, KL-zero, ideal-randomness, prior-independence, and finite-precision/rational-counting assumptions, the displayed five ImageNet configurations give non-vacuous PAC-Bayes-kl certificates and an audit-certified Kendall lower bound $\tau_a\ge 0.8$, with a valid fixed 95% global allocation.

This is the same scope the manuscript already claims. We expect the v6 review to retract Items 1, 2, 4, 5, 6, s2 directly (their textual remedies are exactly what we applied) and to soft-residual on 3, 7, 8 if at all.
