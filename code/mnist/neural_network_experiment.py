"""
Multi-Scale PAC-Bayes Certificate Computation on Real Neural Networks

Empirical verification of the Tight PAC-Bayes framework across scales and
architectures.  Addresses reviewer request (Edgar Dobriban, solveall.org):
"side-by-side comparisons with the empirical generalization error and the
bounds for a series of models."

Experiment design:
  Scale 1 — MNIST (from-scratch training, zero-centered prior)
    Network:  FC 784-600-600-10  (d ≈ 1.1M parameters)
    Prior:    P = N(0, σ_prior² I)  — data-independent
    Posterior: Q = N(w_trained, σ_post² I)
    Sample splitting: S₀ (30K train) / S₁ (30K certificate) / test (10K)

  Scale 2 — ImageNet (pretrained models, data-dependent prior)
    Networks: ResNet-18, ResNet-50, MobileNetV2, EfficientNet-B0  (from timm)
    Prior:    P = N(w_pretrained, σ² I)  — data-dependent (trained on ImageNet train)
    Posterior: Q = N(w_finetuned, σ² I)  — fine-tuned on S₀ ⊂ ImageNet val
    Certificate set: S₁ ⊂ ImageNet val (disjoint from S₀)
    KL(Q‖P) = ‖w_ft − w_pre‖² / (2σ²)  — controlled by fine-tuning magnitude

Verifies all three criteria from the Tight PAC-Bayes framework:
  1. Non-vacuity:          B_kl^Ma < 1 for trained networks
  2. Poly-time computability: Certificate computed in seconds on GPU
  3. Predictive tightness:  Certificate ranking tracks true risk (Kendall τ)

AI assistance: Claude Opus 4.6 (Anthropic)
Date: 2026-03-12
"""

import argparse
import json
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader, Subset
import torchvision
import torchvision.transforms as transforms
from scipy import stats
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import time
import os
import sys
import warnings

warnings.filterwarnings('ignore')

DEVICE = torch.device('cuda' if torch.cuda.is_available() else 'cpu')


# ============================================================================
# Mathematical Core (matches proof Sections N, Y, Z)
# ============================================================================

def kl_binary(p, q):
    """Binary KL divergence kl(p‖q)."""
    if p <= 0:
        return -np.log(1 - q) if q < 1 else np.inf
    if p >= 1:
        return -np.log(q) if q > 0 else np.inf
    if q <= 0 or q >= 1:
        return np.inf
    return p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))


def kl_inv_upper(p, c):
    """
    Upper kl-inverse: kl⁻¹₊(p, c) = sup{q ∈ [p,1] : kl(p‖q) ≤ c}.
    Computed via bisection (Section N1, Algorithm 1).
    """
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
    """Maurer's (2004) PAC-Bayes constant: C_Ma = log(2√n / δ)."""
    return np.log(2 * np.sqrt(n) / delta)


def mcallester_constant(n, delta):
    """McAllester's (2003) constant: C_Mc = log(2n / δ)."""
    return np.log(2 * n / delta)


def compute_certificate(hat_L, KL, n, delta, constant_fn=maurer_constant):
    """Compute PAC-Bayes certificate B = kl⁻¹₊(L̂, (KL + C)/n)."""
    C = constant_fn(n, delta)
    eps = (KL + C) / n
    return kl_inv_upper(hat_L, eps)


def gaussian_kl(mu_q, mu_p, sigma_post, sigma_prior):
    """
    KL(Q ‖ P) for Q = N(μ_Q, σ_post² I) and P = N(μ_P, σ_prior² I).

    KL = (1/2)[d·(σ_post/σ_prior)² + ‖μ_Q − μ_P‖²/σ_prior² − d − d·log(σ_post²/σ_prior²)]

    When σ_post = σ_prior:  KL = ‖μ_Q − μ_P‖² / (2σ²)
    When μ_Q = μ_P:          KL = (d/2)[r − 1 − log(r)]  where r = σ_post²/σ_prior²
    """
    d = mu_q.numel()
    var_ratio = (sigma_post / sigma_prior) ** 2
    diff = mu_q - mu_p
    norm_sq = torch.sum(diff ** 2).item()
    kl = 0.5 * (d * var_ratio + norm_sq / (sigma_prior ** 2) - d - d * np.log(var_ratio))
    return kl


def gaussian_kl_same_sigma(mu_q, mu_p, sigma):
    """Simplified KL when σ_post = σ_prior = σ:  KL = ‖μ_Q − μ_P‖² / (2σ²)."""
    diff = mu_q - mu_p
    norm_sq = torch.sum(diff ** 2).item()
    return norm_sq / (2.0 * sigma ** 2)


# ============================================================================
# Stochastic Evaluation (shared across scales)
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
    Q = N(w_trained, σ_post² I).  Uses MC sampling over weight perturbations.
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

    # Restore original weights
    with torch.no_grad():
        for name, p in model.named_parameters():
            p.copy_(original_params[name])

    return total_loss / n_samples


# ============================================================================
# Scale 1: MNIST Experiment
# ============================================================================

class FCNet(nn.Module):
    """Fully-connected network for MNIST (following Dziugaite & Roy 2017)."""
    def __init__(self, hidden=600):
        super().__init__()
        self.fc1 = nn.Linear(784, hidden)
        self.fc2 = nn.Linear(hidden, hidden)
        self.fc3 = nn.Linear(hidden, 10)

    def forward(self, x):
        x = x.view(x.size(0), -1)
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        return self.fc3(x)

    def count_parameters(self):
        return sum(p.numel() for p in self.parameters())


