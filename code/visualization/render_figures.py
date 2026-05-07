"""
Combined PAC-Bayes Visualization: regenerates figures from the JSON artifacts.

Generates fig11-fig15 for the paper, combining results from:
  - results/plugin_sweep/plugin_classic.json (32 configs: ResNet-18, ResNet-50,
    MobileNetV2, EfficientNet-B0; plus 10 MNIST configurations)
  - results/plugin_sweep/plugin_extended_80.json (48 configs: ViT-S/16, ViT-B/16,
    ViT-L/16, ConvNeXt-Tiny, ConvNeXt-Large, Swin-Tiny)

Total: 80 ImageNet configs across 10 architectures (3.5M-304M parameters).
Output: writes PNGs to <supplementary-root>/figures/.
"""

import json
import os
import numpy as np
from scipy import stats
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SUPP_ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))  # code/visualization/ -> code/ -> supp root
FIGURES_DIR = os.path.join(SUPP_ROOT, "figures")
RESULTS_DIR = os.path.join(SUPP_ROOT, "results", "plugin_sweep")


# ============================================================================
# Setup
# ============================================================================

def setup_plot_style():
    """Publication-quality matplotlib settings."""
    plt.rcParams.update({
        'font.size': 11, 'font.family': 'serif',
        'axes.labelsize': 12, 'axes.titlesize': 13,
        'xtick.labelsize': 10, 'ytick.labelsize': 10,
        'legend.fontsize': 9, 'figure.dpi': 300,
        'savefig.dpi': 300, 'savefig.bbox': 'tight',
        'mathtext.fontset': 'cm',
    })


FAMILY_MAP = {
    'ResNet-18': 'Classic CNN',
    'ResNet-50': 'Classic CNN',
    'MobileNetV2': 'Classic CNN',
    'EfficientNet-B0': 'Classic CNN',
    'ViT-S/16': 'ViT',
    'ViT-B/16': 'ViT',
    'ViT-L/16': 'ViT',
    'ConvNeXt-Tiny': 'Modern CNN',
    'ConvNeXt-Large': 'Modern CNN',
    'Swin-Tiny': 'Swin',
}

FAMILY_COLORS = {
    'Classic CNN': '#2166ac',
    'ViT': '#d6604d',
    'Modern CNN': '#66c2a5',
    'Swin': '#8da0cb',
}

FAMILY_MARKERS = {
    'Classic CNN': 'o',
    'ViT': 's',
    'Modern CNN': '^',
    'Swin': 'D',
}


# ============================================================================
# Data Loading
# ============================================================================

def load_all_results(fig_dir):
    """Load both JSON files and return merged list of ImageNet results.

    `fig_dir` is retained as a parameter for backward compatibility but is
    ignored: the function reads from `<supplementary-root>/results/plugin_sweep/`.
    """
    orig_path = os.path.join(RESULTS_DIR, 'plugin_classic.json')
    ext_path = os.path.join(RESULTS_DIR, 'plugin_extended_80.json')

    with open(orig_path) as f:
        orig = json.load(f)
    with open(ext_path) as f:
        ext = json.load(f)

    original = orig['imagenet']['results']
    extended = ext['extended_imagenet']['results']

    print(f"Original results: {len(original)} configs")
    print(f"Extended results: {len(extended)} configs")
    print(f"Combined: {len(original) + len(extended)} configs")

    return original, extended, original + extended


# ============================================================================
# Statistics
# ============================================================================

