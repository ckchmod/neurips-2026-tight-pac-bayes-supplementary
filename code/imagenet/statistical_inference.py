#!/usr/bin/env python3
"""
Criterion 3 Statistical Inference Layer
========================================
Self-contained, reproducible script that computes all statistical inference
quantities for Criterion 3 (predictive tightness) of the PAC-Bayes proof.

Every number is derived from the actual experiment JSON data files.
This script's output is the SOURCE OF TRUTH for the paper.

Date: 2026-04-03
"""

import json
import math
import os
import sys
from itertools import combinations

import numpy as np
from scipy.stats import kendalltau


# ============================================================================
# 1. LOAD DATA
# ============================================================================

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SUPP_ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))  # 3 levels up: code/imagenet/ -> code/ -> supp root
RESULTS_DIR = os.path.join(SUPP_ROOT, "results", "plugin_sweep")

FILE1 = os.path.join(RESULTS_DIR, "plugin_classic.json")
FILE2 = os.path.join(RESULTS_DIR, "plugin_extended_80.json")

print("=" * 80)
print("CRITERION 3: STATISTICAL INFERENCE LAYER")
print("=" * 80)
print()

# Load both JSON files
with open(FILE1, "r") as f:
    data1 = json.load(f)

with open(FILE2, "r") as f:
    data2 = json.load(f)

# Extract n_test (called n_1 in the JSON — this is the validation/test split)
n_test_1 = data1["imagenet"]["n_1"]
n_test_2 = data2["extended_imagenet"]["n_1"]
assert n_test_1 == n_test_2, f"n_test mismatch: {n_test_1} vs {n_test_2}"
n_test = n_test_1

print(f"Data source 1: {FILE1}")
print(f"Data source 2: {FILE2}")
print(f"n_test (test set size): {n_test}")
print()

# Extract ALL no-fine-tune configs from both files
configs = []

for entry in data1["imagenet"]["results"]:
    if entry["finetune"] is False:
        configs.append({
            "arch": entry["arch"],
            "sigma": entry["sigma_post"],
            "hat_L": entry["hat_L"],
            "L_D": entry["L_D"],
            "B": entry["B_kl_Ma"],
            "label": entry["label"],
        })

for entry in data2["extended_imagenet"]["results"]:
    if entry["finetune"] is False:
        configs.append({
            "arch": entry["arch"],
            "sigma": entry["sigma_post"],
            "hat_L": entry["hat_L"],
            "L_D": entry["L_D"],
            "B": entry["B_kl_Ma"],
            "label": entry["label"],
        })

K = len(configs)
alpha = 0.05

print(f"Number of no-fine-tune configs (K): {K}")
print(f"Familywise confidence level: 1 - alpha = {1 - alpha}")
print()

# ============================================================================
# 2. INPUT DATA SUMMARY
# ============================================================================

print("=" * 80)
print("INPUT DATA SUMMARY")
print("=" * 80)
print()
print(f"{'#':>3}  {'Architecture':<18} {'sigma':>7}  {'hat_L':>10}  {'L_D (test)':>10}  {'B_kl_Ma':>10}")
print("-" * 75)
for i, c in enumerate(configs):
    print(f"{i+1:>3}  {c['arch']:<18} {c['sigma']:>7.3f}  {c['hat_L']:>10.6f}  {c['L_D']:>10.6f}  {c['B']:>10.6f}")
print()

# Extract arrays for computation
B_vals = np.array([c["B"] for c in configs])
L_test_vals = np.array([c["L_D"] for c in configs])
hat_L_vals = np.array([c["hat_L"] for c in configs])

print(f"B range:      [{B_vals.min():.6f}, {B_vals.max():.6f}]")
print(f"L_D range:    [{L_test_vals.min():.6f}, {L_test_vals.max():.6f}]")
print(f"hat_L range:  [{hat_L_vals.min():.6f}, {hat_L_vals.max():.6f}]")
print()


# ============================================================================
# 3. SIMULTANEOUS CONFIDENCE INTERVALS (Hoeffding + union bound)
# ============================================================================

