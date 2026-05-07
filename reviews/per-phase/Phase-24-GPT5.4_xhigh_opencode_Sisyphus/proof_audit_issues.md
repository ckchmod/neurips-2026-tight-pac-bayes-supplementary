# Detailed audit of issues in `solveall-proof-post(2).tex`

## Scope of this audit

This note audits the proof document as written in `solveall-proof-post(2).tex`. The PDF was not machine-readable in this environment, so the TeX source is treated as the source of record. The goal here is not to rewrite the proof, but to identify places where the logic is incomplete, overstated, or dependent on assumptions that are not actually discharged.

---

## Executive summary

The document contains a substantial amount of real mathematical structure. In particular, the monotonicity lemmas for `klinv`, the certificate theorem, the comparison inequality, and the finite-grid Kendall-`\tau` counting argument are mostly coherent at the local proof level.

The main problems are higher-level:

1. **The document overclaims what has been formally established.**
   The strongest empirical claims are repeatedly made using **plug-in approximations** with `\varepsilon_{mc}=\eta_{num}=0`, while the formal theorem chain is about tracked tolerances and certified bounds.

2. **The “solved open problem” claim is stronger than the proved theorem chain supports.**
   The Master Theorem gives structural and conditional statements, but the conclusion presents them as if all three criteria have been fully discharged at theorem level for the exhibited family.

3. **Criterion 3 (“predictive tightness”) is not actually certified at the same level as Criteria 1 and 2.**
   The theorem gives a lower bound in terms of unknown quantities like `\gapmax` and `\delta_L`, and the empirical section uses test-risk surrogates and plug-in certificates to bridge the gap. That is evidence, not a complete formal discharge.

If the paper is meant to be fully rigorous, the top-level claim should be weakened unless the whole claimed solved family is formally certified under nonzero tracked Monte Carlo and numerical tolerances, and unless Criterion 3 is reframed much more carefully.

---

## A. Major issues affecting the main claim

### A1. The document repeatedly treats plug-in bounds as if they were formal certificates

**Where:** lines 513–515, 517, 544, 564, 571, 633.

**Why this is a problem:**

At lines 513–514, the text explicitly says:

> the reported bounds are therefore plug-in approximations to the formal certificates of Theorem `\ref{thm:certificate}`.

That is an important limitation. But the surrounding text then repeatedly speaks as though the plug-in values establish the criterion itself:

- line 515: “10/10 non-vacuous kl-inverse certificates”
- line 517: “80/80 non-vacuous certificates across all configurations”
- line 544: the “official solved family” simultaneously achieves all three criteria
- line 564: “40/40 non-vacuous plug-in certificates” is mixed with theorem-level rhetoric
- line 633: “We have resolved the open problem” followed immediately by “90/90 non-vacuous plug-in certificates”

The formal theorem chain proves validity for `B_{\mathrm{cert}}`, not for the plug-in approximation obtained by setting `\varepsilon_{mc}=\eta_{num}=0` unless that is justified separately. The five tracked witnesses partially address this, but only for five specific examples, not for the full family.

**Why it matters:**

If the open problem asks for a rigorous PAC-Bayes framework satisfying all three criteria simultaneously, then reporting that many *plug-in approximations* are non-vacuous is not enough to claim formal resolution. The paper needs to clearly separate:

- what is proved for the actual certificate `B_{\mathrm{cert}}`, and
- what is merely observed for plug-in approximations.

**Severity:** high.

---

### A2. The “official solved family” claim is stronger than the evidence given

**Where:** lines 544–545, 562–564, 633.

**Why this is a problem:**

The document designates `\Lambda_\star` as the “official solved family” and says it simultaneously achieves all three criteria. But the evidence provided for that family is mixed:

- formal non-vacuity with tracked error tolerances is shown only for **five witnesses** (lines 546–562),
- the broader “40/40 non-vacuous” statement is only about **plug-in certificates** (line 564),
- the ranking evidence for criterion 3 relies on test-estimated risk and later heuristic/empirical arguments.

So the document has not actually shown, for all 40 members of `\Lambda_\star`, a fully formal theorem-level statement of the sort the opening claims suggest.

**Why it matters:**