def compute_combined_stats(all_results, original, extended):
    """Compute all combined statistics and return as dict."""
    certs = np.array([r['B_kl_Ma'] for r in all_results])
    risks = np.array([r['L_D'] for r in all_results])

    # Overall rank correlation
    tau_all, p_tau_all = stats.kendalltau(certs, risks)
    rho_all, p_rho_all = stats.spearmanr(certs, risks)

    # No-fine-tune subset
    noft = [r for r in all_results if not r.get('finetune', False)]
    ft = [r for r in all_results if r.get('finetune', False)]

    certs_noft = np.array([r['B_kl_Ma'] for r in noft])
    risks_noft = np.array([r['L_D'] for r in noft])
    tau_noft, p_tau_noft = stats.kendalltau(certs_noft, risks_noft)
    rho_noft, p_rho_noft = stats.spearmanr(certs_noft, risks_noft)

    certs_ft = np.array([r['B_kl_Ma'] for r in ft])
    risks_ft = np.array([r['L_D'] for r in ft])
    tau_ft, p_tau_ft = stats.kendalltau(certs_ft, risks_ft)
    rho_ft, p_rho_ft = stats.spearmanr(certs_ft, risks_ft)

    # Original-only stats (for comparison)
    certs_orig = np.array([r['B_kl_Ma'] for r in original])
    risks_orig = np.array([r['L_D'] for r in original])
    tau_orig, _ = stats.kendalltau(certs_orig, risks_orig)
    rho_orig, _ = stats.spearmanr(certs_orig, risks_orig)

    # Extended-only stats
    certs_ext = np.array([r['B_kl_Ma'] for r in extended])
    risks_ext = np.array([r['L_D'] for r in extended])
    tau_ext, p_tau_ext = stats.kendalltau(certs_ext, risks_ext)
    rho_ext, p_rho_ext = stats.spearmanr(certs_ext, risks_ext)

    # Pairwise concordance for combined
    concordance = compute_concordance(all_results)
    concordance_noft = compute_concordance(noft)
    concordance_ft = compute_concordance(ft)

    # Per-architecture-family stats
    family_stats = {}
    for family in ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']:
        fam_results = [r for r in all_results if FAMILY_MAP.get(r['arch']) == family]
        if len(fam_results) >= 2:
            fc = np.array([r['B_kl_Ma'] for r in fam_results])
            fr = np.array([r['L_D'] for r in fam_results])
            ft_fam, _ = stats.kendalltau(fc, fr)
            fr_fam, _ = stats.spearmanr(fc, fr)
            family_stats[family] = {
                'n': len(fam_results),
                'tau': ft_fam, 'rho': fr_fam,
                'best_B': min(fc),
                'archs': list(set(r['arch'] for r in fam_results)),
            }

    # Best certificate per architecture
    best_per_arch = {}
    for r in all_results:
        arch = r['arch']
        if r['nonvacuous']:
            if arch not in best_per_arch or r['B_kl_Ma'] < best_per_arch[arch]['B_kl_Ma']:
                best_per_arch[arch] = r

    # Max cert time
    max_cert_time = max(r['cert_time'] for r in all_results)

    # Best certificate overall
    best_overall = min(all_results, key=lambda r: r['B_kl_Ma'])

    # Gap for best overall
    best_gap = best_overall['B_kl_Ma'] - best_overall['L_D']

    return {
        'tau_all': tau_all, 'p_tau_all': p_tau_all,
        'rho_all': rho_all, 'p_rho_all': p_rho_all,
        'tau_noft': tau_noft, 'p_tau_noft': p_tau_noft,
        'rho_noft': rho_noft, 'p_rho_noft': p_rho_noft,
        'tau_ft': tau_ft, 'p_tau_ft': p_tau_ft,
        'rho_ft': rho_ft, 'p_rho_ft': p_rho_ft,
        'tau_orig': tau_orig, 'rho_orig': rho_orig,
        'tau_ext': tau_ext, 'p_tau_ext': p_tau_ext,
        'rho_ext': rho_ext, 'p_rho_ext': p_rho_ext,
        'concordance_all': concordance,
        'concordance_noft': concordance_noft,
        'concordance_ft': concordance_ft,
        'family_stats': family_stats,
        'best_per_arch': best_per_arch,
        'max_cert_time': max_cert_time,
        'best_overall': best_overall,
        'best_gap': best_gap,
        'n_total': len(all_results),
        'n_noft': len(noft), 'n_ft': len(ft),
    }


def compute_concordance(results):
    """Compute pairwise concordance/discordance/tied counts."""
    n = len(results)
    certs = [r['B_kl_Ma'] for r in results]
    risks = [r['L_D'] for r in results]

    concordant = 0
    discordant = 0
    tied = 0
    total_pairs = n * (n - 1) // 2

    for i in range(n):
        for j in range(i + 1, n):
            cert_diff = certs[j] - certs[i]
            risk_diff = risks[j] - risks[i]
            product = cert_diff * risk_diff
            if product > 0:
                concordant += 1
            elif product < 0:
                discordant += 1
            else:
                tied += 1

    return {
        'concordant': concordant,
        'discordant': discordant,
        'tied': tied,
        'total': total_pairs,
        'pct_concordant': 100 * concordant / total_pairs if total_pairs > 0 else 0,
    }


def print_statistics(s):
    """Print all computed statistics to stdout."""
    print("\n" + "=" * 80)
    print("COMBINED STATISTICS (80 ImageNet configs, 10 architectures)")
    print("=" * 80)

    print(f"\n  Overall:     Kendall τ = {s['tau_all']:.4f} (p={s['p_tau_all']:.2e})")
    print(f"               Spearman ρ = {s['rho_all']:.4f} (p={s['p_rho_all']:.2e})")
    print(f"  No-fine-tune ({s['n_noft']}): τ = {s['tau_noft']:.4f} (p={s['p_tau_noft']:.2e}), "
          f"ρ = {s['rho_noft']:.4f}")
    print(f"  Fine-tuned ({s['n_ft']}):   τ = {s['tau_ft']:.4f} (p={s['p_tau_ft']:.2e}), "
          f"ρ = {s['rho_ft']:.4f}")
    print(f"  Original (32):  τ = {s['tau_orig']:.4f}, ρ = {s['rho_orig']:.4f}")
    print(f"  Extended (48):  τ = {s['tau_ext']:.4f} (p={s['p_tau_ext']:.2e}), "
          f"ρ = {s['rho_ext']:.4f}")

    print(f"\n  Best certificate: {s['best_overall']['arch']} "
          f"B = {s['best_overall']['B_kl_Ma']:.3f} "
          f"(gap = {s['best_gap']:.3f} = {100*s['best_gap']:.1f}%)")
    print(f"  Max cert time: {s['max_cert_time']:.0f}s")

    print(f"\n  Concordance (all {s['n_total']} configs):")
    c = s['concordance_all']
    print(f"    Concordant: {c['concordant']}/{c['total']} ({c['pct_concordant']:.1f}%)")
    print(f"    Discordant: {c['discordant']} ({100*c['discordant']/c['total']:.1f}%)")
    print(f"    Tied:       {c['tied']} ({100*c['tied']/c['total']:.1f}%)")

    c_noft = s['concordance_noft']
    print(f"  Concordance (no-ft {s['n_noft']}):")
    print(f"    Concordant: {c_noft['concordant']}/{c_noft['total']} ({c_noft['pct_concordant']:.1f}%)")
    print(f"    Discordant: {c_noft['discordant']}")
    print(f"    Tied:       {c_noft['tied']}")

    c_ft = s['concordance_ft']
    print(f"  Concordance (ft {s['n_ft']}):")
    print(f"    Concordant: {c_ft['concordant']}/{c_ft['total']} ({c_ft['pct_concordant']:.1f}%)")
    print(f"    Discordant: {c_ft['discordant']}")
    print(f"    Tied:       {c_ft['tied']}")

    print(f"\n  Per-family stats:")
    for family, fs in s['family_stats'].items():
        print(f"    {family} ({fs['n']} configs): τ = {fs['tau']:.4f}, "
              f"ρ = {fs['rho']:.4f}, best B = {fs['best_B']:.3f}")

    print(f"\n  Best certificate per architecture:")
    for arch in ['ConvNeXt-Large', 'ViT-L/16', 'ViT-B/16', 'ConvNeXt-Tiny',
                 'ViT-S/16', 'Swin-Tiny', 'EfficientNet-B0', 'MobileNetV2',
                 'ResNet-18', 'ResNet-50']:
        if arch in s['best_per_arch']:
            r = s['best_per_arch'][arch]
            gap = r['B_kl_Ma'] - r['L_D']
            print(f"    {arch:<18} d={r['d']:>12,}  B={r['B_kl_Ma']:.3f}  "
                  f"gap={gap:.3f}  ft={'Y' if r.get('finetune') else 'N'}")


