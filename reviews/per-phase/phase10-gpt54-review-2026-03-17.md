# Referee Report on `solveall-proof-post.tex`

Date: 2026-03-17  
Scope: primary review of `solveall-proof-post.tex`, with cross-checks against `proof/pac-bayes-ai-assisted-proof-updated-3-12-2026.tex`.

## Executive Summary

The document contains several mathematically sound local components, especially the monotonicity lemmas for `\klinv`, the Pinsker proof, and the combinatorial counting argument in the Kendall-`\tau` section. However, there remain a number of substantial issues in the global theorem package.

The most serious issue is not a local algebra mistake but a missing bridge: the paper claims ImageNet-scale non-vacuity for the present split-sample PAC-Bayes-kl framework by importing Zhou et al.'s result, but it does not show that Zhou et al.'s witness transfers unchanged into the current admissibility conditions. This affects the central advertised resolution of the open problem.

In addition, several theorem statements are stronger than the proofs justify, especially for probability bookkeeping, continuous-hyperparameter polynomial-time claims, and the interpretation of predictive tightness.

## Bottom-line Verdict

- The local technical lemmas are mostly sound.
- The core certificate theorem is close to correct, but its stated domain is too broad.
- The finite-grid runtime theorem is mostly salvageable.
- The continuous-`\Lambda` extension is under-justified.
- The ImageNet non-vacuity transfer is not currently established.
- The predictive-tightness criterion is proved only in a conditional/non-operational sense, yet is presented as fully discharged.

## Theorem-by-Theorem Report

### Theorem 1 (`Monotonicity of \kl(p\|q) in q`)

**Assessment:** Correct.

**Comments:**  
The derivative computation is correct, and the sign argument can be tightened by observing directly that
`-p/q + (1-p)/(1-q) = (q-p)/(q(1-q)) > 0` for `q > p`.  
No substantive issue here.

**Severity:** None.

---

### Theorem 2 (`Monotonicity of \klinv in \varepsilon`)

**Assessment:** Essentially correct.

**Comments:**  
The weak monotonicity argument is fine. The strict monotonicity argument relies on existence/uniqueness of the boundary point, which follows from Theorem 1.  
Minor stylistic issue: the theorem statement says `p \in [0,1]`, but the strict part only makes sense when `p < 1`; this is already stated.

**Severity:** None.

---

### Theorem 3 (`Monotonicity of \klinv in p`)

**Assessment:** Correct in substance.

**Comments:**  
The derivative with respect to `p` is computed correctly. The two-case proof is valid.  
A cleaner proof would explicitly mention that `q^* = p` cannot occur in the strict part when `\varepsilon > 0`, because then `\kl(p\|p)=0 < \varepsilon` and the maximizer cannot sit at the left endpoint.

**Severity:** Minor.

---

### Theorem 4 (`PAC-Bayes-kl, Maurer variant`)

**Assessment:** Reasonable as a cited theorem.

**Comments:**  
This is treated as an external theorem, so the key question is whether the surrounding framework preserves its assumptions. The main condition needed later is independence of the prior from `S_1`, which is built into the setup.  
No issue internal to this paper, beyond the usual need to ensure the cited variant is exactly the one stated.

**Severity:** Minor/citation-level only.

---

### Theorem 5 (`Certified kl-inverse bound`)

**Assessment:** Close to correct, but the statement is too broad as written.

**Main issue 1: domain failure for `p_{cert}`.**  
The certificate is defined as
`B_{cert}(Q) := \klinv(\hat L^{(m)}_{S_1}(Q)+\varepsilon_{mc}, ... ) + \eta_{num}`.
But no assumption guarantees that `\hat L^{(m)}_{S_1}(Q)+\varepsilon_{mc} \le 1`. If this quantity exceeds `1`, then:
- the first argument of `\klinv` lies outside its stated domain `[0,1]`, and
- the bisection interval `[p_{cert},1]` used later is invalid.

This is a genuine defect in the statement, even if it is easily repairable.

**Main issue 2: probability space is broader than later references acknowledge.**  
The proof correctly works over `S_1`, Monte Carlo draws, and numerical randomness. Later theorems incorrectly restate the resulting event as a probability only over `S_1`.