print("=" * 80)
print("SECTION 1: SIMULTANEOUS CONFIDENCE INTERVALS")
print("=" * 80)
print()
print("Method: Hoeffding's inequality + Bonferroni correction")
print()
print("For each test risk L_hat_test with 0-1 loss on n_test samples:")
print("  Pr(|L_hat_test - L_D| > t) <= 2 * exp(-2 * n_test * t^2)")
print()
print("With Bonferroni for K simultaneous tests at familywise alpha:")
print("  Set 2 * exp(-2 * n_test * t^2) = alpha / K")
print("  Solve: t = sqrt(ln(2K / alpha) / (2 * n_test))")
print()

# Compute simultaneous half-width
log_arg = (2.0 * K) / alpha
t_simul = math.sqrt(math.log(log_arg) / (2.0 * n_test))

print(f"Parameters:")
print(f"  K = {K}")
print(f"  alpha = {alpha}")
print(f"  n_test = {n_test}")
print(f"  2K/alpha = {log_arg:.1f}")
print(f"  ln(2K/alpha) = {math.log(log_arg):.10f}")
print()
print(f"Simultaneous half-width t = sqrt({math.log(log_arg):.10f} / {2 * n_test})")
print(f"                        t = sqrt({math.log(log_arg) / (2 * n_test):.12f})")
print(f"                        t = {t_simul:.10f}")
print()

# Round UP conservatively for the half-width
import decimal
# Round up to 6 decimal places
t_rounded_up = math.ceil(t_simul * 1e6) / 1e6
print(f"Rounded UP (conservative): t = {t_rounded_up:.6f}")
print(f"Two-sided threshold (2t):  2t = {2 * t_simul:.10f}")
print(f"Two-sided rounded UP:      2t = {2 * t_rounded_up:.6f}")
print()

# Verify: what confidence does this actually give?
actual_prob = 2.0 * K * math.exp(-2.0 * n_test * t_simul**2)
print(f"Verification: 2K * exp(-2*n*t^2) = {actual_prob:.10f} (should = alpha = {alpha})")
print()


# ============================================================================
# 4. PAIRWISE ORDERING CERTIFICATION
# ============================================================================

print("=" * 80)
print("SECTION 2: PAIRWISE ORDERING CERTIFICATION")
print("=" * 80)
print()

# Enumerate all pairs (i, j) with i < j (index-based)
concordant_pairs = []
discordant_pairs = []
tied_pairs = []

for i, j in combinations(range(K), 2):
    B_i, B_j = B_vals[i], B_vals[j]
    L_i, L_j = L_test_vals[i], L_test_vals[j]

    # Determine direction based on B ordering
    if B_i < B_j:
        # Concordant if L_i < L_j (lower bound => lower risk)
        if L_i < L_j:
            concordant_pairs.append((i, j))
        elif L_i > L_j:
            discordant_pairs.append((i, j))
        else:
            tied_pairs.append((i, j))
    elif B_i > B_j:
        # Concordant if L_i > L_j
        if L_i > L_j:
            concordant_pairs.append((i, j))
        elif L_i < L_j:
            discordant_pairs.append((i, j))
        else:
            tied_pairs.append((i, j))
    else:
        tied_pairs.append((i, j))

n_pairs = len(concordant_pairs) + len(discordant_pairs) + len(tied_pairs)
print(f"Total pairs C(K,2) = C({K},2) = {K*(K-1)//2}")
print(f"Concordant pairs:  {len(concordant_pairs)}")
print(f"Discordant pairs:  {len(discordant_pairs)}")
print(f"Tied pairs:        {len(tied_pairs)}")
print(f"Total:             {n_pairs}")
print()

# Certify concordant pairs: |L_i - L_j| > 2t
certified_concordant = []
uncertified_concordant = []
threshold_2t = 2.0 * t_simul

print(f"Certification threshold: 2t = {threshold_2t:.10f}")
print()

for (i, j) in concordant_pairs:
    risk_diff = abs(L_test_vals[i] - L_test_vals[j])
    if risk_diff > threshold_2t:
        certified_concordant.append((i, j, risk_diff))
    else:
        uncertified_concordant.append((i, j, risk_diff))

print(f"Concordant pairs CERTIFIED (|L_i - L_j| > 2t):    {len(certified_concordant)}")
print(f"Concordant pairs UNCERTIFIED (|L_i - L_j| <= 2t): {len(uncertified_concordant)}")
print()

