## Review of the Proof of Theorem 4 (Certified kl-inverse bound)

The overall logic of the proof is sound: the four-step chain of inequalities is valid, the monotonicity theorems are invoked correctly, and the union bound closes the argument. That said, I have several observations ranging from missing definitions to a structural concern in Step 4.

### Issues

**1. The decomposition $\delta = \delta_{pb} + \delta_{mc} + \delta_{num}$ is never stated.**
The theorem statement promises "with probability $\ge 1-\delta$," but $\delta$ is never defined in terms of the three sub-budgets. The union bound at the end of the proof is the first (and only) place this decomposition appears. It should be declared in the theorem statement or at least immediately after it.

**2. $C(n_1, \delta_{pb})$ is used but not defined.**
From the PAC-Bayes theorem (Theorem 3) one can infer $C(n_1, \delta_{pb}) = \ln(2\sqrt{n_1}/\delta_{pb})$, but the proof of Theorem 4 never makes this identification explicit. If $C$ is meant to be a more general "complexity term," that abstraction should be introduced.

**3. The implicit assumption $\eta_{num} \ge 0$ is never stated.**
The chain in Steps 1–4 terminates at $B_{\text{cert}}(Q) = \text{klinv}(\cdots) + \eta_{num}$, so the final inequality relies on $\eta_{num} \ge 0$. This should be an explicit assumption (or part of the definition of the bisection tolerance).

**4. $E_{num}$ conflates an assumption with a computational guarantee.**
The event $E_{num}$ bundles two logically distinct claims: (a) $\text{KL}(Q\|P) \le \text{KL}_{ub}(Q)$, and (b) the bisection returns a value within the stated bracket. Item (a) is really a **precondition on how $\text{KL}_{ub}$ is constructed**, not something that "holds with some failure probability" in the same stochastic sense as $E_{pb}$ or $E_{mc}$. The proof itself essentially concedes this ("$E_{num}$ holds with probability 1 … by construction; $\delta_{num}$ is included for modularity and may be set to 0"). Packaging a deterministic design guarantee as a probabilistic event, complete with a nonzero failure budget, is confusing. It would be cleaner to state $\text{KL}_{ub}(Q) \ge \text{KL}(Q\|P)$ as an explicit assumption of the theorem, and reserve $\delta_{num}$ only for genuinely stochastic numerical routines (or drop it entirely and do a two-term union bound).

**5. Step 4 proves more than the theorem requires and introduces a minor logical wrinkle.**
The theorem claims $L_\mathcal{D}(Q) \le B_{\text{cert}}(Q)$. After Steps 1–3, on $E_{pb} \cap E_{mc} \cap E_{num}$ you already have

$$L_\mathcal{D}(Q) \le \text{klinv}(p_{\text{cert}},\, \varepsilon_{pb}^{\text{cert}}(Q)) \le \text{klinv}(p_{\text{cert}},\, \varepsilon_{pb}^{\text{cert}}(Q)) + \eta_{num} = B_{\text{cert}}(Q),$$

with no reference to $B_{\text{cert}}^{num}$ needed. Step 4 inserts $B_{\text{cert}}^{num}$ into the chain, which is only needed for the remark. Mixing the theorem's proof with the remark's claim muddies the structure. Moreover, the first inequality in Step 4, $\text{klinv}(\cdots) \le B_{\text{cert}}^{num}(Q)$, is a property of the bisection (it returns an *upper* bracket), but this was introduced in the preamble as a property of $B_{\text{cert}}^{num}$ **before** the events were even defined—and then Step 4 places it "on $E_{num}$." The logical dependency should be made more explicit: is the bracket guarantee part of the definition of $B_{\text{cert}}^{num}$ or part of $E_{num}$?

### Minor/Stylistic Points

**6. "Fix a posterior $Q$" vs. the uniform PAC-Bayes bound.**
The PAC-Bayes theorem holds uniformly over all $Q$, which is exactly what allows $Q$ to depend on $S_1$ in practice. The phrase "Fix a posterior $Q$" is technically correct (a universal statement implies each instance) but could mislead a reader into thinking $Q$ must be independent of $S_1$. A brief clarifying note—"$Q$ may depend on $S_1$; the bound holds pointwise for any realized $Q$ because the PAC-Bayes inequality holds uniformly"—would help.

**7. The Hoeffding application is correct but the parenthetical could be tighter.**
The proof says "Hoeffding, since $\hat{L}_{S_1}(h_{\theta_j}) \in [0,1]$." This is fine, but the key structural point is that the $\theta_j$ are i.i.d. draws from $Q$ **conditional on $S_1$**, making the summands i.i.d. bounded random variables. Stating this conditional independence explicitly would strengthen the exposition.

**8. The tower-property sentence at the very end is correct** — conditioning on $S_1$ (and $Q$, if data-dependent) makes the MC draws i.i.d., Hoeffding applies conditionally, and taking expectation over $S_1$ preserves the bound. No issues there.

### Summary

The proof is **correct in substance**. The four-step chain applies the monotonicity theorems in the right direction with the right arguments, the events are composed via union bound properly, and the Hoeffding/tower-property argument for $E_{mc}$ is valid. The issues are primarily about missing declarations ($\delta$ decomposition, $\eta_{num} \ge 0$, definition of $C$), a somewhat awkward treatment of $E_{num}$ (deterministic guarantee dressed as a probabilistic event), and Step 4 mixing the theorem's proof with the remark's concerns. None of these invalidate the result, but addressing them would improve clarity and rigor.