**Assessment of proof body:**  
The implication chain itself is fine, assuming `p_{cert}` is brought back into `[0,1]`.

**Severity:** Substantial, but likely easy to fix.

**Needed fix:** Replace the first argument by `\min\{1, \hat L^{(m)}_{S_1}(Q)+\varepsilon_{mc}\}` or add an explicit hypothesis ensuring it lies in `[0,1]`.

---

### Theorem 6 (`Polynomial-time certificate`)

**Assessment:** Partly correct, partly overclaimed.

**Finite-posterior / finite-grid part:**  
The runtime accounting is acceptable if one assumes that:
- a certified upper bound `\KL_{ub}(Q)` is available, and
- each forward-pass cost is encapsulated in `T_{fwd}`.

**Main issue 1: universality vs computability.**  
The paper claims universality over all finite-KL pairs `(P,Q)`, but the proof of polynomial-time computability only gives an explicit computation for the isotropic Gaussian special case. For a general posterior/prior pair with finite KL, there is no proof that `\KL(Q\|P)` or even a certified `\KL_{ub}` is polynomial-time computable from the representation of `P,Q`.

So the theorem is not valid in the full generality advertised elsewhere in the paper.

**Main issue 2: continuous-`\Lambda` extension is under-justified.**  
The proof assumes standard Lipschitz conditions and then asserts that `\lambda \mapsto B_{cert}(\lambda)` is Lipschitz with constant `L_B = L_p L_L + L_\varepsilon L_K/n_1`. But:
- no theorem establishes the needed regularity of `\klinv`,
- no bounded derivative constants `L_p, L_\varepsilon` are proved,
- such constants can fail to be uniform near boundary regimes.

Thus the compact continuous-`\Lambda` claim is not established in the stated generality.

**Severity:** Substantial.

**Needed fix:** Restrict the theorem to the finite-grid case, or add strong explicit regularity and representation assumptions.

---

### Lemma 1 (`Pinsker's inequality`)

**Assessment:** Correct.

**Comments:**  
This is the repaired, correct first-argument-convexity proof. No substantial issue remains.

**Severity:** None.

---

### Lemma 2 (`Maurer constant dominance`)

**Assessment:** Correct.

**Severity:** None.

---

### Theorem 7 (`Comparison theorem and non-vacuity`)

**Assessment:** Split verdict.

**Part A: abstract comparison inequality**  
The inequality
`\klinv(p,\varepsilon) \le p + \sqrt{\varepsilon/2}`
and the resulting chain
`B_{kl}^{Ma} \le B_{\sqrt{}}^{Ma} \le B_{\sqrt{}}^{Mc}`
are fine.

**Part B: transfer to ImageNet-scale non-vacuity in this framework**  
This is the paper's most serious unresolved issue.

The theorem cites Zhou et al.'s ImageNet witness and concludes that the kl-inversion certificate is non-vacuous for the same `(P,Q,S,\delta)`. But in the present paper, the framework is built around:
- a split sample `S = S_0 \cup S_1`,
- a prior measurable with respect to `S_0`, and
- independence from `S_1`.

The theorem does not prove that Zhou et al.'s construction, with the quoted KL and sample size, remains an admissible witness after imposing this split-sample independence structure. It also does not show that the quoted constants correspond to the same empirical loss and same effective sample size in the present setup.

Therefore the theorem currently proves the comparison inequality, but not the advertised concrete ImageNet witness for the current framework.

**Severity:** Fatal to the claimed ImageNet instantiation of the open-problem solution.

**Needed fix:** Either provide a new witness actually constructed inside the current framework, or weaken the theorem to a conditional statement: if an admissible split-sample witness satisfies `B_{\sqrt{}}^{Mc}<1`, then the kl-inverse certificate is also non-vacuous.

---

### Theorem 8 (`Kendall \tau lower bound`)

**Assessment:** The combinatorial argument is sound, but the theorem is weaker than advertised and one probability statement is misstated.

**What is correct:**  
The counting argument based on `\gapmax` and `\delta_L` is valid. The domain guard `\tilde k = \min(k_{max}, M-1)` is also correct.

