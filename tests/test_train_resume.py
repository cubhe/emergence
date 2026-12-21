"""Resume identity and per-step clipping statistics of emergence.train (CPU, float32)."""
import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence import train as T  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer  # noqa: E402

WINDOW_KEYS = ("steps_since_log", "n_clipped_since_log", "max_grad_norm_since_log", "max_loss_since_log",
               "min_loss_since_log")


def write_tokens(path: Path, n=40000, seed=0, high=50277) -> None:
    np.random.default_rng(seed).integers(0, high, n).astype(np.uint16).tofile(path)


def common(out, data, log_every=1):
    return ["--out", str(out), "--train-data", str(data), "--device", "cpu", "--vocab-size", "50304",
            "--d-model", "32", "--n-layers", "2", "--n-heads", "2", "--d-ff", "16", "--ctx", "16", "--batch", "4",
            "--total-steps", "40", "--warmup-steps", "3", "--lr", "3e-3", "--ckpt-every", "1000",
            "--log-every", str(log_every)]


def latest(out: Path) -> dict:
    return torch.load(out / "ckpt_latest.pt", map_location="cpu", weights_only=False)


def records(out: Path) -> list[dict]:
    return [json.loads(line) for line in open(out / "log.jsonl")]


def assert_same_weights(c1, c2):
    assert c1["step"] == c2["step"]
    for k in c1["model"]:
        assert torch.equal(c1["model"][k], c2["model"][k]), k
    s1, s2 = c1["opt"]["state"], c2["opt"]["state"]
    assert s1.keys() == s2.keys()
    for i in s1:
        for k in s1[i]:
            assert torch.equal(s1[i][k], s2[i][k]), (i, k)


@pytest.fixture
def trunk(tmp_path):
    data = tmp_path / "train.bin"
    write_tokens(data)
    T.main(common(tmp_path / "trunk", data) + ["--stop-step", "6", "--save-steps", "6"])
    return data, tmp_path / "trunk" / "step000006.pt"


def split_args(parent, seed):
    return ["--init-from", str(parent), "--grow", "split", "--split-eps", "0.05", "--noise-seed", str(seed)]


def test_resume_refuses_changed_identity(tmp_path, trunk):
    data, parent = trunk
    out = tmp_path / "A"
    T.main(common(out, data) + split_args(parent, 17) + ["--stop-step", "7"])
    ident = latest(out)["extra"]["identity"]
    assert ident["noise_seed"] == 17 and ident["parent_step"] == 6 and ident["init_from"] == str(parent)
    assert ident["parent_size"] == parent.stat().st_size and len(ident["parent_sha256"]) == 64
    with pytest.raises(SystemExit, match="noise_seed: saved 17, now 18"):
        T.main(common(out, data) + split_args(parent, 18) + ["--stop-step", "9"])
    with pytest.raises(SystemExit, match="split_eps"):
        T.main(common(out, data) + split_args(parent, 17)[:-3] + ["0.2", "--noise-seed", "17", "--stop-step", "9"])
    with pytest.raises(SystemExit, match="grow"):
        T.main(common(out, data) + ["--init-from", str(parent), "--grow", "expand", "--noise-seed", "17",
                                    "--stop-step", "9"])
    ck = latest(out)                                  # nothing was written by the refused launches
    assert ck["step"] == 7 and ck["args"]["noise_seed"] == "17" and len(ck["extra"]["resume_history"]) == 1
    # a run trained from scratch cannot be relabelled as a branch either
    with pytest.raises(SystemExit, match="init_from"):
        T.main(common(tmp_path / "trunk", data) + split_args(parent, 17) + ["--stop-step", "8"])


def test_resume_refuses_changed_parent_file(tmp_path, trunk):
    data, parent = trunk
    out = tmp_path / "A"
    T.main(common(out, data) + split_args(parent, 17) + ["--stop-step", "7"])
    ck = torch.load(parent, map_location="cpu", weights_only=False)
    ck["model"]["blocks.0.ffn.up_b.0"] += 1.0          # same path, step and size; different contents
    torch.save(ck, parent)
    with pytest.raises(SystemExit, match="parent_sha256"):
        T.main(common(out, data) + split_args(parent, 17) + ["--stop-step", "9"])


