"""
Extended PAC-Bayes Certificate Computation: Transformers and Modern CNNs

Tests whether non-vacuous PAC-Bayes certificates extend beyond classical CNNs
to Vision Transformers (ViT), Swin Transformers, and ConvNeXt architectures
spanning 22M-304M parameters.

Same experimental protocol as pac_bayes_neural_network_experiment.py:
  - ImageNet val 50K -> S0=20K (fine-tuning), S1=15K (certificate), test=15K
  - Prior: P = N(w_pre, sigma^2 I), Posterior: Q = N(w_ft, sigma^2 I)
  - KL(Q||P) = ||w_ft - w_pre||^2 / (2 sigma^2)
  - Certificates: B_kl^Ma (kl-inverse, Maurer) and B_sqrt^Mc (Pinsker, McAllester)

Architectures:
  1. ViT-S/16      (22.1M)  - Vision Transformer
  2. ViT-B/16      (86.6M)  - Vision Transformer
  3. ViT-L/16      (304.3M) - Vision Transformer
  4. ConvNeXt-Tiny  (28.6M) - Modern CNN
  5. ConvNeXt-Large (197.8M) - Modern CNN
  6. Swin-Tiny      (28.3M) - Window Transformer

AI assistance: Claude Opus 4.6 (Anthropic)
Date: 2026-03-20
"""

import argparse
import json
import numpy as np
import torch
import torch.nn as nn
import time
import os
import sys
import warnings
import glob
from scipy import stats
from scipy.optimize import brentq

warnings.filterwarnings('ignore')

DEVICE = torch.device('cuda' if torch.cuda.is_available() else 'cpu')


# ============================================================================
# Mathematical Core (copied from pac_bayes_neural_network_experiment.py)
# ============================================================================

def kl_binary(p, q):
    """Binary KL divergence kl(p||q)."""
    if p <= 0:
        return -np.log(1 - q) if q < 1 else np.inf
    if p >= 1:
        return -np.log(q) if q > 0 else np.inf
    if q <= 0 or q >= 1:
        return np.inf
    return p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))


def kl_inv_upper(p, c):
    """Upper kl-inverse: kl^{-1}_+(p, c) = sup{q in [p,1] : kl(p||q) <= c}."""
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


def maurer_constant(n, delta):
    """Maurer's (2004) PAC-Bayes constant: C_Ma = log(2*sqrt(n) / delta)."""
    return np.log(2 * np.sqrt(n) / delta)


def mcallester_constant(n, delta):
    """McAllester's (2003) constant: C_Mc = log(2n / delta)."""
    return np.log(2 * n / delta)


def compute_certificate(hat_L, KL, n, delta, constant_fn=maurer_constant):
    """Compute PAC-Bayes certificate B = kl^{-1}_+(L_hat, (KL + C)/n)."""
    C = constant_fn(n, delta)
    eps = (KL + C) / n
    return kl_inv_upper(hat_L, eps)


def gaussian_kl_same_sigma(mu_q, mu_p, sigma):
    """KL when sigma_post = sigma_prior = sigma: KL = ||mu_Q - mu_P||^2 / (2 sigma^2)."""
    diff = mu_q - mu_p
    norm_sq = torch.sum(diff ** 2).item()
    return norm_sq / (2.0 * sigma ** 2)


# ============================================================================
# Evaluation Functions
# ============================================================================

def evaluate_deterministic(model, data_loader):
    """Evaluate deterministic 0-1 error rate."""
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for inputs, targets in data_loader:
            inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
            outputs = model(inputs)
            _, predicted = outputs.max(1)
            correct += predicted.eq(targets).sum().item()
            total += targets.size(0)
    return 1 - correct / total


def evaluate_stochastic(model, data_loader, sigma_post, n_samples=10):
    """
    Evaluate stochastic (Gibbs) 0-1 loss: E_{w~Q}[L(w)].
    Q = N(w_trained, sigma_post^2 I). Uses MC sampling over weight perturbations.
    """
    model.eval()
    original_params = {name: p.clone() for name, p in model.named_parameters()}

    total_loss = 0.0
    for _ in range(n_samples):
        with torch.no_grad():
            for name, p in model.named_parameters():
                noise = torch.randn_like(p) * sigma_post
                p.copy_(original_params[name] + noise)

        correct = 0
        count = 0
        with torch.no_grad():
            for inputs, targets in data_loader:
                inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
                outputs = model(inputs)
                _, predicted = outputs.max(1)
                correct += predicted.eq(targets).sum().item()
                count += targets.size(0)
        total_loss += (1 - correct / count)

    with torch.no_grad():
        for name, p in model.named_parameters():
            p.copy_(original_params[name])

    return total_loss / n_samples


