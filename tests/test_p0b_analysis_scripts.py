"""Tests for the Phase 0b analysis scripts on tiny CPU models: scripts/p0b_divergence.py (split record and
output identity), scripts/report_p0b_runs.py (log de-duplication by step) and scripts/p0b_drift.py (E / E'
old-neuron drift rho_old)."""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

REPO = Path(__file__).resolve().parents[1]
for sub in ("src", "scripts"):
    sys.path.insert(0, str(REPO / sub))
import p0b_divergence as pdv  # noqa: E402
import p0b_drift  # noqa: E402
import report_p0b_runs as rpr  # noqa: E402
from emergence import train as T  # noqa: E402
from emergence.grow import expand, split  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer  # noqa: E402

TINY = dict(vocab_size=97, d_model=32, n_layers=2, n_heads=2, d_ff=16, ctx=16)
OC = OptimConfig(total_steps=20)
LENGTHS = np.array([12, 9, 16, 5, 14, 11])


def tiny(seed=0, **kw):
    m = Transformer(ModelConfig(**(TINY | kw)))
    m.init_weights(torch.Generator().manual_seed(seed))
    return m.eval()


def save_ckpt(path: Path, model, opt, grow: str, step: int = 7) -> Path:
    # args as train.py stores them: every value a string
    T.save(path, model, opt, step, OC, {"grow": grow, "init_from": "trunk/step000007.pt"})
    return path


def split_ckpt(path: Path, noise_seed: int = 3) -> Path:
    m = tiny()
    opt = split(m, build_optimizer(m, OC), OC, [0, 1], eps_rel=0.05, noise_seed=noise_seed)
    return save_ckpt(path, m, opt, "split")


def make_probe(path: Path, seed: int = 0) -> Path:
    g = np.random.default_rng(seed)
    np.savez(path, tokens=g.integers(1, TINY["vocab_size"], (len(LENGTHS), TINY["ctx"])).astype(np.uint16),
             lengths=LENGTHS)
    return path


def run_div(monkeypatch, ckpts, probe, out, num_tokens=10_000):
    argv = ["p0b_divergence.py", "--ckpts", *map(str, ckpts), "--probes", str(probe), "--out", str(out),
            "--num-tokens", str(num_tokens), "--batch-size", "4", "--device", "cpu"]
    monkeypatch.setattr(sys, "argv", argv)
    pdv.main()


# ---- p0b_divergence: split record ----

@pytest.mark.parametrize("grow, match", [("none", "no split record"),           # B: even width 16, unsplit
                                         ("split", "expects one block of width 32")])   # record mislabelled
def test_divergence_refuses_unsplit_even_width(tmp_path, monkeypatch, grow, match):
    m = tiny()
    assert all(len(b.ffn.up_w) == 1 and b.ffn.width % 2 == 0 for b in m.blocks)   # passed the old check
    (tmp_path / "B").mkdir()
    ck = save_ckpt(tmp_path / "B" / "step000010.pt", m, build_optimizer(m, OC), grow)
    with pytest.raises(SystemExit, match=match):
        run_div(monkeypatch, [ck], make_probe(tmp_path / "probe.npz"), tmp_path / "out")
    assert not list((tmp_path / "out").glob("*.npz"))


def test_divergence_refuses_expanded(tmp_path, monkeypatch):
    m = tiny()
    opt = expand(m, build_optimizer(m, OC), OC, [0, 1], n_new=16, seed=1, step=7, warmup_len=1)
    (tmp_path / "E").mkdir()
    ck = save_ckpt(tmp_path / "E" / "step000010.pt", m, opt, "expand")
    with pytest.raises(SystemExit, match="no split record"):
        run_div(monkeypatch, [ck], make_probe(tmp_path / "probe.npz"), tmp_path / "out")


def test_split_parent_width_from_record(tmp_path):
    ck = split_ckpt(tmp_path / "a.pt")
    assert pdv.split_parent_width(torch.load(ck, weights_only=False), ck) == TINY["d_ff"]


# ---- p0b_divergence: reuse only with a matching identity ----

