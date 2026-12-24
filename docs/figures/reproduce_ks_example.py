"""Recreate the independent NumPy example in Figure 3 after running Notebook 01.

Run python docs/figures/reproduce_ks_example.py from the repository root.
Only the KS table is saved. The frozen reference and PyTorch outputs stay intact.
Seed 42 fixes NumPy's random stream. Floating-point libraries, package versions
and changes in PCA inputs may affect the scores. Notebook 03 uses PyTorch and
its own random stream, so its scores can differ.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import ks_2samp

ROOT = Path(__file__).resolve().parents[2]
COLUMNS = [f"pc_{i}" for i in range(11)]


def generate(failures, count):
    """Train a two-hidden-layer noise predictor and sample PCA failure vectors."""
    rng = np.random.default_rng(42)
    centre = failures.mean(axis=0, keepdims=True)
    scale = failures.std(axis=0, keepdims=True) + 1e-6
    data = (failures - centre) / scale
    dimensions = data.shape[1]

    beta = np.linspace(1e-4, 0.02, 50, dtype=np.float32)
    alpha = 1 - beta
    cumulative = alpha.cumprod()
    previous = np.r_[np.float32(1), cumulative[:-1]]

    def layer(inputs, outputs):
        bound = 1 / np.sqrt(inputs)
        weights = rng.uniform(-bound, bound, (inputs, outputs)).astype(np.float32)
        bias = rng.uniform(-bound, bound, outputs).astype(np.float32)
        return weights, bias

    embedding = rng.standard_normal((len(beta), 32), dtype=np.float32)
    w1, b1 = layer(dimensions + 32, 128)
    w2, b2 = layer(128, 128)
    w3, b3 = layer(128, dimensions)
    params = [embedding, w1, b1, w2, b2, w3, b3]
    first = [np.zeros_like(p) for p in params]
    second = [np.zeros_like(p) for p in params]

    def predict(noisy, times):
        inputs = np.concatenate([noisy, embedding[times]], axis=1)
        z1 = inputs @ w1 + b1
        s1 = expit(z1)
        h1 = z1 * s1
        z2 = h1 @ w2 + b2
        s2 = expit(z2)
        h2 = z2 * s2
        return h2 @ w3 + b3, (inputs, h1, s1, h2, s2)

    def gradients(error, state, times):
        # Backpropagate mean squared error through both SiLU activations.
        inputs, h1, s1, h2, s2 = state
        grad = error * (2 / error.size)
        dz2 = (grad @ w3.T) * (s2 + h2 * (1 - s2))
        dz1 = (dz2 @ w2.T) * (s1 + h1 * (1 - s1))
        de = np.zeros_like(embedding)
        np.add.at(de, times, dz1 @ w1[dimensions:, :].T)
        return [de, inputs.T @ dz1, dz1.sum(0), h1.T @ dz2, dz2.sum(0),
                h2.T @ grad, grad.sum(0)]

    # Match the workshop's 500 epochs, full batches only, and Adam step size.
    step = 0
    batch = 256
    for _ in range(500):
        order = rng.permutation(len(data))
        for start in range(0, len(data) - batch + 1, batch):
            step += 1
            clean = data[order[start:start + batch]]
            times = rng.integers(len(beta), size=batch)
            noise = rng.standard_normal(clean.shape, dtype=np.float32)
            power = cumulative[times, None]
            noisy = np.sqrt(power) * clean + np.sqrt(1 - power) * noise
            estimate, state = predict(noisy, times)
            grads = gradients(estimate - noise, state, times)
            for p, m, v, g in zip(params, first, second, grads):
                m *= 0.9
                m += 0.1 * g
                v *= 0.999
                v += 0.001 * g**2
                p -= (0.001 / (1 - 0.9**step)) * m / (np.sqrt(v / (1 - 0.999**step)) + 1e-8)

    # Reverse the diffusion process without saving synthetic training data.
    samples = []
    for start in range(0, count, 2048):
        n = min(2048, count - start)
        x = rng.standard_normal((n, dimensions), dtype=np.float32)
        for i in reversed(range(len(beta))):
            noise, _ = predict(x, np.full(n, i))
            remaining = 1 - cumulative[i]
            clean = (x - np.sqrt(remaining) * noise) / np.sqrt(cumulative[i])
            a = np.sqrt(previous[i]) * beta[i] / remaining
            b = np.sqrt(alpha[i]) * (1 - previous[i]) / remaining
            x = a * clean + b * x
            if i:
                variance = beta[i] * (1 - previous[i]) / remaining
                x = x + np.sqrt(variance) * rng.standard_normal(x.shape, dtype=np.float32)
        samples.append(x)
    return np.vstack(samples) * scale + centre


def main():
    path = ROOT / "data/processed/pca_aps_mean_failure_train_set.csv"
    if not path.is_file():
        raise FileNotFoundError(f"Run Notebook 01 first to create {path}")
    frame = pd.read_csv(path)
    real = frame.loc[frame["class"] == 1, COLUMNS].to_numpy(dtype=np.float32)
    normal_count = int((frame["class"] == 0).sum())
    if (len(real), normal_count) != (1000, 59000) or not np.isfinite(real).all():
        raise ValueError("Expected the full APS training split with 1,000 finite failure vectors.")
    synthetic = generate(real, normal_count - len(real))
    if not np.isfinite(synthetic).all():
        raise ValueError("Training produced non-finite values. Check the PCA data.")
    results = pd.DataFrame({
        "component": COLUMNS,
        "ks_statistic": [ks_2samp(r, s).statistic for r, s in zip(real.T, synthetic.T)],
        "n_real": len(real),
        "n_synthetic": len(synthetic),
    })
    output = ROOT / "outputs/tables/ks_numpy_example.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(output, index=False)
    print(results.to_string(index=False))
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