def test_same_args_resume_is_bitwise_and_continues_window(tmp_path, trunk):
    data, parent = trunk
    a = split_args(parent, 17)
    T.main(common(tmp_path / "A1", data, log_every=4) + a + ["--stop-step", "11"])
    T.main(common(tmp_path / "A2", data, log_every=4) + a + ["--stop-step", "7"])   # stops inside a log window
    T.main(common(tmp_path / "A2", data, log_every=4) + a + ["--stop-step", "11"])
    c1, c2 = latest(tmp_path / "A1"), latest(tmp_path / "A2")
    assert_same_weights(c1, c2)
    assert c1["extra"]["identity"] == c2["extra"]["identity"]
    assert c1["extra"]["clip_stats"] == c2["extra"]["clip_stats"]
    assert c2["extra"]["clip_stats"]["total"]["steps"] == 5 and c2["extra"]["clip_stats"]["total"]["since_step"] == 6
    h = c2["extra"]["resume_history"]
    assert [(e["kind"], e["at_step"], e["stop_step"]) for e in h] == [("branch", 6, "7"), ("resume", 7, "11")]
    r1, r2 = records(tmp_path / "A1"), records(tmp_path / "A2")
    assert [r["step"] for r in r1] == [r["step"] for r in r2] == [8]
    assert r2[0]["steps_since_log"] == 2              # steps 7 and 8: the window started after the step-6 record
    for x, y in zip(r1, r2):
        x.pop("sec_per_step"), y.pop("sec_per_step")
        assert x == y


def test_window_stats_match_per_step_metrics_and_numerics_unchanged(tmp_path):
    data = tmp_path / "train.bin"
    write_tokens(data)
    stop = 9
    # reference: the training loop alone, no logging, checkpoints or accumulators
    oc = OptimConfig(lr=3e-3, warmup_steps=3, total_steps=40)
    model = Transformer(ModelConfig(vocab_size=50304, d_model=32, n_layers=2, n_heads=2, d_ff=16, ctx=16))
    model.init_weights(torch.Generator().manual_seed(0))
    opt = build_optimizer(model, oc, width_mult=1.0)
    ref = []
    T.train_steps(model, opt, oc, T.ChunkData([data], 16, 4, 0), 0, stop, torch.device("cpu"),
                  on_step=lambda s, m: ref.append(m), micro_batch=16)
    # train.main logging every step, and every 4 steps with an interruption at step 5
    T.main(common(tmp_path / "every1", data, log_every=1) + ["--stop-step", str(stop)])
    T.main(common(tmp_path / "every4", data, log_every=4) + ["--stop-step", "5"])
    T.main(common(tmp_path / "every4", data, log_every=4) + ["--stop-step", str(stop)])
    for out in ("every1", "every4"):
        ck = latest(tmp_path / out)
        for k, v in model.state_dict().items():
            assert torch.equal(ck["model"][k], v), (out, k)
    r1 = records(tmp_path / "every1")
    assert [r["loss"] for r in r1] == [m["loss"] for m in ref]           # bitwise: json floats round-trip
    assert [r["grad_norm"] for r in r1] == [m["grad_norm"] for m in ref]
    assert all(r["steps_since_log"] == 1 and r["max_loss_since_log"] == r["min_loss_since_log"] == r["loss"]
               and r["max_grad_norm_since_log"] == r["grad_norm"] for r in r1)
    r4 = records(tmp_path / "every4")
    assert [r["step"] for r in r4] == [4, 8]
    for r in r4:
        win = ref[r["step"] - 4:r["step"]]
        assert r["steps_since_log"] == 4
        assert r["n_clipped_since_log"] == sum(m["clipped"] for m in win)
        assert r["max_grad_norm_since_log"] == max(m["grad_norm"] for m in win)
        assert r["max_loss_since_log"] == max(m["loss"] for m in win)
        assert r["min_loss_since_log"] == min(m["loss"] for m in win)


@pytest.mark.parametrize("clip,clipped", [(1e-6, True), (1e9, False)])
def test_clip_counts(tmp_path, clip, clipped):
    data = tmp_path / "train.bin"
    write_tokens(data)
    out = tmp_path / "run"
    T.main(common(out, data, log_every=3) + ["--clip", str(clip), "--stop-step", "7"])
    recs = records(out)
    assert [r["step"] for r in recs] == [3, 6]
    for r in recs:
        assert set(WINDOW_KEYS) <= set(r) and r["steps_since_log"] == 3
        assert r["n_clipped_since_log"] == (3 if clipped else 0)
    total = latest(out)["extra"]["clip_stats"]["total"]
    assert total["steps"] == 7 and total["n_clipped"] == (7 if clipped else 0)


