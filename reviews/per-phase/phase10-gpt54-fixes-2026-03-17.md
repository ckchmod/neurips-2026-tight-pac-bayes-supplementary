# Proposed Fixes to Problematic Statements

Date: 2026-03-17  
Target files: `solveall-proof-post.tex` and `proof/pac-bayes-ai-assisted-proof-updated-3-12-2026.tex`

## Executive Assessment

Most of the issues are addressable, but not all in the same way.

- Some are **straightforward statement repairs**.
- Some are **scope-reduction fixes** that weaken claims but preserve correctness.
- One major issue — the transfer from Zhou et al. to the present split-sample framework — requires **new justification or a new witness**, not just editing.

## Issue-by-Issue Fixes

### 1. Domain problem in Theorem 5 and downstream theorems

**Problem:** `p_{cert} = \hat L^{(m)}_{S_1}(Q)+\varepsilon_{mc}` may exceed `1`.

**Fix:** redefine
```tex
p_{\mathrm{cert}} := \min\!\left\{1,\, \hat{L}_{S_1}^{(m)}(Q)+\varepsilon_{mc}\right\}.
```
Then use `\klinv(p_{cert}, \varepsilon)` and bisection on `[p_{cert},1]`.

**Status:** Easy and fully addressable.

---

### 2. Probability statements in Theorems 8--10 use `\Pr_{S_1}` incorrectly

**Problem:** the certification event depends on `S_1`, Monte Carlo draws, and possibly numerical randomness.

**Fix option A:** rewrite all such statements over the joint randomness:
```tex
\Pr\bigl[\mathcal E\bigr] \ge 1 - M\delta,
```
where the probability is over `S_1`, Monte Carlo draws, and numerical randomness.

**Fix option B:** if the empirical section truly uses `\varepsilon_{mc}=0` and deterministic numerics, then explicitly separate:
- the formal theorem with joint randomness, and
- the empirical special case with only `S_1` randomness.

**Status:** Easy and fully addressable.

---

### 3. Theorem 7 overstates the Zhou et al. transfer

**Problem:** Zhou et al.'s ImageNet witness is imported without proving it remains admissible under the current split-sample framework.

**Fix option A: weaken the theorem.**  
Replace the concrete ImageNet claim with a conditional statement:

> If there exists an admissible prior-posterior pair in the present framework such that `B_{\sqrt{}}^{Mc}<1`, then `B_{kl}^{Ma}<1` as well.

This preserves the mathematical comparison theorem without overclaiming a witness.

**Fix option B: provide a new witness.**  
Actually construct or cite a split-sample ImageNet witness satisfying the current assumptions, with verified values of:
- `\hat L`,
- `n_1`,
- `\KL(Q\|P)`,
- prior independence from `S_1`.

Only this option supports the current “ImageNet-scale solved” framing.

**Status:** Addressable only by either weakening the claim or supplying new mathematics/experimental justification.

---

### 4. Universality vs polynomial-time computability

**Problem:** the paper claims universality over all finite-KL pairs but proves polynomial-time computation only for special KL forms.

**Fix option A: restrict the admissible class.**  
State explicitly that the polynomial-time theorem applies to a represented class of `(P,Q)` pairs for which a certified `\KL_{ub}` can be computed in polynomial time.

For example:

> For any posterior family equipped with a polynomial-time computable certified KL upper bound `\KL_{ub}(Q)`, the certificate is polynomial-time computable.

**Fix option B:** split the claims.
- Universality belongs to the *validity* theorem: whenever finite KL exists, the abstract PAC-Bayes-kl inequality applies.
- Polynomial time belongs only to the *computational subclass*.

**Status:** Fully addressable by reframing; no new mathematics required.

---

### 5. Continuous-`\Lambda` extension in Theorem 6 is under-justified

**Problem:** unproved Lipschitz regularity of `\klinv` and certificate map.

**Fix option A: delete the continuous-`\Lambda` extension.**  
Keep only the finite-grid theorem.

**Fix option B: add strong explicit hypotheses.**  
For example, restrict to a compact parameter region where:
- `p_{cert}(\lambda) \in [0,1-\gamma]`,
- `\varepsilon_{pb}^{cert}(\lambda)` stays in a compact interval,
- the inverse solution `q=\klinv(p,\varepsilon)` stays uniformly away from `1`, and
- derivatives of `\klinv` are uniformly bounded.

Then prove the Lipschitz constants.

**Status:** Addressable, but easiest by deleting or downgrading this extension.

---

### 6. Predictive tightness is overinterpreted

**Problem:** Theorem 8 depends on unknown quantities `\gapmax` and `\delta_L`, so it is not an operationally certifiable ranking theorem.

**Fix option A: weaken the language.**  
Replace “predictive tightness is solved” with something like:

> The framework satisfies a conditional rank-consistency guarantee and a deterministic pairwise monotonicity property.

**Fix option B: move the strong empirical claim out of the theorem package.**  
State that strong predictive tightness is supported empirically rather than fully certified theoretically at ImageNet scale.

**Status:** Fully addressable by wording changes.

---

### 7. Master theorem overclaim

**Problem:** The master theorem says all three criteria are simultaneously satisfied, but this bundles together results that currently have different logical strengths.

**Fix:** replace the current theorem by a narrower synthesis theorem, e.g.:

> Under assumptions (A1)--(A4) and assuming a polynomial-time computable certified KL upper bound, the framework provides (i) valid certificates, (ii) finite-grid polynomial-time computability, and (iii) conditional rank-consistency guarantees.

Then move the ImageNet-scale and open-problem-solved language to a discussion section, conditioned on supplying an admissible witness.

**Status:** Fully addressable by reframing, unless the stronger claim is retained.

---

## Suggested Replacement Wording

### Safer replacement for the top-line claim

Current spirit:
> We have resolved the open problem.

Safer replacement:
> We establish a self-contained split-sample PAC-Bayes-kl certification framework with provable validity, finite-grid polynomial-time computability under explicit KL-computability assumptions, and conditional rank-consistency guarantees. We also present empirical evidence of non-vacuity and strong ranking behavior at MNIST and ImageNet scale.

This is materially easier to defend.

## Which Issues Are Truly Hard?

### Straightforward fixes
- `p_{cert}` clamping
- wrong probability space notation
- unnecessary conditioning in Theorem 9
- theorem wording cleanup around `\varepsilon > 0` vs `\varepsilon = 0`

### Medium-difficulty fixes
- separating universality from computability
- weakening the master theorem
- reframing predictive tightness as conditional/theoretical plus empirical
- removing or restricting the continuous-`\Lambda` claim

### Hard fix requiring new justification
- proving that Zhou et al.'s ImageNet witness really instantiates the current split-sample framework, or else replacing it with a new admissible witness.

This is the only issue I would call structurally nontrivial.

## Overall View

Yes, most issues are addressable.

But the answer depends on what you want to preserve:

- If you are willing to **narrow the claims**, then almost everything is repairable.
- If you want to keep the exact headline **“the open problem is solved in full theorem-grade form at ImageNet scale”**, then the Zhou-bridge issue is the main obstacle and needs genuinely new justification.