# ============================================================================
# Figures
# ============================================================================

def generate_fig11(all_results, s, fig_dir):
    """Fig 11: 10-architecture best-certificate bar chart."""
    setup_plot_style()

    best = s['best_per_arch']
    # Sort by best B ascending
    arch_order = sorted(best.keys(), key=lambda a: best[a]['B_kl_Ma'])

    fig, ax = plt.subplots(figsize=(14, 5.5))
    x = np.arange(len(arch_order))
    w = 0.2

    det_errs = [best[a]['det_test_err'] for a in arch_order]
    hat_Ls = [best[a]['hat_L'] for a in arch_order]
    risks = [best[a]['L_D'] for a in arch_order]
    certs = [best[a]['B_kl_Ma'] for a in arch_order]

    bars_det = ax.bar(x - 1.5*w, det_errs, w, color='#b2df8a', edgecolor='k',
                      linewidth=0.5, label='Det. error')
    bars_hat = ax.bar(x - 0.5*w, hat_Ls, w, color='#66c2a5', edgecolor='k',
                      linewidth=0.5, label=r'$\hat{L}(Q, S_1)$')
    bars_risk = ax.bar(x + 0.5*w, risks, w, color='#fc8d62', edgecolor='k',
                       linewidth=0.5, label=r'$L_D(Q)$')
    bars_cert = ax.bar(x + 1.5*w, certs, w, color='#2166ac', edgecolor='k',
                       linewidth=0.5, label=r'$B_{kl}^{\mathrm{Ma}}$')

    # Color-code x labels by family
    ax.set_xticks(x)
    labels = ax.set_xticklabels(arch_order, rotation=25, ha='right')
    for label in labels:
        arch = label.get_text()
        family = FAMILY_MAP.get(arch, 'Classic CNN')
        label.set_color(FAMILY_COLORS[family])
        label.set_fontweight('bold')

    ax.set_ylabel('Error / Bound')
    ax.set_title('Best PAC-Bayes Certificate per Architecture (10 Architectures, 80 Configs)',
                 fontweight='bold')
    ax.legend(fontsize=9, ncol=4, loc='upper left')
    ax.grid(True, axis='y', alpha=0.15)
    ax.set_ylim(0, min(1.05, max(certs) * 1.15))

    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig11_combined_best_certificate.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


def generate_fig12(all_results, s, fig_dir):
    """Fig 12: Best B vs log10(d) scatter, colored by family."""
    setup_plot_style()

    best = s['best_per_arch']
    fig, ax = plt.subplots(figsize=(8, 5.5))

    for family in ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']:
        archs_in_fam = [a for a in best if FAMILY_MAP.get(a) == family]
        if not archs_in_fam:
            continue
        ds = [best[a]['d'] for a in archs_in_fam]
        bs = [best[a]['B_kl_Ma'] for a in archs_in_fam]
        ax.scatter(ds, bs, c=FAMILY_COLORS[family],
                   marker=FAMILY_MARKERS[family], s=120,
                   edgecolors='k', linewidths=0.8, zorder=5, label=family)
        for a, d_val, b_val in zip(archs_in_fam, ds, bs):
            short = a.replace('EfficientNet-', 'Eff-').replace('MobileNetV2', 'MNv2')
            ax.annotate(short, (d_val, b_val), textcoords="offset points",
                        xytext=(8, 5), fontsize=7, alpha=0.8)

    ax.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Vacuous ($B=1$)')
    ax.set_xscale('log')
    ax.set_xlabel('Number of Parameters $d$')
    ax.set_ylabel(r'Best Certificate $B_{kl}^{\mathrm{Ma}}$')
    ax.set_title('Non-Vacuity Across Model Scales (3.5M–304M params)',
                 fontweight='bold')
    ax.legend(loc='upper right')
    ax.grid(True, alpha=0.15)
    ax.set_ylim(0, 1.1)

    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig12_certificate_vs_model_size.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