# ============================================================================
# ImageNet Data Loading (3-fallback strategy from existing experiment)
# ============================================================================

def load_imagenet_val():
    """
    Load ImageNet validation set.
    Strategy 1: Cached HuggingFace parquet files (no network call).
    Strategy 2: HuggingFace load_dataset.
    Strategy 3: torchvision ImageFolder fallback.
    Returns raw PIL dataset (transforms applied per-model later).
    """
    import pyarrow.parquet as pq
    import pyarrow as pa
    from PIL import Image
    import io

    class ParquetImageNet(torch.utils.data.Dataset):
        """Load ImageNet from cached HuggingFace parquet files (no transform)."""
        def __init__(self, parquet_files):
            print(f"  Reading {len(parquet_files)} parquet shards...")
            tables = [pq.read_table(f) for f in sorted(parquet_files)]
            self.table = pa.concat_tables(tables)
            print(f"  Loaded {len(self.table):,} images from parquet cache")

        def __len__(self):
            return len(self.table)

        def __getitem__(self, idx):
            row = self.table.slice(idx, 1).to_pydict()
            img_bytes = row['image'][0]['bytes']
            label = row['label'][0]
            image = Image.open(io.BytesIO(img_bytes)).convert('RGB')
            return image, label

    # Strategy 1: Cached parquet files (honor HF_HOME; accept any positive count
    # since the dataset schema has varied — 14 files in April 2026, 28 later).
    hf_home = os.environ.get('HF_HOME') or os.path.expanduser('~/.cache/huggingface')
    hf_cache = os.path.join(hf_home, 'hub', 'datasets--ILSVRC--imagenet-1k')
    snap_dirs = sorted(glob.glob(os.path.join(hf_cache, 'snapshots/*/data')))
    if snap_dirs:
        val_files = sorted(glob.glob(
            os.path.join(snap_dirs[-1], 'validation-*.parquet')))
        if val_files:
            print(f"  Loading ImageNet val from HF parquet cache ({len(val_files)} files) at {snap_dirs[-1]}")
            return ParquetImageNet(val_files)

    # Strategy 1b: snapshot_download only the validation parquet shards.
    # This bypasses `load_dataset()` which, for this particular HF dataset, does
    # not actually split-filter the download and will pull the full 150GB train
    # split before returning validation.
    try:
        from huggingface_hub import snapshot_download
        print("  Fetching validation parquet shards via snapshot_download (validation-only)...")
        local_dir = snapshot_download(
            repo_id="ILSVRC/imagenet-1k",
            repo_type="dataset",
            allow_patterns=["data/validation-*.parquet"],
        )
        val_files = sorted(glob.glob(os.path.join(local_dir, 'data', 'validation-*.parquet')))
        if val_files:
            print(f"  snapshot_download complete: {len(val_files)} files under {local_dir}")
            return ParquetImageNet(val_files)
    except Exception as e:
        print(f"  snapshot_download failed: {e}")

    # Strategy 2: HuggingFace datasets (LAST RESORT — may download train split too)
    try:
        from datasets import load_dataset
        print("  WARNING: falling back to load_dataset; this may download the full train split.")
        hf_ds = load_dataset("ILSVRC/imagenet-1k", split="validation")
        print(f"  Loaded {len(hf_ds):,} images")

        class HFImageNet(torch.utils.data.Dataset):
            def __init__(self, hf_dataset):
                self.dataset = hf_dataset
            def __len__(self):
                return len(self.dataset)
            def __getitem__(self, idx):
                item = self.dataset[idx]
                image = item['image'].convert('RGB')
                label = item['label']
                return image, label

        return HFImageNet(hf_ds)
    except Exception as e:
        print(f"  HuggingFace failed: {e}")

    raise RuntimeError(
        "Could not load ImageNet validation set.\n"
        "Please accept access at https://huggingface.co/datasets/ILSVRC/imagenet-1k\n"
        "then: pip install datasets && huggingface-cli login"
    )


