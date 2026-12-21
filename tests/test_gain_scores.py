"""CPU-only synthetic fixtures for the Phase 0b prediction pipeline."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import p0b_gain_scores as gs  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.train import ChunkData  # noqa: E402


def test_prefix_selection():
    tokens = np.array([[9, 0, 0, 0], [1, 2, 3, 4], [1, 2, 3, 5],
                       [1, 2, 4, 0], [7, 8, 9, 0]], dtype=np.int32)
    lengths = np.asarray([1, 4, 4, 3, 3], dtype=np.int32)
    ids = np.array(list("abcde"))
    docs = gs.select_docs(tokens, lengths, ids, 2, 3)
    np.testing.assert_array_equal(docs["tokens"], tokens[[1, 3], :3])
    np.testing.assert_array_equal(docs["lengths"], [4, 3])
    np.testing.assert_array_equal(docs["doc_id"], ["b", "d"])
    with pytest.raises(ValueError, match="insufficient"):
        gs.select_docs(tokens, lengths, ids, 4, 3)
    ids[3] = "b"
    with pytest.raises(ValueError, match="duplicate"):
        gs.select_docs(tokens, lengths, ids, 2, 3)


def _files(d, specs, rng, c, S):
    for i, (k, r) in enumerate(specs):
        body = rng.integers(1, S, (k, c))
        body[:, 0], body[:, 1] = S, 0
        np.concatenate([body.ravel(), np.full(r, S)]).astype(np.uint16).tofile(d / f"{i:02d}.bin")
    return sorted(d.glob("*.bin"))


@pytest.mark.parametrize("seed", [100, 101])
@pytest.mark.parametrize("read_rows", [1, 3, 8192])
def test_training_frequencies_matches_chunkdata(tmp_path, seed, read_rows):
    ctx, batch, V, steps = 4, 2, 11, [1, 2, 4]
    c, S = ctx + 1, V - 1
    paths = _files(tmp_path, [(3, 2), (0, 3), (4, 4), (2, 1)], np.random.default_rng(0), c, S)
    freq, hashes = gs.training_frequencies(paths, steps, seed, batch, ctx, V, read_rows=read_rows)
    data = ChunkData(paths, ctx, batch, seed, workers=0)
    try:
        got = [data.get(k).numpy() for k in range(steps[-1])]
    finally:
        for fd in data.fds:
            os.close(fd)
    ref = np.stack([np.bincount(np.concatenate(got[:s])[:, 1:].ravel(), minlength=V) for s in steps])
    assert freq.dtype == np.int64 and freq.shape == (len(steps), V)
    np.testing.assert_array_equal(freq, ref)
    assert (freq[:, S] == 0).all() and (freq[:, 0] == batch * np.array(steps)).all()
    assert hashes == {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


@pytest.mark.parametrize("case", ["id", "odd", "short"])
def test_training_frequencies_rejects(tmp_path, case):
    a = np.ones(10, np.uint16)
    if case == "id":
        a[3] = 11
    p = tmp_path / "00.bin"
    p.write_bytes(a.tobytes() + (b"\x01" if case == "odd" else b""))
    with pytest.raises(ValueError):
        gs.training_frequencies([p], [1, 2] if case == "short" else [1], 100, 2, 4, 11)


@pytest.mark.parametrize("zero", [False, True])
@pytest.mark.parametrize("widths", [[16], [32], [16, 16]])
def test_score_matches_reference(widths, zero):
    model = Transformer(ModelConfig(vocab_size=31, d_model=8, n_heads=2, n_layers=1,
                                    ctx=12, d_ff=16, ffn_blocks=[widths]))
    model.init_weights(torch.Generator().manual_seed(10))
    if zero:
        with torch.no_grad():
            model.embed.weight.zero_()
    toks = np.random.default_rng(1).integers(1, 31, (7, 10)).astype(np.int32)
    model.eval()
    with torch.no_grad():
        logits = model(torch.as_tensor(toks[:, :-1], dtype=torch.long)).float()
    toks[:, -1] = logits[:, -1].argmax(-1).numpy()
    tgt = torch.as_tensor(toks[:, 1:], dtype=torch.long)
    ref_loss = -torch.log_softmax(logits, -1).gather(-1, tgt[..., None])[..., 0]
    ref_hit = logits.argmax(-1) == tgt
    model.train()
    loss, hit = gs.score(model, toks, batch=2, head_rows=7)
    assert not model.training
    assert loss.shape == hit.shape == (7, 9) and loss.dtype == np.float32 and hit.dtype == np.bool_
    np.testing.assert_allclose(loss, ref_loss.numpy(), rtol=1e-5, atol=1e-5)
    np.testing.assert_array_equal(hit, ref_hit.numpy())
    assert hit[:, -1].any()
    if zero:
        assert torch.all(logits == logits[..., :1])
        np.testing.assert_array_equal(hit, toks[:, 1:] == 0)
        np.testing.assert_allclose(loss, np.log(logits.shape[-1]), rtol=1e-5)


def _synthetic_tree(tmp_path, monkeypatch, ckpt_steps=(1, 2), n_tokens=640):
    """Tiny seed-1 run tree; growth happens at step 1 (STEPS[0]), later steps are plain branch saves.

    Returns the data signature and the last checkpoint written (E_prime at ckpt_steps[-1])."""
    cfg = ModelConfig(vocab_size=17, d_model=8, n_heads=2, n_layers=1, ctx=4, d_ff=8)
    monkeypatch.setattr(gs, "CFG", cfg)
    monkeypatch.setattr(gs, "STEPS", (1, 2))
    monkeypatch.setattr(gs, "PREFIX_LEN", 3)
    monkeypatch.setattr(gs, "N_DOCS", 2)
    data = tmp_path / "data/fineweb_edu_neox"
    (data / "train").mkdir(parents=True)
    probe = data / "probe_fineweb_edu_10M.npz"
    np.savez(probe, tokens=np.arange(8, dtype=np.int32).reshape(2, 4),
             lengths=np.array([4, 4], np.int32), doc_id=["a", "b"])
    monkeypatch.setattr(gs, "PROBE_SHA256", gs.sha256(probe))
    train = data / "train/train.bin"
    np.ones(n_tokens, dtype=np.uint16).tofile(train)
    sig = dict(files=[[train.name, 2 * n_tokens]], batch=64, micro_batch=16, deterministic=True,
               data_seed=101)
    run = tmp_path / "runs/p0b/seed1"
    trunk = run / "trunk/step000001.pt"
    oc = gs.OptimConfig(lr=0.002).to_dict()
    for branch, (grow, noise, widths) in {
        "center": ("split", 1001, [16]), "center_rep": ("split", 2001, [16]),
        "B": ("none", 1, [8]), "E": ("expand", 1001, [8, 8]), "E_prime": ("expand", 1001, [8, 8])
    }.items():
        model_cfg = cfg.to_dict() | dict(ffn_blocks=[widths])
        model = Transformer(ModelConfig(**model_cfg))
        model.init_weights(torch.Generator().manual_seed(noise))
        for step in ckpt_steps:
            path = run / branch / f"step{step:06d}.pt"
            if step == 1:
                path = trunk if branch == "B" else run / branch / "grown_step000001.pt"
            path.parent.mkdir(parents=True, exist_ok=True)
            args = dict(out=path.parent, train_data=data / "train", init_seed=1, noise_seed=noise,
                        init_from=None if path == trunk else trunk, grow=grow, split_eps=0.05,
                        split_mode="perp", split_delta=0.0, reset_moments=False, width_mult=1.0,
                        expand_keep_old_lr=branch == "E_prime", new_warmup_frac=0.01)
            args = {k: str(v) for k, v in (args | sig | model_cfg | oc).items()}
            ck = dict(args=args, model_cfg=model_cfg, model=model.state_dict(),
                      extra={"data": sig}, optim_cfg=oc, step=step)
            torch.save(ck, path)
    return sig, ck


def test_synthetic_run(tmp_path, monkeypatch):
    sig, ck = _synthetic_tree(tmp_path, monkeypatch)
    out = tmp_path / "scores"
    gs.run(tmp_path, out, 1, torch.device("cpu"))
    meta = json.loads((out / "meta.json").read_text())
    assert meta["targets_seen"] == {"1": 256, "2": 512}
    assert len(meta["checkpoints"]) == 10
    for name in ("docs.npz", "step000001.npz", "step000002.npz"):
        assert meta["outputs"][name] == gs.sha256(out / name)
    with np.load(out / "step000002.npz") as z:
        assert z["freq"][1] == 512
        for branch in gs.BRANCHES:
            assert z[f"{branch}_loss"].shape == z[f"{branch}_hit"].shape == (2, 2)
    with pytest.raises(FileExistsError):
        gs.run(tmp_path, out, 1, torch.device("cpu"))
    with pytest.raises(ValueError, match="signature"):
        gs.check_checkpoint(ck, tmp_path, 1, "E_prime", 2, sig | {"data_seed": 100})
    with pytest.raises(ValueError, match="training argument"):
        gs.check_checkpoint(ck, tmp_path, 1, "E", 2, sig)


def test_parse_steps():
    assert gs.parse_steps("7630,12207") == (7630, 12207)
    assert gs.parse_steps(" 4578, 7630 ") == (4578, 7630)
    assert gs.parse_steps("12207") == (12207,)
    for bad in ("", "7630,", "a,1", "1.5", "0,5", "-1", "12207,7630", "7630,7630"):
        with pytest.raises(argparse.ArgumentTypeError):
            gs.parse_steps(bad)


def _main_steps(monkeypatch, *extra):
    """Run main() up to run() on a CPU-only host and return the steps it would score."""
    got = {}
    monkeypatch.setattr(gs, "run", lambda root, out, seed, device, steps: got.update(steps=steps))
    monkeypatch.setattr(gs.torch.cuda, "is_available", lambda: True)
    monkeypatch.delenv("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE", raising=False)
    # main() flips these process-wide flags; restore them for the other tests.
    monkeypatch.setattr(torch.backends.cuda.matmul, "allow_tf32", torch.backends.cuda.matmul.allow_tf32)
    monkeypatch.setattr(torch.backends.cudnn, "allow_tf32", torch.backends.cudnn.allow_tf32)
    monkeypatch.setattr(sys, "argv", ["p0b_gain_scores.py", "--seed", "0", "--out", "x", *extra])
    gs.main()
    return got["steps"]


def test_main_steps_default_and_override(monkeypatch):
    assert gs.STEPS == (4578, 5341, 10682, 15259)
    assert _main_steps(monkeypatch) == gs.STEPS
    assert _main_steps(monkeypatch, "--steps", "7630,12207") == (7630, 12207)
    with pytest.raises(SystemExit):
        _main_steps(monkeypatch, "--steps", "12207,7630")


def test_synthetic_run_extra_steps(tmp_path, monkeypatch):
    """Scoring saved steps other than STEPS: same docs and same per-step results, no grown files."""
    sig, ck = _synthetic_tree(tmp_path, monkeypatch, ckpt_steps=(1, 2, 3), n_tokens=960)
    with pytest.raises(FileNotFoundError, match="step000004"):
        gs.run(tmp_path, tmp_path / "missing", 1, torch.device("cpu"), steps=(2, 4))
    assert not (tmp_path / "missing").exists()
    ref, out = tmp_path / "ref", tmp_path / "extra"
    gs.run(tmp_path, ref, 1, torch.device("cpu"))
    gs.run(tmp_path, out, 1, torch.device("cpu"), steps=(2, 3))
    meta = json.loads((out / "meta.json").read_text())
    assert meta["steps"] == [2, 3]
    assert meta["targets_seen"] == {"2": 512, "3": 768}
    assert sorted(meta["outputs"]) == ["docs.npz", "step000002.npz", "step000003.npz"]
    assert not (out / "step000001.npz").exists()
    assert len(meta["checkpoints"]) == 10
    assert not any("grown_" in p or "/trunk/" in p for p in meta["checkpoints"])
    assert {c["step"] for c in meta["checkpoints"].values()} == {2, 3}
    for name in ("docs.npz", "step000002.npz"):
        assert meta["outputs"][name] == json.loads((ref / "meta.json").read_text())["outputs"][name]
    with np.load(out / "step000003.npz") as z:
        assert z["freq"][1] == 768
        for branch in gs.BRANCHES:
            assert z[f"{branch}_loss"].shape == z[f"{branch}_hit"].shape == (2, 2)


def test_run_rejects_bad_steps_before_creating_out(tmp_path, monkeypatch):
    """Neon R6/N1 item 8: run() called directly (not through parse_steps) with empty or unordered steps fails
    before out is created, instead of leaving docs.npz behind and blocking a rerun."""
    _synthetic_tree(tmp_path, monkeypatch, ckpt_steps=(1, 2, 3), n_tokens=960)
    for bad in ((), (2, 1), (2, 2), (0, 1)):
        out = tmp_path / f"bad{len(bad)}{bad[:1]}"
        with pytest.raises(ValueError, match="strictly increasing"):
            gs.run(tmp_path, out, 1, torch.device("cpu"), steps=bad)
        assert not out.exists()
    gs.run(tmp_path, tmp_path / "ok", 1, torch.device("cpu"), steps=[2, 3])     # a list is accepted as before
    assert json.loads((tmp_path / "ok" / "meta.json").read_text())["steps"] == [2, 3]
