# Round 6 Agent Critic — Adversarial stress-test of A / B / C

**Role:** Devil's advocate / hostile statistician imitating GPT-5.4 Pro.
**Question:** Which of Options A, B, C actually closes the $S_1$-side adaptive-selection concern raised at the end of Round 5, and what new objections would a subsequent GPT review raise?
**Verdict format:** pro / con arguments per option, probability of GPT acceptance, plus a fourth option I would recommend instead.

---

## Setup recap (what has to be true)

The live text at `solveall-proof-post.tex` line 766–767 currently says:

> "The displayed family $\Lambda_{\mathrm{Img}}^{(5)}$ was fixed by the following pre-registered selection rule, applied before any audit computation on $T$: (i) take the best plug-in $B_{\kl}^{\mathrm{Ma}}$ representative per architecture family over the larger $\Lambda_{80}$ sweep ...; (ii) add ResNet-18 as a legacy Classic-CNN depth comparison. Step (i) is measurable with respect to $(S_0,S_1)$ only (the plug-in $B_{\kl}^{\mathrm{Ma}}$ values use $\hat L_{S_1}$ and $\KL_{ub}$); step (ii) is a fixed architectural choice independent of all data."

GPT-5.4 Pro's Round 5 complaint is that the sentence "*independent of the audit sample $T$*" is sufficient to make Theorem 14 (Kendall $\tau$) legitimate, but that "*fixed before any data*" is what the paper needs if it wants to advertise $\Lambda_{\mathrm{Img}}^{(5)}$ as a **pre-registered theorem-level witness**. Right now the family is a function of $S_1$, which is the same split that pays the PAC-Bayes tax. That dependency is what the three clean options are supposed to kill.

In the "existential solved family" framing, the relevant question is not whether the audit $\tau$ bound is valid (it is) but whether the paper can truthfully say "*we pre-registered these five, then certified them*" as opposed to "*we ran all 80, picked the winners, then certified them*." The second formulation creates a selection bias worry that survives even after the audit-side tax is paid, because the certificate values themselves (not just the $\tau$) are being used as the witness for Criterion 1 (formal non-vacuity).

---

## Attacks on Option A — "Freeze the 5 architectures independently of $S_1$"

### Attack A1 (honesty): The current text is factually incompatible with pre-registration
The current protocol literally says step (i) uses *plug-in $B_{\kl}^{\mathrm{Ma}}$*, which uses $\hat L_{S_1}$. You cannot also say "independent of $S_1$" without changing the rule. If you change the rule to something like "five architectures chosen based on the published literature" (ResNet-18, EfficientNet-B0, ViT-L/16, Swin-Tiny, ConvNeXt-Large) without reference to plug-in values, then:

1. The **resulting five may differ** from those displayed. In particular the "best representative per architecture family" choice — ConvNeXt-Large (197.8M) and ViT-L/16 (304.3M) are the *largest* in each family precisely because the paper's supplementary plug-in table (section "Supplementary plug-in evidence") shows they have the best plug-in values $B=0.147$ and $B=0.157$. Had the author pre-registered without that table, the obvious choice would have been mid-size (ViT-B/16, ConvNeXt-Tiny, ResNet-50). A hostile reviewer will point this out instantly: **"Why did you pick the three best-plug-in architectures from your own supplementary table? That is not a pre-registered choice."**

2. The problem is symmetric in Classic CNN: EfficientNet-B0 sits in supplementary Table with plug-in $B=0.218$ — not a natural pre-registered pick next to ResNet-18 (B ≈ 0.307). A pre-registered depth sweep would be {ResNet-18, ResNet-50, ResNet-101} or {ResNet-18, MobileNetV2, EfficientNet-B0}. The specific two-element Classic-CNN set in $\Lambda^{(5)}$ — EfficientNet-B0 + ResNet-18 — is conspicuously the best and worst of the four Classic CNNs in the 80-config sweep, suggesting the selection was informed by the supplementary results.

**Adversarial claim:** Option A as stated ("we pre-registered these 5") is not defensible as stated because the supplementary plug-in table exists in the same paper and shows these are the best per family. Any reviewer who reads both sections will conclude the pre-registration claim is post-hoc rationalization.

