# Phase 31 — Bibliographic verification of the empirical-Bernstein two-sided bound

**Agent:** Document Specialist (Phase 31 / Agent 5)
**Date:** 2026-04-24
**Target line:** `solveall-proof-post.tex` lines 995-1002 (also lines 936, 987, 1145, 1222) — `\cite{maurer_pontil2009}` attached to the displayed two-sided form

```
ε^MP_{audit,mc}(λ) = sqrt( 2 · s_a²(λ) · ln(3/δ_{audit,mc,λ}) / m_a(λ) )
                   + 3 · ln(3/δ_{audit,mc,λ}) / m_a(λ).
```

## 1. Verdict

**The current `\cite{maurer_pontil2009}` citation is incorrect.** Maurer & Pontil 2009 Theorem 4 is **one-sided**, uses `ln(2/δ)` (not `ln(3/δ)`), and has additive coefficient `7/3 / (n-1)` (not `3/n`). The displayed formula matches **Audibert, Munos & Szepesvári Theorem 1** verbatim, which is the original empirical-Bernstein source for this two-sided form. This is also exactly how the same formula was cited in the Mnih–Szepesvári–Audibert ICML 2008 follow-up.

## 2. Exact source matching the displayed formula

**Audibert, Munos & Szepesvári, *Theoretical Computer Science* (2009), Theorem 1.**

- Title: "Exploration-exploitation tradeoff using variance estimates in multi-armed bandits"
- Journal: *Theoretical Computer Science* **410**(19), 1876–1902, 2009
- Earlier ALT 2007 conference version: same authors, "Tuning bandit algorithms in stochastic environments," *Proc. ALT 2007*, Springer LNCS 4754, pp. 150–165 — **also Theorem 1**, identical inequality (numbered (4) there; (7) in the journal).
- TCS 2009 PDF: http://imagine.enpc.fr/~audibert/Mes%20articles/TCS08.pdf
- ALT 2007 PDF: http://imagine.enpc.fr/~audibert/ucb_alt.pdf

**Quoted statement (TCS 2009 version, Theorem 1, equation (7); ALT 2007 version is equation (4) and identical up to numbering):**

> Let X₁, …, X_t be i.i.d. random variables taking their values in [0, b]. Let µ = 𝔼[X₁] be their common expected value. Consider the empirical mean X̄_t and variance V_t defined respectively by
> X̄_t = (1/t) Σᵢ Xᵢ and V_t = (1/t) Σᵢ (Xᵢ − X̄_t)² .
> Then, for any t ∈ ℕ and x > 0, with probability at least 1 − 3 e⁻ˣ ,
> |X̄_t − µ| ≤ √(2 V_t x / t) + 3 b x / t.

Setting `x = ln(3/δ)` so that `3 e⁻ˣ = δ` and noting that the bound is two-sided (`|X̄_t − µ|`), the form becomes precisely
```
|X̄_t − µ| ≤ sqrt( 2 V_t ln(3/δ) / t ) + 3 b ln(3/δ) / t,    w.p. ≥ 1 − δ,
```
matching the displayed formula in the proof note for `b = 1` (audit losses are 0/1 indicators so `b = 1`).

