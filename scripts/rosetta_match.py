#!/usr/bin/env python
"""Cross-seed Rosetta matching between two GPT-NeoX checkpoints (all neurons, all layers).

Pass 1 computes per-neuron moments of both models on the probe set. Each later pass takes
a block of model-A layers, accumulates the (A-block x all-B) Pearson correlation matrix in
fp32 (full-precision matmul; --tf32 opts in to TF32, which flipped 3 of 6,204 near-tie pairs
in a 200k-token test), and updates global top-2 partners in both directions.
Rosetta pairs are mutual global top-1 partners with corr >= --min-corr (reference default
0.0); dead neurons (std < 1e-6) never match.

--permute-b-seed S builds the input-permutation null (cf. arXiv:2606.03990, App. C.3) without
random access to activations: model b reads probe batch sigma(k) while model a reads batch k
(sigma(k) != k; batches are sorted by valid-token count and sigma is a random cycle within each
group of 32 consecutive ranks, so paired batches hold similar token counts), and
m = min(n_k, n_sigma(k)) randomly chosen valid tokens of each batch are paired at random.
Both passes use the same pairing.

Outputs in --out:
  summary.json  counts per layer, config, timings
  matches.npz   moments of both models; top-2 partners both ways; mutual pairs (a, b, corr)
Global neuron index = layer * d_ff + channel.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.neuron_stats import (ColumnTopTwo, MLPActivationCapture, NeuronMoments,  # noqa: E402
                                    TopTwo, mutual_best, row_top_two, standardize)
from transformers import GPTNeoXForCausalLM  # noqa: E402


def load_model(path: Path, device: torch.device):
    model = GPTNeoXForCausalLM.from_pretrained(str(path), dtype=torch.bfloat16)
    return model.eval().to(device)


def probe_batches(probe: dict, num_tokens: int, batch_size: int, device: torch.device):
    """Yield (input_ids (B, T) int64, token_mask (B, T) bool) covering the first num_tokens real tokens."""
    lengths = probe["lengths"]
    n_seq = min(len(lengths), int(np.searchsorted(np.cumsum(lengths), num_tokens)) + 1)
    for start in range(0, n_seq, batch_size):
        lens = torch.from_numpy(lengths[start:start + batch_size].astype(np.int64))
        t_max = int(lens.max())
        ids = torch.from_numpy(probe["tokens"][start:start + batch_size, :t_max].astype(np.int64))
        mask = torch.arange(t_max)[None, :] < lens[:, None]
        yield ids.to(device, non_blocking=True), mask.to(device, non_blocking=True)


class ProbePairing:
    """Which probe batch model b reads for each batch of model a, and which of their tokens are paired.

    Without a seed, b reads the same batch and every token is paired with itself (selections are None).
    Token selections index the rows of MLPActivationCapture.gather(mask), i.e. valid tokens in
    row-major (sequence, position) order.
    """

    def __init__(self, lengths: np.ndarray, num_tokens: int, batch_size: int, permute_seed: int | None,
                 size_group: int = 32, seq_ids: np.ndarray | None = None):
        self.lengths = lengths
        # probe rows to use, in order (each row is one document); default: all rows
        self.seq_ids = np.arange(len(lengths)) if seq_ids is None else np.asarray(seq_ids, dtype=np.int64)
        sel_lengths = lengths[self.seq_ids]
        self.n_seq = min(len(self.seq_ids), int(np.searchsorted(np.cumsum(sel_lengths), num_tokens)) + 1)
        self.starts = list(range(0, self.n_seq, batch_size))
        self.batch_size = batch_size
        self.seed = permute_seed
        n_batches = len(self.starts)
        if permute_seed is None:
            self.partner = np.arange(n_batches)
        else:
            if n_batches < 2:
                raise ValueError("the permutation null needs at least two probe batches")
            # a random cycle inside each group of batches with similar valid-token counts; pairing
            # batches of unequal size would drop tokens (13.5% of the 10M probe with one global cycle)
            rng = np.random.default_rng(permute_seed)
            by_size = np.argsort([self.n_valid(k) for k in range(n_batches)], kind="stable")
            groups = [by_size[i:i + size_group] for i in range(0, n_batches, size_group)]
            if len(groups) > 1 and len(groups[-1]) < 2:
                groups[-2], groups = np.concatenate(groups[-2:]), groups[:-1]
            self.partner = np.empty(n_batches, dtype=np.int64)
            for group in groups:
                cycle = rng.permutation(group)
                self.partner[cycle] = np.roll(cycle, -1)

    def batch_rows(self, k: int) -> np.ndarray:
        """Probe row indices of batch k."""
        # as in probe_batches, the last batch is not cut at n_seq (keeps earlier runs reproducible)
        start = self.starts[k]
        return self.seq_ids[start:start + self.batch_size]

    def n_valid(self, k: int) -> int:
        return int(self.lengths[self.batch_rows(k)].sum())

    def selection(self, k: int) -> tuple[np.ndarray, np.ndarray] | tuple[None, None]:
        if self.seed is None:
            return None, None
        n_a, n_b = self.n_valid(k), self.n_valid(int(self.partner[k]))
        m = min(n_a, n_b)
        rng = np.random.default_rng([self.seed, k])
        return rng.permutation(n_a)[:m], rng.permutation(n_b)[:m]


def load_batch(probe: dict, rows: np.ndarray, device: torch.device):
    lens = torch.from_numpy(probe["lengths"][rows].astype(np.int64))
    t_max = int(lens.max())
    ids = torch.from_numpy(probe["tokens"][rows, :t_max].astype(np.int64))
    mask = torch.arange(t_max)[None, :] < lens[:, None]
    return ids.to(device, non_blocking=True), mask.to(device, non_blocking=True)


def paired_batches(probe: dict, pairing: ProbePairing, device: torch.device):
    """Yield (ids_a, mask_a, ids_b, mask_b, sel_a, sel_b); selections are None without permutation."""
    for k in range(len(pairing.starts)):
        ids_a, mask_a = load_batch(probe, pairing.batch_rows(k), device)
        sel_a, sel_b = pairing.selection(k)
        if sel_a is None:
            yield ids_a, mask_a, ids_a, mask_a, None, None
            continue
        ids_b, mask_b = load_batch(probe, pairing.batch_rows(int(pairing.partner[k])), device)
        yield (ids_a, mask_a, ids_b, mask_b,
               torch.from_numpy(sel_a).to(device), torch.from_numpy(sel_b).to(device))


def select(x: torch.Tensor, sel: torch.Tensor | None) -> torch.Tensor:
    return x if sel is None else x[sel]


@torch.inference_mode()
def capture(model, ids: torch.Tensor, mask: torch.Tensor) -> MLPActivationCapture:
    with MLPActivationCapture(model.gpt_neox.layers) as cap:
        model.gpt_neox(input_ids=ids, attention_mask=mask.long())
    return cap


def save_results(out: Path, row_parts: list[TopTwo], cols: ColumnTopTwo, st_a: dict, st_b: dict,
                 n_tok: int, d_ff: int, n_layers_a: int, min_corr: float, extra: dict) -> dict:
    """Mutual-best pairs from the streamed top-2 partners; write matches.npz and summary.json."""
    rows = TopTwo(*[torch.cat([getattr(p, f) for p in row_parts]) for f in ("best_val", "best_idx", "second_val")])
    col_res = cols.result()
    pairs = mutual_best(rows, col_res, min_corr)
    pair_corr = rows.best_val[pairs[:, 0]]

    def np_(t: torch.Tensor) -> np.ndarray:
        return t.detach().cpu().numpy()

    np.savez(out / "matches.npz",
             a_mean=np_(st_a["mean"]), a_std=np_(st_a["std"]), a_frac_pos=np_(st_a["frac_pos"]),
             b_mean=np_(st_b["mean"]), b_std=np_(st_b["std"]), b_frac_pos=np_(st_b["frac_pos"]),
             a_best_val=np_(rows.best_val), a_best_idx=np_(rows.best_idx), a_second_val=np_(rows.second_val),
             b_best_val=np_(col_res.best_val), b_best_idx=np_(col_res.best_idx), b_second_val=np_(col_res.second_val),
             pairs=np_(pairs), pair_corr=np_(pair_corr))
    pa = np_(pairs[:, 0]) // d_ff
    summary = {
        "n_rosetta": int(pairs.shape[0]),
        "n_tokens": int(n_tok),
        "dead_a": int(st_a["dead"].sum()), "dead_b": int(st_b["dead"].sum()),
        "rosetta_per_layer_a": np.bincount(pa, minlength=n_layers_a).tolist(),
        "pair_corr_median": float(np.median(np_(pair_corr))) if pairs.shape[0] else None,
    } | extra
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model-a", type=Path, required=True)
    ap.add_argument("--model-b", type=Path, required=True)
    ap.add_argument("--probe", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--a-block-layers", type=int, default=12)
    ap.add_argument("--min-corr", type=float, default=0.0)
    ap.add_argument("--tf32", action="store_true", help="allow TF32 matmul (faster, flips near-tie pairs)")
    ap.add_argument("--doc-parity", type=int, choices=(0, 1), default=None,
                    help="use only probe rows (documents) whose index has this parity (split-half retest)")
    ap.add_argument("--permute-b-seed", type=int, default=None,
                    help="input-permutation null: pair tokens of mismatched batches (see module docstring)")
    args = ap.parse_args()
    if (args.out / "summary.json").exists():
        raise SystemExit(f"refusing to overwrite {args.out}")
    args.out.mkdir(parents=True, exist_ok=True)
    torch.backends.cuda.matmul.allow_tf32 = args.tf32
    dev = torch.device("cuda")
    t0 = time.time()

    probe = dict(np.load(args.probe))
    model_a, model_b = load_model(args.model_a, dev), load_model(args.model_b, dev)
    la, d_ff = model_a.config.num_hidden_layers, model_a.config.intermediate_size
    lb, d_ff_b = model_b.config.num_hidden_layers, model_b.config.intermediate_size
    n_a, n_b = la * d_ff, lb * d_ff_b

    seq_ids = None
    if args.doc_parity is not None:
        seq_ids = np.flatnonzero(np.arange(len(probe["lengths"])) % 2 == args.doc_parity)
    pairing = ProbePairing(probe["lengths"], args.num_tokens, args.batch_size, args.permute_b_seed,
                           seq_ids=seq_ids)
    mom_a, mom_b = NeuronMoments(n_a, dev), NeuronMoments(n_b, dev)
    for ids_a, mask_a, ids_b, mask_b, sel_a, sel_b in paired_batches(probe, pairing, dev):
        mom_a.update(select(capture(model_a, ids_a, mask_a).gather(mask_a), sel_a))
        mom_b.update(select(capture(model_b, ids_b, mask_b).gather(mask_b), sel_b))
    st_a, st_b = mom_a.finalize(), mom_b.finalize()
    n_tok = mom_a.n
    t_stats = time.time() - t0

    cols = ColumnTopTwo(n_b, dev)
    row_parts: list[TopTwo] = []
    for blk_start in range(0, la, args.a_block_layers):
        layer_ids = list(range(blk_start, min(blk_start + args.a_block_layers, la)))
        c0, c1 = layer_ids[0] * d_ff, (layer_ids[-1] + 1) * d_ff
        acc = torch.zeros(c1 - c0, n_b, device=dev)
        for ids_a, mask_a, ids_b, mask_b, sel_a, sel_b in paired_batches(probe, pairing, dev):
            za = standardize(select(capture(model_a, ids_a, mask_a).gather(mask_a, layer_ids), sel_a),
                             st_a, slice(c0, c1))
            zb = standardize(select(capture(model_b, ids_b, mask_b).gather(mask_b), sel_b), st_b)
            acc.addmm_(za.T, zb)
            del za, zb
        corr = acc.div_(n_tok)
        corr[st_a["dead"][c0:c1]] = float("-inf")
        corr[:, st_b["dead"]] = float("-inf")
        row_parts.append(row_top_two(corr))
        cols.update(corr, c0)
        del acc, corr
        torch.cuda.empty_cache()

    save_results(args.out, row_parts, cols, st_a, st_b, n_tok, d_ff, la, args.min_corr,
                 {"n_neurons_a": n_a, "n_neurons_b": n_b, "seconds_stats": round(t_stats, 1),
                  "seconds_total": round(time.time() - t0, 1), "gpu": torch.cuda.get_device_name(dev),
                  "args": {k: str(v) for k, v in vars(args).items()}})


if __name__ == "__main__":
    main()
