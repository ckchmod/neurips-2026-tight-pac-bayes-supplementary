# Review of Monotonicity Properties of $\text{kl}^{-1}$

I've gone through each theorem and proof in detail. The overall structure is sound and the results are correct, but there are several gaps in rigor worth flagging, ranging from a genuine (though recoverable) hole to minor omissions.

---

## Theorem 1 (Monotonicity of $\text{kl}(p\|q)$ in $q$)

**Issue 1: The derivative vanishes at $q = p$, but the proof doesn't acknowledge this.** For $p \in (0,1)$, the derivative simplifies to

$$\frac{\partial}{\partial q}\text{kl}(p\|q) = \frac{q - p}{q(1-q)},$$

which is exactly zero at $q = p$, not positive. The proof's bounding argument ("$p/q < 1$ and $(1-p)/(1-q) > 1$, so the derivative is positive") is valid only on the *open* interval $(p,1)$, yet the theorem claims strict monotonicity on the *closed-at-left* interval $[p,1)$.

The claim is still true, but it requires one additional sentence: since the derivative is strictly positive on $(p,1)$ and $\text{kl}(p\|p) = 0$, we have $\text{kl}(p\|q) = \int_p^q \frac{t-p}{t(1-t)}\,dt > 0$ for every $q > p$, which gives strict increase on $[p,1)$. As written, the proof leaves this gap.

**Minor note:** The derivative simplification to $(q-p)/[q(1-q)]$ would make the positivity argument more transparent and self-contained than the indirect bounding of the two terms.

---

## Theorem 2 (Monotonicity of $\text{kl}^{-1}$ in $\varepsilon$)

**Issue 2: The jump from "supremum" to "the maximum is attained" needs more justification.** The proof asserts: "the maximum in the definition of $\text{kl}^{-1}$ is attained: $\text{kl}(p\|q^*) = \varepsilon$." The underlying reasoning — that $\text{kl}(p\|\cdot)$ is a continuous bijection from $[p,1)$ onto $[0,+\infty)$, so the preimage of $[0,\varepsilon]$ is a closed interval $[p,q^*]$ with $\text{kl}(p\|q^*) = \varepsilon$ — is correct, but the proof collapses several steps into one sentence. In particular it relies on the fact that the sup cannot be 1 (since $\text{kl}(p\|q) \to +\infty$ as $q\uparrow 1$ for $p < 1$), which ensures the sup is achieved in $(p,1)$ rather than being an unattained limit. This is worth making explicit.

That said, the final conclusion is correct.

---

## Theorem 3 (Monotonicity of $\text{kl}^{-1}$ in $p$)

This proof has the most content, and there are a few points to raise.

**Issue 3 (the most substantive): The derivative $\frac{\partial}{\partial p}\text{kl}(p\|q) = \ln\frac{p(1-q)}{q(1-p)}$ is undefined at $p = 0$.**

Both the weak and strict monotonicity arguments in Case 2 invoke this derivative to conclude $\text{kl}(p'\|q^*) \le \text{kl}(p\|q^*) $ (weak) or $< $ (strict). But the theorem allows $p = 0$, and at $p = 0$ the derivative expression is $-\infty$ (the log of zero). The result still holds — $p \mapsto \text{kl}(p\|q)$ is continuous at $p = 0$ (since $p\ln(p/q) \to 0$) and the derivative is negative on the open interval $(0, q)$ — but the proof needs to either:
- handle $p = 0$ as a separate case (via direct computation with $\text{kl}(0\|q) = -\ln(1-q)$), or
- argue that continuity at $p = 0$ plus strict decrease on $(0, q^*)$ gives the required (non-strict or strict) inequality.

As written, the derivative argument silently requires $p > 0$.

**Issue 4: In the strict monotonicity part, the "interior of the feasible set" conclusion is asserted rather than shown.** The proof ends Case 2 with: "$q^*$ lies in the interior of the feasible set for $(p',\varepsilon)$, and $\text{kl}^{-1}(p',\varepsilon) > q^*$." The passage from $\text{kl}(p'\|q^*) < \varepsilon$ to $\text{kl}^{-1}(p',\varepsilon) > q^*$ requires one more step: by continuity of $\text{kl}(p'\|\cdot)$ at $q^*$, there exists $\delta > 0$ such that $\text{kl}(p'\|q^* + \delta) \le \varepsilon$, so $q^* + \delta$ is feasible, giving $\text{kl}^{-1}(p',\varepsilon) \ge q^* + \delta > q^*$. This is straightforward but isn't spelled out.

**Issue 5 (minor): Case 1 strict monotonicity relies on $\text{kl}^{-1}(p',\varepsilon) \ge p'$ without justification.** The proof says $\text{kl}^{-1}(p',\varepsilon) \ge p'$ "by definition." This is true because $\text{kl}(p'\|p') = 0 \le \varepsilon$, so $p'$ is always feasible. It would be cleaner to state this reason explicitly, since the definition of $\text{kl}^{-1}$ as a supremum doesn't make this completely transparent on its own.

---

## Summary

No theorem statement is wrong, and the proof architecture is correct throughout. The issues are:

| # | Location | Severity | Nature |
|---|----------|----------|--------|
| 1 | Thm 1 proof | Moderate | Derivative is 0 at $q=p$; claimed positive on $[p,1)$ but only proved on $(p,1)$ |
| 2 | Thm 2 proof | Minor | Supremum = maximum claim needs the observation that $q=1$ is never feasible |
| 3 | Thm 3 proof | Moderate | Derivative of $\text{kl}$ in $p$ is undefined at $p=0$; case not handled |
| 4 | Thm 3 proof | Minor | "Interior of feasible set $\Rightarrow$ strict inequality" needs a continuity argument |
| 5 | Thm 3 proof | Minor | $\text{kl}^{-1}(p',\varepsilon) \ge p'$ should be justified, not just cited "by definition" |

Issues 1 and 3 are the ones I'd flag as genuinely needing a fix before this passes a careful referee; the others are more a matter of polish.
