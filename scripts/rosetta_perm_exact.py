#!/usr/bin/env python
"""Exact input-permutation null for Rosetta matching on a small token budget (PLAN v2.3, item 1a(3)).

Model b's MLP activations on the first --num-tokens probe tokens are held on the GPU in bf16
(the dtype the model produces, so storing them loses nothing), their token rows are reordered by
one global random permutation, and the usual all-layers x all-layers Pearson correlation and
global mutual-best matching are run against model a in the original token order. This is the
null of Dravid et al. (arXiv:2606.03990, App. C.3): each neuron keeps its marginal distribution,
input alignment between the two models is destroyed. --perm-seed -1 runs the same code without
permutation, giving the real matching on the same tokens for comparison.
--perm-mode within_token permutes rows only among positions that hold the same token ID, so the
two models stay aligned on token identity while context is mismatched; positions whose token ID
occurs once stay in place (their share is reported as frac_tokens_fixed).

Memory at 100k tokens: b activations 100k x 98,304 x 2 B = 19.7 GB; one 6-layer A block of the
correlation matrix 24,576 x 98,304 x 4 B = 9.7 GB.
Outputs in --out: matches.npz and summary.json, as written by rosetta_match.py.
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emergence.neuron_stats import ColumnTopTwo, NeuronMoments, TopTwo, row_top_two, standardize  # noqa: E402
from rosetta_match import ProbePairing, capture, load_batch, load_model, save_results  # noqa: E402


def make_permutation(token_ids: np.ndarray, seed: int, mode: str) -> np.ndarray:
    """Row order for model b: identity (seed < 0), global shuffle, or shuffle within each token ID."""
    n = len(token_ids)
    if seed < 0:
        return np.arange(n)
    rng = np.random.default_rng(seed)
    if mode == "global":
        return rng.permutation(n)
    perm = np.arange(n)
    order = np.argsort(token_ids, kind="stable")
    bounds = np.flatnonzero(np.diff(token_ids[order])) + 1
    for group in np.split(order, bounds):
        if len(group) > 1:
            perm[group] = rng.permutation(group)
    return perm


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model-a", type=Path, required=True)
    ap.add_argument("--model-b", type=Path, required=True)
    ap.add_argument("--probe", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=100_000)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--a-block-layers", type=int, default=6)
    ap.add_argument("--min-corr", type=float, default=0.0)
    ap.add_argument("--perm-seed", type=int, required=True, help="-1: no permutation (real matching)")
    ap.add_argument("--perm-mode", choices=("global", "within_token"), default="global")
    args = ap.parse_args()
    if (args.out / "summary.json").exists():
        raise SystemExit(f"refusing to overwrite {args.out}")
    args.out.mkdir(parents=True, exist_ok=True)
    torch.backends.cuda.matmul.allow_tf32 = False
    dev = torch.device("cuda")
    t0 = time.time()

    probe = dict(np.load(args.probe))
    model_a, model_b = load_model(args.model_a, dev), load_model(args.model_b, dev)
    la, d_ff = model_a.config.num_hidden_layers, model_a.config.intermediate_size
    lb, d_ff_b = model_b.config.num_hidden_layers, model_b.config.intermediate_size
    n_a, n_b = la * d_ff, lb * d_ff_b

    pairing = ProbePairing(probe["lengths"], args.num_tokens, args.batch_size, None)
    n_batches = len(pairing.starts)
    n_tok = sum(pairing.n_valid(k) for k in range(n_batches))
    b_acts = torch.empty((n_tok, n_b), dtype=torch.bfloat16, device=dev)
    mom_a = NeuronMoments(n_a, dev)
    token_ids = torch.empty(n_tok, dtype=torch.int64, device=dev)
    row = 0
    for k in range(n_batches):
        ids, mask = load_batch(probe, pairing.batch_rows(k), dev)
        token_ids[row:row + int(mask.sum())] = ids[mask]
        mom_a.update(capture(model_a, ids, mask).gather(mask))
        cap_b = capture(model_b, ids, mask)
        n = int(mask.sum())
        b_acts[row:row + n] = torch.cat([cap_b.acts[l][mask] for l in range(lb)], dim=1)
        row += n
        del cap_b
    assert row == n_tok
    mom_b = NeuronMoments(n_b, dev)
    for start in range(0, n_tok, 8192):
        mom_b.update(b_acts[start:start + 8192].float())
    st_a, st_b = mom_a.finalize(), mom_b.finalize()
    t_stats = time.time() - t0

    perm = make_permutation(token_ids.cpu().numpy(), args.perm_seed, args.perm_mode)
    frac_fixed = float(np.mean(perm == np.arange(n_tok)))
    perm = torch.from_numpy(perm).to(dev)

    cols = ColumnTopTwo(n_b, dev)
    row_parts: list[TopTwo] = []
    for blk_start in range(0, la, args.a_block_layers):
        layer_ids = list(range(blk_start, min(blk_start + args.a_block_layers, la)))
        c0, c1 = layer_ids[0] * d_ff, (layer_ids[-1] + 1) * d_ff
        acc = torch.zeros(c1 - c0, n_b, device=dev)
        row = 0
        for k in range(n_batches):
            ids, mask = load_batch(probe, pairing.batch_rows(k), dev)
            za = standardize(capture(model_a, ids, mask).gather(mask, layer_ids), st_a, slice(c0, c1))
            n = za.shape[0]
            zb = standardize(b_acts[perm[row:row + n]].float(), st_b)
            acc.addmm_(za.T, zb)
            row += n
            del za, zb
        corr = acc.div_(n_tok)
        corr[st_a["dead"][c0:c1]] = float("-inf")
        corr[:, st_b["dead"]] = float("-inf")
        row_parts.append(row_top_two(corr))
        cols.update(corr, c0)
        del acc, corr
        torch.cuda.empty_cache()

    save_results(args.out, row_parts, cols, st_a, st_b, n_tok, d_ff, la, args.min_corr,
                 {"n_neurons_a": n_a, "n_neurons_b": n_b, "perm_seed": args.perm_seed,
                  "perm_mode": args.perm_mode, "frac_tokens_fixed": frac_fixed,
                  "seconds_stats": round(t_stats, 1), "seconds_total": round(time.time() - t0, 1),
                  "gpu": torch.cuda.get_device_name(dev),
                  "args": {k: str(v) for k, v in vars(args).items()}})


if __name__ == "__main__":
    main()