def test_divergence_output_identity_and_reuse(tmp_path, monkeypatch):
    (tmp_path / "center").mkdir()
    ck = split_ckpt(tmp_path / "center" / "step000010.pt")
    probe, out = make_probe(tmp_path / "probe.npz"), tmp_path / "out"
    run_div(monkeypatch, [ck], probe, out)
    f = out / "center__step000010__probe.npz"
    z = np.load(f)
    assert z["D"].shape == (2, 16) and int(z["n_tokens"]) == LENGTHS.sum()
    assert int(z["ckpt_step"]) == 7 and int(z["ckpt_size"]) == ck.stat().st_size
    assert z["probe_sha256"].item() == pdv.file_identity(probe, "probe_")["probe_sha256"]
    assert not list(out.glob("*.tmp.npz"))
    before = f.read_bytes()
    run_div(monkeypatch, [ck], probe, out)                       # same inputs: reused, not recomputed
    assert f.read_bytes() == before

    with pytest.raises(SystemExit, match="n_tokens"):            # fewer rows: 12 + 9 tokens
        run_div(monkeypatch, [ck], probe, out, num_tokens=15)
    make_probe(probe, seed=1)                                     # same path and lengths, other tokens
    with pytest.raises(SystemExit, match="probe_sha256"):
        run_div(monkeypatch, [ck], probe, out)
    make_probe(probe, seed=0)
    run_div(monkeypatch, [ck], probe, out)                       # original probe back: reused again
    split_ckpt(ck, noise_seed=4)                                  # same path and size, other weights
    with pytest.raises(SystemExit, match="ckpt_sha256"):
        run_div(monkeypatch, [ck], probe, out)
    assert f.read_bytes() == before


def test_divergence_legacy_output(tmp_path, monkeypatch, capsys):
    (tmp_path / "center").mkdir()
    ck = split_ckpt(tmp_path / "center" / "step000010.pt")
    probe, out = make_probe(tmp_path / "probe.npz"), tmp_path / "out"
    out.mkdir()
    f = out / "center__step000010__probe.npz"
    np.savez(f, **{k: np.zeros((2, 16)) for k in pdv.OUTPUT_KEYS if k != "n_tokens"},
             n_tokens=np.array(int(LENGTHS.sum())))                         # old format: no identity
    run_div(monkeypatch, [ck], probe, out)
    assert "reused_unverified_legacy" in capsys.readouterr().out
    assert "ckpt_sha256" not in np.load(f).files
    with pytest.raises(SystemExit, match="n_tokens"):
        run_div(monkeypatch, [ck], probe, out, num_tokens=15)
    t = ck.stat().st_mtime
    os.utime(f, (t - 100, t - 100))                              # checkpoint rewritten after the output
    with pytest.raises(SystemExit, match="older than its checkpoint"):
        run_div(monkeypatch, [ck], probe, out)


# ---- report_p0b_runs: read_log de-duplication ----

def rec(step, loss):
    return {"step": step, "loss": loss, "lr": 1e-3, "grad_norm": 0.5, "grad_norm_plain": 0.5, "clipped": False,
            "sec_per_step": 0.1}


def test_read_log_dedup_keeps_last(tmp_path):
    # logged 50..150, then resumed from a step-50 checkpoint: 100 and 150 are logged again
    recs = [rec(50, 5.0), rec(100, 4.0), rec(150, 3.0), rec(100, 4.1), rec(150, 3.1), rec(200, 2.0)]
    p = tmp_path / "log.jsonl"
    p.write_text("\n".join(json.dumps(r) for r in recs) + "\n\n")
    got, n_dup = rpr.read_log(p)
    assert n_dup == 2
    assert [r["step"] for r in got] == [50, 100, 150, 200]
    assert [r["loss"] for r in got] == [5.0, 4.1, 3.1, 2.0]
    assert "去掉 2 条重复记录（x 2）" in rpr.dedup_line({"x": 2, "y": 0})
    assert rpr.dedup_line({"x": 0}).endswith("去掉 0 条重复记录。")


def test_branch_runs_reports_dedup(tmp_path):
    d = tmp_path / "seed0" / "center"
    d.mkdir(parents=True)
    recs = [rec(s, 5.0 - s / 100) for s in range(50, 450, 50)] + [rec(300, 9.9), rec(350, 9.9), rec(400, 1.0)]
    (d / "log.jsonl").write_text("\n".join(json.dumps(r) for r in recs))
    md = "\n".join(rpr.branch_runs(tmp_path))
    js = json.loads((tmp_path / "p0b_runs.json").read_text())
    r = js["seed0"]["runs"]["center"]
    assert r["n_dup_dropped"] == 3 and r["first_step"] == 50 and r["last_step"] == 400
    assert "去掉 3 条重复记录（seed0/center 3）" in md


