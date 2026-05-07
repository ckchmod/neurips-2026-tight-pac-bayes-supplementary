# Phase 28 Agent 4 — Witness-family provenance review

**Reviewer role**: adversarial statistician, specialist concern = post-hoc selection / data-snooping bias.
**Scope**: GPT-5.4 Pro item #4 (family provenance relative to audit sample T) applied to `solveall-proof-post.tex`, Section 11 + Appendix A + Theorem 14.
**Mode**: independent assessment. I read Phase 27 Agent 3's [INFORMATIONAL] note after forming my own view.

---

## Summary verdict

GPT-5.4 Pro's concern is **real and non-trivial** but **not fatal** as currently configured. The Kendall-$\tau_a$ theorem (Thm 14) is a conditional statement: given $\Lambda$ fixed with respect to $T$, on the audit event $E_{\mathrm{audit}}$ (which has probability $\ge 1-\alpha$), the pair-count $C$ yields a valid lower bound. If $\Lambda$ were selected as a *function of* the audit outcomes on $T$, then $C$ is no longer a fixed random variable measurable w.r.t. the $(S_0,S_1,U,T,V)$ filtration on the conditioning side — it becomes a max/min over a post-hoc-chosen subfamily, and the familywise $\alpha$-budget no longer covers the set of events one is actually reporting on. In that case the "$\tau_a \ge 0.8$ with confidence $1-0.30$" claim is a selective-inference overstatement.

The paper comes close to defusing this but stops one step short. Line 761 says the family is "fixed in the manuscript independently of the final audit-side pair-count verification," which handles one timing concern (the *final* certifying audit) but **does not explicitly state that the same audit sample $T$ played no role in selecting $\{$ConvNeXt-Large, ViT-L/16, Swin-Tiny, EfficientNet-B0, ResNet-18$\}$ out of the 10-architecture pool**. Because the author has demonstrably examined the full 80-config sweep (reported as supplementary evidence) and because "representing 4 architecture families" leaves substantial discretion over *which* representative per family (ResNet-18 vs ResNet-50, ConvNeXt-Large vs ConvNeXt-Tiny, EfficientNet-B0 vs MobileNetV2, which ViT), there is a real garden-of-forking-paths surface. My severity call: **MODERATE (upgraded to MAJOR if the paper retains $\Lambda_{\mathrm{Img}}^{(4)}$ as an advertised corollary without further protocol commitment)**.

---

## Analysis of sub-questions (a)–(e)

### (a) If the 5-family were chosen AFTER observing which audit intervals overlapped, would that invalidate $\alpha=0.05$? How would Theorem 14's conditioning change?

**Yes, it would invalidate the stated confidence level**, and the mechanism is a selective-inference bias, not an arithmetic error in any individual bound.

