# Mathematical Audit Report (Latest LLM Extensions)

**Date:** 2026-03-10  
**Target file audited:** `pac-bayes-solve-attempt-2026-03-09.md`  
**Method:** line-by-line local read + independent cross-verification (Oracle, Explore, Librarian, independent verifier agent)

## Verdict

**FAIL (blocking issues found in latest added sections).**

The fixed-\(Q\) core (Section N) remains structurally consistent under explicit assumptions, but newly added sections (especially **T, U, X, Y, Z**) contain mathematical and adjudication-level defects that prevent a valid “solved” claim.

## Blocking Issues (with line references)

1. **Section T1 concavity proof is not valid as written**  
   - **Lines:** 862–874  
   - **Issue:** determinant formula used for Hessian of the implicit map \(q^*(p,\varepsilon)\) is incomplete for a full joint-concavity proof; required second-order implicit terms are missing.  
   - **Impact:** claim of **joint strict concavity** is unproven.

2. **Section T2 downstream claims depend on invalid T1 result**  
   - **Lines:** 880–883  
   - **Issue:** non-convexity/tractability conclusions are stated as consequences of T1.  
   - **Impact:** these conclusions are unsupported until T1 is repaired or weakened.

3. **U2 gap upper-bound derivation omits numeric-bracketing slack and assumes concentration in a potentially data-dependent setting**  
   - **Lines:** 919–933 (also 922, 931)  
   - **Issue A:** bound on \(\mathrm{gap}_\lambda\) is written without explicit \(+\tau\)-style numeric bracketing contribution despite use of \(B^{num}\).  
   - **Issue B:** concentration step at line 931 needs explicit assumptions if \(Q_\lambda\) depends on the same sample.  
   - **Impact:** proposition is not theorem-clean as stated.

4. **U3 theorem title mismatches metric actually bounded**  
   - **Lines:** 942 vs 955–958  
   - **Issue:** title says “Spearman \(\rho\) lower bound,” statement proves a bound on **Kendall \(\tau\)**.  
   - **Impact:** claim mismatch / metric substitution error.

5. **Asymptotic statement overclaims without required parameter limits**  
   - **Lines:** 1011, 1313–1314  
   - **Issue:** “\(\tau\to1\) as \(n_1\to\infty\)” is asserted without simultaneously requiring vanishing MC/numerical slack where needed.  
   - **Impact:** asymptotic claim is too strong as written.

6. **“Checkable conditions” wording overstates observability**  
   - **Lines:** 1010, 1014, 1317  
   - **Issue:** conditions use true-risk separation quantities that are not directly observable/certifiable from certificates alone.  
   - **Impact:** epistemic status is overstated.

7. **Y4/Y5.2 contradiction: unverified external details used as if established**  
   - **Lines:** 1203–1216 vs 1238  
   - **Issue:** Y4 states specific external facts and numerical implications, while Y5.2 says exact published values were not extracted and reconstructions are inferred.  
   - **Impact:** inference chain for Q1 closure is not fully evidence-clean.

8. **Section Z overclaims full closure (“Status: SOLVED”)**  
   - **Lines:** 1252–1348 (especially 1347)  
   - **Issue:** this section promotes conditional / partially unverified arguments to final solved status.  
   - **Impact:** invalid final adjudication against document’s own closure gates.

## Non-Blocking but Important Consistency Notes

- `tight-pac-bayes-bounds-deep-networks.md` remains mostly a problem statement and is not the source of the blocking proof defects above.  
- Core PB-kl template structure is broadly consistent with standard forms, but this does not validate the newer closure claims in T/U/X/Y/Z.

## Required Resolution Path

1. **Downgrade status claims** in X/Z from solved to conditional/open until blocking proofs are repaired.  
2. **Repair or weaken Section T** (joint concavity theorem).  
3. **Fix U2/U3 rigor** (gap bound assumptions, metric naming, numeric slack accounting).  
4. **Clean external-evidence usage** in Y4/Y5.2 (either verified extraction or explicit assumption-only labeling).  
5. Re-run full line-by-line adversarial verification after patches.

---

**Conclusion:** latest LLM-added extensions are **not mathematically closure-safe** in current form; do not keep “Status: SOLVED” until the above are corrected and re-verified.