def generate_fig13(all_results, s, fig_dir):
    """Fig 13: KL vs B_kl_Ma for all 80 configs, markers by family."""
    setup_plot_style()

    # Only fine-tuned configs have KL > 0
    ft = [r for r in all_results if r.get('finetune', False)]
    noft = [r for r in all_results if not r.get('finetune', False)]

    fig, ax = plt.subplots(figsize=(8, 5.5))

    for family in ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']:
        fam_ft = [r for r in ft if FAMILY_MAP.get(r['arch']) == family]
        if fam_ft:
            KLs = [r['KL'] for r in fam_ft]
            certs = [r['B_kl_Ma'] for r in fam_ft]
            ax.scatter(KLs, certs, c=FAMILY_COLORS[family],
                       marker=FAMILY_MARKERS[family], s=80,
                       edgecolors='k', linewidths=0.6, zorder=5,
                       label=f'{family} (ft)')

            # Connect points for same architecture
            for arch in set(r['arch'] for r in fam_ft):
                arch_pts = [(r['KL'], r['B_kl_Ma']) for r in fam_ft if r['arch'] == arch]
                arch_pts.sort()
                ax.plot([p[0] for p in arch_pts], [p[1] for p in arch_pts],
                        color=FAMILY_COLORS[family], alpha=0.3, linewidth=1)

        # No-ft configs at KL=0 (plot at x=0.5 for log scale)
        fam_noft = [r for r in noft if FAMILY_MAP.get(r['arch']) == family]
        if fam_noft:
            certs_noft = [r['B_kl_Ma'] for r in fam_noft]
            ax.scatter([0.5] * len(certs_noft), certs_noft,
                       c=FAMILY_COLORS[family],
                       marker=FAMILY_MARKERS[family], s=40,
                       edgecolors='k', linewidths=0.4, alpha=0.4, zorder=4)

    ax.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Vacuous')
    ax.set_xscale('log')
    ax.set_xlabel(r'$\mathrm{KL}(Q \| P)$ (nats)')
    ax.set_ylabel(r'Certificate $B_{kl}^{\mathrm{Ma}}$')
    ax.set_title(f'KL vs Certificate: All 80 ImageNet Configs (10 Architectures)',
                 fontweight='bold')
    ax.legend(loc='lower right', fontsize=8, ncol=2)
    ax.grid(True, alpha=0.15)

    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig13_combined_kl_vs_certificate.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


def generate_fig14(all_results, s, fig_dir):
    """Fig 14: Box/violin plot of B_kl_Ma distribution by family."""
    setup_plot_style()

    families = ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']
    family_data = []
    for family in families:
        fam_certs = [r['B_kl_Ma'] for r in all_results
                     if FAMILY_MAP.get(r['arch']) == family]
        family_data.append(fam_certs)

    fig, ax = plt.subplots(figsize=(8, 5.5))

    parts = ax.violinplot(family_data, positions=range(len(families)),
                          showmeans=True, showmedians=True)

    for i, (pc, family) in enumerate(zip(parts['bodies'], families)):
        pc.set_facecolor(FAMILY_COLORS[family])
        pc.set_alpha(0.6)

    for partname in ['cmeans', 'cmedians', 'cbars', 'cmins', 'cmaxes']:
        parts[partname].set_color('black')
        parts[partname].set_linewidth(0.8)

    # Overlay individual points
    for i, (data, family) in enumerate(zip(family_data, families)):
        jitter = np.random.RandomState(42).uniform(-0.1, 0.1, len(data))
        ax.scatter(np.full(len(data), i) + jitter, data,
                   c=FAMILY_COLORS[family], marker=FAMILY_MARKERS[family],
                   s=30, edgecolors='k', linewidths=0.4, alpha=0.7, zorder=5)

    ax.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5)
    ax.set_xticks(range(len(families)))
    ax.set_xticklabels(families)
    ax.set_ylabel(r'Certificate $B_{kl}^{\mathrm{Ma}}$')
    ax.set_title('Certificate Distribution by Architecture Family', fontweight='bold')
    ax.grid(True, axis='y', alpha=0.15)

    # Add count annotations
    for i, (data, family) in enumerate(zip(family_data, families)):
        n_archs = len(set(r['arch'] for r in all_results
                          if FAMILY_MAP.get(r['arch']) == family))
        ax.text(i, max(data) + 0.02, f'{n_archs} arch, {len(data)} cfg',
                ha='center', fontsize=8, alpha=0.7)

    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig14_architecture_family_comparison.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


