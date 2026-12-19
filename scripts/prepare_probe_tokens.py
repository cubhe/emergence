#!/usr/bin/env python
"""Sample a fixed probe set of Pile documents and tokenize it with the Pythia tokenizer.

Two sampling rules (--rule):
  uniform    (the 2026-12-18 probe) documents drawn uniformly at random without replacement
             (seeded); each is truncated to --seq-len tokens, short documents are kept, until the
             count of real tokens reaches --num-tokens.
  reference  the default of the authors' sampler (avdravid/rosetta-neuron-scaling,
             language/data/pile_sampler.py, use_padding=False, ratio_by="tokens"): only documents
             with at least --seq-len tokens (and >= 50 characters) are eligible; each Pile subset
             gets ceil(budget_s / seq_len) windows with budget_s proportional to the subset's tokens
             in eligible documents; documents are drawn uniformly within the subset (the reference
             takes them in shuffled stream order) and contribute their first --seq-len tokens.
Tokenization uses the tokenizer's default special-token handling (none for Pythia).

Output .npz
  tokens     (n_seq, seq_len) int32, right-padded with --pad-id
  lengths    (n_seq,) int32, real tokens per row
  doc_index  (n_seq,) int64, 0-based line index in the source file
  pile_set   (n_seq,) str, meta.pile_set_name of each document
  meta       json string with the arguments and source path
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from tokenizers import Tokenizer


def iter_lines(path: Path):
    """Yield decoded JSON objects from a .jsonl.zst file via the zstd CLI."""
    proc = subprocess.Popen(["zstd", "-dc", str(path)], stdout=subprocess.PIPE)
    try:
        for raw in proc.stdout:
            yield json.loads(raw)
    finally:
        proc.stdout.close()
        if proc.wait() != 0:
            raise RuntimeError(f"zstd failed on {path}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pile-zst", type=Path, required=True)
    ap.add_argument("--tokenizer", type=Path, required=True, help="path to tokenizer.json")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--num-tokens", type=int, default=10_000_000)
    ap.add_argument("--seq-len", type=int, default=1024)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--pad-id", type=int, default=0)
    ap.add_argument("--candidates", type=int, default=60_000,
                    help="uniform rule: documents read in permutation order before giving up")
    ap.add_argument("--rule", choices=("uniform", "reference"), default="uniform")
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"refusing to overwrite {args.out}")
    if args.rule == "reference":
        build_reference(args)
        return

    n_docs = sum(1 for _ in iter_lines(args.pile_zst))
    order = np.random.default_rng(args.seed).permutation(n_docs)[: args.candidates]
    rank = {int(doc): r for r, doc in enumerate(order)}
    picked: list[tuple[int, int, str, str]] = []  # (rank, doc_index, text, pile_set)
    for i, obj in enumerate(iter_lines(args.pile_zst)):
        if i in rank:
            picked.append((rank[i], i, obj["text"], obj.get("meta", {}).get("pile_set_name", "")))
    picked.sort()

    tok = Tokenizer.from_file(str(args.tokenizer))
    rows, lengths, doc_index, pile_set = [], [], [], []
    total = 0
    for start in range(0, len(picked), 512):
        chunk = picked[start:start + 512]
        for (_, di, _, ps), enc in zip(chunk, tok.encode_batch([c[2] for c in chunk])):
            ids = enc.ids[: args.seq_len]
            if not ids:
                continue
            row = np.full(args.seq_len, args.pad_id, dtype=np.int32)
            row[: len(ids)] = ids
            rows.append(row)
            lengths.append(len(ids))
            doc_index.append(di)
            pile_set.append(ps)
            total += len(ids)
            if total >= args.num_tokens:
                break
        if total >= args.num_tokens:
            break
    if total < args.num_tokens:
        raise SystemExit(f"only {total} tokens from {len(picked)} candidates; raise --candidates")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    meta = {k: str(v) for k, v in vars(args).items()} | {"n_docs_in_file": n_docs, "n_tokens": total}
    np.savez(args.out, tokens=np.stack(rows), lengths=np.array(lengths, dtype=np.int32),
             doc_index=np.array(doc_index, dtype=np.int64), pile_set=np.array(pile_set),
             meta=json.dumps(meta))
    sets, counts = np.unique(pile_set, return_counts=True)
    print(json.dumps(meta | {"n_seq": len(rows), "subset_counts": dict(zip(sets.tolist(), counts.tolist()))}, indent=1))


def build_reference(args: argparse.Namespace, min_chars: int = 50) -> None:
    """Reference-rule probe: first seq_len tokens of long documents, subset quotas by eligible tokens."""
    tok = Tokenizer.from_file(str(args.tokenizer))
    n_tok_doc, subset_doc, long_enough_chars = [], [], []
    batch_text: list[str] = []

    def flush() -> None:
        for enc in tok.encode_batch(batch_text):
            n_tok_doc.append(len(enc.ids))
        batch_text.clear()

    for obj in iter_lines(args.pile_zst):
        subset_doc.append(obj.get("meta", {}).get("pile_set_name", ""))
        long_enough_chars.append(len(obj["text"]) >= min_chars)
        batch_text.append(obj["text"])
        if len(batch_text) == 512:
            flush()
    flush()
    n_tok_doc = np.array(n_tok_doc)
    subset_doc = np.array(subset_doc)
    eligible = (n_tok_doc >= args.seq_len) & np.array(long_enough_chars)

    rng = np.random.default_rng(args.seed)
    subsets = sorted(set(subset_doc[eligible].tolist()))
    tokens_by_subset = {s: int(n_tok_doc[eligible & (subset_doc == s)].sum()) for s in subsets}
    total_eligible = sum(tokens_by_subset.values())
    chosen: list[int] = []
    windows_by_subset = {}
    for s in subsets:
        budget = args.num_tokens * tokens_by_subset[s] / total_eligible
        n_win = int(np.ceil(budget / args.seq_len))
        pool = np.flatnonzero(eligible & (subset_doc == s))
        take = rng.choice(pool, size=min(n_win, len(pool)), replace=False)
        windows_by_subset[s] = int(len(take))
        chosen.extend(take.tolist())
    chosen = rng.permutation(np.array(chosen))  # mix subsets across batches
    order = {int(d): r for r, d in enumerate(chosen)}

    rows = np.zeros((len(chosen), args.seq_len), dtype=np.int32)
    picked = []
    for i, obj in enumerate(iter_lines(args.pile_zst)):
        if i in order:
            picked.append((order[i], obj["text"]))
    picked.sort()
    for start in range(0, len(picked), 512):
        chunk = picked[start:start + 512]
        for (r, _), enc in zip(chunk, tok.encode_batch([c[1] for c in chunk])):
            rows[r] = enc.ids[: args.seq_len]

    args.out.parent.mkdir(parents=True, exist_ok=True)
    meta = {k: str(v) for k, v in vars(args).items()} | {
        "n_docs_in_file": int(len(n_tok_doc)), "n_eligible_docs": int(eligible.sum()),
        "n_tokens": int(len(chosen) * args.seq_len), "tokens_by_subset_eligible": tokens_by_subset,
        "windows_by_subset": windows_by_subset}
    np.savez(args.out, tokens=rows, lengths=np.full(len(chosen), args.seq_len, dtype=np.int32),
             doc_index=chosen.astype(np.int64), pile_set=subset_doc[chosen], meta=json.dumps(meta))
    print(json.dumps(meta | {"n_seq": int(len(chosen))}, indent=1))


if __name__ == "__main__":
    main()