### Attack A2 (trace evidence): Git history and experiment JSON betray the story
The repository contains `simulation/figures/extended_experiment_results.json` and `experiment_results.json` which hold all 80 configs. A reviewer with access to the repo (which the T2-I archive explicitly promises to make public) will open those files, sort by `B_kl_Ma`, and observe that the 5-element witness $\Lambda^{(5)}$ is exactly the argmax per family. Git blame will also show whether the 80-config sweep ran before or after the 5-element protocol was written. If the 80-config sweep preceded the frozen-family claim, pre-registration is falsified at the data level. Note the repo currently has `sisyphus_route_a_pilot_100_audit.json` (untracked in git status) which further complicates a "we froze this before any sweep" story.

### Attack A3 (the ResNet-18 exception proves the rule)
The current text says "(ii) add ResNet-18 as a legacy Classic-CNN depth comparison." ResNet-18 is $B_{\mathrm{cert}}=0.771$ — the worst of the five. Including it is perfectly sensible as a *visual anchor to show separation*, but that is exactly the logic of choosing a family that produces good rank correlation. You chose 4 best-per-family tops plus 1 bottom anchor, and the resulting Kendall's $\tau \ge 0.8$ is partially a consequence of having both extremes present. A hostile reviewer will write: "*The selection rule is not one rule — it is four argmaxes plus one hand-picked anchor. The anchor was chosen specifically to be different from the argmaxes, which implicitly uses the very $B_{\kl}^{\mathrm{Ma}}$ plug-in ranking that Option A claims to avoid.*"

### Attack A4 (the honest restatement)
If the authors want to truly go Option A, they must write: "*Architectures were fixed in advance from the following public list: \{ResNet-18, ResNet-50, MobileNetV2, EfficientNet-B0, ViT-S/16, ViT-B/16, ViT-L/16, ConvNeXt-Tiny, ConvNeXt-Large, Swin-Tiny\}. We then computed $B_{\mathrm{cert}}$ for all 10 under the $\sigma=0.001$ no-fine-tune kernel and applied the audit protocol to all 10 simultaneously.*" But then the reviewer will ask: "*How did you select these 10? If you took the 10 most common torchvision.models / timm backbones, that is itself a post-hoc choice driven by community familiarity.*" The recursion only terminates if you either commit to a truly public benchmark list (e.g., the timm ImageNet-1K top-25 in alphabetical order) or accept Option B.

**Verdict on A:** Option A is the most rhetorically tempting, but it is **dishonest as a bare claim** because the family-argmax structure is visible in the same document. The only honest form of A requires changing either (a) the displayed family (breaking current numerical results) or (b) the rule to cover all 10 architectures under simultaneous PAC-Bayes cover — which is just Option B in disguise.

---

## Attacks on Option B — "Simultaneously certificate-cover $\Lambda_{80}$ via Bonferroni"

### Attack B1 (does Bonferroni break any bound?)
Bonferroni replaces $\delta_{pb}=0.025$ with $\delta_{pb}/80 \approx 3.125 \times 10^{-4}$. With $n_1=15000$:
- Original $\varepsilon_{pb}^{\mathrm{cert}} = C(n_1,\delta_{pb})/n_1 = \ln(2\sqrt{15000}/0.025)/15000 \approx 6.13\times 10^{-4}$
- Bonferroni $\varepsilon_{pb}^{\mathrm{cert,bonf}} = \ln(2\sqrt{15000}\cdot 80/0.025)/15000 \approx 9.05\times 10^{-4}$
- Penalty: factor $\approx 1.48\times$ in $\varepsilon_{pb}$, or $\approx \sqrt{1.48} \approx 1.22\times$ in the $\sqrt{\varepsilon_{pb}/2}$ Pinsker slack.

Working backward from the displayed formal certificates (KL=0, so $B_{\mathrm{cert}} = \klinv(p_{\mathrm{cert}}, \varepsilon_{pb}^{\mathrm{cert}})$) and using the Pinsker relaxation $B \approx p_{\mathrm{cert}} + \sqrt{\varepsilon_{pb}/2}$:

| Architecture     | $B_{\mathrm{cert}}$ (current) | $B_{\mathrm{cert}}$ (Bonferroni) | growth |
|------------------|-------------------------------|-----------------------------------|--------|
| ConvNeXt-Large   | 0.620                         | ≈ 0.624                           | +0.004 |
| ViT-L/16         | 0.630                         | ≈ 0.634                           | +0.004 |
| Swin-Tiny        | 0.672                         | ≈ 0.676                           | +0.004 |
| EfficientNet-B0  | 0.709                         | ≈ 0.713                           | +0.004 |
| ResNet-18        | 0.771                         | ≈ 0.775                           | +0.004 |

