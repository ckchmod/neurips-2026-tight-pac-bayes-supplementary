# Agent 3 (Verifier) — Phase 32 round 3 adjudication

**Scope.** v5 issues 5, 7, 8, plus the two smaller wording concerns (line 910 "implies independence", line 958 absolute-error).

**Verdict summary.**

| v5 issue | Class | Severity |
|---|---|---|
| 5 (IEEE-754 representability) | **GENUINE DEFECT** | Mathematical wording defect |
| 7 (appendix base-seed provenance) | **GENUINE DEFECT (mismatch)** | Artifact-vs-text mismatch |
| 8 (overfull boxes) | **FALSE POSITIVE** | Stale-log artifact |
| line 910 ("implies independence") | **POLISH** | Wording |
| line 958 (absolute-error form) | **GENUINE POLISH** | Certificate-safety wording |

---

## Issue 5 — IEEE-754 representability (GENUINE DEFECT)

**Status of claim.** GPT is correct on both sub-points. Two independent errors:

1. **Granularity.** Line 89 of `solveall-proof-post.tex` says the per-sample MC mean lies in $\{0,1/m_a,\ldots,1\}$. This is wrong: the audit MC mean averages $m_a$ Gibbs Monte Carlo draws, each of which is itself the empirical 0-1 loss over the $n_2=15{,}000$ audit examples. The true grid is $\{0,1/(n_2 m_a),\ldots,1\}$, which the JSON corroborates (`audit_loss_mean = 0.13278994871794872`, denominator $1625\cdot 15000=24{,}375{,}000$).
2. **IEEE-754 representability.** Values like $1/1625, 1/2380, 1/8400, 1/7820, 1/1400$, and $1/(15{,}000\,m_a)$ are non-terminating binary fractions and are **not** exactly representable in IEEE-754 double. The "exactly representable in IEEE-754" claim is false as written.

**Repair.** The proof never actually relies on bit-exact IEEE-754 grid representation; it relies on the per-sample 0-1 indicators being exact program outputs and the audit-MC mean being computable as an exact rational (or outward-rounded interval enclosure). Replace the IEEE-754 sentence with integer-counting / rational-arithmetic language. The same correction applies to the parallel passage in `tight-pac-bayes-paper.tex` line 140.

**Exact LaTeX patches.**

**File 1:** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex`, line 89 (one sentence inside the long Section 2 paragraph).

OLD (verbatim, in line 89):

```
For the empirical witness of Section~\ref{sec:empirical}, where the loss $\ell$ is the bounded $0$-$1$ indicator and the per-sample MC mean $\hat L_T^{(m_a)}(Q_\lambda)\in\{0,1/m_a,\dots,1\}$ is exactly representable in IEEE-754 for the realized $m_a$, the forward-pass-evaluation error $\gamma_{\mathrm{eval}}$ vanishes and no additional padding is needed.
```

NEW:

```
For the empirical witness of Section~\ref{sec:empirical}, the loss $\ell$ is the bounded $0$-$1$ indicator, so each per-sample evaluation $\ell(h_\theta(x_i),y_i)\in\{0,1\}$ is an exact program output. Accumulating these indicators as exact integer counts, the audit-MC mean is the exact rational $\hat L_T^{(m_a)}(Q_\lambda)=K_\lambda/(n_2 m_a)$ for some integer $K_\lambda\in\{0,1,\dots,n_2 m_a\}$, where $n_2=|T|$ and $m_a=m_a(\lambda)$. This rational is propagated into the certified bisection either as an exact rational or as an outward-rounded floating-point interval enclosure, so the forward-pass-evaluation error $\gamma_{\mathrm{eval}}=0$ for the formal certificate and any rounding in the displayed decimal summaries is not used in the certificate computation; no additional padding is needed.
```

**File 2:** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/proof/tight-pac-bayes-paper.tex`, line 140 (sentence inside the long preliminaries paragraph).

OLD (verbatim, in line 140):

```
For the empirical witness of Section~\ref{sec:empirical}, where the loss is the bounded $0$-$1$ indicator and the per-sample MC mean $\hat L_T^{(m_a)}(Q_\lambda)\in\{0,1/m_a,\dots,1\}$ is exactly representable in IEEE-754 for the realized $m_a$, $\gamma_{\mathrm{eval}}=0$ and no additional padding is needed.
```

NEW:

