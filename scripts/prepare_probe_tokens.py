#!/usr/bin/env python
"""Sample a fixed probe set of Pile documents and tokenize it with the Pythia tokenizer.

Documents are drawn uniformly at random without replacement (seeded) from a Pile-format
jsonl.zst file. Each is tokenized with the tokenizer's default special-token handling,
truncated to --seq-len tokens, and kept until the count of real tokens reaches
--num-tokens. The reference pipeline of Dravid et al. (2026) instead draws documents with
per-subset sampling ratios; this script samples documents uniformly.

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
                    help="documents read in permutation order before giving up")
    args = ap.parse_args()
    if args.out.exists():
        raise SystemExit(f"refusing to overwrite {args.out}")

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


if __name__ == "__main__":
    main()
