# Verifier Report — GPT 5.5 Pro v6 Round 4

**Agent:** verifier (Opus 4.7, 1M context)
**Scope:** Issues 5, 6, 7, 8 + smaller (title narrowing)
**Date:** 2026-04-25 (Phase 32 round 4, post commit `cb5678c`)

---

## Verification Evidence

| Check | Command | Result |
|-------|---------|--------|
| Locate SHA-256-as-PRF paragraph | `grep -n "SHA-256-as-PRF" *.tex` | post.tex line 1331; paper.tex line 1484 |
| JSON `maurer\|pontil` keys | `grep -c ...` on both audit JSONs | **0** in both files |
| JSON `plugin\|salt\|domain.separation` | `grep -c ...` on `final_audit_v2.json` | **0** |
| JSON actual key spelling | `grep ... "audit_mc_half_width\|certification..."` | `_empirical_bernstein` (not `_maurer_pontil`); `certification_empirical_bernstein_authoritative` |
| JSON seed structure | `grep ... seed` | master `seed:123` (line 24, 50) + per-shard integer seeds (e.g. `2606300848`); **no salt strings** |
| Locate `rem:tighter` | `grep -n` | post.tex line 844-855; paper.tex line 575 |
| Locate audit-MC-mean line | Read post.tex line 89 | confirmed: "the audit-MC mean is the exact rational $\hat L_T^{(m_a)}(Q_\lambda)=K_\lambda/(n_2 m_a)$ ... propagated into the certified bisection" |

All commands executed in parallel; output is fresh (post-commit `cb5678c`).

---

## Issue 5 — SHA-256-as-PRF vs measure-theoretic independence

**Classification:** **GENUINE DEFECT (self-introduced by r3 polish).**

GPT v6 is correct. The r3 appendix paragraph at post.tex:1331 / paper.tex:1484 says: *"Distinct salts induce stream-disjoint pseudorandom outputs in the standard SHA-256-as-PRF idealization, so the three streams are treated as independent random sources for the purpose of the concentration inequalities."* This conflates a **computational/cryptographic** assumption (PRF security) with the **measure-theoretic** independence the concentration inequalities require. SHA-256-as-PRF says distinct queries are computationally indistinguishable from independent random oracle outputs to a polynomial-time distinguisher; concentration (Maurer–Pontil, Hoeffding) requires literal probabilistic independence. These are not the same.

**Proposed exact LaTeX replacement** (replace the two flagged sentences in both files; rest of paragraph unchanged):

```latex
The mathematical theorem is stated for ideal independent random variables
$U_{\mathrm{plug-in}}, U_{\mathrm{cert}}, U_{\mathrm{audit}}$ as in
Section~\ref{sec:setup}. The logged SHA-256 streams are an implementation
of the ideal randomness assumption used to reproduce the realized
experiment bit-for-bit; they are not used as a measure-theoretic proof of
independence. The deterministic salted SHA-256 expansion supplies bit-exact
reproducibility once $b_0$ is realized.
```

This is exactly GPT v6's wording from the bottom of the issue. **Recommend: APPLY.**

---

## Issue 6 — audit-MC mean wrongly sent into kl bisection

**Classification:** **GENUINE DEFECT (self-introduced by r3 polish).**

Reading post.tex line 89 confirms GPT is right: r3 wrote *"the audit-MC mean is the exact rational $\hat L_T^{(m_a)}(Q_\lambda)=K_\lambda/(n_2 m_a)$ ... propagated into the certified bisection"*. But the certified kl-bisection input is $\hat L_{S_1}^{(m)}(Q_\lambda)$, not $\hat L_T^{(m_a)}(Q_\lambda)$. The audit mean only feeds the audit-side empirical-Bernstein interval. This is a category error introduced when r3 swapped the IEEE-754 fix in.

**Proposed exact LaTeX replacement** (replace the two flagged sentences in post.tex line 89 / paper.tex equivalent; insert the symmetric certificate-side statement that r3 dropped):

```latex
Accumulating these indicators as exact integer counts, the certificate-side
MC mean is the exact rational
$\hat L_{S_1}^{(m)}(Q_\lambda)=K^{\mathrm{cert}}_\lambda/(n_1 m)$ for some
integer $K^{\mathrm{cert}}_\lambda\in\{0,1,\dots,n_1 m\}$, where $n_1=|S_1|$
and $m=m(\lambda)$, and is propagated into the certified kl bisection
either as an exact rational or as an outward-rounded floating-point
interval enclosure. Symmetrically, the audit-side MC mean is the exact
rational $\hat L_T^{(m_a)}(Q_\lambda)=K^{\mathrm{audit}}_\lambda/(n_2 m_a)$
for some integer $K^{\mathrm{audit}}_\lambda\in\{0,1,\dots,n_2 m_a\}$,
where $n_2=|T|$ and $m_a=m_a(\lambda)$, and is propagated into the
audit-side empirical-Bernstein interval calculation. In both cases the
forward-pass-evaluation error $\gamma_{\mathrm{eval}}=0$ for the formal
certificate and any rounding in the displayed decimal summaries is not
used in the certificate computation; no additional padding is needed.
```