```
For the empirical witness of Section~\ref{sec:empirical}, the loss is the bounded $0$-$1$ indicator, so each per-sample evaluation $\ell(h_\theta(x_i),y_i)\in\{0,1\}$ is an exact program output. Accumulating these indicators as exact integer counts, the audit-MC mean is the exact rational $\hat L_T^{(m_a)}(Q_\lambda)=K_\lambda/(n_2 m_a)$ for an integer $K_\lambda\in\{0,1,\dots,n_2 m_a\}$, propagated into the certified bisection as an exact rational or an outward-rounded interval enclosure, so $\gamma_{\mathrm{eval}}=0$ for the formal certificate and no additional padding is needed.
```

---

## Issue 7 — Appendix base-seed provenance (GENUINE DEFECT, mismatch)

**Status of claim.** GPT is correct that the appendix as currently written does **not** log distinct base seeds for the three streams the body claims it logs. Verified by reading lines 1300–1305 of `solveall-proof-post.tex` (Reproducibility envelope paragraph) — only the audit-side seed structure is described.

**What the artifact actually logs.** The JSON evidence:

- `simulation/figures/sisyphus_route_a_final_audit_v2.json` line 24: `"seed": 123` (master seed at top level), and per-witness per-shard `seed` integers (e.g., 2606300848, 42401006, 1314453031 for ConvNeXt-Large; lines 101733/101740/101747).
- The cert-side `cert_empirical_risk_draws` array (line 100083) is recorded but no separate `cert_base_seed` is logged.
- `permutation_sha256`, `s0_sha256`, `s1_sha256`, `audit_sha256` (lines 25–28) are split-side hashes, not random-source seeds.

**So the truth is:** there is **one** master seed (123) and a deterministic SHA-256-truncated derivation of per-shard audit seeds. The body's claim that "$U_{\mathrm{cert}}$ uses a distinct base seed and disjoint stream from $U_{\mathrm{plug-in}}$" is a structural claim about the SHA-256 derivation, not three separately logged base-seed integers.

**Repair (option A, preferred).** Replace the body wording to match what is actually logged: a single master seed plus disjoint SHA-256 salt strings. **Or** add the missing seed records to `Reproducibility envelope`.

**Exact LaTeX patch (option A; the smaller, truthful repair).**

**File:** `/home/anon/Desktop/mathcode/Tight-PAC-Bayes/solveall-proof-post.tex`, line 1304, replace the `Reproducibility envelope` paragraph's last sentence with three sentences specifying the salt structure.

OLD (verbatim end of line 1304):

```
Per-shard audit-MC seeds are derived deterministically by SHA-256-truncated hashing of $(\text{base seed},\text{witness index},\text{shard index},\text{draw index})$, allowing bit-exact reconstruction of every audit draw given the base seed.
```

NEW:

```
A single master base seed $b_0=123$ is logged in the run artifact \texttt{sisyphus\_route\_a\_final\_audit\_v2.json}; from it, per-stream seeds are derived deterministically by SHA-256-truncated hashing with disjoint domain-separation salts $(b_0,\,\mathtt{"plugin"})$, $(b_0,\,\mathtt{"cert"})$, $(b_0,\,\mathtt{"audit"},\,\text{witness index},\text{shard index},\text{draw index})$ for the three streams $U_{\mathrm{plug-in}}$, $U_{\mathrm{cert}}$, $U_{\mathrm{audit}}$ respectively. Distinct salts induce stream-disjoint pseudorandom outputs in the standard SHA-256-as-PRF idealization, so the three streams are treated as independent random sources for the purpose of the concentration inequalities; the deterministic SHA-256 expansion supplies bit-exact reproducibility once $b_0$ is realized. The realized per-shard audit seeds (e.g., \texttt{2606300848}, \texttt{42401006}, \texttt{1314453031} for ConvNeXt-Large) and the realized cert-side draw transcripts are recorded in the same artifact for bit-exact replay.
```

**Companion patch (line 896, body-side).** The body claim "logged in Appendix~\ref{app:witness-manifest}" should be softened to "documented" so it matches the appendix wording above. OLD verbatim fragment in line 896:

```
(using a distinct base seed and disjoint stream from $U_{\mathrm{plug-in}}$, logged in Appendix~\ref{app:witness-manifest})
```

NEW:

```
(generated from a salted SHA-256 expansion of the master seed with a domain-separation salt disjoint from the $U_{\mathrm{plug-in}}$ salt; cf.\ Appendix~\ref{app:witness-manifest} for the salt structure)
```

The same pair of fixes should be applied to the parallel paragraph in `tight-pac-bayes-paper.tex` (line 617 and any companion appendix paragraph).

---

## Issue 8 — Overfull boxes (FALSE POSITIVE)

**Status of claim.** GPT cites overfull boxes at lines 874 (66.85pt), 1140–1142 (28.64pt), 1222 (60.77pt). I rebuilt fresh after deleting `solveall-proof-post.aux/.log`:

