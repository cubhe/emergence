"""ProbePairing (permutation null and split-half selection) and dead-neuron handling."""
import sys
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from emergence.neuron_stats import ColumnTopTwo, mutual_best, row_top_two  # noqa: E402
from rosetta_match import ProbePairing, paired_batches, probe_batches  # noqa: E402


def _probe(n_seq: int = 203, seq_len: int = 64, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    lengths = rng.integers(1, seq_len + 1, size=n_seq).astype(np.int32)
    tokens = rng.integers(1, 50_000, size=(n_seq, seq_len)).astype(np.int32)
    tokens[np.arange(seq_len)[None, :] >= lengths[:, None]] = 0
    return {"tokens": tokens, "lengths": lengths}


def test_unpermuted_pairing_reproduces_probe_batches():
    probe = _probe()
    pairing = ProbePairing(probe["lengths"], 5_000, 8, None)
    old = list(probe_batches(probe, 5_000, 8, torch.device("cpu")))
    new = list(paired_batches(probe, pairing, torch.device("cpu")))
    assert len(old) == len(new)
    for (ids, mask), (ids_a, mask_a, ids_b, mask_b, sel_a, sel_b) in zip(old, new):
        assert torch.equal(ids, ids_a) and torch.equal(mask, mask_a)
        assert ids_b is ids_a and sel_a is None and sel_b is None


def test_permuted_pairing_is_a_derangement_with_matched_sizes():
    probe = _probe()
    pairing = ProbePairing(probe["lengths"], 10**9, 4, permute_seed=3, size_group=8)
    nb = len(pairing.starts)
    partner = pairing.partner
    assert sorted(partner.tolist()) == list(range(nb))
    assert np.all(partner != np.arange(nb))
    kept = 0
    for k in range(nb):
        sel_a, sel_b = pairing.selection(k)
        sel_a2, sel_b2 = pairing.selection(k)  # both passes must see the same pairing
        assert np.array_equal(sel_a, sel_a2) and np.array_equal(sel_b, sel_b2)
        n_a, n_b = pairing.n_valid(k), pairing.n_valid(int(partner[k]))
        assert len(sel_a) == len(sel_b) == min(n_a, n_b)
        assert len(np.unique(sel_a)) == len(sel_a) and sel_a.max() < n_a and sel_b.max() < n_b
        kept += len(sel_a)
    total = sum(pairing.n_valid(k) for k in range(nb))
    assert kept / total > 0.9  # size-grouped cycles keep most tokens


def test_doc_parity_selects_alternate_rows():
    probe = _probe()
    rows = np.flatnonzero(np.arange(len(probe["lengths"])) % 2 == 1)
    pairing = ProbePairing(probe["lengths"], 10**9, 8, None, seq_ids=rows)
    seen = np.concatenate([pairing.batch_rows(k) for k in range(len(pairing.starts))])
    assert np.array_equal(seen, rows)
    batches = list(paired_batches(probe, pairing, torch.device("cpu")))
    assert int(sum(m.sum() for _, m, *_ in batches)) == int(probe["lengths"][rows].sum())


def test_dead_neurons_get_no_partner_index():
    corr = torch.tensor([[0.2, 0.9, 0.1], [float("-inf")] * 3, [0.3, 0.1, 0.5]])
    corr[:, 2] = float("-inf")
    rows = row_top_two(corr)
    assert rows.best_idx.tolist() == [1, -1, 0]
    cols = ColumnTopTwo(3, "cpu")
    cols.update(corr, 0)
    res = cols.result()
    assert res.best_idx.tolist() == [2, 0, -1]
    pairs = mutual_best(rows, res)
    assert {tuple(p) for p in pairs.tolist()} == {(0, 1), (2, 0)}