The constant `3` in front of `e⁻ˣ` (i.e. the implicit "ln(3/δ)") is exactly the 3-event Bonferroni split mentioned in the task description: Audibert et al. derive (7) by combining the upper-tail Bernstein bound for X̄_t − µ, the lower-tail Bernstein bound, and an upper deviation bound on V_t around the true variance, each used at confidence `1 − e⁻ˣ`, then unionized to give `1 − 3e⁻ˣ` total failure probability. The `3` in `3 b x / t` is a different constant (it comes from Bennett's exponent `(1 − e⁻ˣ) ≥ 2x/3`).

**Independent confirmation.** Mnih, Szepesvári & Audibert, "Empirical Bernstein Stopping," *Proc. ICML 2008*, Section 2 ("Hoeffding Bounds vs. Empirical Bernstein Bounds"), restate exactly this two-sided form attributing it to Audibert et al. 2007a:

> "the empirical Bernstein bound (Audibert et al., 2007a) states that with probability at least 1 − δ
>   |X̄_t − µ| ≤ σ̄_t · √(2 log(3/δ) / t) + 3R log(3/δ) / t ,
> where σ̄_t is the empirical standard deviation of X₁, …, X_t : σ̄²_t = (1/t) Σᵢ (Xᵢ − X̄_t)²."

Note: "σ̄²_t = (1/t) Σ (Xᵢ − X̄_t)²" — the **biased** MLE variance, not Bessel-corrected. See sanity-check §6 below.

## 3. Why Maurer–Pontil 2009 does not match

Maurer & Pontil 2009 (the currently cited paper), Theorem 4, states (one-sided form, quoted from the COLT 2009 PDF):

> Theorem 4. Under the conditions of Theorem 1 we have with probability at least 1 − δ in the i.i.d. vector Z = (Z₁, …, Z_n) that
> 𝔼Z − (1/n) Σᵢ Zᵢ ≤ √( 2 V_n(Z) ln(2/δ) / n ) + 7 ln(2/δ) / (3 (n−1)).

Differences from the displayed formula in the proof note:

| feature | Maurer–Pontil Thm 4 | displayed in proof note | Audibert et al. Thm 1 |
|---|---|---|---|
| sided | one-sided (𝔼Z − X̄) | two-sided (\|X̄ − µ\|) | two-sided (\|X̄ − µ\|) |
| log argument | ln(2/δ) | ln(3/δ) | ln(3/δ) (for `x = ln(3/δ)`) |
| sqrt-term denominator | n | m | t |
| sqrt-term variance | V_n (= Bessel sample var, see Maurer–Pontil §1.2) | s_a² Bessel-corrected | V_t biased (1/t denominator) |
| additive coeff | 7/3 | 3 | 3 |
| additive denominator | n − 1 | m | t |

Maurer–Pontil's Theorem 4 yields a slightly tighter additive constant (`7/3 ≈ 2.33` vs `3`) but only one-sided coverage and no two-sided constant `ln(3/δ)`. The displayed formula is therefore **not** Maurer–Pontil. (One could derive a two-sided Maurer–Pontil at confidence `1 − δ` by union-bounding two `δ/2` one-sided bounds, which yields `ln(4/δ)` — still not matching.)

## 4. Recommended .tex citation form

Replace at lines 936, 987, 995, 1145, 1222 the citation `\cite{maurer_pontil2009}` with `\cite{audibert_munos_szepesvari2009}` for **the displayed two-sided bound only**. The narrative phrase "Maurer–Pontil empirical Bernstein" should be re-phrased to "empirical-Bernstein" (or "Audibert–Munos–Szepesvári empirical Bernstein") — keep `\cite{maurer_pontil2009}` only if you also want to acknowledge them as a parallel reference for the one-sided variant.

Concrete patch suggestions (minimal):

- Line 71: replace `Maurer--Pontil empirical-Bernstein audit run` with `empirical-Bernstein audit run~\cite{audibert_munos_szepesvari2009}` (drop the author names from the prose; keep narrative compact).
- Line 936: replace `Maurer--Pontil empirical Bernstein inequality~\cite{maurer_pontil2009}` with `Audibert--Munos--Szepesv\'ari empirical Bernstein inequality~\cite{audibert_munos_szepesvari2009}`.
- Line 987: replace `Maurer--Pontil empirical Bernstein concentration~\cite{maurer_pontil2009}` with `Audibert--Munos--Szepesv\'ari empirical Bernstein concentration~\cite{audibert_munos_szepesvari2009}`.
- Line 995: replace `The Maurer--Pontil empirical Bernstein bound takes the explicit form` with `The Audibert--Munos--Szepesv\'ari empirical Bernstein bound (\cite{audibert_munos_szepesvari2009}, Theorem~1) takes the explicit form`.
- Line 1145: replace `Maurer--Pontil empirical Bernstein concentration` with `Audibert--Munos--Szepesv\'ari empirical Bernstein concentration~\cite{audibert_munos_szepesvari2009}`.
- Line 1222: replace `Maurer--Pontil empirical-Bernstein half-width` with `empirical-Bernstein half-width (Audibert--Munos--Szepesv\'ari)~\cite{audibert_munos_szepesvari2009}`.

The current `\bibitem{maurer2004}` and `\bibitem{maurer_pontil2009}` entries should remain in the bibliography (they support the prose surrounding PAC-Bayes-Bernstein and one-sided variants), and a new `\bibitem{audibert_munos_szepesvari2009}` entry should be added.

## 5. BibTeX entry

```
\bibitem{audibert_munos_szepesvari2009}
J.-Y.~Audibert, R.~Munos, and C.~Szepesv\'ari.
\newblock Exploration-exploitation tradeoff using variance estimates in multi-armed bandits.
\newblock \emph{Theoretical Computer Science}, 410(19):1876--1902, 2009.
```

(BibTeX equivalent in `.bib` form, if the project uses `.bib` rather than `\bibitem`:)

```bibtex
@article{audibert_munos_szepesvari2009,
  author  = {Audibert, Jean-Yves and Munos, R{\'e}mi and Szepesv{\'a}ri, Csaba},
  title   = {Exploration-exploitation tradeoff using variance estimates in multi-armed bandits},
  journal = {Theoretical Computer Science},
  volume  = {410},
  number  = {19},
  pages   = {1876--1902},
  year    = {2009},
  doi     = {10.1016/j.tcs.2009.01.016}
}
```

If you prefer to cite the original ALT 2007 conference version (which Mnih et al. 2008 cite as "Audibert et al. 2007a"):

```
\bibitem{audibert_munos_szepesvari2007}
J.-Y.~Audibert, R.~Munos, and C.~Szepesv\'ari.
\newblock Tuning bandit algorithms in stochastic environments.
\newblock In \emph{Proc.\ Algorithmic Learning Theory (ALT)}, volume 4754 of \emph{LNCS}, pages 150--165. Springer, 2007.
```

```bibtex
@inproceedings{audibert_munos_szepesvari2007,
  author    = {Audibert, Jean-Yves and Munos, R{\'e}mi and Szepesv{\'a}ri, Csaba},
  title     = {Tuning Bandit Algorithms in Stochastic Environments},
  booktitle = {Algorithmic Learning Theory (ALT 2007)},
  series    = {LNCS},
  volume    = {4754},
  pages     = {150--165},
  publisher = {Springer},
  year      = {2007},
  doi       = {10.1007/978-3-540-75225-7_15}
}
```

**Recommendation:** cite the **TCS 2009 journal version** as the primary reference (it is the canonical refereed version, Theorem 1 there is identical to the ALT 2007 Theorem 1, and most modern empirical-Bernstein literature points there). Optionally add the ALT 2007 conference paper as a secondary `\bibitem` if you wish to acknowledge both.

## 6. Sanity check — constants match exactly

For the audit run, `b = 1` (0/1 audit-loss indicators), `t = m_a(λ)`, `x = ln(3/δ_{audit,mc,λ})`. Substituting Audibert et al. Theorem 1, equation (7):

```
|X̄_t − µ| ≤ sqrt(2 V_t · ln(3/δ) / t) + 3 · 1 · ln(3/δ) / t
            = sqrt(2 V_t · ln(3/δ) / m_a) + 3 · ln(3/δ) / m_a.
```

This **matches** the displayed `ε^MP_{audit,mc}(λ)` in `solveall-proof-post.tex` lines 996-1002 **exactly** in the constants `(ln(3/δ), 3)`, `(1/m_a, 1/m_a)` denominators, and the two-sidedness `|·|`.

**Caveat (variance convention).** Audibert et al. define `V_t = (1/t) Σ (Xᵢ − X̄_t)²` — the **biased / MLE** sample variance, denominator `t`. The proof note declares `s_a²` to be the **Bessel-corrected** sample variance, denominator `m_a − 1`. Since
```
s² = V_t · t / (t − 1) ≥ V_t,
```
substituting `s_a²` in place of `V_t` yields a **larger** half-width than the theorem guarantees, i.e. the resulting interval is **strictly more conservative (still valid)**. The certificate therefore remains correct. There is no mathematical issue, but for full rigor I recommend adding a one-line footnote:

> "Audibert et al.\ (Theorem~1) state the bound with the biased variance $V_t = t^{-1} \sum_i (X_i - \bar X_t)^2$. We use the Bessel-corrected $s_a^2 = (m_a-1)^{-1} \sum_i (X_i - \bar X_t)^2 \geq V_{m_a}$, which only inflates the half-width, hence preserves coverage."

This footnote is optional — many published works (including Mnih et al. 2008's own restatement) silently use whichever variance convention is more convenient, as both yield valid upper bounds with `s² ≥ V_t`.

## 7. Cleanest combination (if you want a single-citation path)

**My recommendation:** single citation `\cite{audibert_munos_szepesvari2009}` for the displayed formula, with one-line in-line attribution (Theorem 1, eq. 7). No combination needed — Audibert–Munos–Szepesvári is a complete match by itself.

If you prefer to keep the existing `maurer_pontil2009` citation as well (e.g. because the broader "empirical Bernstein" framing in §1 originally pointed there), then cite both: `\cite{audibert_munos_szepesvari2009,maurer_pontil2009}` and add one sentence:

> "The two-sided form with constants $(\ln(3/\delta), 3)$ is due to Audibert, Munos \& Szepesv\'ari (Theorem~1); the one-sided variant with sharper additive constant $7/3$ is due to Maurer \& Pontil (Theorem~4)."

## 8. Constants matrix — final crosscheck

| target form (proof note) | sqrt-coeff | log arg | sqrt-denom | additive coeff | additive denom | sided | source matches? |
|---|---|---|---|---|---|---|---|
| `ε^MP = sqrt(2 s² ln(3/δ)/m) + 3 ln(3/δ)/m` | 2 | 3/δ | m | 3 | m | two-sided | **Audibert–Munos–Szepesvári Thm 1, eq. (7)/(4)**: identical, with `V_t` instead of `s²` |
| Maurer–Pontil Thm 4 | 2 | 2/δ | n | 7/3 | n − 1 | one-sided | **does not match** |
| Mnih–Szepesvári–Audibert ICML 2008 §2 | 2 | 3/δ | t | 3 | t | two-sided | matches; explicitly attributes to Audibert et al. 2007a |

All numerical constants align with Audibert–Munos–Szepesvári (TCS 2009, Theorem 1, eq. (7); equivalently ALT 2007, Theorem 1, eq. (4)).

## Sources

- Audibert, Munos, Szepesvári 2009 TCS journal: http://imagine.enpc.fr/~audibert/Mes%20articles/TCS08.pdf — Theorem 1, eq. (7), p. 8 of preprint
- Audibert, Munos, Szepesvári 2007 ALT conference: http://imagine.enpc.fr/~audibert/ucb_alt.pdf — Theorem 1, eq. (4), p. 6 of preprint; Springer DOI: https://link.springer.com/chapter/10.1007/978-3-540-75225-7_15
- Maurer, Pontil 2009 COLT: http://www.andreas-maurer.eu/svp-final.pdf — Theorem 4, p. 3 of preprint; arXiv: https://arxiv.org/abs/0907.3740
- Mnih, Szepesvári, Audibert 2008 ICML: https://www.cs.toronto.edu/~vmnih/docs/ebstop.pdf — §2 ("Hoeffding Bounds vs. Empirical Bernstein Bounds"), p. 2