def generate_fig15(all_results, s, fig_dir):
    """Fig 15: Combined rank correlation scatter + concordance breakdown."""
    setup_plot_style()

    certs = np.array([r['B_kl_Ma'] for r in all_results])
    risks = np.array([r['L_D'] for r in all_results])

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # Left: B vs L_D scatter
    ax = axes[0]
    for family in ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']:
        fam = [r for r in all_results if FAMILY_MAP.get(r['arch']) == family]
        fc = [r['B_kl_Ma'] for r in fam]
        fr = [r['L_D'] for r in fam]
        ax.scatter(fr, fc, c=FAMILY_COLORS[family],
                   marker=FAMILY_MARKERS[family], s=60,
                   edgecolors='k', linewidths=0.5, zorder=5, label=family)

    lims = [0, max(max(certs), max(risks)) * 1.05]
    ax.plot(lims, lims, 'k--', alpha=0.3, linewidth=0.8, label='$B = L_D$')
    ax.set_xlabel(r'True Gibbs Risk $L_D(Q)$')
    ax.set_ylabel(r'Certificate $B_{kl}^{\mathrm{Ma}}$')
    ax.legend(loc='lower right', fontsize=8)
    ax.text(0.95, 0.30,
            f'$\\tau = {s["tau_all"]:.3f}$\n$\\rho = {s["rho_all"]:.3f}$',
            transform=ax.transAxes, va='top', ha='right', fontsize=10,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    ax.grid(True, alpha=0.15)
    ax.text(-0.12, 0.98, '(a)', transform=ax.transAxes, fontsize=14,
            fontweight='bold', va='top')

    # Right: concordance breakdown by subset
    ax2 = axes[1]
    subsets = ['All 80', f'No-ft ({s["n_noft"]})', f'Fine-tuned ({s["n_ft"]})']

    conc_list = [s['concordance_all'], s['concordance_noft'], s['concordance_ft']]

    y = np.arange(len(subsets))
    conc_vals = [c['concordant'] for c in conc_list]
    disc_vals = [c['discordant'] for c in conc_list]
    tied_vals = [c['tied'] for c in conc_list]
    totals = [c['total'] for c in conc_list]

    conc_pcts = [100 * c / t if t > 0 else 0 for c, t in zip(conc_vals, totals)]
    disc_pcts = [100 * d / t if t > 0 else 0 for d, t in zip(disc_vals, totals)]
    tied_pcts = [100 * t_v / t if t > 0 else 0 for t_v, t in zip(tied_vals, totals)]

    bars_c = ax2.barh(y, conc_pcts, color='#2166ac', edgecolor='k',
                      linewidth=0.5, label='Concordant')
    bars_d = ax2.barh(y, disc_pcts, left=conc_pcts, color='#d6604d',
                      edgecolor='k', linewidth=0.5, label='Discordant')
    bars_t = ax2.barh(y, tied_pcts,
                      left=[c + d for c, d in zip(conc_pcts, disc_pcts)],
                      color='#cccccc', edgecolor='k', linewidth=0.5, label='Tied')

    # Add percentage labels
    for i, (cp, dp, tp) in enumerate(zip(conc_pcts, disc_pcts, tied_pcts)):
        ax2.text(cp / 2, i, f'{cp:.1f}%', ha='center', va='center',
                 fontsize=8, fontweight='bold', color='white')
        if dp > 5:
            ax2.text(cp + dp / 2, i, f'{dp:.1f}%', ha='center', va='center',
                     fontsize=8, color='white')

    ax2.set_yticks(y)
    ax2.set_yticklabels(subsets)
    ax2.set_xlabel('Percentage of Pairs')
    ax2.legend(loc='lower right', fontsize=8)
    ax2.set_xlim(0, 100)
    ax2.text(-0.12, 0.98, '(b)', transform=ax2.transAxes, fontsize=14,
             fontweight='bold', va='top')

    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig15_combined_rank_correlation.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


# ============================================================================
# Combined Multi-Panel Figures
# ============================================================================

def kl_binary(p, q):
    """Binary KL divergence."""
    if p <= 0:
        return -np.log(1 - q) if q < 1 else np.inf
    if p >= 1:
        return -np.log(q) if q > 0 else np.inf
    if q <= 0 or q >= 1:
        return np.inf
    return p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))


def kl_inv_upper(p, c):
    """Upper kl-inverse via bisection."""
    if c <= 0:
        return p
    if p >= 1.0:
        return 1.0
    lo, hi = p, 1.0 - 1e-12
    if kl_binary(p, hi) <= c:
        return hi
    try:
        q_star = brentq(lambda q: kl_binary(p, q) - c, lo, hi, xtol=1e-12)
        return min(q_star, 1.0)
    except ValueError:
        return 1.0


def compute_cert(hat_L, KL, n, delta):
    """Compute PAC-Bayes certificate B = kl_inv(hat_L, (KL + C)/n)."""
    C = np.log(2 * np.sqrt(n) / delta)
    eps = (KL + C) / n
    return kl_inv_upper(hat_L, eps)


def _add_label(ax, label):
    """Add journal-style panel label using matplotlib's built-in title positioning."""
    ax.set_title(label, loc='left', fontsize=14, fontweight='bold')