class TransformDataset(torch.utils.data.Dataset):
    """Wraps a PIL dataset with a per-model transform."""
    def __init__(self, dataset, transform, indices=None):
        self.dataset = dataset
        self.transform = transform
        self.indices = indices

    def __len__(self):
        return len(self.indices) if self.indices is not None else len(self.dataset)

    def __getitem__(self, idx):
        real_idx = self.indices[idx] if self.indices is not None else idx
        image, label = self.dataset[real_idx]
        if self.transform:
            image = self.transform(image)
        return image, label


# ============================================================================
# Model Loading with timm
# ============================================================================

def load_pretrained_model(arch_name):
    """Load a pretrained model from timm and return (model, d, transform)."""
    import timm
    from timm.data import resolve_data_config, create_transform

    model = timm.create_model(arch_name, pretrained=True)
    model.to(DEVICE)
    model.eval()
    d = sum(p.numel() for p in model.parameters())

    data_config = resolve_data_config(model.pretrained_cfg)
    transform = create_transform(**data_config, is_training=False)

    return model, d, transform


def finetune_model(model, train_loader, lr=0.0001, epochs=1):
    """Lightly fine-tune a pretrained model. Returns fine-tuned model."""
    model.train()
    optimizer = torch.optim.SGD(model.parameters(), lr=lr, momentum=0.9)
    criterion = nn.CrossEntropyLoss()
    for epoch in range(epochs):
        correct = 0
        total = 0
        for inputs, targets in train_loader:
            inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()
            _, predicted = outputs.max(1)
            correct += predicted.eq(targets).sum().item()
            total += targets.size(0)
        print(f"    Fine-tune epoch {epoch+1}/{epochs}: "
              f"acc={100*correct/total:.1f}%")
    model.eval()
    return model


# ============================================================================
# Architecture Definitions
# ============================================================================

ARCHITECTURES = [
    # (timm_name, display_name, batch_size)
    ('vit_small_patch16_224',        'ViT-S/16',       64),
    ('vit_base_patch16_224',         'ViT-B/16',       32),
    ('vit_large_patch16_224',        'ViT-L/16',        8),
    ('convnext_tiny',                'ConvNeXt-Tiny',  64),
    ('convnext_large',               'ConvNeXt-Large', 16),
    ('swin_tiny_patch4_window7_224', 'Swin-Tiny',      64),
]


# ============================================================================
# Main Experiment
# ============================================================================