def test_old_checkpoint_without_identity_still_resumes(tmp_path, trunk, capsys):
    data, parent = trunk
    a = split_args(parent, 17)
    T.main(common(tmp_path / "A1", data) + a + ["--stop-step", "9"])
    T.main(common(tmp_path / "A2", data) + a + ["--stop-step", "7"])
    p = tmp_path / "A2" / "ckpt_latest.pt"
    ck = torch.load(p, map_location="cpu", weights_only=False)
    ck["extra"] = {"data": ck["extra"]["data"]}       # as written before identities were stored
    del ck["args"]["new_warmup_frac"]                  # an arg an older version may not have saved
    torch.save(ck, p)
    with pytest.raises(SystemExit, match="noise_seed: saved 17, now 18"):   # rebuilt from the saved args
        T.main(common(tmp_path / "A2", data) + split_args(parent, 18) + ["--stop-step", "9"])
    capsys.readouterr()
    T.main(common(tmp_path / "A2", data) + a + ["--stop-step", "9"])
    warn = [line for line in capsys.readouterr().out.splitlines() if line.startswith("warning:")]
    assert len(warn) == 1 and all(k in warn[0] for k in ("new_warmup_frac", "parent_step", "parent_sha256"))
    c1, c2 = latest(tmp_path / "A1"), latest(tmp_path / "A2")
    assert_same_weights(c1, c2)
    meta = c2["extra"]["identity_meta"]
    assert meta["source"] == "rebuilt from saved args" and meta["at_step"] == 7
    # fields that could not be rebuilt are kept apart with this launch's values, not merged into the identity
    unverified = {"new_warmup_frac", *T.PARENT_FIELDS}
    assert set(meta["unchecked"]) == unverified
    assert c2["extra"]["identity"] == {k: v for k, v in c1["extra"]["identity"].items() if k not in unverified}
    assert c2["extra"]["identity_unverified"] == {k: c1["extra"]["identity"][k] for k in unverified}
    assert c2["extra"]["clip_stats"]["total"]["since_step"] == 7
    # ... and stay unverified: the second resume warns again instead of taking them as checked
    T.main(common(tmp_path / "A2", data) + a + ["--stop-step", "10"])
    warn = [line for line in capsys.readouterr().out.splitlines() if line.startswith("warning:")]
    assert len(warn) == 1 and all(k in warn[0] for k in unverified)
    c3 = latest(tmp_path / "A2")
    assert c3["extra"]["identity"] == c2["extra"]["identity"]
    assert c3["extra"]["identity_unverified"] == c2["extra"]["identity_unverified"]
    # a run from scratch has no parent: nothing is left unchecked
    T.main(common(tmp_path / "S", data) + ["--stop-step", "3"])
    p = tmp_path / "S" / "ckpt_latest.pt"
    ck = torch.load(p, map_location="cpu", weights_only=False)
    ck["extra"] = {"data": ck["extra"]["data"]}
    torch.save(ck, p)
    capsys.readouterr()
    T.main(common(tmp_path / "S", data) + ["--stop-step", "4"])
    assert "warning:" not in capsys.readouterr().out