def generate_mnist_combined(fig_dir):
    """Combined MNIST figure: 2x2 grid with (a)(b)(c)(d) labels."""
    setup_plot_style()

    results_path = os.path.join(RESULTS_DIR, 'plugin_classic.json')
    with open(results_path) as f:
        data = json.load(f)
    if 'mnist' not in data:
        print("  SKIP: No MNIST data in plugin_classic.json")
        return
    mnist = data['mnist']
    results = mnist['results']
    n_1 = mnist['n_1']
    delta = mnist['delta']

    certs = np.array([r['B_kl_Ma'] for r in results])
    risks = np.array([r['L_D'] for r in results])
    hat_Ls = np.array([r['hat_L'] for r in results])
    certs_sqrt = np.array([r.get('B_sqrt_Mc', 1) for r in results])
    KLs = np.array([r['KL'] for r in results])

    tau, _ = stats.kendalltau(certs, risks)
    rho, _ = stats.spearmanr(certs, risks)

    fig, axes = plt.subplots(2, 2, figsize=(14, 9))

    # (a) Certificate vs True Risk scatter
    ax = axes[0, 0]
    ax.scatter(risks, certs, c='#2166ac', marker='o', s=80, edgecolors='k',
               linewidths=0.5, zorder=5, label=r'$B_{\mathrm{kl}}^{\mathrm{Ma}}$')
    ax.scatter(risks, certs_sqrt, c='#d6604d', marker='s', s=60, edgecolors='k',
               linewidths=0.5, zorder=4, alpha=0.7,
               label=r'$B_{\mathrm{Pin}}^{\mathrm{Mc}}$')
    lims = [min(risks.min(), certs.min()) - 0.02,
            max(risks.max(), certs_sqrt.max()) + 0.02]
    ax.plot(lims, lims, 'k--', alpha=0.3, linewidth=0.8, label='$B = L_D$')
    ax.set_xlabel(r'True Gibbs Risk $L_D(Q)$')
    ax.set_ylabel('Certificate Bound $B$')
    ax.legend(loc='lower right', fontsize=8)
    ax.text(0.98, 0.22, f'$\\tau = {tau:.3f}$\n$\\rho = {rho:.3f}$',
            transform=ax.transAxes, va='bottom', ha='right', fontsize=9,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    ax.grid(True, alpha=0.15)
    _add_label(ax, '(a)')

    # (b) Bound tightness
    ax2 = axes[0, 1]
    gaps_kl = certs - risks
    gaps_sqrt = certs_sqrt - risks
    x = np.arange(len(results))
    w = 0.35
    ax2.bar(x - w/2, gaps_kl, w, color='#2166ac', edgecolor='k', linewidth=0.5,
            label=r'$B_{\mathrm{kl}}^{\mathrm{Ma}} - L_D$', alpha=0.85)
    ax2.bar(x + w/2, gaps_sqrt, w, color='#d6604d', edgecolor='k', linewidth=0.5,
            label=r'$B_{\mathrm{Pin}}^{\mathrm{Mc}} - L_D$', alpha=0.85)
    ax2.set_xticks(x)
    ax2.set_xticklabels([str(i+1) for i in x])
    ax2.set_xlabel('Configuration index')
    ax2.set_ylabel(r'Gap: $B - L_D$')
    ax2.legend(fontsize=8)
    ax2.grid(True, axis='y', alpha=0.15)
    _add_label(ax2, '(b)')

    # (c) Side-by-side bar chart
    ax3 = axes[1, 0]
    x = np.arange(len(results))
    w = 0.2
    ax3.bar(x - 1.5*w, hat_Ls, w, color='#66c2a5', edgecolor='k', linewidth=0.5,
            label=r'$\hat{L}(Q, S_1)$')
    ax3.bar(x - 0.5*w, risks, w, color='#fc8d62', edgecolor='k', linewidth=0.5,
            label=r'$L_D(Q)$')
    ax3.bar(x + 0.5*w, certs, w, color='#2166ac', edgecolor='k', linewidth=0.5,
            label=r'$B_{\mathrm{kl}}^{\mathrm{Ma}}$')
    ax3.bar(x + 1.5*w, certs_sqrt, w, color='#d6604d', edgecolor='k', linewidth=0.5,
            label=r'$B_{\mathrm{Pin}}^{\mathrm{Mc}}$')
    ax3.axhline(y=1.0, color='gray', linestyle=':', alpha=0.4, label='Vacuous ($B=1$)')
    ax3.set_xticks(x)
    ax3.set_xticklabels([f"C{i+1}" for i in x], fontsize=8)
    ax3.set_xlabel('Hyperparameter Configuration')
    ax3.set_ylabel('Loss / Bound Value')
    ax3.legend(loc='upper left', fontsize=7, ncol=2)
    ax3.grid(True, axis='y', alpha=0.15)
    _add_label(ax3, '(c)')

    # (d) KL vs Certificate (non-vacuity map)
    ax4 = axes[1, 1]
    KL_range = np.logspace(0, 6, 500)
    for hat_L_ref, color, ls in [(0.01, '#66c2a5', '--'), (0.05, '#fc8d62', '--'),
                                  (0.15, '#8da0cb', '--')]:
        boundary = [compute_cert(hat_L_ref, k, n_1, delta) for k in KL_range]
        ax4.plot(KL_range, boundary, color=color, linestyle=ls, alpha=0.6,
                 linewidth=1.2, label=f'$\\hat{{L}}={hat_L_ref}$')
    ax4.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Vacuous')
    sc = ax4.scatter(KLs, certs, c=risks, cmap='RdYlGn_r', s=100,
                     edgecolors='k', linewidths=0.8, zorder=5, vmin=0, vmax=0.15)
    plt.colorbar(sc, ax=ax4, label=r'True Gibbs risk $L_D(Q)$', shrink=0.8)
    ax4.set_xscale('log')
    ax4.set_xlabel(r'$\mathrm{KL}(Q \| P)$ (nats)')
    ax4.set_ylabel(r'Certificate $B_{\mathrm{kl}}^{\mathrm{Ma}}$')
    ax4.legend(loc='upper left', fontsize=7)
    ax4.grid(True, alpha=0.15)
    _add_label(ax4, '(d)')

    plt.tight_layout(rect=[0.02, 0, 1, 1])
    path = os.path.join(fig_dir, 'fig_mnist_combined.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


def generate_imagenet_combined(all_results, s, fig_dir):
    """Combined ImageNet figure: (a) bar chart, (b)(c) scaling/KL, (d)(e) rank/concordance."""
    setup_plot_style()
    import matplotlib.gridspec as gridspec

    best = s['best_per_arch']
    arch_order = sorted(best.keys(), key=lambda a: best[a]['B_kl_Ma'])
    certs_all = np.array([r['B_kl_Ma'] for r in all_results])
    risks_all = np.array([r['L_D'] for r in all_results])

    fig = plt.figure(figsize=(14, 14))
    gs = gridspec.GridSpec(3, 2, height_ratios=[1, 1, 1], hspace=0.32, wspace=0.30)

    # (a) Top row: 10-arch bar chart (spans both columns)
    ax_a = fig.add_subplot(gs[0, :])
    x = np.arange(len(arch_order))
    w = 0.2
    det_errs = [best[a]['det_test_err'] for a in arch_order]
    hat_Ls_bar = [best[a]['hat_L'] for a in arch_order]
    risks_bar = [best[a]['L_D'] for a in arch_order]
    certs_bar = [best[a]['B_kl_Ma'] for a in arch_order]
    ax_a.bar(x - 1.5*w, det_errs, w, color='#b2df8a', edgecolor='k',
             linewidth=0.5, label='Det. error')
    ax_a.bar(x - 0.5*w, hat_Ls_bar, w, color='#66c2a5', edgecolor='k',
             linewidth=0.5, label=r'$\hat{L}(Q, S_1)$')
    ax_a.bar(x + 0.5*w, risks_bar, w, color='#fc8d62', edgecolor='k',
             linewidth=0.5, label=r'$L_D(Q)$')
    ax_a.bar(x + 1.5*w, certs_bar, w, color='#2166ac', edgecolor='k',
             linewidth=0.5, label=r'$B_{\mathrm{kl}}^{\mathrm{Ma}}$')
    ax_a.set_xticks(x)
    labels = ax_a.set_xticklabels(arch_order, rotation=25, ha='right')
    for label in labels:
        arch = label.get_text()
        family = FAMILY_MAP.get(arch, 'Classic CNN')
        label.set_color(FAMILY_COLORS[family])
        label.set_fontweight('bold')
    ax_a.set_ylabel('Error / Bound')
    ax_a.legend(fontsize=9, ncol=4, loc='upper left')
    ax_a.grid(True, axis='y', alpha=0.15)
    ax_a.set_ylim(0, min(1.05, max(certs_bar) * 1.15))
    _add_label(ax_a, '(a)')

    # (b) Middle-left: Best B vs model size
    ax_b = fig.add_subplot(gs[1, 0])
    for family in ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']:
        archs_in_fam = [a for a in best if FAMILY_MAP.get(a) == family]
        if not archs_in_fam:
            continue
        ds = [best[a]['d'] for a in archs_in_fam]
        bs = [best[a]['B_kl_Ma'] for a in archs_in_fam]
        ax_b.scatter(ds, bs, c=FAMILY_COLORS[family],
                     marker=FAMILY_MARKERS[family], s=120,
                     edgecolors='k', linewidths=0.8, zorder=5, label=family)
        for a, d_val, b_val in zip(archs_in_fam, ds, bs):
            short = a.replace('EfficientNet-', 'Eff-').replace('MobileNetV2', 'MNv2')
            ax_b.annotate(short, (d_val, b_val), textcoords="offset points",
                          xytext=(8, 5), fontsize=7, alpha=0.8)
    ax_b.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Vacuous')
    ax_b.set_xscale('log')
    ax_b.set_xlabel('Number of Parameters $d$')
    ax_b.set_ylabel(r'Best Certificate $B_{\mathrm{kl}}^{\mathrm{Ma}}$')
    ax_b.legend(loc='upper right', fontsize=8)
    ax_b.grid(True, alpha=0.15)
    ax_b.set_ylim(0, 1.1)
    _add_label(ax_b, '(b)')

    # (c) Middle-right: KL vs certificate
    ax_c = fig.add_subplot(gs[1, 1])
    ft = [r for r in all_results if r.get('finetune', False)]
    noft = [r for r in all_results if not r.get('finetune', False)]
    for family in ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']:
        fam_ft = [r for r in ft if FAMILY_MAP.get(r['arch']) == family]
        if fam_ft:
            KLs = [r['KL'] for r in fam_ft]
            certs_kl = [r['B_kl_Ma'] for r in fam_ft]
            ax_c.scatter(KLs, certs_kl, c=FAMILY_COLORS[family],
                         marker=FAMILY_MARKERS[family], s=80,
                         edgecolors='k', linewidths=0.6, zorder=5, label=family)
            for arch in set(r['arch'] for r in fam_ft):
                arch_pts = [(r['KL'], r['B_kl_Ma']) for r in fam_ft
                            if r['arch'] == arch]
                arch_pts.sort()
                ax_c.plot([p[0] for p in arch_pts], [p[1] for p in arch_pts],
                          color=FAMILY_COLORS[family], alpha=0.3, linewidth=1)
        fam_noft = [r for r in noft if FAMILY_MAP.get(r['arch']) == family]
        if fam_noft:
            certs_noft = [r['B_kl_Ma'] for r in fam_noft]
            ax_c.scatter([0.5] * len(certs_noft), certs_noft,
                         c=FAMILY_COLORS[family],
                         marker=FAMILY_MARKERS[family], s=40,
                         edgecolors='k', linewidths=0.4, alpha=0.4, zorder=4)
    ax_c.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Vacuous')
    ax_c.set_xscale('log')
    ax_c.set_xlabel(r'$\mathrm{KL}(Q \| P)$ (nats)')
    ax_c.set_ylabel(r'Certificate $B_{\mathrm{kl}}^{\mathrm{Ma}}$')
    ax_c.legend(loc='lower right', fontsize=8, ncol=2)
    ax_c.grid(True, alpha=0.15)
    _add_label(ax_c, '(c)')

    # (d) Bottom-left: Certificate vs True Risk scatter
    ax_d = fig.add_subplot(gs[2, 0])
    for family in ['Classic CNN', 'ViT', 'Modern CNN', 'Swin']:
        fam = [r for r in all_results if FAMILY_MAP.get(r['arch']) == family]
        fc = [r['B_kl_Ma'] for r in fam]
        fr = [r['L_D'] for r in fam]
        ax_d.scatter(fr, fc, c=FAMILY_COLORS[family],
                     marker=FAMILY_MARKERS[family], s=60,
                     edgecolors='k', linewidths=0.5, zorder=5, label=family)
    lims = [0, max(max(certs_all), max(risks_all)) * 1.05]
    ax_d.plot(lims, lims, 'k--', alpha=0.3, linewidth=0.8, label='$B = L_D$')
    ax_d.set_xlabel(r'True Gibbs Risk $L_D(Q)$')
    ax_d.set_ylabel(r'Certificate $B_{\mathrm{kl}}^{\mathrm{Ma}}$')
    ax_d.legend(loc='lower right', fontsize=8)
    ax_d.text(0.98, 0.35,
              f'$\\tau = {s["tau_all"]:.3f}$\n$\\rho = {s["rho_all"]:.3f}$',
              transform=ax_d.transAxes, va='bottom', ha='right', fontsize=9,
              bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    ax_d.grid(True, alpha=0.15)
    _add_label(ax_d, '(d)')

    # (e) Bottom-right: Concordance breakdown
    ax_e = fig.add_subplot(gs[2, 1])
    subsets = ['All 80', f'No-ft ({s["n_noft"]})', f'Fine-tuned ({s["n_ft"]})']
    conc_list = [s['concordance_all'], s['concordance_noft'], s['concordance_ft']]
    y = np.arange(len(subsets))
    conc_vals = [c['concordant'] for c in conc_list]
    disc_vals = [c['discordant'] for c in conc_list]
    tied_vals = [c['tied'] for c in conc_list]
    totals = [c['total'] for c in conc_list]
    conc_pcts = [100 * c / t if t > 0 else 0 for c, t in zip(conc_vals, totals)]
    disc_pcts = [100 * d / t if t > 0 else 0 for d, t in zip(disc_vals, totals)]
    tied_pcts = [100 * tv / t if t > 0 else 0 for tv, t in zip(tied_vals, totals)]
    ax_e.barh(y, conc_pcts, color='#2166ac', edgecolor='k',
              linewidth=0.5, label='Concordant')
    ax_e.barh(y, disc_pcts, left=conc_pcts, color='#d6604d',
              edgecolor='k', linewidth=0.5, label='Discordant')
    ax_e.barh(y, tied_pcts,
              left=[c + d for c, d in zip(conc_pcts, disc_pcts)],
              color='#cccccc', edgecolor='k', linewidth=0.5, label='Tied')
    for i, (cp, dp, tp) in enumerate(zip(conc_pcts, disc_pcts, tied_pcts)):
        ax_e.text(cp / 2, i, f'{cp:.1f}%', ha='center', va='center',
                  fontsize=8, fontweight='bold', color='white')
        if dp > 5:
            ax_e.text(cp + dp / 2, i, f'{dp:.1f}%', ha='center', va='center',
                      fontsize=8, color='white')
    ax_e.set_yticks(y)
    ax_e.set_yticklabels(subsets)
    ax_e.set_xlabel('Percentage of Pairs')
    ax_e.legend(loc='lower right', fontsize=8)
    ax_e.set_xlim(0, 100)
    _add_label(ax_e, '(e)')

    plt.tight_layout(rect=[0.02, 0, 1, 1])
    path = os.path.join(fig_dir, 'fig_imagenet_combined.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    fig_dir = FIGURES_DIR
    os.makedirs(fig_dir, exist_ok=True)

    print("=" * 80)
    print("COMBINED PAC-BAYES VISUALIZATION")
    print("=" * 80)

    original, extended, all_results = load_all_results(fig_dir)

    # Compute all statistics
    s = compute_combined_stats(all_results, original, extended)
    print_statistics(s)

    # Generate figures
    print(f"\n{'=' * 80}")
    print("GENERATING COMBINED FIGURES (fig11–fig15)")
    print("=" * 80)

    generate_imagenet_combined(all_results, s, fig_dir)
    generate_mnist_combined(fig_dir)

    print(f"\nAll figures generated in: {fig_dir}")
    print("Done.")