The existence claim for the open problem needs one fully rigorous exhibited family. Right now, the document exhibits:

- one family with strong empirical evidence,
- five formally tracked non-vacuous witnesses inside that family,
- and separate arguments suggesting the ranking structure is robust.

That is impressive evidence, but it is weaker than “the family is formally solved as stated.”

**Severity:** high.

---

### A3. Criterion 3 is presented as a theorem-level guarantee, but is only conditionally linked to reality

**Where:** Theorem `\ref{thm:kendall}` (lines 366–415), Theorem `\ref{thm:master}` part (III) (lines 485–489), empirical bridge in Remark `\ref{rem:rank-certification}` (lines 585–627).

**Why this is a problem:**

The Kendall-`\tau` theorem is mathematically fine as a structural result: if the certificate gaps are uniformly smaller than the true-risk separations in a quantified sense, then ranking distortion is limited.

But the theorem depends on:

- `\gapmax = \max_\lambda [B_{\mathrm{cert}}(Q_\lambda) - L_\mathcal D(Q_\lambda)]`, and
- `\delta_L`, the minimum gap between unknown true risks.

Those are not quantities the theorem itself makes observable or computable. So part (III) of the Master Theorem is not a directly checkable certificate in the same way as part (I) or part (II). It is a conditional implication.

The empirical section then tries to bridge this with test-risk estimates and simultaneous Hoeffding bounds. That is useful, but it is **not the same thing** as the theorem certifying predictive tightness outright.

**Why it matters:**

The phrase in line 465—“the certified PAC-Bayes framework provides the following simultaneous guarantees”—reads too strongly. Part (III) is not a direct certified guarantee unless the unknown gap parameters are themselves controlled.

**Severity:** high.

---

### A4. The conclusion overstates the strength of the result

**Where:** lines 633–634.

**Why this is a problem:**

The conclusion says:

> We have resolved the open problem ... simultaneously achieves non-vacuous bounds at practical scale, polynomial-time computability, and predictive tightness across hyperparameters.

That statement reads as if all three have been fully established at the same level of rigor. But in the body:

- criterion 1 at scale is largely supported by plug-in approximations, not formal tracked certificates for the whole family,
- criterion 2 is the cleanest part,
- criterion 3 depends partly on empirical test-risk surrogates and partly on a theorem with unknown latent quantities.

So the conclusion is too categorical relative to the internal evidence.

**Severity:** high.

---

## B. Theorem-level issues and logical gaps

### B1. Theorem `\ref{thm:comparison}` conflates analytic dominance with empirical non-vacuity

**Where:** lines 316–361, especially 329–330 and 360.

**Why this is a problem:**

The theorem statement is half analytic and half empirical.

The analytic part is:

`\klinv(p,\varepsilon) \le p + \sqrt{\varepsilon/2}`

and the derived comparison chain.

But the remark and Step 3 then say empirical experiments “confirm non-vacuity at ImageNet scale within the present framework.” This is not wrong as a qualitative statement, but it is out of place in a theorem whose main content is analytic and which, elsewhere in the paper, is used to support stronger claims than the data strictly justify.

**What should be fixed:**

Keep the theorem purely analytic, and move the empirical non-vacuity discussion into the empirical section with a precise label such as “plug-in empirical evidence” or “formal tracked witnesses.”

**Severity:** medium-high.

---

### B2. Equality statement in Theorem `\ref{thm:comparison}` should be phrased more carefully

**Where:** line 322 and the equality discussion at line 341.

**Issue:**

The theorem says:

> with equality iff `\varepsilon = 0`.

As written, the inequality is

`\klinv(p,\varepsilon) \le p + \sqrt{\varepsilon/2}`.

For `\varepsilon = 0`, equality indeed holds because `\klinv(p,0)=p`. For `p=1` and `\varepsilon>0`, the right-hand side is outside `[0,1]`, so the inequality is trivially strict. That does not make the statement false, but the equality/tightness wording reads as if the right-hand side is always a natural bound inside the same range. The statement would be cleaner as a one-sided inequality, with equality characterization discussed separately.

**Severity:** low-medium.

---

