"""Unit tests for scripts/p0b_dd.py::read_docs on tiny synthetic NPZ probes."""
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parents[1]
for sub in ("src", "scripts"):
    sys.path.insert(0, str(REPO / sub))
from p0b_dd import read_docs  # noqa: E402

PM, GH, FW = "PubMed Abstracts", "Github", "FineWeb-Edu"
BASE = (np.arange(130) % 97 + 1).astype(np.uint16)  # shared body; column 0 holds the doc id


def row(first, tail=0):
    """130-token row with a prefix unique per `first`; `tail` edits columns 128-129 only."""
    r = BASE.copy()
    r[0] = first
    r[128:] += tail
    return r


def build():
    """Pile: exactly 1280 eligible docs per domain plus filtered rows; FineWeb: exactly 768."""
    rows, lens, sets = [], [], []
    for k in range(1280):
        rows += [row(2279 - k), row(4279 - k)]
        lens += [128 if k % 5 == 0 else 130, 130]  # length exactly 128 must be kept
        sets += [PM, GH]
        if k == 3:  # filtered: too short, same prefix with new suffix, cross-domain duplicate
            rows += [row(9000), row(2279, 7), row(2278, 9)]
            lens += [127, 130, 130]
            sets += [PM, PM, GH]
    pile = dict(tokens=np.stack(rows), lengths=np.array(lens), pile_set=np.array(sets),
                doc_index=np.arange(len(rows)) + 100)
    rows, lens = [], []
    for k in range(768):
        rows.append(row(6767 - k))
        lens.append(128 if k % 7 == 0 else 130)
        if k == 2:  # filtered: self duplicate, seen Pile cal/agg prefixes, too short
            rows += [row(6766, 5), row(2279, 3), row(3000, 4), row(9100)]
            lens += [130, 130, 130, 127]
    fine = dict(tokens=np.stack(rows), lengths=np.array(lens), doc_id=np.arange(len(rows)) + 7000)
    return pile, fine


def save(root, pile, fine):
    """Write both probes under root/data and return root."""
    (root / "data" / "fineweb_edu_neox").mkdir(parents=True)
    np.savez(root / "data" / "probe_pile_val_10M.npz", **pile)
    np.savez(root / "data" / "fineweb_edu_neox" / "probe_fineweb_edu_10M.npz", **fine)
    return root


def check(got, first):
    """Assert an N x 128 split with the expected first-token column and truncated body."""
    first = np.asarray(first)
    assert got.shape == (len(first), 128)
    np.testing.assert_array_equal(got[:, 0], first)
    np.testing.assert_array_equal(got[:, 1:], np.broadcast_to(BASE[1:128], (len(first), 127)))


def test_splits_order_filter_dedup(tmp_path):
    cal, confirm, agg, _meta = read_docs(save(tmp_path, *build()))
    assert len(cal) == len(confirm) == 2 and set(agg) == {PM, GH, FW}
    k = np.arange(1280)
    for i, (top, name) in enumerate(((2279, PM), (4279, GH))):
        check(cal[i], top - k[:384])
        check(confirm[i], top - k[384:896])
        check(agg[name], top - k[896:])
    check(agg[FW], 6767 - np.arange(768))
    # Hand-computed spot checks.
    assert cal[0][:3, 0].tolist() == [2279, 2278, 2277]
    assert confirm[1][0, 0] == 3895 and agg[PM][0, 0] == 1383 and agg[GH][-1, 0] == 3000
    assert agg[FW][:4, 0].tolist() == [6767, 6766, 6765, 6764]


@pytest.mark.parametrize("case", ["dup_index", "dup_fine", "few_pubmed", "few_github", "few_fineweb"])
def test_errors(tmp_path, case):
    pile, fine = build()
    if case == "dup_index":
        pile["doc_index"][2] = pile["doc_index"][0]  # two selected PubMed docs share an index
    elif case == "dup_fine":
        fine["doc_id"][1] = fine["doc_id"][0]
    elif case == "few_fineweb":
        fine["lengths"][-1] = 127  # leaves 767 eligible FineWeb docs
    else:
        name = PM if case == "few_pubmed" else GH
        pile["lengths"][np.flatnonzero(pile["pile_set"] == name)[-1]] = 127  # leaves 1279
    with pytest.raises(ValueError):
        read_docs(save(tmp_path, pile, fine))