def run_extended_experiment(arch_filter=None):
    """
    Run PAC-Bayes certificate experiment on extended architectures.

    Args:
        arch_filter: Optional list of timm names to run (for smoke testing).
    """
    print("\n" + "=" * 80)
    print("EXTENDED PAC-BAYES: Transformers & Modern CNNs")
    print("=" * 80)

    # Load raw ImageNet val (no transforms yet)
    raw_dataset = load_imagenet_val()
    n_total = len(raw_dataset)

    # Split val: S0 (fine-tuning) / S1 (certificate) / test
    # Same seed as existing experiment for identical splits
    np.random.seed(123)
    indices = np.random.permutation(n_total).tolist()
    n_s0 = 20000
    n_s1 = 15000

    s0_indices = indices[:n_s0]
    s1_indices = indices[n_s0:n_s0 + n_s1]
    test_indices = indices[n_s0 + n_s1:]

    n_1 = n_s1
    delta = 0.05
    n_mc = 10
    sigma_values = [0.001, 0.003, 0.005, 0.01]

    print(f"\n  S0 (fine-tuning):  {n_s0:,}")
    print(f"  S1 (certificate):  {n_1:,}")
    print(f"  Test (true risk):  {len(test_indices):,}")
    print(f"  delta = {delta},  MC samples = {n_mc}")
    print(f"  sigma values: {sigma_values}")

    # Filter architectures if requested
    archs = ARCHITECTURES
    if arch_filter:
        archs = [a for a in ARCHITECTURES if a[0] in arch_filter]
        print(f"\n  Running subset: {[a[1] for a in archs]}")

    results = []

    for timm_name, display_name, default_batch in archs:
        print(f"\n{'=' * 70}")
        print(f"  Architecture: {display_name} ({timm_name})")
        print(f"{'=' * 70}")

        # Load model and get per-model transform
        try:
            model, d, transform = load_pretrained_model(timm_name)
        except Exception as e:
            print(f"  FAILED to load {timm_name}: {e}")
            continue

        w_pretrained = torch.cat([p.detach().cpu().flatten()
                                  for p in model.parameters()])
        print(f"  Parameters: d = {d:,}")

        # Create data loaders with model-specific transforms
        batch_size = default_batch
        s0_ds = TransformDataset(raw_dataset, transform, s0_indices)
        s1_ds = TransformDataset(raw_dataset, transform, s1_indices)
        test_ds = TransformDataset(raw_dataset, transform, test_indices)

        s0_loader = torch.utils.data.DataLoader(
            s0_ds, batch_size=batch_size, shuffle=True,
            num_workers=4, pin_memory=True)
        s1_loader = torch.utils.data.DataLoader(
            s1_ds, batch_size=batch_size, shuffle=False,
            num_workers=4, pin_memory=True)
        test_loader = torch.utils.data.DataLoader(
            test_ds, batch_size=batch_size, shuffle=False,
            num_workers=4, pin_memory=True)

        # Deterministic test error
        det_err = evaluate_deterministic(model, test_loader)
        print(f"  Deterministic top-1 error: {det_err:.4f} ({100*(1-det_err):.1f}% acc)")

        # --- No fine-tuning configs (KL = 0) ---
        for sigma in sigma_values:
            print(f"\n  [No fine-tune] sigma = {sigma}")
            try:
                t0 = time.time()
                hat_L = evaluate_stochastic(model, s1_loader, sigma, n_samples=n_mc)
                cert_time = time.time() - t0
                L_D = evaluate_stochastic(model, test_loader, sigma, n_samples=n_mc)

                KL = 0.0
                B_kl_Ma = compute_certificate(hat_L, KL, n_1, delta, maurer_constant)
                B_sqrt_Mc = hat_L + np.sqrt(
                    (KL + mcallester_constant(n_1, delta)) / (2 * n_1))

                print(f"    L_hat={hat_L:.4f}  L_D={L_D:.4f}  "
                      f"B_kl^Ma={B_kl_Ma:.4f} "
                      f"{'[non-vacuous]' if B_kl_Ma < 1 else '[vacuous]'}  "
                      f"time={cert_time:.1f}s")

                results.append({
                    'scale': 'ImageNet-Extended', 'arch': display_name,
                    'label': f'{display_name} sigma={sigma} (no ft)',
                    'finetune': False, 'sigma_post': sigma, 'sigma_prior': sigma,
                    'd': d, 'KL': KL,
                    'hat_L': hat_L, 'L_D': L_D,
                    'det_test_err': det_err,
                    'B_kl_Ma': B_kl_Ma, 'B_sqrt_Mc': B_sqrt_Mc,
                    'nonvacuous': B_kl_Ma < 1.0,
                    'cert_time': cert_time,
                    'status': 'ok',
                })

            except RuntimeError as e:
                if 'out of memory' in str(e).lower():
                    print(f"    OOM — skipping")
                    torch.cuda.empty_cache()
                    results.append({
                        'scale': 'ImageNet-Extended', 'arch': display_name,
                        'label': f'{display_name} sigma={sigma} (no ft)',
                        'finetune': False, 'sigma_post': sigma, 'sigma_prior': sigma,
                        'd': d, 'KL': 0.0,
                        'hat_L': None, 'L_D': None, 'det_test_err': det_err,
                        'B_kl_Ma': None, 'B_sqrt_Mc': None,
                        'nonvacuous': False, 'cert_time': None,
                        'status': 'OOM',
                    })
                    continue
                raise

        # --- Fine-tune configs ---
        print(f"\n  Fine-tuning {display_name} on S0 (1 epoch, lr=0.0001)...")

        # Reload fresh pretrained weights
        del model
        torch.cuda.empty_cache()

        ft_batch = default_batch
        # For ViT-L, use smaller batch for fine-tuning (needs gradient memory)
        if timm_name == 'vit_large_patch16_224':
            ft_batch = min(ft_batch, 4)
        elif timm_name in ('vit_base_patch16_224', 'convnext_large'):
            ft_batch = min(ft_batch, 16)

        try:
            model_ft, _, _ = load_pretrained_model(timm_name)

            # Recreate loaders with fine-tune batch size if different
            if ft_batch != default_batch:
                s0_loader_ft = torch.utils.data.DataLoader(
                    s0_ds, batch_size=ft_batch, shuffle=True,
                    num_workers=4, pin_memory=True)
            else:
                s0_loader_ft = s0_loader

            model_ft = finetune_model(model_ft, s0_loader_ft, lr=0.0001, epochs=1)

            w_finetuned = torch.cat([p.detach().cpu().flatten()
                                     for p in model_ft.parameters()])
            delta_w_sq = torch.sum((w_finetuned - w_pretrained) ** 2).item()
            print(f"  ||w_ft - w_pre||^2 = {delta_w_sq:.6f}")

            det_err_ft = evaluate_deterministic(model_ft, test_loader)
            print(f"  Fine-tuned det error: {det_err_ft:.4f}")

            for sigma in sigma_values:
                KL = delta_w_sq / (2.0 * sigma ** 2)
                print(f"\n  [Fine-tuned] sigma = {sigma},  KL = {KL:.1f}")

                try:
                    t0 = time.time()
                    hat_L = evaluate_stochastic(
                        model_ft, s1_loader, sigma, n_samples=n_mc)
                    cert_time = time.time() - t0
                    L_D = evaluate_stochastic(
                        model_ft, test_loader, sigma, n_samples=n_mc)

                    B_kl_Ma = compute_certificate(
                        hat_L, KL, n_1, delta, maurer_constant)
                    B_sqrt_Mc = hat_L + np.sqrt(
                        (KL + mcallester_constant(n_1, delta)) / (2 * n_1))

                    print(f"    L_hat={hat_L:.4f}  L_D={L_D:.4f}  "
                          f"B_kl^Ma={B_kl_Ma:.4f} "
                          f"{'[non-vacuous]' if B_kl_Ma < 1 else '[vacuous]'}  "
                          f"time={cert_time:.1f}s")

                    results.append({
                        'scale': 'ImageNet-Extended', 'arch': display_name,
                        'label': f'{display_name} sigma={sigma} (ft)',
                        'finetune': True, 'sigma_post': sigma, 'sigma_prior': sigma,
                        'd': d, 'KL': KL, 'delta_w_sq': delta_w_sq,
                        'hat_L': hat_L, 'L_D': L_D,
                        'det_test_err': det_err_ft,
                        'B_kl_Ma': B_kl_Ma, 'B_sqrt_Mc': B_sqrt_Mc,
                        'nonvacuous': B_kl_Ma < 1.0,
                        'cert_time': cert_time,
                        'status': 'ok',
                    })

                except RuntimeError as e:
                    if 'out of memory' in str(e).lower():
                        print(f"    OOM — skipping")
                        torch.cuda.empty_cache()
                        results.append({
                            'scale': 'ImageNet-Extended', 'arch': display_name,
                            'label': f'{display_name} sigma={sigma} (ft)',
                            'finetune': True, 'sigma_post': sigma,
                            'sigma_prior': sigma,
                            'd': d, 'KL': KL, 'delta_w_sq': delta_w_sq,
                            'hat_L': None, 'L_D': None,
                            'det_test_err': det_err_ft,
                            'B_kl_Ma': None, 'B_sqrt_Mc': None,
                            'nonvacuous': False, 'cert_time': None,
                            'status': 'OOM',
                        })
                        continue
                    raise

            del model_ft, w_finetuned

        except RuntimeError as e:
            if 'out of memory' in str(e).lower():
                print(f"  OOM during fine-tuning — skipping all ft configs")
                torch.cuda.empty_cache()
                for sigma in sigma_values:
                    results.append({
                        'scale': 'ImageNet-Extended', 'arch': display_name,
                        'label': f'{display_name} sigma={sigma} (ft)',
                        'finetune': True, 'sigma_post': sigma,
                        'sigma_prior': sigma,
                        'd': d, 'KL': None, 'hat_L': None, 'L_D': None,
                        'det_test_err': det_err,
                        'B_kl_Ma': None, 'B_sqrt_Mc': None,
                        'nonvacuous': False, 'cert_time': None,
                        'status': 'OOM',
                    })
            else:
                raise

        del w_pretrained
        torch.cuda.empty_cache()

    return results, n_1, delta