### B3. Theorem `\ref{thm:certificate}` depends critically on a special numerical-bisection convention that should be stated more prominently

**Where:** lines 191–194, 217–221, 230–232.

**Why this is a problem:**

The proof is valid only because the numerical routine is assumed to return an **upper bracket endpoint** satisfying

`\klinv(\cdot) \le B_{\mathrm{cert}}^{num}(Q) \le \klinv(\cdot)+\eta_{num}`.

That is not the default behavior of many bisection implementations, which return the midpoint or a bracket center. The theorem does say this eventually, but the whole validity argument depends on it, so it should be stated as part of the theorem assumptions, not buried in the proof/remark.

**Why it matters:**

Without the upper-endpoint convention, you only get an approximate value, not necessarily a certified upper bound.

**Severity:** medium.

---

### B4. Theorem `\ref{thm:polytime}` contains an under-justified continuous-`\Lambda` extension

**Where:** lines 265–266.

**Why this is a problem:**

The compact-continuous-`\Lambda` remark asserts that the certificate map is Lipschitz and that covering-number arguments then give polynomial total runtime for fixed dimension. But the proof is omitted, and the derivative-control discussion is too compressed for a claim at this level.

This is not used in the main theorem, so it is not a fatal issue. But in a proof document that emphasizes rigor, the remark sounds stronger than it is.

**Recommended fix:**

Either remove it, or clearly label it as an informal extension not used anywhere in the main claims.

**Severity:** medium.

---

### B5. The Master Theorem packages conditional and directly certified statements under one “simultaneous guarantees” heading

**Where:** lines 465–489.

**Why this is a problem:**

Part (I) is a direct upper bound on risk under the high-probability event.

Part (II) is a runtime guarantee under the algorithmic assumptions.

Part (III), however, is not a direct observed certificate but a bound in terms of unknown true-risk structure (`\gapmax`, `\delta_L`). It should not be presented at the same rhetorical level as if all three were equally operationally discharged.

**Severity:** medium-high.

---

## C. Probability bookkeeping and familywise claims

### C1. The global confidence accounting is conservative in theorems but sharper in remarks, which weakens the presentation of the main result

**Where:** lines 372, 465, 495–496, and Remark `\ref{rem:tighter}` at lines 504–506.

**Why this is a problem:**

The theorem statements use the conservative bound `1-M\delta`, while the remark explains that with common priors the PAC-Bayes event is shared and a sharper accounting is available. That is mathematically okay, but because the “solved family” rhetoric depends on confidence allocation, the sharper accounting is not merely cosmetic. It affects how convincing the main claim is.

The document currently uses the weaker theorem statement in the main theorem and the more relevant sharper version in a remark and later prose. That creates a mismatch between the formal headline theorem and the way the empirical family is sold.

**Severity:** medium.

---

### C2. The formal-vs-plug-in distinction is especially important because `\varepsilon_{mc}` can be large at small `m`

**Where:** lines 580–582.

**Why this matters:**

The EfficientNet-B0 witness is actually a very strong illustration of the problem. At `m=10`, the tracked certificate moves from plug-in `0.239` to formal `0.709`. That is still non-vacuous, but it shows the plug-in approximation can be dramatically tighter than the actual tracked certificate.

This makes the repeated use of plug-in values in the “problem solved” rhetoric especially risky.

**Severity:** high in relation to presentation; not a theorem error.

---

## D. Empirical-to-theoretical bridge issues

### D1. The rank-certification remark is useful evidence, but it does not fully prove criterion 3 as stated

**Where:** lines 585–627.

**Why this is a problem:**

The remark shows that many pairwise orderings inferred from test risk are stable under simultaneous confidence intervals. That is a meaningful robustness argument. But it still does not yield the same kind of theorem-level statement as “predictive tightness across choices” unless the paper explicitly weakens criterion 3 to an empirically supported notion.

The remark itself admits a bridge is needed:

> To bridge the gap between the test-estimated rank correlation ... and the true-risk ordering required by criterion 3 ...

That sentence is exactly right. The issue is that the conclusion later speaks as though the bridge has fully closed the theorem gap.

**Severity:** medium-high.

---

### D2. The claim that overall criterion 3 is achieved is not well aligned with the reported overall Kendall `\tau = 0.450`