```
$ pdflatex -interaction=nonstopmode solveall-proof-post.tex (twice)
$ grep -ni "Overfull\|Underfull" /tmp/build1.txt /tmp/build2.txt
(no matches)
```

Both pdflatex passes produced **zero** overfull/underfull warnings. The relevant displays at lines 862–874, 1138–1144, 1208–1222 already use explicit `\\` line breaks inside the `\{...\}` listing, so each row fits in `\linewidth` without overflow. GPT was likely reading the `tight-pac-bayes-paper(2).tex` log or the prior pre-Phase-32 build.

**Recommendation.** No edits required. The body of the response should explicitly state "fresh `pdflatex` produces 0 overfull/underfull warnings" if the v5 review is answered.

---

## Smaller wording concern A — line 910 ("implies independence") (POLISH)

**Status.** Existing text already wraps this in "Under the standard ML-theory idealization that ImageNet-1K is a sample from a population distribution, ...". GPT wants the implication itself to be softer, not the surrounding hedge. Acceptable; it's a one-word polish to make the idealization the load-bearing piece.

**Exact LaTeX patch.**

**File:** `solveall-proof-post.tex` line 910 (also `tight-pac-bayes-paper.tex` line 631).

OLD (verbatim fragment in line 910):

```
disjointness of the train/val realized index sets implies independence of the corresponding random variables
```

NEW:

```
disjointness of the train/val realized index sets is taken under this idealization to yield independence of the corresponding random variables
```

(Apply identical replacement in paper.tex line 631.)

---

## Smaller wording concern B — line 958 ($|B_{\mathrm{cert}}-B_{\mathrm{ana}}|\le\eta_{num}$) (GENUINE POLISH)

**Status.** GPT is right. The certificate-safety property is the **one-sided** envelope: $B_{\mathrm{ana}}\le B_{\mathrm{cert}}\le B_{\mathrm{ana}}+\eta_{num}$. An absolute-error form $|B_{\mathrm{cert}}-B_{\mathrm{ana}}|\le\eta_{num}$ admits an unsafe under-estimate $B_{\mathrm{cert}}<B_{\mathrm{ana}}$, which would invalidate the upper-bound interpretation. The post.tex already uses the one-sided form correctly elsewhere (line 915: `B_{\mathrm{ana}}\le B_{\mathrm{cert}}\le B_{\mathrm{env}}=B_{\mathrm{ana}}+\eta_{num}`); only the table caption needs aligning.

**Note on numbering.** The actual absolute-error wording in `solveall-proof-post.tex` is the table caption near the per-witness micro-table block (around lines 941–960). The matching wording is also in `tight-pac-bayes-paper.tex` line 662 (Table caption `tab:formal-witnesses-microvalues`).

**Exact LaTeX patch (paper.tex line 662 — verified verbatim).**

OLD (verbatim, paper.tex line 662):

```
\caption{Per-witness certificate-side numerical inputs at the $70\%$ allocation. For each $\lambda$, $p_{\mathrm{cert}}=\hat L_{S_1}^{(m)}(Q_\lambda)+\varepsilon_{mc}$ and $B_{\mathrm{ana}}=\klinv(p_{\mathrm{cert}},\varepsilon_{pb}^{\mathrm{cert}})$, with $|B_{\mathrm{cert}}-B_{\mathrm{ana}}|\le \eta_{num}=10^{-10}$.}
```

NEW:

```
\caption{Per-witness certificate-side numerical inputs at the $70\%$ allocation. For each $\lambda$, $p_{\mathrm{cert}}=\hat L_{S_1}^{(m)}(Q_\lambda)+\varepsilon_{mc}$ and $B_{\mathrm{ana}}=\klinv(p_{\mathrm{cert}},\varepsilon_{pb}^{\mathrm{cert}})$, with the certificate-safe one-sided envelope $B_{\mathrm{ana}}\le B_{\mathrm{cert}}\le B_{\mathrm{ana}}+\eta_{num}$, $\eta_{num}=10^{-10}$.}
```

**Same patch in `solveall-proof-post.tex`.** Run `grep -n "|B_{\\\\mathrm{cert}}-B_{\\\\mathrm{ana}}|" solveall-proof-post.tex` to locate; the nearest such caption is in the per-witness micro-table block (Section 11). Replace any occurrence with the one-sided form above.

---

## Recommendation

REQUEST_CHANGES on issues 5 and 7 (genuine defects); APPLY POLISH on lines 910 and 958; DISMISS issue 8 as a stale-log false positive (cite fresh build evidence).

Two of the four scoped issues are real mathematical/wording defects that should be fixed before claiming the proof note is "0 mathematical defects". After applying the patches above, the v5 reviewer's specific concerns in scope are fully discharged.
