"""Cross-fitted token share against a direct numpy computation."""
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.token_stats import TokenConditionalSums, token_share  # noqa: E402


def _numpy_tau(ids, half, a, b, vocab, k=0.0):
    cov = np.mean((a - a.mean()) * (b - b.mean()))
    d = {}
    for name, x in (("a", a), ("b", b)):
        for h in (0, 1):
            sel = half == h
            mu = x[sel].mean()
            s = np.bincount(ids[sel], weights=x[sel], minlength=vocab)
            n = np.bincount(ids[sel], minlength=vocab)
            with np.errstate(invalid="ignore", divide="ignore"):
                d[name, h] = np.where(n + k > 0, (s + k * mu) / (n + k) - mu, 0.0)
    w = np.bincount(ids, minlength=vocab) / len(ids)
    return 0.5 * np.sum(w * (d["a", 0] * d["b", 1] + d["a", 1] * d["b", 0])) / cov


def test_token_share_matches_numpy_and_separates_token_from_context():
    rng = np.random.default_rng(0)
    vocab, n = 300, 60_000
    ids = rng.zipf(1.3, size=n) % vocab
    half = rng.integers(0, 2, size=n)
    f = rng.standard_normal(vocab)                    # a token-level feature shared by both models
    ctx = rng.standard_normal(n)                      # a context feature shared by both models
    a_tok = f[ids] + 0.3 * rng.standard_normal(n) + 5.0
    b_tok = 2 * f[ids] + 0.3 * rng.standard_normal(n)
    a_ctx = ctx + 0.3 * rng.standard_normal(n)
    b_ctx = ctx + 0.3 * rng.standard_normal(n)
    A = np.stack([a_tok, a_ctx], 1).astype(np.float32)
    B = np.stack([b_tok, b_ctx], 1).astype(np.float32)
    acc_a, acc_b = TokenConditionalSums(vocab, 2, "cpu"), TokenConditionalSums(vocab, 2, "cpu")
    t_ids, t_half = torch.from_numpy(ids.astype(np.int64)), torch.from_numpy(half.astype(np.int64))
    for chunk in np.array_split(np.arange(n), 7):
        acc_a.update(t_ids[chunk], t_half[chunk], torch.from_numpy(A[chunk]))
        acc_b.update(t_ids[chunk], t_half[chunk], torch.from_numpy(B[chunk]))
    cov = torch.tensor([np.mean((A[:, j] - A[:, j].mean()) * (B[:, j] - B[:, j].mean())) for j in range(2)],
                       dtype=torch.float64)
    tau = token_share(acc_a, acc_b, torch.tensor([0, 1]), torch.tensor([0, 1]), cov).numpy()
    ref = [_numpy_tau(ids, half, A[:, j].astype(np.float64), B[:, j].astype(np.float64), vocab) for j in range(2)]
    np.testing.assert_allclose(tau, ref, rtol=1e-4, atol=1e-6)
    assert tau[0] > 0.9          # shared token feature: covariance carried by token means
    tau_shrunk = token_share(acc_a, acc_b, torch.tensor([0]), torch.tensor([0]), cov[:1], k=20.0).numpy()
    assert tau_shrunk[0] < tau[0]  # shrinkage attenuates tau, which is why tau uses k = 0
    assert abs(tau[1]) < 0.1     # shared context feature: no token-level share after cross-fitting