# Report certified concordant pairs
if certified_concordant:
    print("--- Certified concordant pairs (showing first 30, sorted by risk diff desc) ---")
    certified_sorted = sorted(certified_concordant, key=lambda x: x[2], reverse=True)
    for idx, (i, j, diff) in enumerate(certified_sorted[:30]):
        bi, bj = B_vals[i], B_vals[j]
        li, lj = L_test_vals[i], L_test_vals[j]
        margin = diff - threshold_2t
        print(f"  ({configs[i]['arch']} s={configs[i]['sigma']}) vs ({configs[j]['arch']} s={configs[j]['sigma']}): "
              f"|L_D| = {diff:.6f}, margin = {margin:.6f}")
    if len(certified_sorted) > 30:
        print(f"  ... and {len(certified_sorted) - 30} more certified pairs")
    print()

# Report uncertified concordant pairs
if uncertified_concordant:
    print("--- Uncertified concordant pairs (risk diff too small to certify) ---")
    uncertified_sorted = sorted(uncertified_concordant, key=lambda x: x[2], reverse=True)
    for idx, (i, j, diff) in enumerate(uncertified_sorted):
        bi, bj = B_vals[i], B_vals[j]
        li, lj = L_test_vals[i], L_test_vals[j]
        shortfall = threshold_2t - diff
        print(f"  ({configs[i]['arch']} s={configs[i]['sigma']}) vs ({configs[j]['arch']} s={configs[j]['sigma']}): "
              f"|L_D| = {diff:.6f}, shortfall = {shortfall:.6f}")
    print()

# Report discordant pairs
print("--- Discordant pairs ---")
if discordant_pairs:
    for (i, j) in discordant_pairs:
        bi, bj = B_vals[i], B_vals[j]
        li, lj = L_test_vals[i], L_test_vals[j]
        risk_diff = abs(li - lj)
        within_noise = risk_diff < threshold_2t
        # Determine which has lower B
        if bi < bj:
            low_B_idx, high_B_idx = i, j
        else:
            low_B_idx, high_B_idx = j, i
        print(f"  ({configs[low_B_idx]['arch']} s={configs[low_B_idx]['sigma']}) [B={B_vals[low_B_idx]:.6f}] vs "
              f"({configs[high_B_idx]['arch']} s={configs[high_B_idx]['sigma']}) [B={B_vals[high_B_idx]:.6f}]")
        print(f"    L_D: {L_test_vals[low_B_idx]:.6f} vs {L_test_vals[high_B_idx]:.6f}, "
              f"|diff| = {risk_diff:.6f}, within noise (< 2t)? {within_noise}")
else:
    print("  None")
print()

# Count discordant pairs within noise
disc_within_noise = sum(
    1 for (i, j) in discordant_pairs
    if abs(L_test_vals[i] - L_test_vals[j]) < threshold_2t
)
disc_outside_noise = len(discordant_pairs) - disc_within_noise
print(f"Discordant pairs within noise (|diff| < 2t): {disc_within_noise} / {len(discordant_pairs)}")
print(f"Discordant pairs outside noise:              {disc_outside_noise} / {len(discordant_pairs)}")
print()


# ============================================================================
# 5. KENDALL TAU AND JACKKNIFE STANDARD ERROR
# ============================================================================

print("=" * 80)
print("SECTION 3: KENDALL TAU AND JACKKNIFE STANDARD ERROR")
print("=" * 80)
print()

# Compute observed tau
tau_obs, p_value_obs = kendalltau(B_vals, L_test_vals)
print(f"Observed Kendall tau (scipy): {tau_obs:.10f}")
print(f"Observed p-value (scipy):     {p_value_obs:.6e}")
print()

# Manual verification of tau
n_conc = len(concordant_pairs)
n_disc = len(discordant_pairs)
n_tied = len(tied_pairs)
tau_manual = (n_conc - n_disc) / (n_conc + n_disc + n_tied)
# Note: scipy uses a specific tie-handling formula; verify the basic formula
print(f"Manual tau = (C - D) / (C + D + T)")
print(f"           = ({n_conc} - {n_disc}) / ({n_conc} + {n_disc} + {n_tied})")
print(f"           = {n_conc - n_disc} / {n_conc + n_disc + n_tied}")
print(f"           = {tau_manual:.10f}")
print()