def test_branch_first_launch_checks_parent(tmp_path, trunk, capsys):
    """Neon R6/N1 item 2: the weights of a branch come from its parent, so the model arguments, init_seed and
    width_mult of the first launch must match the parent; a mismatch used to be recorded as the identity."""
    data, parent = trunk
    a = split_args(parent, 17)
    for extra, match in ((["--init-seed", "1"], "init_seed: parent 0, now 1"), (["--d-ff", "32"], "d_ff: parent 16"),
                         (["--width-mult", "2"], "width_mult: parent 1.0, now 2.0")):
        out = tmp_path / ("bad" + extra[0])
        with pytest.raises(SystemExit, match=match):
            T.main(common(out, data) + a + extra + ["--stop-step", "7"])
        assert not list(out.glob("*.pt"))
    capsys.readouterr()
    T.main(common(tmp_path / "A", data) + a + ["--stop-step", "7"])
    assert "warning:" not in capsys.readouterr().out
    ck = latest(tmp_path / "A")
    assert set(T.STRUCTURE_ARGS + T.INHERITED_ARGS) == set(ck["extra"]["identity_meta"]["parent_checked"])
    assert "identity_unverified" not in ck["extra"]
    # a parent without a stored identity (all current trunks) is checked against its saved args
    old = torch.load(parent, map_location="cpu", weights_only=False)
    old["extra"] = {"data": old["extra"]["data"]}
    old["args"]["init_seed"] = "1"
    p1 = tmp_path / "old_parent.pt"
    torch.save(old, p1)
    with pytest.raises(SystemExit, match="init_seed: parent 1, now 0"):
        T.main(common(tmp_path / "B1", data) + split_args(p1, 17) + ["--stop-step", "7"])
    # an arg the parent never saved cannot be checked: kept apart and reported at the first launch and every resume
    old["args"]["init_seed"] = "0"
    del old["args"]["width_mult"]
    torch.save(old, p1)
    capsys.readouterr()
    T.main(common(tmp_path / "B2", data) + split_args(p1, 17) + ["--stop-step", "7"])
    assert "width_mult" in capsys.readouterr().out
    ck = latest(tmp_path / "B2")
    assert "width_mult" not in ck["extra"]["identity"] and ck["extra"]["identity_unverified"] == {"width_mult": 1.0}
    T.main(common(tmp_path / "B2", data) + split_args(p1, 17) + ["--stop-step", "8"])
    assert "width_mult" in capsys.readouterr().out
    assert latest(tmp_path / "B2")["extra"]["identity_unverified"] == {"width_mult": 1.0}


def test_resume_checks_model_cfg_and_init_from_first(tmp_path, trunk):
    data, parent = trunk
    a = split_args(parent, 17)
    T.main(common(tmp_path / "A", data) + a + ["--stop-step", "7"])
    with pytest.raises(SystemExit, match="model arguments differ from the weights.*n_heads: model_cfg 2, now 4"):
        T.main(common(tmp_path / "A", data) + a + ["--n-heads", "4", "--stop-step", "9"])
    # a wrong --init-from is refused on its path, before it is hashed or unpickled
    junk = tmp_path / "probe.npz"
    np.savez(junk, x=np.zeros(3))
    with pytest.raises(SystemExit, match="init_from: saved"):
        T.main(common(tmp_path / "A", data) + split_args(junk, 17) + ["--stop-step", "9"])
    # the same parent reached through a symbolic link is the same parent
    link = tmp_path / "link"
    link.symlink_to(parent.parent, target_is_directory=True)
    T.main(common(tmp_path / "A", data) + split_args(link / parent.name, 17) + ["--stop-step", "8"])
    assert latest(tmp_path / "A")["step"] == 8


def test_old_checkpoint_relative_init_from(tmp_path, trunk, monkeypatch, capsys):
    """An old checkpoint whose args hold a relative --init-from: its directory is unknown, so the path is not
    compared (it used to be resolved against the current directory and refused); a non-checkpoint parent file
    is refused with a message."""
    data, parent = trunk
    T.main(common(tmp_path / "A", data) + split_args(parent, 17) + ["--stop-step", "7"])
    p = tmp_path / "A" / "ckpt_latest.pt"
    ck = torch.load(p, map_location="cpu", weights_only=False)
    ck["extra"] = {"data": ck["extra"]["data"]}
    ck["args"]["init_from"] = "trunk/step000006.pt"                 # launched from tmp_path
    torch.save(ck, p)
    (tmp_path / "elsewhere").mkdir()
    monkeypatch.chdir(tmp_path / "elsewhere")
    junk = tmp_path / "probe.npz"
    np.savez(junk, x=np.zeros(3))
    with pytest.raises(SystemExit, match="is not a checkpoint of this script"):
        T.main(common(tmp_path / "A", data) + split_args(junk, 17) + ["--stop-step", "8"])
    capsys.readouterr()
    T.main(common(tmp_path / "A", data) + split_args(parent, 17) + ["--stop-step", "8"])
    warn = [line for line in capsys.readouterr().out.splitlines() if line.startswith("warning:")]
    assert len(warn) == 1 and "init_from" in warn[0]
    ck = latest(tmp_path / "A")
    assert "init_from" not in ck["extra"]["identity"] and ck["extra"]["identity_unverified"]["init_from"] == str(parent)