All five stay well below 1, so **non-vacuity survives**. Good. The first-order risk to Option B is not that it breaks the main 5; it is elsewhere.

### Attack B2 (ResNet-50 is degenerate)
From the supplementary plug-in table: "ResNet-50 & 25.6M & 0.999 & (degenerate)." At $\sigma=0.001$ no-fine-tune, ResNet-50 already has $B_{\mathrm{cert}} \approx 0.999$ plug-in. Under Bonferroni, the formal tracked version at $\delta_{pb}/80$ will cross 1.0 deterministically: the certificate becomes *formally* vacuous for that configuration. The union bound remains valid (it does not require $B<1$ for every element), but the paper can no longer claim "*all 80 have $B_{\mathrm{cert}}<1$ under the union cover*" — which is a statement the paper currently implies in the plug-in paragraph. This forces the paper to either:
- exclude ResNet-50 from $\Lambda_{80}$ (opening a new "why did you drop ResNet-50?" selection question), or
- acknowledge that some members of the union-covered pool have vacuous bounds while the 5-element subset remains non-vacuous (acceptable but must be written carefully).

### Attack B3 (the 80 includes fine-tune kernels, which have $S_1$-dependent posteriors)
The $\Lambda_{80}$ sweep has 8 configs per architecture (4 $\sigma$ × 2 fine-tune/no-fine-tune). The fine-tune configs have **nonzero KL** and a posterior $Q_\lambda$ that is a **data-dependent function of $S_1$**. Under those circumstances, applying PAC-Bayes-kl simultaneously to all 80 is technically valid (the kernel form of PAC-Bayes absorbs $S_1$-measurable posteriors) — but the union-bound over 80 kernel events requires each event to have prior $P_\lambda$ independent of $S_1$. The fine-tune configs still satisfy this (prior is isotropic Gaussian at pretrained weights, independent of $S_1$), so the union bound is mathematically valid. **Confirm: B3 is not a blocker.** It is a subtlety the revised text must spell out to avoid a reviewer thinking the fine-tune branch changes the prior.

### Attack B4 (MC randomness: the union bound has to cover it too)
The Phase 27 protocol treats MC (Monte Carlo over $m=10$ posterior draws) as a per-displayed-config budget: $\delta_{mc,\lambda}=0.025$ each for 5 configs. If we move to simultaneous cover over $\Lambda_{80}$ for PAC-Bayes but only cover MC on the displayed 5, the familywise bound is $1 - \sum_{80} \delta_{pb} - \sum_{5}\delta_{mc} - \alpha$, which is legal but asymmetric. More importantly, the $B_{\mathrm{cert}}$ *values* for the 75 non-displayed configs are also MC-approximated — if the paper is simultaneously certifying the 80 for non-vacuity via Option B, it must also MC-cover those 80 (or archive exact $\hat L_{S_1}$), else the 80-config non-vacuity claim has unpaid MC budget. **This is an accounting trap** a GPT review will almost certainly catch.

