"""Resume identity and per-step clipping statistics of emergence.train (CPU, float32)."""
import json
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
    assert c2["extra"]["identity"] == c1["extra"]["identity"]
    assert c2["extra"]["clip_stats"]["total"]["since_step"] == 7
    # a run from scratch has no parent: nothing is left unchecked
    T.main(common(tmp_path / "S", data) + ["--stop-step", "3"])
    p = tmp_path / "S" / "ckpt_latest.pt"
    ck = torch.load(p, map_location="cpu", weights_only=False)
    ck["extra"] = {"data": ck["extra"]["data"]}
    torch.save(ck, p)
    capsys.readouterr()
    T.main(common(tmp_path / "S", data) + ["--stop-step", "4"])
    assert "warning:" not in capsys.readouterr().out
