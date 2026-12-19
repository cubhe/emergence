#!/usr/bin/env python
"""Tokenize FineWeb-Edu sample/10BT with the GPT-NeoX (Pythia) tokenizer and split off held-out sets.

shard     one parquet file -> uint16 token files for three splits, chosen per document by a hash of
          its id: h = blake2b-64(id) mod 1000; eval if h < --eval-per-mille, probe if the next
          --probe-per-mille values, train otherwise. train and eval documents are followed by the
          end-of-text token (id 0), as in GPT-NeoX training data; probe documents are stored without it.
          Per input file <stem>, writes in --out-dir:
            {train,eval,probe}/<stem>.bin   uint16 tokens
            {eval,probe}/<stem>.idx.npy     int64 document start offsets (n_docs + 1, last = length)
            {eval,probe}/<stem>.ids.npy     document ids (str)
            meta/<stem>.json                counts per split (documents, tokens incl. EOS, GPT-2 token_count)
          Files are written under a .tmp suffix and renamed at the end; an existing meta file means done.
finalize  sums the meta files and builds the FineWeb-Edu probe .npz in the format of the Pile probe
          (tokens (n_seq, seq_len) int32 right-padded with 0, lengths, doc_id): probe-split documents in
          the order of a second hash of their id, each truncated to --seq-len tokens, short documents
          kept, until --num-tokens real tokens.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np

EOS = 0
SPLITS = ("train", "eval", "probe")


def bucket(doc_id: str, salt: bytes = b"") -> int:
    return int.from_bytes(hashlib.blake2b(salt + doc_id.encode(), digest_size=8).digest(), "little")


def shard(args) -> None:
    import pyarrow.parquet as pq
    from tokenizers import Tokenizer

    stem = args.parquet.stem
    meta_path = args.out_dir / "meta" / f"{stem}.json"
    if meta_path.exists():
        print(f"done already: {meta_path}")
        return
    for d in (*SPLITS, "meta"):
        (args.out_dir / d).mkdir(parents=True, exist_ok=True)
    tok = Tokenizer.from_file(str(args.tokenizer))
    assert tok.token_to_id("<|endoftext|>") == EOS and tok.get_vocab_size() < 2 ** 16
    tmp = {s: args.out_dir / s / f"{stem}.bin.tmp" for s in SPLITS}
    fh = {s: open(tmp[s], "wb") for s in SPLITS}
    offsets = {"eval": [0], "probe": [0]}
    ids = {"eval": [], "probe": []}
    counts = {s: {"docs": 0, "tokens": 0, "gpt2_token_count": 0} for s in SPLITS}
    pf = pq.ParquetFile(args.parquet)
    for batch in pf.iter_batches(batch_size=args.batch_docs, columns=["id", "text", "token_count"]):
        doc_ids = batch.column("id").to_pylist()
        texts = batch.column("text").to_pylist()
        gpt2 = batch.column("token_count").to_numpy()
        enc = tok.encode_batch(texts)
        for doc_id, e, g in zip(doc_ids, enc, gpt2):
            h = bucket(doc_id) % 1000
            split = "eval" if h < args.eval_per_mille else (
                "probe" if h < args.eval_per_mille + args.probe_per_mille else "train")
            arr = np.asarray(e.ids, dtype=np.uint16)
            if split != "probe":
                arr = np.append(arr, np.uint16(EOS))
            arr.tofile(fh[split])
            c = counts[split]
            c["docs"] += 1
            c["tokens"] += int(arr.size)
            c["gpt2_token_count"] += int(g)
            if split in offsets:
                offsets[split].append(offsets[split][-1] + int(arr.size))
                ids[split].append(doc_id)
    for s in SPLITS:
        fh[s].close()
        os.replace(tmp[s], args.out_dir / s / f"{stem}.bin")
    for s in ("eval", "probe"):
        np.save(args.out_dir / s / f"{stem}.idx.npy", np.asarray(offsets[s], dtype=np.int64))
        np.save(args.out_dir / s / f"{stem}.ids.npy", np.asarray(ids[s]))
    meta = {"parquet": str(args.parquet), "tokenizer": str(args.tokenizer), "eval_per_mille": args.eval_per_mille,
            "probe_per_mille": args.probe_per_mille, "counts": counts}
    meta_path.write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta, indent=1))


def finalize(args) -> None:
    metas = sorted((args.out_dir / "meta").glob("*.json"))
    total = {s: {"docs": 0, "tokens": 0, "gpt2_token_count": 0} for s in SPLITS}
    for m in metas:
        for s, c in json.loads(m.read_text())["counts"].items():
            for k, v in c.items():
                total[s][k] += v
    out = args.out_dir / "probe_fineweb_edu_10M.npz"
    if out.exists():
        raise SystemExit(f"refusing to overwrite {out}")
    docs = []                                   # (order key, stem, doc number)
    for m in metas:
        stem = m.stem
        for k, doc_id in enumerate(np.load(args.out_dir / "probe" / f"{stem}.ids.npy")):
            docs.append((bucket(str(doc_id), salt=b"probe-order"), stem, k, str(doc_id)))
    docs.sort()
    rows, lengths, doc_ids, n_tok = [], [], [], 0
    cache: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for _, stem, k, doc_id in docs:
        if n_tok >= args.num_tokens:
            break
        if stem not in cache:
            cache[stem] = (np.fromfile(args.out_dir / "probe" / f"{stem}.bin", dtype=np.uint16),
                           np.load(args.out_dir / "probe" / f"{stem}.idx.npy"))
        toks, idx = cache[stem]
        d = toks[idx[k]:idx[k + 1]][:args.seq_len]
        if len(d) == 0:
            continue
        row = np.zeros(args.seq_len, dtype=np.int32)
        row[:len(d)] = d
        rows.append(row)
        lengths.append(len(d))
        doc_ids.append(doc_id)
        n_tok += len(d)
    meta = {"source": str(args.out_dir), "rule": "probe split, hash order, first seq_len tokens, short docs kept",
            "num_tokens": n_tok, "n_seq": len(rows), "seq_len": args.seq_len, "totals": total, "n_files": len(metas)}
    np.savez(out, tokens=np.stack(rows), lengths=np.asarray(lengths, dtype=np.int32),
             doc_id=np.asarray(doc_ids), meta=json.dumps(meta))
    (args.out_dir / "totals.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta, indent=1))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    p = sub.add_parser("shard")
    p.add_argument("--parquet", type=Path, required=True)
    p.add_argument("--tokenizer", type=Path, required=True)
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--eval-per-mille", type=int, default=5, help="~50M tokens of 10B")
    p.add_argument("--probe-per-mille", type=int, default=2, help="~20M tokens; the probe keeps 10M after truncation")
    p.add_argument("--batch-docs", type=int, default=4096)
    f = sub.add_parser("finalize")
    f.add_argument("--out-dir", type=Path, required=True)
    f.add_argument("--num-tokens", type=int, default=10_000_000)
    f.add_argument("--seq-len", type=int, default=1024)
    args = ap.parse_args()
    shard(args) if args.mode == "shard" else finalize(args)


if __name__ == "__main__":
    main()