def test_merged_identity_of_previous_version_is_demoted(tmp_path, trunk, capsys):
    """Checkpoints saved by the previous version: a rebuilt identity with the unchecked values merged in, and a
    branch identity stored without the parent check. Neither may count as verified."""
    data, parent = trunk
    a = split_args(parent, 17)
    T.main(common(tmp_path / "A", data) + a + ["--stop-step", "7"])
    p = tmp_path / "A" / "ckpt_latest.pt"
    ck = torch.load(p, map_location="cpu", weights_only=False)
    ck["extra"]["identity_meta"] = {"source": "rebuilt from saved args", "at_step": 7, "unchecked": ["parent_sha256"]}
    torch.save(ck, p)
    capsys.readouterr()
    T.main(common(tmp_path / "A", data) + a + ["--stop-step", "8"])
    assert "parent_sha256" in capsys.readouterr().out
    ex = latest(tmp_path / "A")["extra"]
    assert "parent_sha256" not in ex["identity"] and set(ex["identity_unverified"]) == {"parent_sha256"}
    ck = torch.load(p, map_location="cpu", weights_only=False)
    ck["extra"]["identity_meta"] = {"source": "first launch", "at_step": 6}          # no parent_checked
    ck["extra"]["identity"] |= {"parent_sha256": ex["identity_unverified"]["parent_sha256"]}
    ck["extra"].pop("identity_unverified")
    torch.save(ck, p)
    T.main(common(tmp_path / "A", data) + a + ["--stop-step", "9"])
    assert "init_seed" in capsys.readouterr().out
    ex = latest(tmp_path / "A")["extra"]
    assert set(ex["identity_unverified"]) == set(T.INHERITED_ARGS) and "parent_sha256" in ex["identity"]


def test_resume_after_parent_deleted(tmp_path, trunk, capsys):
    data, parent = trunk
    a = split_args(parent, 17)
    T.main(common(tmp_path / "A1", data) + a + ["--stop-step", "9"])
    T.main(common(tmp_path / "A2", data) + a + ["--stop-step", "7"])
    parent.unlink()
    capsys.readouterr()
    T.main(common(tmp_path / "A2", data) + a + ["--stop-step", "9"])
    warn = [line for line in capsys.readouterr().out.splitlines() if line.startswith("warning:")]
    assert len(warn) == 1 and all(k in warn[0] for k in T.PARENT_FIELDS) and "never verified" not in warn[0]
    c1, c2 = latest(tmp_path / "A1"), latest(tmp_path / "A2")
    assert_same_weights(c1, c2)
    assert c2["extra"]["identity"] == c1["extra"]["identity"]        # verified at the first launch: kept
    assert "identity_unverified" not in c2["extra"]


def test_expand_resume_with_changed_resume_args_is_bitwise(tmp_path, trunk):
    """An expand branch interrupted and resumed with other RESUME_ARGS (log / checkpoint intervals) gives the
    weights and optimizer state of an uninterrupted run; the launches are recorded in resume_history."""
    data, parent = trunk
    e = ["--init-from", str(parent), "--grow", "expand", "--noise-seed", "17"]
    T.main(common(tmp_path / "E1", data, log_every=2) + e + ["--stop-step", "11"])
    T.main(common(tmp_path / "E2", data, log_every=2) + e + ["--stop-step", "7"])
    T.main(common(tmp_path / "E2", data, log_every=3) + e + ["--ckpt-every", "2", "--stop-step", "11"])
    c1, c2 = latest(tmp_path / "E1"), latest(tmp_path / "E2")
    assert [len(b) for b in c2["model_cfg"]["ffn_blocks"]] == [2, 2]
    assert_same_weights(c1, c2)
    assert c1["extra"]["identity"] == c2["extra"]["identity"]
    h = c2["extra"]["resume_history"]
    assert [(x["kind"], x["log_every"], x["ckpt_every"]) for x in h] == [("branch", "2", "1000"), ("resume", "3", "2")]
    r2 = records(tmp_path / "E2")
    assert [r["step"] for r in r2] == [9] and r2[0]["steps_since_log"] == 3   # window 7-9 spans the two launches


