"""Permutations used by the exact input-permutation null."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from rosetta_perm_exact import make_permutation  # noqa: E402


def test_permutation_modes():
    rng = np.random.default_rng(0)
    tok = rng.integers(0, 50, size=2000)
    tok[0] = 999  # a token ID that occurs once
    assert np.array_equal(make_permutation(tok, -1, "global"), np.arange(len(tok)))
    g = make_permutation(tok, 1, "global")
    assert sorted(g.tolist()) == list(range(len(tok))) and np.mean(g == np.arange(len(tok))) < 0.01
    w = make_permutation(tok, 1, "within_token")
    assert sorted(w.tolist()) == list(range(len(tok)))
    assert np.array_equal(tok[w], tok)          # token identity preserved at every position
    assert w[0] == 0                            # singleton stays in place
    assert np.mean(w == np.arange(len(tok))) < 0.1
    assert np.array_equal(w, make_permutation(tok, 1, "within_token"))