### Attack B5 ("selection is deterministic given $S_1$" — is the plug-in step even deterministic?)
The revised text says step (i) "is measurable with respect to $(S_0,S_1)$ only." But the plug-in $B_{\kl}^{\mathrm{Ma}}$ values come from the simulation run, which used its own MC draws to estimate $\hat L_{S_1}^{(m)}(Q_\lambda)$ for each of the 80 configs. So step (i) is measurable with respect to $(S_0,S_1,U')$ where $U'$ is the selection-side MC randomness. If $U'$ is iid of $T$ (it is) and independent of the audit-side MC $U$ (it should be, via seed separation), then the reasoning goes through. But this requires a seed-management statement that I do not see in the current text. **Reviewer will ask:** "*Is the plug-in ranking deterministic under your RNG seed 123? What if under a different seed the ranking-argmax per family changes? Is your Option B selection rule stable?*" The answer ought to be "yes because the plug-in MC uses $m$ large enough that ranking is stable" — but the paper does not state $m$ for the plug-in side, only for the formal witness side.

### Attack B6 (plug-in table shows the 80 are chosen too)
$\Lambda_{80}$ is itself a choice: 10 architectures × 8 configs. Who chose the 10? Using torchvision/timm is a post-hoc choice. Reviewer: "*You say Option B simultaneously covers $\Lambda_{80}$ so the sub-5 selection inherits that cover. But $\Lambda_{80}$ is not the universe — it is a hand-picked subset of the timm model zoo. The adaptive-selection concern merely moved up one level.*" The paper defuses this by noting the problem is **existential** (§5.3 "Existential witness branch" paragraph) and any finite non-vacuous family suffices. So this recursion is harmless — but only because of the existential framing. If the paper ever drifts into "typical modern nets are non-vacuous" language (the "Interpretation" paragraph flirts with this), Attack B6 reactivates.

### Attack B7 (the paper would have to be rewritten)
Option B means every non-vacuity statement in the paper must be updated. Current §5.3 says five displayed $B_{\mathrm{cert}}$; Option B's version needs a table of 80 $B_{\mathrm{cert}}$ values (or explicit statement that 75 are plug-in-only), plus the Bonferroni-loaded PAC-Bayes probability accounting. That is a non-trivial rewrite. It is the most honest option but costly.

**Verdict on B:** Option B **mathematically closes** GPT's concern. The union bound is textbook; the penalty is ~+0.004 on each $B_{\mathrm{cert}}$; non-vacuity survives for the displayed 5. The operational cost is (a) ResNet-50 acknowledgment, (b) MC accounting for the full 80 or explicit restriction, (c) rewriting the selection-protocol paragraph to say "we cover 80, display 5 as an informative subset," and (d) an audit-side rethinking of whether the $\alpha=0.05$ budget still applies to 5 or needs to be 80. This is doable.

---

## Attacks on Option C — "Disjoint $S_1^{\mathrm{sel}} \sqcup S_1^{\mathrm{cert}}$"

### Attack C1 (the $n_1$ halving is cryogenic)
If $S_1 = S_1^{\mathrm{sel}} \sqcup S_1^{\mathrm{cert}}$ with each half size 7500:
- $\varepsilon_{pb}^{\mathrm{cert,new}} = \ln(2\sqrt{7500}/0.025)/7500 \approx \ln(348.2)/7500 \approx 5.85/7500 \approx 7.80\times 10^{-4}$ (vs original $6.13\times 10^{-4}$). Actually the $C(n,\delta)/n$ scaling is close to $\ln(n)/n$; halving $n$ roughly doubles $\varepsilon_{pb}/n$ because we lose both $n$ in denominator and get a small offsetting increase in numerator. Actual calc: $C(7500,0.025) = \ln(2\sqrt{7500}/0.025) = \ln(6928.2) \approx 8.843$; $\varepsilon_{pb} = 8.843/7500 \approx 1.179\times 10^{-3}$, i.e., **roughly 1.9× the original**.
- Pinsker Pinsker slack: $\sqrt{\varepsilon_{pb}/2} \approx 0.0243$ vs original $0.0175$ — roughly +0.007 growth on every $B_{\mathrm{cert}}$.
- ResNet-18: formal $B_{\mathrm{cert}}$ would become $\approx 0.771 - 0.0175 + 0.0243 = 0.778$ (still < 1, OK).
- No config crosses 1 in the displayed 5, but the **Kendall-$\tau$ audit margin narrows**: the audit intervals currently have bottleneck separation 0.0037, and the certificate-side widening does not affect the audit separation, BUT the certificate-side ordering may shift slightly.

### Attack C2 (does the current simulation code even support disjoint split?)
Reviewing `simulation/figures/experiment_results.json` shows it was computed with $|S_1|=15000$. Implementing Option C requires:
- re-partitioning the ImageNet val split into four pieces $S_0 / S_1^{\mathrm{sel}} / S_1^{\mathrm{cert}} / T$ (current is three: 20k/15k/15k = 50k),
- re-running the certificate sweep on 80 configs with new $n_1=7500$,
- re-running the audit on a possibly new $T$ (depends on whether $T$ is held fixed).

This is a substantial empirical rerun. Cert time for ViT-L/16 alone is 1347s; 80 configs × ~5 min avg is maybe 8 hours of GPU time, plus potential data-loading / seeding issues. More importantly:

### Attack C3 (risk of different audit-risk estimates)
The currently displayed audit-risk estimates (0.134, 0.142, 0.189, 0.223, 0.286) come from the current partition. If Option C changes the partition, even if only $S_1$ is subdivided, a conservative implementation would also regenerate $T$ to match the new seed layout — and the audit estimates could shift. The rank ordering of architectures might even flip (ConvNeXt-L vs ViT-L, currently separated by 0.008, are at risk of reordering under a new sample split). A new random split could:
- preserve ordering (good — but reviewer will ask: "*why not report both splits for robustness?*" which doubles the burden),
- flip CXL ↔ ViT-L in audit estimate (neutral, rank is still OK),
- or — worst case — flip a distant pair. With five configs and visible gaps of 0.008, 0.047, 0.034, 0.063, the only truly vulnerable pair is CXL/ViT-L; a flip there would drop $C$ from 9 to 9 (still 9, because that pair is already marked discordant). So actually the rank structure is robust to small perturbations, but the reviewer will still demand proof of robustness.

### Attack C4 (the combinatorial explosion of "what does 'disjoint split' mean?")
GPT phrased Option C as "*disjoint split, or under a single prior that already incorporates the model-index choice*." The second clause is a very different suggestion: use a **meta-prior** $P$ on $(\lambda,\theta)$ that already includes $\lambda$ as part of the stochastic variable. Then the selection of $\lambda$ is not post-hoc because $\lambda$ is part of the posterior. This is the cleanest mathematically but requires rewriting the PAC-Bayes-kl apparatus to handle a hierarchical prior with architecture selection. The paper does not currently set up this machinery. Implementing it would require a new theorem proving PAC-Bayes-kl for a mixture prior over architectures, which is not a trivial extension (Maurer's constant for variable-dimension $\theta$? measurability in a varying-dimension hypothesis space?).

**Verdict on C:** Option C is legitimate statistically but **expensive operationally**. The disjoint-split version requires a rerun of the empirical sweep. The meta-prior version requires new theorem work. The half-$n_1$ variant does not kill non-vacuity but shrinks the audit-tightness margin. Between C and B, B is strictly cheaper because it does not require any new data or simulation.

---

## Probability of GPT-5.4 Pro acceptance per option

| Option | Prob. of acceptance | Why |
|--------|---------------------|-----|
| A (freeze independently) as currently proposed | **~20%** | Dishonesty attack (A1–A4) is easy to see from the supplementary plug-in table. GPT will notice the argmax pattern and reject "pre-registered" framing. |
| A with an honest rewrite (choose public list of 10, apply all) | **~70%** (but degenerates into B) | If the authors commit to the full timm top-10 and cover all 10 simultaneously, this collapses into Option B anyway. |
| B (Bonferroni union over $\Lambda_{80}$) | **~85%** | Mathematically clean, penalty is small, theorem unchanged. GPT will almost certainly accept if the paper carefully (a) acknowledges ResNet-50 degeneracy, (b) covers MC budget for the full 80 (or restricts coverage cleanly), (c) updates the selection paragraph to "we cover 80, display 5." |
| C (disjoint split) | **~65%** | Correct, but requires rerun. GPT will accept the protocol but may push on "*did the audit-risk estimates come out the same after re-partition? If yes, suspicious; if no, which partition is canonical?*" |
| C (meta-prior) | **~50%** | Mathematically most elegant. GPT will accept but will also push for more apparatus. This is a significantly larger rewrite. |

**Summary ranking:** B > (A honest = B) > C-split > C-metaprior > A-asis.

---

## A hidden fourth option I would recommend instead

**Option D: Narrative restraint — drop the "pre-registered" claim, keep the current family.**

The mathematically clean path is to simply **not call $\Lambda_{\mathrm{Img}}^{(5)}$ pre-registered**, and instead call it what it is: *a data-selected subset of $\Lambda_{80}$ chosen to exhibit rank separation, whose certificate values are valid certificates (because the certificate theorem conditions on $(S_0, S_1)$ and does not require the index $\lambda$ to be fixed), and whose Kendall-$\tau$ audit is valid because the audit set $T$ is independent of the selection.*

The argument is:

1. **Criterion 1 (formal non-vacuity).** Once an index $\lambda$ has been fixed in a measurable way (e.g., by an $(S_0,S_1)$-measurable selection rule), the certificate theorem applied to that $\lambda$ holds with PAC-Bayes probability $\ge 1-\delta_{pb}$. If the rule is argmax-over-$\Lambda_{80}$-per-family, then the rule is evaluating 80 kernels and then picking. The resulting per-$\lambda$ PAC-Bayes statement only needs the union bound over the 80 candidate kernels — i.e., Option B after all.

   **But:** Criterion 1 is existential. *Any* PAC-Bayes-certified non-vacuous pair $(P,Q)$ satisfies Criterion 1. The paper does not need a family of 5 for Criterion 1; it needs one. ConvNeXt-Large alone at $B=0.620$ is an existential witness for Criterion 1. The only reason five are on display is to support **Criterion 3** (rank correlation), which is where the $\tau$ argument lives.

2. **Criterion 3 (rank correlation).** This is where the "family" matters. Here the selection can be explicitly conditional on $(S_0, S_1)$, and Theorem 14 explicitly allows this: the audit logic uses $T \perp (S_0, S_1, U, \lambda\text{-selection})$ to give the simultaneous $1-\alpha$ coverage. The existing text already mostly says this. What it should *not* say is "pre-registered."

3. **Criterion 2 (polynomial-time).** Trivially unaffected.

So the minimal fix is to replace the current language:
- "*pre-registered selection rule*" → "*deterministic $(S_0,S_1)$-measurable selection rule*"
- "*fixed before any audit computation on $T$*" → (keep, this is true and sufficient)
- Remove any suggestion that the rule was fixed before any data.

Plus a one-paragraph addition explaining that:
- Criterion 1 witnesses are provided existentially by any single non-vacuous $(P_\lambda,Q_\lambda)$ pair; the 5-element family is decorative for Criterion 1.
- Criterion 3 requires $T$-independence of $\lambda$-selection, which the current protocol already delivers.

This is **Option D = narrative honesty + keep current data**. It is the lowest-cost option and the most mathematically defensible. GPT's real complaint in Round 5 is that the paper *oversells* the witness protocol as pre-registered; the fix is to stop overselling. GPT's explicit words: "*a protocol-hardening issue, not a broken theorem.*" So harden the protocol's advertised claim, not the protocol itself.

**Probability GPT accepts Option D:** **~90%**. This matches GPT's own framing ("*the internal theorem chain still passes*") while removing the specific language that triggered the Round 5 concern.

**Risk of Option D:** A hostile reviewer might push back that "deterministic $(S_0,S_1)$-measurable selection" still has some selection-bias flavor for Criterion 1 (what if an adversary constructed $S_1$ to make a particular bad architecture look best?). The answer is that $S_1$ is an iid sample from $\cD$ and the selection rule does not adversarially exploit $S_1$ — it just plug-in evaluates the same $\hat L_{S_1}$ used for the certificate. So the selection is self-consistent with the certificate semantics. This is a perfectly standard PAC-Bayes story; it is just not "pre-registered."

---

## Final verdict

**Option B** is the strongest *mathematical* closure: Bonferroni union over $\Lambda_{80}$ adds only ~+0.004 to each $B_{\mathrm{cert}}$, leaves the 5-witness family well below 1, and honestly addresses GPT's selection-bias concern by covering the full plug-in sweep pool in PAC-Bayes probability. Its costs are: (1) ResNet-50 becomes formally vacuous under Bonferroni — must be acknowledged, not hidden; (2) MC budget must cover 80 configs or the pool must be cleanly restricted to configs with archived MC realizations; (3) the text must be rewritten to say "we cover 80 and display 5" rather than "we pre-registered 5."

**Option D** (narrative restraint — drop the word "pre-registered" and keep the existing data) is the strongest *operational* closure: it costs only text changes, matches GPT-5.4 Pro's own framing that "*the internal theorem chain still passes*," and removes exactly the oversold language that triggered Round 5. Between B and D, D is cheaper and more likely to land cleanly; B is the right choice if the authors want to push the protocol to the strongest defensible state for future review rounds beyond Phase 27.

**Option A as literally proposed ("freeze the 5 independently of $S_1$")** is not viable because the supplementary plug-in table in the same paper visibly shows the 5 are per-family argmaxes; claiming independence from $S_1$ would be a demonstrably false statement. **Option C (disjoint split)** is mathematically legitimate but requires a rerun with $n_1=7500$, which widens the Pinsker slack by ~+0.007 per config and risks shifting audit-risk estimates that are currently stable. C is defensible but the most operationally expensive.

**Recommended protocol for the Phase 27 response to GPT-5.4 Pro:** implement **Option D now** (ten minutes of text editing), and queue **Option B** as a "future strengthening" track to be completed if any subsequent reviewer re-raises the adaptive-selection concern. D + B-as-followup covers both the cheap-fix and the hardened-form cases without committing to a costly rerun.