**Main issue 1: wrong probability space.**  
The theorem says `\Pr_{S_1}[\mathcal E] \ge 1 - M\delta`. But `\mathcal E` depends on the computed certificates, which in turn depend on Monte Carlo randomness and numerical randomness if those are part of the certification procedure. The result should be stated on the joint randomness space, unless `\varepsilon_{mc}=\eta_{num}=0` and numerical randomness is absent.

**Main issue 2: non-operational notion of predictive tightness.**  
The lower bound depends on `\gapmax` and `\delta_L`, both defined using the true risks `L_\mathcal D(Q_\lambda)`. Thus the theorem is mathematically valid only as a conditional/ex post statement, not as an a priori theorem-grade certification of ranking quality. This does not make the theorem false, but it substantially weakens its interpretation as a solved criterion.

**Severity:** Substantial for presentation; not a proof failure.

---

### Theorem 9 (`Direct monotonicity`)

**Assessment:** Correct as a deterministic monotonicity statement, assuming the certificate arguments are well-defined.

**Comments:**  
The proof is straightforward and valid. However, the conditioning on the event `\mathcal E` is unnecessary: the theorem does not use that event at all. The result is deterministic once the inputs are defined.

**Severity:** Minor.

---

### Theorem 10 (`Master Theorem`)

**Assessment:** Overstated relative to what earlier theorems establish.

**Criterion (I): non-vacuity.**  
The upper-bound inequality is fine modulo the domain fix from Theorem 5. But the global claim that the open problem is resolved at ImageNet scale depends on the unresolved bridge issue from Theorem 7.

**Criterion (II): polynomial time.**  
The finite-grid version is plausible under explicit computability assumptions on `\KL_{ub}`. The universal formulation remains too strong.

**Criterion (III): predictive tightness.**  
The theorem presents predictive tightness as simultaneously discharged, but the actual theorem gives:
- a conditional lower bound depending on unknown population quantities, and
- a sufficient pairwise monotonicity condition.

This is weaker than the informal criterion “the bound ranking across hyperparameters agrees with true risk ranking” unless one is explicit that the theorem gives only a conditional/worst-case structural guarantee, not a practically certifiable ranking theorem.

**Main issue 1: wrong probability space again.**  
The statement says “with probability `\ge 1-M\delta` over `S_1`,” but the joint randomness issue from Theorem 8 persists.

**Main issue 2: overclaim in assembling the three criteria.**  
As written, the theorem presents the three criteria as fully solved. In reality:
- criterion (I) needs the missing Zhou-bridge or a new witness,
- criterion (II) needs restricted admissible classes or extra assumptions,
- criterion (III) is proved only in a conditional/ex post sense.

**Severity:** Substantial to fatal at the level of the advertised “problem solved” conclusion.

---

## Cross-Check Against the Extended Proof

The same core issues persist in `proof/pac-bayes-ai-assisted-proof-updated-3-12-2026.tex`, because the condensed self-contained proof reuses the same theorem statements and proof skeletons.

In particular, the following issues appear in both places:

1. The `p_{cert}` domain problem.
2. The continuous-`\Lambda` Lipschitz/polytime overclaim.
3. The Zhou-to-current-framework transfer gap.
4. The probability statements written as probabilities over `S_1` alone.
5. The tension between “universality” and actually polynomial-time computability.

The extended proof does contain some language acknowledging that the theoretical `\tau` bound can be vacuous in practice, which is helpful. But that does not fully resolve the overclaim in the top-line “all three criteria solved” presentation.

## Recommended Disposition

If this were a journal submission in its current form, my recommendation would be:

- **Reject in current form / major revision required** if the claim remains “the open problem is solved.”
- **Potentially publishable after major revision** if the claims are narrowed to what is actually proved.

## What Is Salvageable

There is still a solid paper here if the claims are reframed appropriately. A more defensible version would say something like:

- We prove a self-contained certificate theorem for split-sample PAC-Bayes-kl with numerical error accounting.
- We prove monotonicity and comparison lemmas showing kl-inversion dominates Pinsker-style relaxations.
- We give a finite-grid polynomial-time computation result under explicit computability assumptions on the KL upper bound.
- We prove a conditional rank-consistency theorem.
- We provide empirical evidence at MNIST and ImageNet scale.

That would be much easier to defend than the present “full resolution of the open problem” language.