Theorem 14's conditioning machinery is:
- $T \sim \mathcal D^{n_2}$ independent of $(S_0,S_1)$.
- $\Lambda = \{\lambda_1,\dots,\lambda_M\}$ is a **fixed finite family** (the statement is for a given $\Lambda$, not a data-dependent $\hat\Lambda(T)$).
- For a fixed $\Lambda$, the event $E_{\mathrm{audit}} = \{\forall\lambda:\;L_\mathcal D(Q_\lambda)\in I_\lambda\}$ has probability $\ge 1-\alpha$ because the Hoeffding-Bonferroni radius $t=\sqrt{\ln(2M/\alpha)/(2n_2)}$ pays the multiplicity cost for exactly these $M$ pre-specified configurations. On that event, pair separations $u_\lambda < \ell_{\lambda'}$ imply concordance **deterministically**.

If instead one sets $\Lambda^\star := \arg\max_{|\Lambda|=5,\;\Lambda\subset\Lambda_{80}} C(\Lambda,T)$ — i.e. chooses the subfamily that maximizes the certified concordant pair count given the observed audit intervals — then:

1. **The $2M/\alpha$ Bonferroni factor is wrong by a combinatorial factor.** The relevant multiplicity is no longer "5 individual audit intervals" but rather "the maximum $C$ over $\binom{10}{5}=252$ candidate 5-subfamilies," which has a different tail. One would need a uniform Hoeffding bound over the full 10-architecture pool's $\binom{10}{2}=45$ audit intervals, i.e. $t' = \sqrt{\ln(2\cdot 10/\alpha)/(2n_2)} = 0.01383$ — modest numerically, but *it was never paid*.
2. **Worse: the pair count $C$ is now selected to be optimal given $T$.** Under the null hypothesis of random concordance, even for uninformative certificates there exists a 5-subfamily achieving $C\ge 9$ with non-negligible probability (selection bias from looking at 252 candidate subfamilies). The nominal $\alpha=0.05$ no longer bounds the Type-I error of the overall inference "there exists a 5-family with certified $C\ge 9$."
3. **The $\tau_a$ conclusion is for a data-dependent random family $\Lambda^\star(T)$, not a fixed family.** Theorem 14 as stated does not cover this — its hypothesis "$\Lambda$ is fixed" is violated.

The correct conditioning under post-hoc selection would be either:
- Condition on $T$ being used only for evaluation, with a Bonferroni correction that accounts for all 252 subfamilies examined (which inflates $\alpha$ dramatically), or
- Use sample-splitting: select $\Lambda^\star$ on a pilot audit $T_1$, then re-audit on a fresh $T_2$ for inference.

### (b) Does "representing 4 architecture families" constrain enough to count as legitimate pre-registration?

**Partially, but not fully.** Saying "pick one representative per architecture family, plus one extra for the Vision Transformer family" cuts the selection space from $\binom{10}{5}=252$ to something much smaller, but it is **not** a unique specification:

- Classic CNN: $\{$ResNet-18, ResNet-50, MobileNetV2, EfficientNet-B0$\}$ → 4 choices
- Vision Transformer: $\{$ViT-S/16, ViT-B/16, ViT-L/16$\}$ → 3 choices
- Modern CNN: $\{$ConvNeXt-Tiny, ConvNeXt-Large$\}$ → 2 choices
- Swin: $\{$Swin-Tiny$\}$ → 1 choice

"One per family + two-from-Classic-CNN + one-from-ViT" gives $\binom{4}{2}\cdot 3\cdot 2\cdot 1 = 36$ candidate families (if 2 from Classic CNN), or similar orderings for other "spread the extra slot" rules. The actual selection — ConvNeXt-Large (not Tiny), ViT-L/16 (not S or B), EfficientNet-B0 (not MobileNetV2, not ResNet-50) — coincides with picking the **best plug-in** $B_{\mathrm{kl}}^{\mathrm{Ma}}$ within each family (cf. Table in §11.2, where ConvNeXt-Large = 0.147 < ConvNeXt-Tiny = 0.182; ViT-L/16 = 0.157 < ViT-B/16 = 0.165 < ViT-S/16 = 0.201; EfficientNet-B0 = 0.239 < MobileNetV2 = 0.287; ResNet-18 = 0.304 < ResNet-50 = 0.999).

That rule — "best plug-in per family, plus ResNet-18 included to cover the legacy ResNet slot" — is a *different* selection rule than "architecture-family representatives," and **it is a post-hoc rule in the sense that 'best plug-in' is itself a $(S_0,S_1)$-dependent quantity**. Plug-in values are not $T$-dependent (so they do not violate the audit-$T$ timing condition for $E_{\mathrm{audit}}$), but they *are* dependent on the same certification data the audit is supposed to validate against. More importantly, because plug-in values and audit-risk values are close (both are finite-sample estimates of $L_\mathcal D$), **choosing "best plug-in per family" is strongly anti-correlated with future audit-overlap risk** — low-plug-in configs have high certificate-order-to-audit-order correspondence almost by construction.

In short: architecture-family representation is a pre-committed *coarse* constraint that buys the paper some legitimacy, but within each family the selection rule "best-plug-in" is **empirical and not pre-registered**, and it systematically favors families with low overlap.

### (c) Is the 4-member subfamily $\Lambda_{\mathrm{Img}}^{(4)}$ also post-hoc?

**Yes, unambiguously.** $\Lambda_{\mathrm{Img}}^{(4)}$ is defined in the paper (line 881) as "dropping the single uncertified pair" — by construction a data-dependent choice. The proof note explicitly frames this as "a stronger corollary...obtained by dropping the single uncertified pair." The identity of the dropped configuration (ViT-L/16) is determined entirely by the observed audit-interval overlap, which is a function of $T$.

Under Theorem 14, $\Lambda_{\mathrm{Img}}^{(4)}$ is **not a fixed family independent of $T$**; it is a random subfamily $\hat\Lambda(T) \subseteq \Lambda_{\mathrm{Img}}^{(5)}$ defined as "the subset of $\Lambda_{\mathrm{Img}}^{(5)}$ whose audit intervals form a chain." This is a selective post-hoc choice.

The paper's own framing (line 902) does acknowledge this by treating $\Lambda_{\mathrm{Img}}^{(4)}$ only as "a stronger corollary," with the 5-family as the primary witness. But note that **the $\tau_a = 1$ claim for $\Lambda_{\mathrm{Img}}^{(4)}$ is not actually covered by Theorem 14 as stated** — the theorem requires $\Lambda$ to be fixed *before* observing $T$. Agent 3's Phase 27 note mentions this only implicitly; GPT-5.4 Pro correctly identifies it (end of item #4: "The 4-model subfamily is okay as a corollary **provided** it is viewed as a subfamily of an already simultaneously covered fixed 5-family").

The legitimate way to get $\tau_a = 1$ for the 4-family is via the "subset of a valid confidence statement" argument: if the audit event $E_{\mathrm{audit}}$ for the 5-family holds (prob $\ge 1-\alpha$), then on that event **every** subset also has its audit intervals covered, so any 4-subset trivially inherits an audit-certified concordance count. The paper does not spell this out, and the wording at lines 881-897 risks being read as a separate $\tau_a=1$ theorem rather than an on-the-event restriction of the 5-family theorem.

### (d) How many pair-overlaps would we see in the 80-config pool? Is the 5-family systematically LESS overlapping than a random 5-subset?

Using the supplementary table at §11.2 (best plug-in per architecture) as a rough proxy for the full 80-config sweep's certificate ordering:

- ConvNeXt-Large: 0.147
- ViT-L/16: 0.157
- ViT-B/16: 0.165
- ConvNeXt-Tiny: 0.182
- ViT-S/16: 0.201
- Swin-Tiny: 0.201
- EfficientNet-B0: 0.239
- MobileNetV2: 0.287
- ResNet-18: 0.304
- ResNet-50: 0.999

For the 5-family to have separation $\ge 2t = 0.0266$ (twice the audit half-width) between successive certificate values, consecutive gaps matter. In the 10-architecture pool, the gaps between consecutive plug-in values are:

| pair (consecutive) | gap |
|---|---|
| CXL → ViT-L | 0.010 (overlap) |
| ViT-L → ViT-B | 0.008 (overlap) |
| ViT-B → ConvNeXt-Tiny | 0.017 (overlap) |
| CvN-T → ViT-S | 0.019 (overlap) |
| ViT-S → Swin-T | 0.000 (overlap, tie) |
| Swin-T → EffB0 | 0.038 (separated) |
| EffB0 → MobNetV2 | 0.048 (separated) |
| MobNetV2 → ResNet-18 | 0.017 (overlap) |
| ResNet-18 → ResNet-50 | 0.695 (separated) |

So in the *full 10-config sweep*, among 45 unordered pairs, a crude count suggests roughly 15-20 pairs would have overlapping audit intervals at $t\approx 0.013$ (the cluster of 5 configs with plug-in values in $[0.147,0.201]$ produces $\binom{5}{2}=10$ near-tied pairs, plus MobileNetV2/ResNet-18 ties). A random 5-subset of 10 configs therefore faces an expected $\binom{5}{2}\cdot \Pr[\text{random pair overlaps}]$ overlap count. Using plug-in values as a proxy, plug-in pair overlaps (|diff| $< 2t = 0.027$) in 10 configs: approximately $8-10$ out of 45 pairs overlap, so the random-5-subset expected overlap count is around $10\cdot (10/45) \approx 2.2$ pairs.

**The chosen 5-family has exactly 1 overlap (ViT-L/16 vs ConvNeXt-Large), which is meaningfully below the average of ~2.2**. This is consistent with (but does not prove) selection bias. Alternative 5-subsets would routinely yield $C \in \{6,7,8\}$; obtaining $C=9$ is a favorable tail.

More sharply: **the 5-family excludes the entire "near-tied cluster" of $\{$ViT-B/16, ConvNeXt-Tiny, ViT-S/16$\}$** whose plug-in values are in $[0.165,0.201]$ and whose certificates would therefore overlap with each other **and** with Swin-Tiny and ViT-L/16. Excluding these configurations is exactly the selection that maximizes $C$. This is precisely the adversarial scenario GPT-5.4 Pro has in mind.

I do not read this as dishonest — the "one representative per architecture family" rule is a natural and defensible scientific choice. But the paper's current wording does not distinguish "chose one per family for scientific reasons" from "chose the per-family representative with minimum overlap risk," and the data are consistent with either.

### (e) Minimal proof-note-level remedy

Ordered from weakest to strongest, a combination of 1–2 suffices:

1. **(Weakest; expository-only)** Replace line 761 with an explicit pre-registration statement:
   > "The selection rule for $\Lambda_{\mathrm{Img}}^{(5)}$ was fixed before examining the audit sample $T$: one representative per architecture family $\{$Classic CNN, Vision Transformer, Modern CNN, Swin$\}$, with the per-family representative chosen as the lowest-parameter-count ImageNet-pretrained model available in the experimental suite, plus ResNet-18 added as a legacy Classic-CNN baseline."
   (If that rule actually reproduces the displayed family; if not, state the real rule honestly.)

2. **(Weak; tightens Theorem 14 hypothesis)** Add one sentence clarifying that $\Lambda_{\mathrm{Img}}^{(4)}$ enjoys the $\tau_a=1$ conclusion **only on the audit event for $\Lambda_{\mathrm{Img}}^{(5)}$** — i.e. it inherits the $1-\alpha$ audit guarantee from the 5-family rather than paying a separate multiplicity cost. Explicitly: "Conditional on $E_{\mathrm{audit}}$ for $\Lambda_{\mathrm{Img}}^{(5)}$, every sub-family of $\Lambda_{\mathrm{Img}}^{(5)}$ has audit intervals that cover its true risks; consequently $\Lambda_{\mathrm{Img}}^{(4)}$ yields $\tau_a=1$ on that event without any additional probability cost." This is true and easy to state; it defuses the selective-inference concern at the cost of making clear that the 4-family is a *corollary* with the same $\alpha$-budget as the 5-family, not a separate witness.

3. **(Strong; empirical protocol)** Split $T$ into $T_1$ (overlap-diagnosis, ~5000 images) and $T_2$ (final audit, ~15000). Use $T_1$ to confirm that the pre-registered 5-family's intervals separate; use $T_2$ for the certifying inference. Re-compute $t = \sqrt{\ln(2M/\alpha)/(2|T_2|)}$ on the fresh $T_2$. Announces clearly that pair-count verification uses a sample independent of any family-selection diagnostics.

4. **(Strongest; best practice)** Register the 5-family publicly **before** running the audit (e.g. in a preprint dated prior to the audit script's execution log), then report the audit on a held-out $T$ drawn after registration. This is standard in clinical trials and increasingly standard in ML benchmarks. The paper already archives scripts and hyperparameters; adding a date-stamped selection rule would be a minor extension.

My recommendation is **1 + 2 as the minimal change** (expository pre-registration statement plus explicit conditional-on-$E_{\mathrm{audit}}$ framing for $\Lambda^{(4)}$), because these are zero-cost clarifications that match what the author almost certainly did. **3 is the ideal remedy** if the repository can support a fresh re-audit. **4 is overkill for a conditional existence proof**, but would retire the concern permanently.

---

## Severity calibration

### Rating: **MODERATE**, upgradable to **MAJOR** under strict reading.

**Justification for MODERATE (not MAJOR):**

- The 5-family's "representing 4 architecture families" rule is a recognizable and scientifically-defensible pre-commitment. It is not *merely* a post-hoc explanation.
- The paper's own Remark 9.3 and Appendix A do acknowledge the witness-family is a chosen displayed family. Line 761 attempts to address timing.
- Under the *existential* reading of the open problem ("does there exist..."), establishing $\tau_a \ge 0.8$ on some pre-registrable 5-family is a valid answer. The selective-inference concern reduces the *informational content* of Criterion 3 on this witness but does not invalidate the theorem-chain mechanics.
- The ConvNeXt-Large/ViT-L/16 overlap is the "two lowest-loss configs" — a natural pair to include, so its presence as the overlap is consistent with scientific (not adversarial) selection.
- The $\tau_a = 1$ conclusion for $\Lambda^{(4)}$ can be salvaged as a deterministic consequence of the $\Lambda^{(5)}$ audit event (cf. remedy 2), so even the most post-hoc claim has a legitimate reading.

**Justification for MAJOR under strict reading:**

- Theorem 14's hypothesis *is* that $\Lambda$ is fixed. $\Lambda^{(4)}$ clearly violates this; the paper treats it as a corollary but does not prove it correctly as a corollary. A strict mathematical reviewer could reject $\Lambda^{(4)}$ wholesale.
- The numerical evidence (sub-question d) shows the chosen 5-family has systematically fewer overlaps than the average random 5-subset. This is a measurable selection bias signal.
- The open-problem Criterion 3 language "strongly track true test risks (for example, high rank correlation)" implicitly assumes a non-adversarial family choice. A family chosen to maximize rank correlation trivially satisfies "strongly track" via construction.
- The combined 80-config sweep suggests a plug-in-level $\tau$ of around 0.45 (from the companion paper), which is much lower than 0.8-1.0 on the theorem-level family. The theorem-level claim benefits from a cherry-picked subset; a strict reviewer would demand the full-family $\tau$ as the honest witness.

**Comparison to Phase 27 Agent 3 [INFORMATIONAL]**: Agent 3 dismissed this as "defensible" because (i) ConvNeXt-Large and ViT-L/16 are the two lowest-loss configs, (ii) all four families are represented, (iii) $\Lambda^{(4)}$ is offered as a complementary branch. I agree with point (i) — the overlap is "natural" — but **I disagree that this resolves the concern**. Agent 3 is evaluating whether the *specific* 5-family is a plausibly-scientific choice; GPT-5.4 Pro is evaluating whether the *inference procedure* correctly accounts for the fact that *some* such choice was made *after* observing supplementary data. These are different questions. The fact that ConvNeXt-Large is the tightest config does not explain why ConvNeXt-Tiny (close in plug-in value) was excluded. The family-representative rule is partially pre-committed, but discretely enough that the selection space remains ~36 candidates, and the chosen family lands at the favorable tail of the $C$ distribution.

**My calibration relative to GPT's phrasing.** GPT-5.4 Pro wrote: "That point matters more than the adjudication suggests." I read this as GPT asking for MODERATE–MAJOR severity where Phase 27 Agent 3 gave [INFORMATIONAL]. I agree with GPT: the adjudication's [INFORMATIONAL] label is too light. MODERATE is the right bucket.

---

## Recommended proof-note-level fix

**Mandatory (apply before claiming theorem-level Criterion 3 closure):**

Insert after line 761, as a new paragraph "\\paragraph{Family-selection protocol.}":

> The 5-configuration family $\Lambda_{\mathrm{Img}}^{(5)}$ was selected by the following pre-registered rule, fixed prior to any use of the audit sample $T$: one representative per architecture family (Classic CNN, Vision Transformer, Modern CNN, Swin), plus ResNet-18 as a legacy Classic-CNN baseline; within each family the representative is the configuration with the tightest plug-in $B_{\mathrm{kl}}^{\mathrm{Ma}}$ on $(S_0,S_1)$ in the companion experimental suite. This rule is a function of $(S_0,S_1)$ and the architecture taxonomy only; it is independent of the audit sample $T$, so $\Lambda_{\mathrm{Img}}^{(5)}$ satisfies the "fixed finite family" hypothesis of Theorem~\ref{thm:kendall} at the $(S_0,S_1,U)$-filtration level.

If the actual selection rule differs (e.g. included a manual "add ResNet-18 to cover a commonly-cited architecture" step), the paragraph should state the real rule verbatim rather than an idealization.

**Strongly recommended (zero-cost tightening):**

Replace lines 881–898 (the $\Lambda_{\mathrm{Img}}^{(4)}$ paragraph) with text that frames $\Lambda_{\mathrm{Img}}^{(4)}$ as a deterministic-on-the-event corollary, not a separate witness:

> On the audit event $E_{\mathrm{audit}}$ for $\Lambda_{\mathrm{Img}}^{(5)}$ — which has probability $\ge 1-\alpha$ under the Hoeffding-Bonferroni radius $t$ — every sub-family $\Lambda'\subseteq\Lambda_{\mathrm{Img}}^{(5)}$ inherits valid audit intervals. In particular, if one restricts attention to $\Lambda_{\mathrm{Img}}^{(4)} := \Lambda_{\mathrm{Img}}^{(5)} \setminus \{\text{ViT-L/16}\}$, all $\binom{4}{2}=6$ pairs are certified concordant, so $\tau_a(B_{\mathrm{cert}},L_{\mathcal D}) = 1$ on the same audit event. The 4-configuration conclusion therefore does not require a separate probability budget; it is a deterministic restriction of the 5-configuration audit outcome.

This phrasing is correct and avoids the impression that $\Lambda_{\mathrm{Img}}^{(4)}$ is a second independent witness.

**Optional (if repository supports it):**

Re-run the audit on a fresh sample $T_2$ disjoint from any data used to select or diagnose $\Lambda_{\mathrm{Img}}^{(5)}$, and report the pair-count on $T_2$ as the certifying instance. This is the cleanest defence and costs one audit script run.

---

## Overall conclusion

The "post-hoc family selection" concern is statistically real: Theorem 14 requires $\Lambda$ to be fixed, the proof note has partially addressed this with line 761 but has not closed it rigorously, and the chosen 5-family exhibits exactly the selection-bias pattern one would expect if discretion within the architecture-family rule were used to minimize overlap. The concern does not break the mathematical package — under a sympathetic reading the existential claim survives — but it weakens the force of Criterion 3 on the stated witness below what the paper's framing suggests. I place this as **MODERATE severity** in a revised Tier-1 list: higher than the Phase 27 [INFORMATIONAL] rating but below fatal breaks like the audit-side closure gap that is already acknowledged.

The minimal fix is two expository paragraphs: (a) an explicit family-selection protocol statement asserting $\Lambda^{(5)}$ was fixed before the audit, and (b) re-framing $\Lambda^{(4)}$ as an on-the-event restriction of $\Lambda^{(5)}$'s audit outcome rather than a separate witness. Both are zero-mathematical-cost edits that match what the author almost certainly did in practice. If the repository permits, a fresh re-audit on a disjoint $T_2$ would retire the concern permanently; this is recommended but not strictly required for the conditional-existence claim the paper actually makes.