# ---- p0b_drift: E / E' ----

def acts(model, probe):
    """Post-GELU activations of every layer over all probe tokens, one row at a time without padding."""
    out = [[] for _ in model.blocks]
    with torch.no_grad():
        for toks, n in zip(probe["tokens"], probe["lengths"]):
            for blk in model.blocks:
                blk.ffn.capture = []
            model(torch.from_numpy(toks[:n].astype(np.int64))[None])
            for l, blk in enumerate(model.blocks):
                out[l].append(blk.ffn.capture[0][0].double().numpy())
                blk.ffn.capture = None
    return [np.concatenate(x) for x in out]


def expanded_child(parent, drift: float):
    child = Transformer(ModelConfig(**json.loads(json.dumps(parent.cfg.to_dict()))))
    child.load_state_dict(parent.state_dict())
    expand(child, build_optimizer(child, OC), OC, [0, 1], n_new=16, seed=1, step=7, warmup_len=1)
    g = torch.Generator().manual_seed(2)
    with torch.no_grad():
        for blk in child.blocks:
            # old rows drift; new columns become nonzero, so later layers' old neurons also see the new ones
            blk.ffn.up_w[0] += drift * torch.randn(blk.ffn.up_w[0].shape, generator=g)
            blk.ffn.down_w[1] += drift * torch.randn(blk.ffn.down_w[1].shape, generator=g)
    return child.eval()


def test_drift_expanded_rho_old_matches_hand_computation(tmp_path):
    parent = tiny()
    probe = dict(np.load(make_probe(tmp_path / "probe.npz")))
    child = expanded_child(parent, drift=0.05)
    assert [[w.shape[0] for w in b.ffn.up_w] for b in child.blocks] == [[16, 16], [16, 16]]
    res = p0b_drift.measure(parent, child, probe, 10_000, 4, torch.device("cpu"), "expand")
    ap, ac = acts(parent, probe), acts(child, probe)
    n = 16
    want = np.array([[np.corrcoef(ap[l][:, j], ac[l][:, j])[0, 1] for j in range(n)] for l in range(2)])
    assert np.isfinite(want).all() and (1 - want).max() > 1e-3          # the old neurons did drift
    np.testing.assert_allclose(res["rho_1"], want, atol=1e-5)
    np.testing.assert_allclose(res["freq_parent"], np.stack([(a > 0).mean(0) for a in ap]), atol=1e-12)
    assert res["rho_1"].shape == (2, n) and np.isnan(res["rho_2"]).all() and np.isnan(res["c_12"]).all()
    assert int(res["n_tokens"]) == LENGTHS.sum()
    assert sorted(res) == ["c_12", "freq_parent", "n_tokens", "rho_1", "rho_2"]    # same fields as B


def test_drift_expanded_at_growth_is_parent():
    parent = tiny()
    probe = {"tokens": np.random.default_rng(0).integers(1, 97, (6, 16)).astype(np.uint16), "lengths": LENGTHS}
    res = p0b_drift.measure(parent, expanded_child(parent, drift=0.0), probe, 10_000, 4, torch.device("cpu"), "expand")
    np.testing.assert_allclose(res["rho_1"], 1.0, atol=1e-6)            # zero new columns: old neurons unchanged


def test_drift_refuses_other_layouts():
    parent = tiny()
    half = tiny(d_ff=8)
    expand(half, build_optimizer(half, OC), OC, [0, 1], n_new=8, seed=1, step=7, warmup_len=1)
    assert half.blocks[0].ffn.width == 16                               # width n, but not B's layout
    probe = {"tokens": np.ones((1, 4), dtype=np.uint16), "lengths": np.array([4])}
    with pytest.raises(SystemExit, match="expects"):
        p0b_drift.measure(parent, half, probe, 10, 1, torch.device("cpu"), "expand")



# ---- p0b_divergence: legacy outputs also checked against the probe; damaged outputs refused with a message ----