# Scipy's kendalltau uses tau-b which handles ties differently
# tau_b = (C - D) / sqrt((C+D+T0)*(C+D+T1))
# where T0 = ties only in B, T1 = ties only in L_D
# Let's also compute tau-b manually
# Count ties in B only, ties in L_D only
ties_B_only = 0
ties_L_only = 0
ties_both = 0
for i_idx, j_idx in combinations(range(K), 2):
    b_eq = (B_vals[i_idx] == B_vals[j_idx])
    l_eq = (L_test_vals[i_idx] == L_test_vals[j_idx])
    if b_eq and not l_eq:
        ties_B_only += 1
    elif not b_eq and l_eq:
        ties_L_only += 1
    elif b_eq and l_eq:
        ties_both += 1

print(f"Tie analysis:")
print(f"  Ties in B only:   {ties_B_only}")
print(f"  Ties in L_D only: {ties_L_only}")
print(f"  Ties in both:     {ties_both}")
denom_taub = math.sqrt((n_conc + n_disc + ties_B_only) * (n_conc + n_disc + ties_L_only))
if denom_taub > 0:
    tau_b_manual = (n_conc - n_disc) / denom_taub
    print(f"  tau_b (manual) = ({n_conc} - {n_disc}) / sqrt(({n_conc+n_disc+ties_B_only}) * ({n_conc+n_disc+ties_L_only}))")
    print(f"                 = {n_conc - n_disc} / {denom_taub:.6f}")
    print(f"                 = {tau_b_manual:.10f}")
    print(f"  scipy tau_b    = {tau_obs:.10f}")
    print(f"  Match: {abs(tau_b_manual - tau_obs) < 1e-6}")
print()

# Jackknife standard error
print("Jackknife leave-one-out procedure:")
print()
tau_loo = np.zeros(K)
for k in range(K):
    B_loo = np.delete(B_vals, k)
    L_loo = np.delete(L_test_vals, k)
    tau_k, _ = kendalltau(B_loo, L_loo)
    tau_loo[k] = tau_k

tau_bar = np.mean(tau_loo)
jackknife_var = ((K - 1) / K) * np.sum((tau_loo - tau_bar) ** 2)
jackknife_se = math.sqrt(jackknife_var)

print(f"{'k':>3}  {'Dropped config':<35}  {'tau_{-k}':>12}")
print("-" * 60)
for k in range(K):
    print(f"{k+1:>3}  {configs[k]['arch'] + ' s=' + str(configs[k]['sigma']):<35}  {tau_loo[k]:>12.6f}")
print()
print(f"tau_bar (mean of leave-one-out taus): {tau_bar:.10f}")
print(f"Jackknife variance: (K-1)/K * sum((tau_k - tau_bar)^2)")
print(f"                  = ({K-1}/{K}) * {np.sum((tau_loo - tau_bar) ** 2):.12f}")
print(f"                  = {jackknife_var:.12f}")
print(f"Jackknife SE:       sqrt({jackknife_var:.12f}) = {jackknife_se:.10f}")
print()

# 95% confidence interval
z_95 = 1.96
tau_lower_95 = tau_obs - z_95 * jackknife_se
tau_upper_95 = tau_obs + z_95 * jackknife_se
print(f"95% confidence interval for tau:")
print(f"  tau_obs +/- z_0.975 * SE = {tau_obs:.6f} +/- {z_95} * {jackknife_se:.6f}")
print(f"  = [{tau_lower_95:.6f}, {tau_upper_95:.6f}]")
print()

# Conservative rounding: lower bound DOWN
tau_lower_rounded = math.floor(tau_lower_95 * 1000) / 1000
print(f"95% lower confidence bound (rounded DOWN): {tau_lower_rounded:.3f}")
print()


# ============================================================================
# 6. WORST-CASE TAU ANALYSIS
# ============================================================================

print("=" * 80)
print("SECTION 4: WORST-CASE TAU ANALYSIS")
print("=" * 80)
print()
print("Question: If ALL uncertified concordant pairs flipped to discordant,")
print("what would tau be?")
print()

n_uncertified = len(uncertified_concordant)
n_certified = len(certified_concordant)

# Worst case: uncertified concordant become discordant
# New concordant = certified only
# New discordant = original discordant + uncertified concordant
worst_conc = n_certified
worst_disc = n_disc + n_uncertified

print(f"Current:   C = {n_conc}, D = {n_disc}, certified_C = {n_certified}, uncertified_C = {n_uncertified}")
print(f"Worst case: C' = {worst_conc}, D' = {worst_disc}, T = {n_tied}")
print()