**Where:** lines 542, 573, 633.

**Why this is a problem:**

The opening problem asks for bounds that “strongly track true test risks.” The reported overall ImageNet Kendall `\tau = 0.450` is moderate, not obviously “strong” without further qualification. The document then narrows attention to the no-fine-tune family `\Lambda_\star`, where `\tau = 0.987`, and declares that family the official solved family.

That move may be defensible, because the problem is existential. But the document should say much more clearly that:

- the whole 80-configuration collection does **not** uniformly satisfy a strong version of criterion 3,
- the existential claim is being discharged by a narrower subfamily.

Right now, this is present, but not emphasized enough to keep the conclusion from sounding broader than the evidence.

**Severity:** medium.

---

### D3. “All three criteria are confirmed empirically” is too sweeping given the formal caveat one sentence later

**Where:** lines 513–514.

**Issue:**

The section opens by saying all three criteria are confirmed empirically, then immediately says the reported bounds are plug-in approximations to the formal certificates. Those two sentences pull in opposite directions. The first is rhetorically strong; the second is a real caveat.

**Severity:** medium.

---

## E. Smaller mathematical and editorial issues

### E1. The external citation to Maurer is plausible but should be checked against the exact theorem statement

**Where:** lines 154–161.

**Issue:**

The cited Maurer-form PAC-Bayes-kl theorem is plausible and standard-looking, but because it is used as the foundation of the whole paper, the exact formulation should be checked carefully against the source:

- whether the universal quantifier over all `Q` is exactly as stated,
- whether the `n_1 \ge 8` condition is exactly a theorem assumption,
- whether the constant is exactly `\ln(2\sqrt{n}/\delta)` in the cited form.

The external check I ran suggests the statement is probably right in substance, but it did not fully verify the exact theorem text from the original source.

**Severity:** medium as a citation-accuracy issue.

---

### E2. Terminology shifts between “certificate,” “plug-in certificate,” and “formal certificate” create ambiguity

**Where:** throughout Section 7 and the conclusion.

**Issue:**

Sometimes `B_{\mathrm{cert}}` means the formally tracked certificate. Elsewhere “certificate” is used colloquially for the plug-in quantity `B_{\kl}^{\mathrm{Ma}}`. That makes the strongest claims difficult to parse precisely.

**Recommended fix:**

Reserve:

- **formal certificate** for tracked `B_{\mathrm{cert}}`,
- **plug-in bound** for the empirical quantity with `\varepsilon_{mc}=\eta_{num}=0`.

**Severity:** medium.

---

### E3. The statement “universality over all admissible prior-posterior pairs” is rhetorically broader than the actual computability theorem

**Where:** lines 68–75, 633.

**Issue:**

The framework is universal in a validity sense for admissible pairs with finite KL, but the polynomial-time theorem requires a polynomial-time computable certified upper bound `\KL_{ub}` and efficient sampling/evaluation assumptions. That is a much narrower computational claim than the language of universality may suggest.

**Severity:** low-medium.

---

## Bottom-line assessment

### What looks solid

- The monotonicity lemmas for `\klinv` are broadly sound.
- The certified bound theorem has a coherent logic under its stated numerical conventions.
- The polynomial-time argument is reasonable under the stated computational assumptions.
- The Kendall-`\tau` counting proof is structurally fine as a conditional combinatorial statement.

### What does **not** currently justify the paper’s top-line claim

- Plug-in empirical non-vacuity is repeatedly presented as if it established formal non-vacuity at scale.
- The “official solved family” is not fully certified in the same formal sense across all members.
- Criterion 3 is not proved at the same level as criteria 1 and 2; it is partly theorem-conditional and partly empirical.
- The conclusion therefore overstates the result.

### Safest rigorous reframing

If you want the document to be maximally defensible, the conclusion should be softened to something like:

> We provide a PAC-Bayes framework with rigorous certificate and runtime theorems, a conditional theorem relating certificate slack to rank consistency, strong empirical evidence on large-scale models, and formally tracked non-vacuous witnesses across major architecture families.

That would still be a strong contribution, while avoiding the strongest overclaim presently made.