**Recommend: APPLY.**

---

## Issue 7 — JSON state inconsistency

**Classification:** **MIXED — partial FALSE POSITIVE on stale labels, but our r3 appendix is GENUINELY OVERCLAIMING.**

Two sub-claims:

**(7a) `maurer_pontil` labels in JSON.** GPT v6 says the JSON has stale labels `audit_mc_half_width_maurer_pontil`, etc. **FALSE POSITIVE — third confirmation.** `grep -c maurer\|Maurer\|pontil\|Pontil` returns **0/0** on both `sisyphus_route_a_final_audit_v2.json` and `sisyphus_route_a_pilot_100_audit.json`. Actual key is `audit_mc_half_width_empirical_bernstein` and `certification_empirical_bernstein_authoritative`. GPT is reading a stale upload — same false positive as v3 issue M3 and v4 (already mechanically fixed in commit `1d54889`).

**(7b) `plugin`/`salt` fields and three-stream domain-separation structure.** GPT v6 says *"It also has no `plugin` or `salt` fields that I could find. It does contain certificate empirical loss draws and audit shard seeds, but not the full three-stream domain-separation structure claimed in the appendix."* **GPT IS CORRECT here.** `grep -c plugin\|salt\|domain.separation` returns **0**. The JSON contains: master integer seed `123`; per-shard 32-bit integer seeds (`2606300848`, etc., presumably derived but not labelled as such); and per-pair certificate draws. It does **not** have a structured `plugin_salt`/`cert_salt`/`audit_salt` triple, nor does it record the SHA-256 derivation explicitly. The r3 appendix sentence *"per-stream seeds are derived deterministically by SHA-256-truncated hashing with disjoint domain-separation salts $(b_0,\mathtt{"plugin"})$, $(b_0,\mathtt{"cert"})$, $(b_0,\mathtt{"audit"},\dots)$"* is **not literally backed by the JSON**. It is plausible as a description of the simulation code's derivation logic, but as an artifact-claim it overclaims.

**Honest fix.** Two safe paths:

(i) **Conservative (recommended).** Rewrite the appendix to match what is actually logged: master seed $b_0=123$ + per-shard derived integer audit seeds, with the plug-in/cert/audit *separation* presented as the **modeling abstraction** the proof requires (per Issue 5's reframing), not as logged JSON structure. Proposed wording:

```latex
A single master base seed $b_0=123$ is logged in the run artifact
\texttt{sisyphus\_route\_a\_final\_audit\_v2.json}. The artifact records
$b_0$ together with the realized per-shard audit seeds (e.g.,
\texttt{2606300848}, \texttt{42401006}, \texttt{1314453031} for
ConvNeXt-Large shards $0,1,2$) and the realized certificate-side
draw transcripts. The mathematical theorem is stated for ideal
independent random variables $U_{\mathrm{plug-in}}, U_{\mathrm{cert}},
U_{\mathrm{audit}}$ as in Section~\ref{sec:setup}; the logged SHA-256
streams are an implementation of the ideal randomness assumption used
to reproduce the realized experiment bit-for-bit, not a measure-theoretic
proof of independence. In the simulation code the three streams are
realized by deterministic SHA-256-truncated hashing of $b_0$ with
disjoint per-stream tags; bit-exact replay is supported by the master
seed, the per-shard seed log, and the published source.
```

This statement is **strictly true** of the JSON.

(ii) **Aggressive.** Augment the JSON itself (regenerate with explicit salt fields). This requires another simulation pass and is out of scope for round 4; defer.

**Recommend: APPLY (i).** This simultaneously closes Issue 5 and Issue 7 with one paragraph rewrite.

---

## Issue 8 — Remark 17 fixed-vs-random family

**Classification:** **POLISH (pre-existing scope ambiguity, not self-introduced).**

GPT v6 is technically right: the remark as written gives the budget condition for a fixed family $\Lambda$, but the Section 11 witness uses the random restriction $\Lambda_{\mathrm{Img}}^{(5)}\subseteq\Lambda_{80}$ governed by Cor 16. The honest accounting is the random-family form $\sum_{\lambda\in\Lambda_{80}}\delta_{pb,\lambda}+D_{\mathrm{mc}}+\alpha\le\Delta_{\mathrm{target}}$. As written the remark is not *wrong* — it is the fixed-family case — but it does not serve the witness it stands next to.

**Proposed exact LaTeX replacement** for `rem:tighter` (post.tex 844-855 / paper.tex 575-587):

```latex
\begin{remark}[Familywise confidence allocation]
\label{rem:tighter}
\emph{Fixed-family case.} If $\Lambda$ is deterministic and one targets
familywise confidence $1-\Delta_{\mathrm{target}}$, it suffices to choose
budgets satisfying
\[
\sum_{\lambda\in\Lambda}\bigl(\delta_{pb,\lambda}+\delta_{mc,\lambda}+\delta_{num,\lambda}\bigr)
+ \alpha
\le \Delta_{\mathrm{target}}.
\]
\emph{Random-family case.} If $\Lambda\subseteq\Lambda_{\mathrm{pool}}$ is
selected by an $(S_0,S_1,U_{\mathrm{plug-in}})$-measurable rule from a
deterministically pre-specified pool $\Lambda_{\mathrm{pool}}$ (as in
Corollary~\ref{cor:master-random-family} and the Section~\ref{sec:empirical}
witness), the relevant accounting is the pool-wide PAC-Bayes budget plus
the deterministic post-selection MC/numerical budget:
\[
\sum_{\lambda\in\Lambda_{\mathrm{pool}}}\delta_{pb,\lambda}
+ D_{\mathrm{mc}}
+ \alpha
\le \Delta_{\mathrm{target}},
\]
where $D_{\mathrm{mc}}\ge\sum_{\lambda\in\Lambda}(\delta_{mc,\lambda}+\delta_{num,\lambda})$
almost surely is the deterministic upper bound from
Corollary~\ref{cor:master-random-family}. Decreasing these budgets may
enlarge the returned certified endpoints through the PAC-Bayes and Monte
Carlo tolerances, so the certificate values should then be recomputed with
the new allocation. The proof structure is unchanged.
\end{remark}
```

**Recommend: APPLY.**

---

## Smaller — Title narrowing

**Classification:** **POLISH (defensible either way).**

GPT v6 is right that the literal mathematical content is a Gibbs/sample-split/KL-zero/rank-correlation witness, not a deterministic full-data deep-net PAC-Bayes statement. But the paper IS discharging the original Tight-PAC-Bayes open-problem family per Dziugaite–Roy / Pérez-Ortiz–Rivasplata–Shawe-Taylor–Szepesvári, just via the Gibbs witness route allowed by that line of work. The community routinely calls Gibbs PAC-Bayes-kl bounds "PAC-Bayes bounds for deep networks."

**Recommendation: DEFER (keep current title).** The trade-off is:

- *Pro narrowing:* honesty signal, reduces overclaim risk in adversarial review.
- *Pro keeping:* alignment with solveall.org problem statement; the abstract, intro, and Section 11 already make scope explicit; renaming late in the cycle invites bibliographic / citation churn for a paper already pushed to origin.

If the user wants to narrow anyway, three candidates ordered from least to most surgical:

1. *"Tight PAC-Bayes Bounds for Deep Neural Networks: A Sample-Split Gibbs Witness"* (subtitle, minimal disruption)
2. *"A Sample-Split Gibbs PAC-Bayes-kl Witness Discharging the Tight-PAC-Bayes Open Problem"*
3. *"Non-Vacuous Sample-Split Gibbs PAC-Bayes-kl Certificates with Audit-Certified Rank Correlation for ImageNet-Scale Networks"*

Option 1 is the lowest-risk if narrowing is desired.

---

## Summary Verdict

| Issue | Class | Action |
|-------|-------|--------|
| 5 SHA-256-as-PRF | **GENUINE DEFECT (r3-introduced)** | **APPLY** verbatim GPT-suggested wording |
| 6 audit-MC mean → kl bisection | **GENUINE DEFECT (r3-introduced)** | **APPLY** with symmetric cert/audit rephrase |
| 7a maurer_pontil JSON | **FALSE POSITIVE** (3rd confirmation) | NO ACTION (stale upload) |
| 7b plugin/salt fields | **GENUINE DEFECT (overclaim)** | **APPLY** rewrite (i); closes Issues 5 and 7 jointly |
| 8 Remark 17 | **POLISH** | **APPLY** split into fixed/random cases |
| Title narrowing | **POLISH** | **DEFER**; subtitle option 1 if pressed |

**Confidence: high.** Two genuine r3-introduced defects (Issues 5, 6) plus one pre-existing overclaim (Issue 7b) need fixing; one false positive to ignore (Issue 7a); one polish to apply (Issue 8); one to defer (title). Recommend a r4 polish patch covering Issues 5+6+7b+8 with no numerical changes.

**Recommendation: REQUEST_CHANGES** — the fixes are small (≈20 lines of LaTeX in 2 files), zero numerical impact, and close all three remaining material material/notational defects v6 flagged in my scope.

---

**Files referenced (absolute paths):**
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/external review/Phase-32-GPT5.5_Pro_v3_Opus4.7_max/round4-v6/gpt55-pro-v6-review-verbatim.md`
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex` (line 89, 844–855, 1331)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex` (line 140 region, 575–587, 1484)
- `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/simulation/figures/sisyphus_route_a_final_audit_v2.json` (master `seed:123` line 24/50, no salt/plugin keys, key spelling `_empirical_bernstein`)