# Compute worst-case tau (using simple formula; ties unchanged)
total_pairs_nontied_worst = worst_conc + worst_disc + n_tied
if total_pairs_nontied_worst > 0:
    # Use tau-a style (simple, includes tied as denominator)
    tau_worst_a = (worst_conc - worst_disc) / total_pairs_nontied_worst
    print(f"Worst-case tau (tau-a style) = ({worst_conc} - {worst_disc}) / {total_pairs_nontied_worst}")
    print(f"                             = {worst_conc - worst_disc} / {total_pairs_nontied_worst}")
    print(f"                             = {tau_worst_a:.10f}")

# Also compute using tau-b style for consistency with scipy
# In worst case, tie structure doesn't change (only concordant/discordant shifts)
denom_worst_b = math.sqrt((worst_conc + worst_disc + ties_B_only) * (worst_conc + worst_disc + ties_L_only))
if denom_worst_b > 0:
    tau_worst_b = (worst_conc - worst_disc) / denom_worst_b
    print(f"Worst-case tau (tau-b style) = ({worst_conc} - {worst_disc}) / sqrt(({worst_conc+worst_disc+ties_B_only}) * ({worst_conc+worst_disc+ties_L_only}))")
    print(f"                             = {worst_conc - worst_disc} / {denom_worst_b:.6f}")
    print(f"                             = {tau_worst_b:.10f}")
print()

print(f"Interpretation: Even if every uncertified concordant pair actually had")
print(f"reversed true risk ordering, tau would still be {tau_worst_b:.4f}")
print(f"{'(positive => ordinal structure survives worst case)' if tau_worst_b > 0 else '(negative => ordinal structure does NOT survive worst case)'}")
print()


# ============================================================================
# 7. SIGNAL-TO-NOISE SUMMARY
# ============================================================================

print("=" * 80)
print("SECTION 5: SIGNAL-TO-NOISE SUMMARY")
print("=" * 80)
print()

# Pairwise risk differences among concordant pairs
concordant_diffs = np.array([
    abs(L_test_vals[i] - L_test_vals[j]) for (i, j) in concordant_pairs
])

# Also compute among ALL pairs for reference
all_diffs = np.array([
    abs(L_test_vals[i] - L_test_vals[j]) for i, j in combinations(range(K), 2)
])

print(f"Concordant pair risk differences |L_D_i - L_D_j|:")
print(f"  Count:  {len(concordant_diffs)}")
print(f"  Min:    {concordant_diffs.min():.10f}")
print(f"  Q1:     {np.percentile(concordant_diffs, 25):.10f}")
print(f"  Median: {np.median(concordant_diffs):.10f}")
print(f"  Q3:     {np.percentile(concordant_diffs, 75):.10f}")
print(f"  Max:    {concordant_diffs.max():.10f}")
print(f"  Mean:   {concordant_diffs.mean():.10f}")
print()

print(f"All pair risk differences |L_D_i - L_D_j|:")
print(f"  Count:  {len(all_diffs)}")
print(f"  Median: {np.median(all_diffs):.10f}")
print(f"  Mean:   {all_diffs.mean():.10f}")
print()

median_concordant_diff = np.median(concordant_diffs)
snr = median_concordant_diff / t_simul

print(f"Signal-to-noise ratio:")
print(f"  Signal  = median concordant |L_D_i - L_D_j| = {median_concordant_diff:.10f}")
print(f"  Noise   = simultaneous CI half-width t       = {t_simul:.10f}")
print(f"  SNR     = signal / noise                     = {snr:.4f}")
print()

# Also compute with 2t (the pairwise certification threshold)
snr_2t = median_concordant_diff / (2 * t_simul)
print(f"  SNR vs 2t (pairwise threshold) = {snr_2t:.4f}")
print()

# Fraction of concordant pairs with diff > various multiples of t
for mult in [1, 2, 3, 5]:
    frac = np.mean(concordant_diffs > mult * t_simul)
    count = np.sum(concordant_diffs > mult * t_simul)
    print(f"  Concordant pairs with |diff| > {mult}t: {count}/{len(concordant_diffs)} ({frac*100:.1f}%)")
print()


# ============================================================================
# 8. FINAL SUMMARY TABLE
# ============================================================================