def test_accumulate_propagates_nan():
    acc = T.new_window()
    for loss, g in ((2.0, 1.0), (float("nan"), float("nan")), (1.0, 3.0), (5.0, 0.5)):
        T.accumulate(acc, {"loss": loss, "grad_norm": g, "clipped": g > 1.0})
    assert acc["steps"] == 4 and acc["n_clipped"] == 1                   # NaN > clip is False, as in train_steps
    assert all(math.isnan(acc[k]) for k in ("max_grad_norm", "max_loss", "min_loss"))   # a diverged step stays visible


@pytest.mark.parametrize("workers", [0, 16])
def test_chunk_data_offset_reads_shifted_batches(tmp_path, workers):
    """get(t) with offset o is batch t + o of the offset-0 stream, also through the prefetch queue."""
    data = tmp_path / "train.bin"
    write_tokens(data)
    o = 7
    base = T.ChunkData([data], 16, 4, 0, workers=workers)
    shifted = T.ChunkData([data], 16, 4, 0, workers=workers, offset=o)
    assert shifted.n_batches == base.n_batches
    assert torch.equal(shifted.get(0), base.get(o))
    if workers:
        assert set(shifted.pending) == {o + 1, o + 2}        # prefetch keys are batch numbers, offset included
    for t in range(1, 12):                                   # in step order
        assert torch.equal(shifted.get(t), base.get(t + o)), t
    last = base.n_batches - 1 - o                            # bounds are checked on t + o
    assert torch.equal(shifted.get(last), base.get(last + o))
    with pytest.raises(IndexError, match=f"batch {base.n_batches} beyond the single pass"):
        shifted.get(last + 1)
    with pytest.raises(ValueError):
        T.ChunkData([data], 16, 4, 0, offset=-1)


def test_branch_with_data_offset_reads_shifted_stream_and_resumes_bitwise(tmp_path, trunk, capsys):
    data, parent = trunk
    a = split_args(parent, 17) + ["--data-offset", "5"]
    T.main(common(tmp_path / "A1", data) + a + ["--stop-step", "11"])
    T.main(common(tmp_path / "A2", data) + a + ["--stop-step", "7"])
    capsys.readouterr()
    T.main(common(tmp_path / "A2", data) + a + ["--stop-step", "11"])
    assert "warning:" not in capsys.readouterr().out
    c1, c2 = latest(tmp_path / "A1"), latest(tmp_path / "A2")
    assert_same_weights(c1, c2)
    assert c1["extra"]["identity"] == c2["extra"]["identity"] and c2["extra"]["identity"]["data_offset"] == 5
    assert "identity_unverified" not in c2["extra"]
    # the data signature does not hold the offset: the branch started from the offset-0 trunk
    assert c2["extra"]["data"] == torch.load(parent, map_location="cpu", weights_only=False)["extra"]["data"]
    # step t read batch t + 5 of the offset-0 stream: replay the grown checkpoint with an explicit shift
    model, opt, step, oc, _ = T.load(tmp_path / "A1" / "grown_step000006.pt", torch.device("cpu"))
    base = T.ChunkData([data], 16, 4, 0)
    shifted = type("Shifted", (), {"get": lambda self, k: base.get(k + 5)})()
    T.train_steps(model, opt, oc, shifted, step, 11, torch.device("cpu"))
    for k, v in model.state_dict().items():
        assert torch.equal(c1["model"][k], v), k
    # the same branch at offset 0 sees other batches
    T.main(common(tmp_path / "B", data) + split_args(parent, 17) + ["--stop-step", "11"])
    cb = latest(tmp_path / "B")
    assert any(not torch.equal(cb["model"][k], c1["model"][k]) for k in c1["model"])