# ============================================================================
# Results Display
# ============================================================================

def print_results_table(results):
    """Print summary table."""
    print(f"\n{'=' * 115}")
    print(f"EXTENDED EXPERIMENT RESULTS")
    print(f"{'=' * 115}")

    hdr = (f"{'Config':<40} {'L_hat':>6} {'L_D':>6} {'KL':>10} "
           f"{'B_kl^Ma':>9} {'B_sqrt^Mc':>9} {'B<1':>4} {'Status':>6}")
    print(hdr)
    print("-" * 115)

    for r in results:
        if r['status'] == 'OOM':
            print(f"{r['label']:<40} {'--':>6} {'--':>6} {'--':>10} "
                  f"{'--':>9} {'--':>9} {'--':>4} {'OOM':>6}")
            continue

        nv = "YES" if r['nonvacuous'] else "no"
        kl_str = f"{r['KL']:.0f}" if r['KL'] > 0 else "0"
        print(f"{r['label']:<40} {r['hat_L']:>6.4f} {r['L_D']:>6.4f} "
              f"{kl_str:>10} {r['B_kl_Ma']:>9.4f} {r['B_sqrt_Mc']:>9.4f} "
              f"{nv:>4} {'ok':>6}")

    ok = [r for r in results if r['status'] == 'ok']
    n_nv = sum(1 for r in ok if r['nonvacuous'])
    n_oom = sum(1 for r in results if r['status'] == 'OOM')
    print(f"\nNon-vacuous: {n_nv}/{len(ok)} (completed)")
    if n_oom:
        print(f"OOM: {n_oom} configs skipped")