print("=" * 80)
print("FINAL SUMMARY")
print("=" * 80)
print()
print(f"{'Quantity':<55} {'Value':>15}")
print("-" * 72)
print(f"{'Number of no-fine-tune configs (K)':<55} {K:>15d}")
print(f"{'Test set size (n_test)':<55} {n_test:>15d}")
print(f"{'Familywise alpha':<55} {alpha:>15.3f}")
print(f"{'Simultaneous CI half-width (t)':<55} {t_simul:>15.6f}")
print(f"{'Pairwise certification threshold (2t)':<55} {2*t_simul:>15.6f}")
print()
print(f"{'Total pairs':<55} {n_pairs:>15d}")
print(f"{'Concordant pairs':<55} {n_conc:>15d}")
print(f"{'Discordant pairs':<55} {n_disc:>15d}")
print(f"{'Tied pairs':<55} {n_tied:>15d}")
print()
print(f"{'Certified concordant pairs (|diff| > 2t)':<55} {n_certified:>15d}")
print(f"{'Uncertified concordant pairs (|diff| <= 2t)':<55} {n_uncertified:>15d}")
print(f"{'Certification rate (certified / concordant)':<55} {n_certified/n_conc*100 if n_conc > 0 else 0:>14.1f}%")
print()
print(f"{'Discordant within noise (|diff| < 2t)':<55} {disc_within_noise:>15d}")
print(f"{'Discordant outside noise':<55} {disc_outside_noise:>15d}")
print()
print(f"{'Observed Kendall tau_b':<55} {tau_obs:>15.6f}")
print(f"{'Kendall tau p-value':<55} {p_value_obs:>15.6e}")
print(f"{'Jackknife SE':<55} {jackknife_se:>15.6f}")
print(f"{'95% CI lower bound (tau - 1.96*SE)':<55} {tau_lower_95:>15.6f}")
print(f"{'95% CI upper bound (tau + 1.96*SE)':<55} {tau_upper_95:>15.6f}")
print(f"{'95% lower bound (rounded DOWN to 3dp)':<55} {tau_lower_rounded:>15.3f}")
print()
print(f"{'Worst-case tau_b (all uncertified flipped)':<55} {tau_worst_b:>15.6f}")
print()
print(f"{'Median concordant risk diff (signal)':<55} {median_concordant_diff:>15.6f}")
print(f"{'CI half-width t (noise)':<55} {t_simul:>15.6f}")
print(f"{'Signal-to-noise ratio (median_diff / t)':<55} {snr:>15.4f}")
print(f"{'Signal-to-noise ratio (median_diff / 2t)':<55} {snr_2t:>15.4f}")
print()

# ============================================================================
# 9. PAPER-READY ASSERTIONS
# ============================================================================

print("=" * 80)
print("PAPER-READY ASSERTIONS")
print("=" * 80)
print()
print("The following statements are supported by the data above:")
print()
print(f"1. With K={K} no-fine-tune configurations evaluated on n_test={n_test} ImageNet")
print(f"   samples, the simultaneous Hoeffding half-width at familywise alpha={alpha}")
print(f"   is t = {t_simul:.6f}.")
print()
print(f"2. Of {n_conc} concordant pairs, {n_certified} ({n_certified/n_conc*100:.1f}%) have test risk")
print(f"   differences exceeding the 2t = {2*t_simul:.6f} threshold, certifying")
print(f"   that their ordering is genuine (not due to test noise).")
print()
print(f"3. Of {n_disc} discordant pairs, {disc_within_noise} ({disc_within_noise/len(discordant_pairs)*100 if discordant_pairs else 0:.1f}%) have risk differences")
print(f"   within the noise threshold 2t, meaning the discordance may be due to")
print(f"   finite-sample test noise.")
print()
print(f"4. The observed Kendall tau_b = {tau_obs:.6f} (p = {p_value_obs:.2e}). The")
print(f"   jackknife 95% lower confidence bound is {tau_lower_95:.6f} (rounded: {tau_lower_rounded:.3f}).")
print()
print(f"5. In the worst case where all {n_uncertified} uncertified concordant pairs")
print(f"   have reversed true ordering, tau would still be {tau_worst_b:.4f}.")
print()
print(f"6. The median concordant risk difference is {median_concordant_diff:.6f},")
print(f"   giving a signal-to-noise ratio of {snr:.1f}x vs the CI half-width.")
print()
print("=" * 80)
print("END OF REPORT")
print("=" * 80)
