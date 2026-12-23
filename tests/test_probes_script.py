"""Tests of scripts/p0b_probes.py and scripts/p0b_probes_analyze.py helpers (PLAN 2l; Carbon R2l item 6)."""
import sys
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import p0b_probes as pp  # noqa: E402
import p0b_probes_analyze as pa  # noqa: E402
from emergence import readout as ro  # noqa: E402


def test_boot_auc_matches_weighted_auc():
    rng = np.random.default_rng(0)
    n, n_docs = 600, 37
    score = np.round(rng.normal(size=n), 1)                  # ties
    y = rng.random(n) < 0.4
    doc = rng.integers(0, n_docs, n)
    w = rng.exponential(size=(5, n_docs))
    point, reps = pp.boot_auc(torch.as_tensor(score), torch.as_tensor(y), torch.as_tensor(doc), n_docs,
                              torch.as_tensor(w))
    assert abs(point - ro.weighted_auc(score, y, np.ones((1, n)))[0]) < 1e-12
    ref = ro.weighted_auc(score, y, w[:, doc])
    assert np.allclose(reps.numpy(), ref, rtol=0, atol=1e-12)


def fake_tab(vocab=20):
    z = np.zeros(vocab, dtype=bool)
    tab = dict(digit=z.copy(), has_alpha=~z, upper=z.copy(), space=z.copy(), n_open=np.zeros(vocab, int),
               n_close=np.zeros(vocab, int), n_quote=np.zeros(vocab, int), sent_end=z.copy(), newline=z.copy(),
               det=z.copy(), control=z.copy())
    tab["n_open"][1], tab["n_close"][2], tab["n_quote"][3] = 1, 1, 1
    return tab


def test_task_labels_near_repeat_and_context():
    rng = np.random.default_rng(1)
    tokens = rng.integers(4, 20, size=(3, pp.LENGTH))
    tokens[0, 5], tokens[0, 9] = 1, 2                        # "(" at 5, ")" at 9
    lab = pp.task_labels(tokens, fake_tab())
    assert (lab["near_repeat"][:, :33] == -1).all()          # k <= 32: no far repeats possible
    rep = lab["repeat"][:, 33:] == 1
    assert ((lab["near_repeat"][:, 33:] >= 0) == rep).all()   # defined exactly on repeated tokens beyond k = 32
    assert (lab["near_repeat"][:, 33:] == 0).any()            # far repeats exist with this vocabulary
    assert lab["paren"][0, 5] == 1 and lab["paren"][0, 8] == 1 and lab["paren"][0, 9] == 0
    assert (lab["repeat"][:, 0] == -1).all()
    # repeat: the token occurred earlier in the document (positions 1..510)
    for d in range(3):
        for k in (1, 50, 300, 510):
            assert lab["repeat"][d, k] == int(tokens[d, k] in tokens[d, :k])


def test_classify_requires_e_prime_for_clone():
    pos, zero = dict(ci=[0.01, 0.02]), dict(ci=[-0.01, 0.01])
    c = {k: pos for k in pa.CONTRASTS}
    assert pa.classify(c) == "clone"
    c[("A", "E_prime")] = zero
    assert pa.classify(c) == "other"
    c = {k: pos for k in pa.CONTRASTS}
    c[("A", "E")] = zero
    assert pa.classify(c) == "capacity"


def test_logistic_probe_float64_and_strong_penalty():
    g = torch.Generator().manual_seed(0)
    xc, xe = torch.randn(400, 300, generator=g), torch.randn(200, 300, generator=g)   # p comparable to n
    yc = (xc[:, 0] + torch.randn(400, generator=g)) > 0
    res = ro.logistic_probe(xc, yc, torch.arange(400) % 2, xe)
    assert res["scores"].dtype == torch.float64 and len(res["cv"]) == len(ro.LAMBDAS)
    assert res["lam"] >= 1e-2                                 # noisy high-dimensional case wants a strong penalty