def print_architecture_summary(results):
    """Print per-architecture summary."""
    print(f"\n{'=' * 80}")
    print("PER-ARCHITECTURE SUMMARY")
    print(f"{'=' * 80}")

    archs = []
    seen = set()
    for r in results:
        if r['arch'] not in seen:
            archs.append(r['arch'])
            seen.add(r['arch'])

    for arch in archs:
        arch_results = [r for r in results if r['arch'] == arch]
        ok = [r for r in arch_results if r['status'] == 'ok']
        n_nv = sum(1 for r in ok if r['nonvacuous'])
        n_oom = sum(1 for r in arch_results if r['status'] == 'OOM')
        d = arch_results[0]['d']
        det_err = arch_results[0]['det_test_err']

        best = None
        for r in ok:
            if r['nonvacuous']:
                if best is None or r['B_kl_Ma'] < best['B_kl_Ma']:
                    best = r

        print(f"\n  {arch} (d={d:,}, det_err={det_err:.4f})")
        print(f"    Non-vacuous: {n_nv}/{len(ok)}"
              + (f" (+{n_oom} OOM)" if n_oom else ""))
        if best:
            print(f"    Best cert: B_kl^Ma={best['B_kl_Ma']:.4f} "
                  f"(sigma={best['sigma_post']}, "
                  f"{'ft' if best['finetune'] else 'no ft'})")


# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Extended PAC-Bayes experiment: transformers & modern CNNs")
    parser.add_argument('--smoke-test', type=str, default=None,
                        help='Run only specified arch(s), comma-separated timm names')
    args = parser.parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    supp_root = os.path.dirname(os.path.dirname(script_dir))  # code/imagenet/ -> code/ -> supp root
    fig_dir = os.path.join(supp_root, 'figures')
    results_dir = os.path.join(supp_root, 'results', 'plugin_sweep')
    os.makedirs(fig_dir, exist_ok=True)
    os.makedirs(results_dir, exist_ok=True)

    print(f"Device: {DEVICE}")
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")
        print(f"GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")

    arch_filter = None
    if args.smoke_test:
        arch_filter = [s.strip() for s in args.smoke_test.split(',')]

    t_start = time.time()
    results, n_1, delta = run_extended_experiment(arch_filter=arch_filter)
    total_time = time.time() - t_start

    print_results_table(results)
    print_architecture_summary(results)

    # Rank correlation on completed results
    ok = [r for r in results if r['status'] == 'ok']
    if len(ok) >= 4:
        certs = np.array([r['B_kl_Ma'] for r in ok])
        risks = np.array([r['L_D'] for r in ok])
        if len(set(certs)) >= 2 and len(set(risks)) >= 2:
            tau, p_tau = stats.kendalltau(certs, risks)
            rho, p_rho = stats.spearmanr(certs, risks)
            print(f"\n  Rank correlation (all completed):")
            print(f"    Kendall tau = {tau:.4f} (p={p_tau:.2e})")
            print(f"    Spearman rho = {rho:.4f} (p={p_rho:.2e})")

    print(f"\n  Total runtime: {total_time/3600:.1f} hours ({total_time:.0f}s)")

    # Save results
    results_path = os.path.join(results_dir, 'plugin_extended_80.json')
    serializable = {
        'extended_imagenet': {
            'n_1': n_1,
            'delta': delta,
            'results': [{key: (val if not isinstance(val, (np.floating, np.integer))
                               else float(val))
                         for key, val in r.items()}
                        for r in results]
        }
    }
    with open(results_path, 'w') as f:
        json.dump(serializable, f, indent=2)
    print(f"  Results saved to: {results_path}")
    print()