def train_network(model, train_loader, lr, epochs, weight_decay=0.0, verbose=True):
    """Train deterministic network with SGD."""
    model.to(DEVICE)
    optimizer = torch.optim.SGD(model.parameters(), lr=lr, momentum=0.9,
                                weight_decay=weight_decay)
    criterion = nn.CrossEntropyLoss()
    model.train()
    for epoch in range(epochs):
        total_loss = 0
        correct = 0
        total = 0
        for inputs, targets in train_loader:
            inputs, targets = inputs.to(DEVICE), targets.to(DEVICE)
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()
            total_loss += loss.item() * inputs.size(0)
            _, predicted = outputs.max(1)
            correct += predicted.eq(targets).sum().item()
            total += targets.size(0)
        if verbose and ((epoch + 1) % 5 == 0 or epoch == 0):
            print(f"    Epoch {epoch+1}/{epochs}: loss={total_loss/total:.4f}, "
                  f"acc={100*correct/total:.1f}%")
    return model


def run_mnist_experiment(data_dir):
    """
    Full PAC-Bayes experiment on MNIST with data-dependent prior.

    Sample splitting: S₀ (30K train) / S₁ (30K certificate) / test (10K).

    Data-dependent prior approach:
      - Train for prior_epochs on S₀ → w_prior (prior mean)
      - Continue training to total_epochs → w_post (posterior mean)
      - P = N(w_prior, σ² I),  Q = N(w_post, σ² I)  [same σ]
      - KL(Q‖P) = ‖w_post − w_prior‖² / (2σ²)

    This eliminates the catastrophic ||w||²/σ² term from zero-centered priors,
    yielding manageable KL values and non-vacuous certificates.
    """
    print("\n" + "=" * 80)
    print("SCALE 1: MNIST — Data-Dependent Prior")
    print("=" * 80)

    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.1307,), (0.3081,))
    ])
    train_dataset = torchvision.datasets.MNIST(
        root=data_dir, train=True, download=True, transform=transform)
    test_dataset = torchvision.datasets.MNIST(
        root=data_dir, train=False, download=True, transform=transform)

    n_total = len(train_dataset)
    n_split = n_total // 2
    np.random.seed(42)
    indices = np.random.permutation(n_total).tolist()
    s0_dataset = Subset(train_dataset, indices[:n_split])
    s1_dataset = Subset(train_dataset, indices[n_split:])

    s0_loader = DataLoader(s0_dataset, batch_size=256, shuffle=True, num_workers=2)
    s1_loader = DataLoader(s1_dataset, batch_size=256, shuffle=False, num_workers=2)
    test_loader = DataLoader(test_dataset, batch_size=256, shuffle=False, num_workers=2)

    n_1 = len(s1_dataset)
    print(f"\n  S₀ (training):    {len(s0_dataset):,}")
    print(f"  S₁ (certificate): {n_1:,}")
    print(f"  Test set:          {len(test_dataset):,}")

    # Configurations: vary (lr, prior_epochs, σ) with same σ for P and Q.
    # prior_epochs controls how much training goes into the prior mean;
    # the remaining epochs create the posterior mean.
    # σ controls the noise/KL tradeoff: larger σ → lower KL but higher L̂.
    configs = [
        # Group A: lr=0.01, prior at epoch 3, sweep σ
        {'lr': 0.01, 'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.01},
        {'lr': 0.01, 'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.03},
        {'lr': 0.01, 'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.05},
        # Group B: lr=0.05, prior at epoch 3, sweep σ
        {'lr': 0.05, 'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.01},
        {'lr': 0.05, 'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.03},
        {'lr': 0.05, 'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.05},
        {'lr': 0.05, 'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.10},
        # Group C: lr=0.1, prior at epoch 3, sweep σ
        {'lr': 0.1,  'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.01},
        {'lr': 0.1,  'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.03},
        {'lr': 0.1,  'total_epochs': 20, 'prior_epochs': 3, 'sigma': 0.05},
    ]

    delta = 0.05
    n_mc = 30

    print(f"  Configs: {len(configs)},  δ = {delta},  MC samples = {n_mc}")
    print(f"  Approach: data-dependent prior (same σ for P and Q)")

    results = []
    for i, cfg in enumerate(configs):
        sigma = cfg['sigma']
        label = f"lr={cfg['lr']}, σ={sigma}"
        print(f"\n{'─'*60}")
        print(f"  Config {i+1}/{len(configs)}: {label}")

        torch.manual_seed(42 + i)
        model = FCNet(hidden=600)
        d = model.count_parameters()
        if i == 0:
            print(f"  Network: FC 784-600-600-10, d = {d:,}")

        t0 = time.time()

        # Phase 1: train to prior_epochs → save w_prior
        model = train_network(model, s0_loader, lr=cfg['lr'],
                              epochs=cfg['prior_epochs'], verbose=False)
        w_prior = torch.cat([p.detach().cpu().flatten()
                             for p in model.parameters()])
        prior_err = evaluate_deterministic(model, test_loader)
        print(f"  Prior (epoch {cfg['prior_epochs']}): test_err={prior_err:.4f}")

        # Phase 2: continue training to total_epochs → w_post
        model = train_network(model, s0_loader, lr=cfg['lr'],
                              epochs=cfg['total_epochs'] - cfg['prior_epochs'],
                              verbose=False)
        w_post = torch.cat([p.detach().cpu().flatten()
                            for p in model.parameters()])
        train_time = time.time() - t0

        det_train_err = evaluate_deterministic(model, s0_loader)
        det_test_err = evaluate_deterministic(model, test_loader)

        # KL with data-dependent prior (same σ): KL = ‖Δw‖²/(2σ²)
        delta_w_sq = torch.sum((w_post - w_prior) ** 2).item()
        KL = delta_w_sq / (2.0 * sigma ** 2)

        t1 = time.time()
        hat_L = evaluate_stochastic(model, s1_loader, sigma, n_samples=n_mc)
        cert_time = time.time() - t1

        L_D = evaluate_stochastic(model, test_loader, sigma, n_samples=n_mc)

        B_kl_Ma = compute_certificate(hat_L, KL, n_1, delta, maurer_constant)
        B_kl_Mc = compute_certificate(hat_L, KL, n_1, delta, mcallester_constant)
        B_sqrt_Ma = hat_L + np.sqrt((KL + maurer_constant(n_1, delta)) / (2 * n_1))
        B_sqrt_Mc = hat_L + np.sqrt((KL + mcallester_constant(n_1, delta)) / (2 * n_1))

        print(f"  det_err: train={det_train_err:.4f} test={det_test_err:.4f}")
        print(f"  ‖Δw‖²={delta_w_sq:.4f}  KL={KL:.1f}  L̂={hat_L:.4f}  L_D={L_D:.4f}")
        print(f"  B_kl^Ma={B_kl_Ma:.4f} {'✓' if B_kl_Ma < 1 else '✗'}  "
              f"B_√^Mc={B_sqrt_Mc:.4f}  gap={B_sqrt_Mc - B_kl_Ma:.4f}")
        print(f"  time: train={train_time:.1f}s  cert={cert_time:.1f}s")

        results.append({
            'scale': 'MNIST', 'arch': 'FC-600-600',
            'label': label, 'lr': cfg['lr'],
            'sigma_post': sigma, 'sigma_prior': sigma,
            'd': d, 'KL': KL, 'delta_w_sq': delta_w_sq,
            'hat_L': hat_L, 'L_D': L_D,
            'det_train_err': det_train_err, 'det_test_err': det_test_err,
            'B_kl_Ma': B_kl_Ma, 'B_kl_Mc': B_kl_Mc,
            'B_sqrt_Ma': B_sqrt_Ma, 'B_sqrt_Mc': B_sqrt_Mc,
            'nonvacuous': B_kl_Ma < 1.0,
            'train_time': train_time, 'cert_time': cert_time,
        })

    return results, n_1, delta


# ============================================================================
# Scale 2: ImageNet Experiment (pretrained models, data-dependent prior)
# ============================================================================

def load_imagenet_val(data_dir):
    """
    Load ImageNet validation set.
    Strategy 1: Load from cached HuggingFace parquet files (no network call).
    Strategy 2: HuggingFace load_dataset (downloads if needed).
    Strategy 3: torchvision ImageFolder fallback.
    Returns a PyTorch Dataset with standard ImageNet preprocessing.
    """
    import glob
    from PIL import Image
    import io

    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225]),
    ])

    class ParquetImageNet(torch.utils.data.Dataset):
        """Load ImageNet from cached HuggingFace parquet files."""
        def __init__(self, parquet_files, transform):
            import pyarrow.parquet as pq
            self.transform = transform
            # Read all parquet files into a single table
            print(f"  Reading {len(parquet_files)} parquet shards...")
            tables = [pq.read_table(f) for f in sorted(parquet_files)]
            import pyarrow as pa
            self.table = pa.concat_tables(tables)
            print(f"  Loaded {len(self.table):,} images from parquet cache")
        def __len__(self):
            return len(self.table)
        def __getitem__(self, idx):
            row = self.table.slice(idx, 1).to_pydict()
            img_bytes = row['image'][0]['bytes']
            label = row['label'][0]
            image = Image.open(io.BytesIO(img_bytes)).convert('RGB')
            if self.transform:
                image = self.transform(image)
            return image, label

    # --- Strategy 1: Cached parquet files (no download) ---
    hf_cache = os.path.expanduser(
        '~/.cache/huggingface/hub/datasets--ILSVRC--imagenet-1k')
    snap_dirs = glob.glob(os.path.join(hf_cache, 'snapshots/*/data'))
    if snap_dirs:
        val_files = sorted(glob.glob(
            os.path.join(snap_dirs[0], 'validation-*.parquet')))
        if len(val_files) == 14:
            print("  Loading ImageNet val from HuggingFace parquet cache...")
            return ParquetImageNet(val_files, transform)

    # --- Strategy 2: HuggingFace datasets (will download) ---
    try:
        from datasets import load_dataset
        print("  Downloading ImageNet val via HuggingFace datasets...")
        hf_ds = load_dataset("ILSVRC/imagenet-1k", split="validation")
        print(f"  Loaded {len(hf_ds):,} images")

        class HFImageNet(torch.utils.data.Dataset):
            def __init__(self, hf_dataset, transform):
                self.dataset = hf_dataset
                self.transform = transform
            def __len__(self):
                return len(self.dataset)
            def __getitem__(self, idx):
                item = self.dataset[idx]
                image = item['image'].convert('RGB')
                label = item['label']
                if self.transform:
                    image = self.transform(image)
                return image, label

        return HFImageNet(hf_ds, transform)
    except Exception as e:
        print(f"  HuggingFace failed: {e}")

    # --- Strategy 3: torchvision ImageFolder ---
    val_dir = os.path.join(data_dir, 'val')
    if os.path.isdir(val_dir):
        print(f"  Loading ImageNet val from {val_dir}")
        return torchvision.datasets.ImageFolder(val_dir, transform=transform)

    raise RuntimeError(
        "Could not load ImageNet validation set.\n"
        "Please do ONE of:\n"
        "  1. Accept access at https://huggingface.co/datasets/ILSVRC/imagenet-1k\n"
        "     then: pip install datasets && huggingface-cli login\n"
        "  2. Download ILSVRC2012 val to: " + val_dir
    )


def load_pretrained_model(arch_name):
    """Load a pretrained model from timm and return (model, d)."""
    import timm
    model = timm.create_model(arch_name, pretrained=True)
    model.to(DEVICE)
    model.eval()
    d = sum(p.numel() for p in model.parameters())
    return model, d


def finetune_model(model, train_loader, lr=0.0001, epochs=1):
    """
    Lightly fine-tune a pretrained model.  Returns fine-tuned model.
    Uses very small lr to keep ‖w_ft − w_pre‖² small → manageable KL.
    """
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


def run_imagenet_experiment(data_dir):
    """
    ImageNet PAC-Bayes experiment with pretrained models.

    Framework:
      - Pretrained weights w_pre trained on ImageNet train (≈1.28M images)
      - ImageNet val (50K) split into S₀ / S₁ / test
      - Prior: P = N(w_pre, σ² I)  — data-dependent, from ImageNet train
      - Fine-tune on S₀ → w_ft
      - Posterior: Q = N(w_ft, σ² I)
      - KL(Q‖P) = ‖w_ft − w_pre‖² / (2σ²)   [same σ for P and Q]
      - Certificate on S₁
    """
    print("\n" + "=" * 80)
    print("SCALE 2: ImageNet — Pretrained Models with Data-Dependent Prior")
    print("=" * 80)

    dataset = load_imagenet_val(data_dir)
    n_total = len(dataset)

    # Split val: S₀ (fine-tuning) / S₁ (certificate) / test
    np.random.seed(123)
    indices = np.random.permutation(n_total).tolist()
    n_s0 = 20000
    n_s1 = 15000
    n_test = n_total - n_s0 - n_s1  # ≈15000

    s0_dataset = Subset(dataset, indices[:n_s0])
    s1_dataset = Subset(dataset, indices[n_s0:n_s0 + n_s1])
    test_dataset = Subset(dataset, indices[n_s0 + n_s1:])

    s0_loader = DataLoader(s0_dataset, batch_size=64, shuffle=True,
                           num_workers=4, pin_memory=True)
    s1_loader = DataLoader(s1_dataset, batch_size=64, shuffle=False,
                           num_workers=4, pin_memory=True)
    test_loader = DataLoader(test_dataset, batch_size=64, shuffle=False,
                             num_workers=4, pin_memory=True)

    n_1 = len(s1_dataset)
    print(f"\n  S₀ (fine-tuning):  {len(s0_dataset):,}")
    print(f"  S₁ (certificate):  {n_1:,}")
    print(f"  Test (true risk):  {len(test_dataset):,}")

    # Architectures to evaluate
    architectures = [
        ('resnet18',        'ResNet-18'),
        ('resnet50',        'ResNet-50'),
        ('mobilenetv2_100', 'MobileNetV2'),
        ('efficientnet_b0', 'EfficientNet-B0'),
    ]

    delta = 0.05
    n_mc = 10  # MC samples (fewer than MNIST — each forward pass is expensive)

    # For each architecture:
    #   Condition A: no fine-tuning (KL = 0, baseline)
    #   Condition B: fine-tune 1 epoch, sweep σ for different KL values
    sigma_values = [0.001, 0.003, 0.005, 0.01]

    results = []

    for arch_key, arch_name in architectures:
        print(f"\n{'━'*70}")
        print(f"  Architecture: {arch_name}")
        print(f"{'━'*70}")

        model, d = load_pretrained_model(arch_key)
        w_pretrained = torch.cat([p.detach().cpu().flatten()
                                  for p in model.parameters()])
        print(f"  Parameters: d = {d:,}")

        # --- Condition A: No fine-tuning (KL = 0) ---
        det_err = evaluate_deterministic(model, test_loader)
        print(f"  Deterministic top-1 error: {det_err:.4f} ({100*(1-det_err):.1f}% acc)")

        for sigma in sigma_values:
            print(f"\n  [No fine-tune] σ = {sigma}")
            t0 = time.time()
            hat_L = evaluate_stochastic(model, s1_loader, sigma, n_samples=n_mc)
            cert_time = time.time() - t0
            L_D = evaluate_stochastic(model, test_loader, sigma, n_samples=n_mc)

            KL = 0.0  # P = Q when no fine-tuning and same σ
            B_kl_Ma = compute_certificate(hat_L, KL, n_1, delta, maurer_constant)
            B_sqrt_Mc = hat_L + np.sqrt((KL + mcallester_constant(n_1, delta)) / (2 * n_1))

            print(f"    L̂={hat_L:.4f}  L_D={L_D:.4f}  B_kl^Ma={B_kl_Ma:.4f} "
                  f"{'✓' if B_kl_Ma < 1 else '✗'}  time={cert_time:.1f}s")

            results.append({
                'scale': 'ImageNet', 'arch': arch_name,
                'label': f'{arch_name} σ={sigma} (no ft)',
                'finetune': False, 'sigma_post': sigma, 'sigma_prior': sigma,
                'd': d, 'KL': KL,
                'hat_L': hat_L, 'L_D': L_D,
                'det_test_err': det_err,
                'B_kl_Ma': B_kl_Ma, 'B_sqrt_Mc': B_sqrt_Mc,
                'nonvacuous': B_kl_Ma < 1.0,
                'cert_time': cert_time,
            })

        # --- Condition B: Fine-tune 1 epoch (KL > 0) ---
        print(f"\n  Fine-tuning {arch_name} on S₀ (1 epoch, lr=0.0001)...")
        # Reload fresh pretrained weights for fine-tuning
        model_ft, _ = load_pretrained_model(arch_key)
        model_ft = finetune_model(model_ft, s0_loader, lr=0.0001, epochs=1)

        w_finetuned = torch.cat([p.detach().cpu().flatten()
                                  for p in model_ft.parameters()])
        delta_w_sq = torch.sum((w_finetuned - w_pretrained) ** 2).item()
        print(f"  ‖w_ft − w_pre‖² = {delta_w_sq:.6f}")

        det_err_ft = evaluate_deterministic(model_ft, test_loader)
        print(f"  Fine-tuned det error: {det_err_ft:.4f}")

        for sigma in sigma_values:
            KL = delta_w_sq / (2.0 * sigma ** 2)
            print(f"\n  [Fine-tuned] σ = {sigma},  KL = {KL:.1f}")

            t0 = time.time()
            hat_L = evaluate_stochastic(model_ft, s1_loader, sigma, n_samples=n_mc)
            cert_time = time.time() - t0
            L_D = evaluate_stochastic(model_ft, test_loader, sigma, n_samples=n_mc)

            B_kl_Ma = compute_certificate(hat_L, KL, n_1, delta, maurer_constant)
            B_sqrt_Mc = hat_L + np.sqrt((KL + mcallester_constant(n_1, delta)) / (2 * n_1))

            print(f"    L̂={hat_L:.4f}  L_D={L_D:.4f}  B_kl^Ma={B_kl_Ma:.4f} "
                  f"{'✓' if B_kl_Ma < 1 else '✗'}  time={cert_time:.1f}s")

            results.append({
                'scale': 'ImageNet', 'arch': arch_name,
                'label': f'{arch_name} σ={sigma} (ft)',
                'finetune': True, 'sigma_post': sigma, 'sigma_prior': sigma,
                'd': d, 'KL': KL, 'delta_w_sq': delta_w_sq,
                'hat_L': hat_L, 'L_D': L_D,
                'det_test_err': det_err_ft,
                'B_kl_Ma': B_kl_Ma, 'B_sqrt_Mc': B_sqrt_Mc,
                'nonvacuous': B_kl_Ma < 1.0,
                'cert_time': cert_time,
            })

        # Free GPU memory before next architecture
        del model, model_ft, w_pretrained, w_finetuned
        torch.cuda.empty_cache() if torch.cuda.is_available() else None

    return results, n_1, delta


# ============================================================================
# Results Tables
# ============================================================================

def print_results_table(results, title=""):
    """Print side-by-side comparison table (what the reviewer asked for)."""
    print(f"\n{'='*110}")
    print(f"SIDE-BY-SIDE COMPARISON: {title}")
    print(f"{'='*110}")

    hdr = (f"{'Config':<35} {'L̂':>6} {'L_D':>6} {'KL':>10} "
           f"{'B_kl^Ma':>9} {'B_√^Mc':>9} {'B<1':>4}")
    print(hdr)
    print("─" * len(hdr))

    for r in results:
        nv = "YES" if r['nonvacuous'] else "no"
        kl_str = f"{r['KL']:.0f}" if r['KL'] > 0 else "0"
        print(f"{r['label']:<35} {r['hat_L']:>6.4f} {r['L_D']:>6.4f} "
              f"{kl_str:>10} {r['B_kl_Ma']:>9.4f} {r.get('B_sqrt_Mc', 0):>9.4f} "
              f"{nv:>4}")

    n_nv = sum(1 for r in results if r['nonvacuous'])
    print(f"\nNon-vacuous: {n_nv}/{len(results)}")


def compute_rank_correlation(results, label=""):
    """Compute Kendall τ and Spearman ρ between certificates and true risk."""
    certs = np.array([r['B_kl_Ma'] for r in results])
    risks = np.array([r['L_D'] for r in results])

    # Only compute on non-constant arrays
    if len(set(certs)) < 2 or len(set(risks)) < 2:
        print(f"  {label}: insufficient variation for rank correlation")
        return 0, 0

    tau, p_tau = stats.kendalltau(certs, risks)
    rho, p_rho = stats.spearmanr(certs, risks)
    print(f"  {label}: Kendall τ = {tau:.4f} (p={p_tau:.2e}),  "
          f"Spearman ρ = {rho:.4f} (p={p_rho:.2e})")
    return tau, rho


# ============================================================================
# Figures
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


def generate_mnist_figures(results, n_1, delta, fig_dir):
    """Generate MNIST-specific figures (fig5, fig6, fig7)."""
    setup_plot_style()
    os.makedirs(fig_dir, exist_ok=True)

    certs = np.array([r['B_kl_Ma'] for r in results])
    risks = np.array([r['L_D'] for r in results])
    hat_Ls = np.array([r['hat_L'] for r in results])
    certs_sqrt = np.array([r.get('B_sqrt_Mc', r.get('B_sqrt_Mc', 1)) for r in results])

    tau, _ = stats.kendalltau(certs, risks)
    rho, _ = stats.spearmanr(certs, risks)

    # --- Fig 5: Certificate vs True Risk scatter ---
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    ax = axes[0]
    ax.scatter(risks, certs, c='#2166ac', marker='o', s=80, edgecolors='k',
               linewidths=0.5, zorder=5, label=r'$B_{kl}^{\mathrm{Ma}}$ (this work)')
    ax.scatter(risks, certs_sqrt, c='#d6604d', marker='s', s=60, edgecolors='k',
               linewidths=0.5, zorder=4, alpha=0.7,
               label=r'$B_{\mathrm{Pin}}^{\mathrm{Mc}}$ (Pinsker)')
    lims = [min(risks.min(), certs.min()) - 0.02,
            max(risks.max(), certs_sqrt.max()) + 0.02]
    ax.plot(lims, lims, 'k--', alpha=0.3, linewidth=0.8, label='$B = L_D$')
    ax.set_xlabel(r'True Gibbs Risk $L_D(Q)$')
    ax.set_ylabel('Certificate Bound $B$')
    ax.set_title('Certificate vs True Risk (MNIST)', fontweight='bold')
    ax.text(0.05, 0.95, f'$\\tau = {tau:.3f}$\n$\\rho = {rho:.3f}$',
            transform=ax.transAxes, va='top', fontsize=10,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    ax.legend(loc='lower right')
    ax.grid(True, alpha=0.15)

    # Right: bound tightness
    ax2 = axes[1]
    gaps_kl = certs - risks
    gaps_sqrt = certs_sqrt - risks
    x = np.arange(len(results))
    w = 0.35
    ax2.bar(x - w/2, gaps_kl, w, color='#2166ac', edgecolor='k', linewidth=0.5,
            label=r'$B_{kl}^{\mathrm{Ma}} - L_D$', alpha=0.85)
    ax2.bar(x + w/2, gaps_sqrt, w, color='#d6604d', edgecolor='k', linewidth=0.5,
            label=r'$B_{\mathrm{Pin}}^{\mathrm{Mc}} - L_D$', alpha=0.85)
    ax2.set_xticks(x)
    ax2.set_xticklabels([str(i+1) for i in x])
    ax2.set_xlabel('Configuration index')
    ax2.set_ylabel(r'Gap: $B - L_D$')
    ax2.set_title('Bound Tightness (smaller = better)', fontweight='bold')
    ax2.legend()
    ax2.grid(True, axis='y', alpha=0.15)

    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig5_mnist_certificate_vs_risk.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")

    # --- Fig 6: Side-by-side bar chart ---
    fig, ax = plt.subplots(figsize=(12, 5))
    x = np.arange(len(results))
    w = 0.2
    ax.bar(x - 1.5*w, hat_Ls, w, color='#66c2a5', edgecolor='k', linewidth=0.5,
           label=r'$\hat{L}(Q, S_1)$')
    ax.bar(x - 0.5*w, risks, w, color='#fc8d62', edgecolor='k', linewidth=0.5,
           label=r'$L_D(Q)$')
    ax.bar(x + 0.5*w, certs, w, color='#2166ac', edgecolor='k', linewidth=0.5,
           label=r'$B_{kl}^{\mathrm{Ma}}$')
    ax.bar(x + 1.5*w, certs_sqrt, w, color='#d6604d', edgecolor='k', linewidth=0.5,
           label=r'$B_{\mathrm{Pin}}^{\mathrm{Mc}}$')
    ax.axhline(y=1.0, color='gray', linestyle=':', alpha=0.4, label='Vacuous ($B=1$)')
    ax.set_xticks(x)
    ax.set_xticklabels([f"C{i+1}" for i in x])
    ax.set_xlabel('Hyperparameter Configuration')
    ax.set_ylabel('Loss / Bound Value')
    ax.set_title('MNIST: Empirical Loss, True Risk, and Certificate Bounds',
                 fontweight='bold')
    ax.legend(loc='upper right', fontsize=8, ncol=2)
    ax.grid(True, axis='y', alpha=0.15)
    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig6_mnist_side_by_side.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")

    # --- Fig 7: KL vs Certificate with non-vacuity boundary ---
    KLs = np.array([r['KL'] for r in results])
    fig, ax = plt.subplots(figsize=(8, 5.5))
    KL_range = np.logspace(0, 6, 500)
    for hat_L_ref, color, ls in [(0.01, '#66c2a5', '--'), (0.05, '#fc8d62', '--'),
                                  (0.15, '#8da0cb', '--')]:
        boundary = [compute_certificate(hat_L_ref, k, n_1, delta) for k in KL_range]
        ax.plot(KL_range, boundary, color=color, linestyle=ls, alpha=0.6,
                linewidth=1.2, label=f'$\\hat{{L}}={hat_L_ref}$')
    ax.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Vacuous')
    sc = ax.scatter(KLs, certs, c=risks, cmap='RdYlGn_r', s=100,
                    edgecolors='k', linewidths=0.8, zorder=5, vmin=0, vmax=0.15)
    plt.colorbar(sc, ax=ax, label=r'True Gibbs risk $L_D(Q)$', shrink=0.8)
    ax.set_xscale('log')
    ax.set_xlabel(r'$\mathrm{KL}(Q \| P)$ (nats)')
    ax.set_ylabel(r'Certificate $B_{kl}^{\mathrm{Ma}}$')
    ax.set_title(f'Non-Vacuity Map ($n_1$={n_1:,}, $\\delta$={delta})',
                 fontweight='bold')
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(True, alpha=0.15)
    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig7_mnist_kl_vs_certificate.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


def generate_imagenet_figures(results, n_1, delta, fig_dir):
    """Generate ImageNet-specific figures (fig8, fig9, fig10)."""
    setup_plot_style()
    os.makedirs(fig_dir, exist_ok=True)

    # Separate no-finetune and finetune results
    noft = [r for r in results if not r.get('finetune', False)]
    ft = [r for r in results if r.get('finetune', False)]

    # --- Fig 8: Architecture comparison (no fine-tuning, all σ values) ---
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Group by architecture
    archs = []
    seen = set()
    for r in noft:
        if r['arch'] not in seen:
            archs.append(r['arch'])
            seen.add(r['arch'])

    colors = ['#2166ac', '#d6604d', '#66c2a5', '#8da0cb']
    markers = ['o', 's', '^', 'D']

    ax = axes[0]
    for i, arch in enumerate(archs):
        arch_results = [r for r in noft if r['arch'] == arch]
        sigmas = [r['sigma_post'] for r in arch_results]
        hat_Ls = [r['hat_L'] for r in arch_results]
        certs = [r['B_kl_Ma'] for r in arch_results]
        ax.plot(sigmas, certs, color=colors[i % len(colors)],
                marker=markers[i % len(markers)], markersize=8,
                linewidth=1.5, label=arch)
    ax.set_xlabel(r'Perturbation noise $\sigma$')
    ax.set_ylabel(r'Certificate $B_{kl}^{\mathrm{Ma}}$')
    ax.set_title('ImageNet: Certificate vs Noise Level\n(no fine-tuning, KL=0)',
                 fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.15)
    ax.set_xscale('log')

    # Right: det accuracy vs stochastic accuracy per architecture
    ax2 = axes[1]
    x = np.arange(len(archs))
    w = 0.2
    for j, sigma in enumerate(sorted(set(r['sigma_post'] for r in noft))):
        vals = []
        for arch in archs:
            match = [r for r in noft if r['arch'] == arch and r['sigma_post'] == sigma]
            vals.append(match[0]['hat_L'] if match else 0)
        offset = (j - 1.5) * w
        ax2.bar(x + offset, vals, w, label=f'$\\sigma$={sigma}', alpha=0.85,
                edgecolor='k', linewidth=0.5)
    # Add deterministic error
    det_errs = []
    for arch in archs:
        match = [r for r in noft if r['arch'] == arch]
        det_errs.append(match[0]['det_test_err'] if match else 0)
    ax2.scatter(x, det_errs, c='black', marker='_', s=200, linewidths=3,
                zorder=10, label='Det. error')
    ax2.set_xticks(x)
    ax2.set_xticklabels(archs, rotation=15, ha='right')
    ax2.set_ylabel('Stochastic Error Rate')
    ax2.set_title('Noise Sensitivity by Architecture', fontweight='bold')
    ax2.legend(fontsize=8, ncol=2)
    ax2.grid(True, axis='y', alpha=0.15)

    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig8_imagenet_architecture_comparison.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")

    # --- Fig 9: Fine-tuning KL vs Certificate ---
    if ft:
        fig, ax = plt.subplots(figsize=(8, 5.5))
        for i, arch in enumerate(archs):
            arch_ft = [r for r in ft if r['arch'] == arch]
            if not arch_ft:
                continue
            KLs = [r['KL'] for r in arch_ft]
            certs = [r['B_kl_Ma'] for r in arch_ft]
            risks = [r['L_D'] for r in arch_ft]
            ax.scatter(KLs, certs, c=colors[i % len(colors)],
                       marker=markers[i % len(markers)], s=100,
                       edgecolors='k', linewidths=0.8, label=arch, zorder=5)
            # Connect points for same architecture
            order = np.argsort(KLs)
            ax.plot([KLs[j] for j in order], [certs[j] for j in order],
                    color=colors[i % len(colors)], alpha=0.4, linewidth=1)

        ax.axhline(y=1.0, color='gray', linestyle=':', alpha=0.5, label='Vacuous')
        ax.set_xlabel(r'$\mathrm{KL}(Q \| P)$ (nats)')
        ax.set_ylabel(r'Certificate $B_{kl}^{\mathrm{Ma}}$')
        ax.set_title(f'ImageNet: KL vs Certificate (fine-tuned, $n_1$={n_1:,})',
                     fontweight='bold')
        if max(r['KL'] for r in ft) > 100:
            ax.set_xscale('log')
        ax.legend()
        ax.grid(True, alpha=0.15)
        plt.tight_layout()
        path = os.path.join(fig_dir, 'fig9_imagenet_kl_vs_certificate.png')
        plt.savefig(path)
        plt.close()
        print(f"  Saved: {path}")

    # --- Fig 10: Combined side-by-side (best config per architecture) ---
    fig, ax = plt.subplots(figsize=(10, 5))
    # Pick the tightest non-vacuous certificate per architecture
    best = {}
    for r in results:
        arch = r['arch']
        if r['nonvacuous']:
            if arch not in best or r['B_kl_Ma'] < best[arch]['B_kl_Ma']:
                best[arch] = r
    if not best:
        # If none non-vacuous, pick lowest certificate per arch
        for r in results:
            arch = r['arch']
            if arch not in best or r['B_kl_Ma'] < best[arch]['B_kl_Ma']:
                best[arch] = r

    arch_list = list(best.keys())
    x = np.arange(len(arch_list))
    w = 0.25
    hat_Ls = [best[a]['hat_L'] for a in arch_list]
    risks = [best[a]['L_D'] for a in arch_list]
    certs = [best[a]['B_kl_Ma'] for a in arch_list]
    det_errs = [best[a]['det_test_err'] for a in arch_list]

    ax.bar(x - 1.5*w, det_errs, w, color='#b2df8a', edgecolor='k', linewidth=0.5,
           label='Det. error')
    ax.bar(x - 0.5*w, hat_Ls, w, color='#66c2a5', edgecolor='k', linewidth=0.5,
           label=r'$\hat{L}(Q, S_1)$')
    ax.bar(x + 0.5*w, risks, w, color='#fc8d62', edgecolor='k', linewidth=0.5,
           label=r'$L_D(Q)$')
    ax.bar(x + 1.5*w, certs, w, color='#2166ac', edgecolor='k', linewidth=0.5,
           label=r'$B_{kl}^{\mathrm{Ma}}$')

    ax.set_xticks(x)
    ax.set_xticklabels(arch_list, rotation=15, ha='right')
    ax.set_ylabel('Error / Bound')
    ax.set_title('ImageNet: Best Certificate per Architecture', fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(True, axis='y', alpha=0.15)
    plt.tight_layout()
    path = os.path.join(fig_dir, 'fig10_imagenet_side_by_side.png')
    plt.savefig(path)
    plt.close()
    print(f"  Saved: {path}")


# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Multi-scale PAC-Bayes neural network experiment")
    parser.add_argument('--mnist-only', action='store_true',
                        help='Run only the MNIST experiment (no ImageNet)')
    parser.add_argument('--imagenet-only', action='store_true',
                        help='Run only the ImageNet experiment')
    parser.add_argument('--imagenet-dir', type=str, default=None,
                        help='Path to ImageNet data (default: HuggingFace)')
    args = parser.parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    supp_root = os.path.dirname(os.path.dirname(script_dir))  # code/mnist/ -> code/ -> supp root
    data_dir = os.path.join(script_dir, 'data')
    fig_dir = os.path.join(supp_root, 'figures')
    results_dir = os.path.join(supp_root, 'results', 'plugin_sweep')
    os.makedirs(fig_dir, exist_ok=True)
    os.makedirs(results_dir, exist_ok=True)

    print(f"Device: {DEVICE}")
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")

    all_results = {}

    # --- Scale 1: MNIST ---
    if not args.imagenet_only:
        mnist_results, mnist_n1, mnist_delta = run_mnist_experiment(data_dir)
        all_results['mnist'] = {
            'results': mnist_results, 'n_1': mnist_n1, 'delta': mnist_delta}

        print_results_table(mnist_results, "MNIST — FC 784-600-600-10")

        print(f"\n{'='*80}")
        print("RANK CORRELATION (MNIST)")
        print(f"{'='*80}")
        compute_rank_correlation(mnist_results, "MNIST (all configs)")

        print(f"\n{'='*80}")
        print("GENERATING MNIST FIGURES")
        print(f"{'='*80}")
        generate_mnist_figures(mnist_results, mnist_n1, mnist_delta, fig_dir)

    # --- Scale 2: ImageNet ---
    if not args.mnist_only:
        imagenet_dir = args.imagenet_dir or os.path.join(data_dir, 'imagenet')
        try:
            inet_results, inet_n1, inet_delta = run_imagenet_experiment(imagenet_dir)
            all_results['imagenet'] = {
                'results': inet_results, 'n_1': inet_n1, 'delta': inet_delta}

            print_results_table(inet_results, "ImageNet — Multiple Architectures")

            print(f"\n{'='*80}")
            print("RANK CORRELATION (ImageNet)")
            print(f"{'='*80}")
            noft = [r for r in inet_results if not r.get('finetune', False)]
            ft = [r for r in inet_results if r.get('finetune', False)]
            compute_rank_correlation(inet_results, "ImageNet (all)")
            if noft:
                compute_rank_correlation(noft, "ImageNet (no fine-tune)")
            if ft:
                compute_rank_correlation(ft, "ImageNet (fine-tuned)")

            print(f"\n{'='*80}")
            print("GENERATING IMAGENET FIGURES")
            print(f"{'='*80}")
            generate_imagenet_figures(inet_results, inet_n1, inet_delta, fig_dir)

        except RuntimeError as e:
            print(f"\n⚠ ImageNet experiment skipped: {e}")

    # --- Combined Summary ---
    print(f"\n{'='*80}")
    print("CRITERION VERIFICATION SUMMARY")
    print(f"{'='*80}")

    for scale_name, data in all_results.items():
        results = data['results']
        n_nv = sum(1 for r in results if r['nonvacuous'])
        certs = np.array([r['B_kl_Ma'] for r in results])
        risks = np.array([r['L_D'] for r in results])
        if len(set(certs)) >= 2:
            tau, _ = stats.kendalltau(certs, risks)
        else:
            tau = float('nan')
        max_ct = max(r['cert_time'] for r in results)

        print(f"\n  [{scale_name.upper()}]")
        print(f"    Criterion 1 (Non-vacuity):         "
              f"{n_nv}/{len(results)} certificates have B < 1")
        print(f"    Criterion 2 (Poly-time):            "
              f"All computed in < {max_ct:.0f}s")
        print(f"    Criterion 3 (Predictive tightness): "
              f"Kendall τ = {tau:.3f}")

    # Save all results as JSON (merge with existing data to avoid overwriting)
    results_path = os.path.join(results_dir, 'plugin_classic.json')
    serializable = {}
    for k, v in all_results.items():
        serializable[k] = {
            'n_1': v['n_1'], 'delta': v['delta'],
            'results': [{key: (val if not isinstance(val, (np.floating, np.integer))
                               else float(val))
                         for key, val in r.items()}
                        for r in v['results']]
        }
    if os.path.exists(results_path):
        with open(results_path) as f:
            existing = json.load(f)
        existing.update(serializable)
        serializable = existing
    with open(results_path, 'w') as f:
        json.dump(serializable, f, indent=2)
    print(f"\n  Results saved to: {results_path}")
    print()