def test_divergence_legacy_output_older_than_probe(tmp_path, monkeypatch):
    (tmp_path / "center").mkdir()
    ck = split_ckpt(tmp_path / "center" / "step000010.pt")
    probe, out = make_probe(tmp_path / "probe.npz"), tmp_path / "out"
    out.mkdir()
    f = out / "center__step000010__probe.npz"
    np.savez(f, **{k: np.zeros((2, 16)) for k in pdv.OUTPUT_KEYS if k != "n_tokens"},
             n_tokens=np.array(int(LENGTHS.sum())))
    t = f.stat().st_mtime
    make_probe(probe, seed=1)                                       # same path and token count, other tokens
    os.utime(probe, (t + 100, t + 100))
    with pytest.raises(SystemExit, match="older than its probe"):
        run_div(monkeypatch, [ck], probe, out)


@pytest.mark.parametrize("damage, match", [("garbage", "unreadable"), ("truncated", "unreadable"),
                                           ("no_half", "incomplete, no D_half0"),
                                           ("no_ident", "incomplete, no ckpt_step")])
def test_divergence_damaged_output_is_refused(tmp_path, monkeypatch, damage, match):
    (tmp_path / "center").mkdir()
    ck = split_ckpt(tmp_path / "center" / "step000010.pt")
    probe, out = make_probe(tmp_path / "probe.npz"), tmp_path / "out"
    run_div(monkeypatch, [ck], probe, out)
    f = out / "center__step000010__probe.npz"
    with np.load(f) as z:
        full = {k: z[k] for k in z.files}
    if damage == "garbage":
        f.write_bytes(b"not an npz")
    elif damage == "truncated":
        f.write_bytes(f.read_bytes()[: f.stat().st_size // 2])
    else:
        drop = "D_half0" if damage == "no_half" else "ckpt_step"
        np.savez(f, **{k: v for k, v in full.items() if k != drop})
    with pytest.raises(SystemExit, match=match):
        run_div(monkeypatch, [ck], probe, out)


# ---- p0b_drift: kind of checkpoint from its growth record ----

def run_drift(monkeypatch, parent, ckpts, probe, out):
    argv = ["p0b_drift.py", "--parent", str(parent), "--ckpts", *map(str, ckpts), "--probe", str(probe),
            "--out", str(out), "--num-tokens", "10000", "--batch-size", "4", "--device", "cpu"]
    monkeypatch.setattr(sys, "argv", argv)
    p0b_drift.main()


def test_drift_uses_growth_record(tmp_path, monkeypatch):
    """Neon R6/N1 item 4: a model trained from scratch at width 2n (group C: grow none, one block of 2n per layer)
    has the layout of a split and used to be measured as one; the recorded grow decides now."""
    probe = make_probe(tmp_path / "probe.npz")
    m = tiny()
    parent = save_ckpt(tmp_path / "trunk.pt", m, build_optimizer(m, OC), "none")
    for d in ("C", "center"):
        (tmp_path / d).mkdir()
    c = tiny(seed=1, d_ff=32)
    c_ck = save_ckpt(tmp_path / "C" / "step000010.pt", c, build_optimizer(c, OC), "none")
    with pytest.raises(SystemExit, match="grow='none', FFN blocks \\[\\[32\\], \\[32\\]\\]"):
        run_drift(monkeypatch, parent, [c_ck], probe, tmp_path / "out")
    assert not list((tmp_path / "out").glob("*.npz"))
    run_drift(monkeypatch, parent, [split_ckpt(tmp_path / "center" / "step000010.pt")], probe, tmp_path / "out")
    with np.load(tmp_path / "out" / "center__step000010__probe.npz") as z:
        assert np.isfinite(z["c_12"]).all() and np.isfinite(z["rho_2"]).all()


def test_drift_refuses_mismatched_parent_and_layers():
    probe = {"tokens": np.ones((1, 4), dtype=np.uint16), "lengths": np.array([4])}
    parent = tiny()
    with pytest.raises(SystemExit, match="layers"):                    # zip would truncate to the parent's 2
        p0b_drift.measure(parent, tiny(n_layers=3), probe, 10, 1, torch.device("cpu"), "none")
    grown = tiny(d_ff=8)
    expand(grown, build_optimizer(grown, OC), OC, [0, 1], n_new=8, seed=1, step=7, warmup_len=1)
    with pytest.raises(SystemExit, match="expects a parent with one FFN block"):
        p0b_drift.measure(grown, parent, probe, 10, 1, torch.device("cpu"), "none")
    with pytest.raises(SystemExit, match="grow=None"):                  # no growth record at all
        p0b_drift.measure(parent, tiny(), probe, 10, 1, torch.device("cpu"), None)