def test_resume_refuses_changed_data_offset(tmp_path, trunk):
    data, parent = trunk
    out = tmp_path / "A"
    T.main(common(out, data) + split_args(parent, 17) + ["--data-offset", "5", "--stop-step", "7"])
    with pytest.raises(SystemExit, match="data_offset: saved 5, now 0"):
        T.main(common(out, data) + split_args(parent, 17) + ["--stop-step", "9"])
    with pytest.raises(SystemExit, match="data_offset: saved 5, now 6"):
        T.main(common(out, data) + split_args(parent, 17) + ["--data-offset", "6", "--stop-step", "9"])
    ck = latest(out)                                  # nothing was written by the refused launches
    assert ck["step"] == 7 and len(ck["extra"]["resume_history"]) == 1
    # a run from scratch (offset 0) cannot take an offset on resume either
    with pytest.raises(SystemExit, match="data_offset: saved 0, now 3"):
        T.main(common(tmp_path / "trunk", data) + ["--data-offset", "3", "--stop-step", "8"])
    with pytest.raises(SystemExit):
        T.main(common(tmp_path / "C", data) + ["--data-offset", "-1"])
    assert not (tmp_path / "C").exists()


def test_checkpoint_without_data_offset_counts_as_offset_zero(tmp_path, trunk, capsys):
    """Checkpoints written before --data-offset existed ran with offset 0: (a) no stored identity and no data_offset
    in the saved args; (b) a stored identity without the key. Both resume as verified offset 0 (no warning, not in
    identity_unverified) and refuse another offset. (c) A branch from such a parent may take any offset."""
    data, parent = trunk
    a = split_args(parent, 17)
    T.main(common(tmp_path / "ref", data) + a + ["--stop-step", "9"])
    ref = latest(tmp_path / "ref")

    def strip(p: Path, keep_identity: bool) -> None:
        ck = torch.load(p, map_location="cpu", weights_only=False)
        del ck["args"]["data_offset"]
        if keep_identity:
            del ck["extra"]["identity"]["data_offset"]
        else:
            ck["extra"] = {"data": ck["extra"]["data"]}
        torch.save(ck, p)

    for case, keep_identity in (("a", False), ("b", True)):
        out = tmp_path / case
        T.main(common(out, data) + a + ["--stop-step", "7"])
        strip(out / "ckpt_latest.pt", keep_identity)
        with pytest.raises(SystemExit, match="data_offset: saved 0, now 2"):
            T.main(common(out, data) + a + ["--data-offset", "2", "--stop-step", "9"])
        capsys.readouterr()
        T.main(common(out, data) + a + ["--stop-step", "9"])
        warn = [line for line in capsys.readouterr().out.splitlines() if line.startswith("warning:")]
        ck = latest(out)
        ex = ck["extra"]
        assert ex["identity"]["data_offset"] == 0
        assert "data_offset" not in ex.get("identity_unverified", {})
        assert "data_offset" not in ex["identity_meta"].get("unchecked", [])
        assert_same_weights(ref, ck)
        if keep_identity:                             # (b): nothing else is missing either
            assert not warn and "identity_unverified" not in ex and ex["identity"] == ref["extra"]["identity"]
        else:                                         # (a): only the parent fingerprint, never saved in args
            assert len(warn) == 1 and "data_offset" not in warn[0]
            assert set(ex["identity_meta"]["unchecked"]) == set(T.PARENT_FIELDS)
    # (a) for a run from scratch: no warning at all
    T.main(common(tmp_path / "S", data) + ["--stop-step", "3"])
    strip(tmp_path / "S" / "ckpt_latest.pt", keep_identity=False)
    capsys.readouterr()
    T.main(common(tmp_path / "S", data) + ["--stop-step", "4"])
    assert "warning:" not in capsys.readouterr().out
    ex = latest(tmp_path / "S")["extra"]
    assert ex["identity"]["data_offset"] == 0 and "identity_unverified" not in ex
    # (c) a branch with an offset from a parent written before --data-offset existed
    old = tmp_path / "old_parent.pt"
    old.write_bytes(parent.read_bytes())
    strip(old, keep_identity=False)
    capsys.readouterr()
    T.main(common(tmp_path / "C", data) + split_args(old, 17) + ["--data-offset", "5", "--stop-step", "7"])
    T.main(common(tmp_path / "C", data) + split_args(old, 17) + ["--data-offset", "5", "--stop-step", "8"])
    assert "warning:" not in capsys.readouterr().out
    ex = latest(tmp_path / "C")["extra"]
    assert ex["identity"]["data_offset"] == 5 and "identity_unverified" not in ex
    with pytest.raises(SystemExit, match="data_offset: saved 5, now 0"):
        T.main(common(tmp_path / "C", data) + split_args(old, 17) + ["--stop-step", "9"])
