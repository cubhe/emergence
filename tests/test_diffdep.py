"""CPU synthetic checks for the PLAN 2h interventions (scripts/p0b_diffdep.py, scripts/report_p0b_diffdep.py)."""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pytest
import torch
import torch.nn.functional as F

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import p0b_diffdep as dd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_gain_stats as gst  # noqa: E402
import report_p0b_diffdep as rep  # noqa: E402
from analyze_p0b import effective  # noqa: E402
from emergence.grow import split  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer  # noqa: E402

CFG = ModelConfig(vocab_size=37, d_model=16, n_heads=2, n_layers=2, d_ff=8, ctx=16)
N, OC = CFG.d_ff, OptimConfig(lr=0.002)
TOKENS = np.random.default_rng(5).integers(0, 37, (6, 12)).astype(np.int32)
MASKS = np.zeros((2, N), dtype=bool)
MASKS[0, [0, 2, 5]] = MASKS[1, [1, 3, 4, 6, 7]] = True


@pytest.fixture(autouse=True)
def first_target(monkeypatch):
    monkeypatch.setattr(dd, "FIRST_TARGET", 4)


@pytest.fixture(autouse=True)
def one_thread():
    """Bitwise-repeatable CPU results (a busy node can otherwise change the BLAS threading between runs)."""
    n = torch.get_num_threads()
    torch.set_num_threads(1)
    yield
    torch.set_num_threads(n)


def trunk(seed):
    m = Transformer(ModelConfig(**CFG.to_dict()))
    m.init_weights(torch.Generator().manual_seed(seed))
    return m


def split_model(seed=0, noise_seed=1000, spread=0.0):
    """Clone split of every layer (function preserving); spread > 0 then moves the second copies' inputs."""
    m = trunk(seed)
    split(m, build_optimizer(m, OC), OC, list(range(CFG.n_layers)), 0.05, noise_seed)
    g = torch.Generator().manual_seed(noise_seed + 1)
    with torch.no_grad():
        for blk in m.blocks:
            for p in (blk.ffn.up_w[0], blk.ffn.up_b[0]):
                p[N:] += spread * torch.randn(p[N:].shape, generator=g)
    return m.eval().requires_grad_(False)


def hooked_nll(model, edits):
    """p0b_gain_scores.score with FFN outputs replaced: edits[layer](z, h, w2, b2) -> output."""
    handles = []
    for layer, f in edits.items():
        def hook(mod, inp, out, f=f):
            w1, b1, w2 = mod.weights()
            z = F.linear(inp[0], w1, b1)
            return f(z, F.gelu(z), w2, mod.down_b)
        handles.append(model.blocks[layer].ffn.register_forward_hook(hook))
    try:
        return gs.score(model, TOKENS)[0]
    finally:
        for h in handles:
            h.remove()


def clean_diffs(model):
    for blk in model.blocks:
        blk.ffn.capture = []
    try:
        gs.score(model, TOKENS)
        return [blk.ffn.capture[0][..., :N] - blk.ffn.capture[0][..., N:] for blk in model.blocks]
    finally:
        for blk in model.blocks:
            blk.ffn.capture = None


def term(h, w2, eff):
    """Sum over effective pairs of (a1 - a2)(v1 - v2) / 2."""
    j = torch.as_tensor(np.flatnonzero(eff))
    return 0.5 * (h[..., j] - h[..., j + N]) @ (w2[:, j] - w2[:, j + N]).t()


def edit_a(layer):
    def f(z, h, w2, b2):
        h = h.clone()
        for j in np.flatnonzero(MASKS[layer]):
            h[..., j] = h[..., j + N] = (h[..., j] + h[..., j + N]) / 2
        return F.linear(h, w2, b2)
    return f


def edit_c(layer, d_clean, source):
    def f(z, h, w2, b2):
        h, d = h.clone(), d_clean[layer][source]
        for j in np.flatnonzero(MASKS[layer]):
            m = (h[..., j] + h[..., j + N]) / 2
            h[..., j], h[..., j + N] = m + d[..., j] / 2, m - d[..., j] / 2
        return F.linear(h, w2, b2)
    return f


def edit_d(layer, batch):
    u = torch.cat([dd.unit_noise((len(TOKENS[s:s + batch]), TOKENS.shape[1] - 1, CFG.d_model), layer, b, "cpu")
                   for b, s in enumerate(range(0, len(TOKENS), batch))])

    def f(z, h, w2, b2):
        t = term(h, w2, MASKS[layer])
        return F.linear(h, w2, b2) - t + t.norm(dim=-1, keepdim=True) * u
    return f


def merged_model(model, layers):
    """Explicit model in which every effective pair of the given layers is one unit (mean input, v1 + v2)."""
    cfg = ModelConfig(**model.cfg.to_dict())
    state = {k: v.clone() for k, v in model.state_dict().items()}
    for layer in layers:
        eff = np.flatnonzero(MASKS[layer])
        keep = np.concatenate([np.flatnonzero(~MASKS[layer]), np.flatnonzero(~MASKS[layer]) + N])
        pre = f"blocks.{layer}.ffn."
        w, b, v = state[pre + "up_w.0"], state[pre + "up_b.0"], state[pre + "down_w.0"]
        state[pre + "up_w.0"] = torch.cat([w[keep], (w[eff] + w[eff + N]) / 2])
        state[pre + "up_b.0"] = torch.cat([b[keep], (b[eff] + b[eff + N]) / 2])
        state[pre + "down_w.0"] = torch.cat([v[:, keep], v[:, eff] + v[:, eff + N]], 1)
        cfg.ffn_blocks[layer] = [len(keep) + len(eff)]
    m = Transformer(cfg)
    m.load_state_dict(state)
    return m.eval()


@pytest.mark.parametrize("batch", [4, 32])
def test_conditions_match_explicit_references(batch):
    model = split_model(spread=0.3)
    nll, sums, source = dd.score_conditions(model, TOKENS, MASKS, N, "cpu", batch=batch)
    clean = gs.score(model, TOKENS)[0]
    if batch == 32:      # the same batches as p0b_gain_scores.score: bitwise the same forward
        np.testing.assert_array_equal(nll["clean"], clean)
    np.testing.assert_allclose(nll["clean"], clean, rtol=0, atol=1e-6)
    d_clean = clean_diffs(model)
    for name, layers in dd.layer_sets(CFG.n_layers).items():
        refs = dict(a=hooked_nll(model, {l: edit_a(l) for l in layers}),
                    b=gs.score(merged_model(model, layers), TOKENS)[0],
                    c=hooked_nll(model, {l: edit_c(l, d_clean, source) for l in layers}),
                    d=hooked_nll(model, {l: edit_d(l, batch) for l in layers}))
        for kind, ref in refs.items():
            got = nll[f"{kind}_{name}"]
            assert got.dtype == np.float32 and got.shape == (6, 11)
            np.testing.assert_allclose(got, ref, rtol=0, atol=1e-5, err_msg=f"{kind}_{name}")
            assert np.abs(got - clean).max() > 1e-4, f"{kind}_{name} had no effect"
    # sums of squares over positions predicting targets >= FIRST_TARGET, single-layer runs
    for layer in range(CFG.n_layers):
        blk, cap = model.blocks[layer], []
        hook = blk.ffn.register_forward_hook(lambda mod, inp, out: cap.append((inp[0], out)))
        try:
            gs.score(model, TOKENS)
        finally:
            hook.remove()
        w1, b1, w2 = blk.ffn.weights()
        t = term(F.gelu(F.linear(cap[0][0], w1, b1)), w2, MASKS[layer])[:, 3:]
        y = cap[0][1][:, 3:]
        s = sums[f"a_L{layer}"][layer]
        np.testing.assert_allclose(s[:2], [float(y.square().sum()), float(t.square().sum())], rtol=1e-5)
        assert s[2] == pytest.approx(s[1], rel=1e-5) and s[3] == 6 * 8
        r = dd.rms_ratios(sums, dd.layer_sets(CFG.n_layers))[f"a_L{layer}"][str(layer)]
        assert r["diff"] == pytest.approx(np.sqrt(s[1] / s[0])) and r["n_positions"] == 48
        assert r["ffn_rms"] == pytest.approx(float(y.square().sum(-1).mean().sqrt()), rel=1e-5)
        assert sums[f"d_L{layer}"][layer][1] == pytest.approx(s[1], rel=1e-5)
        assert not sums[f"a_L{layer}"][1 - layer].any()


def test_d_adds_a_vector_of_the_removed_norm():
    model = split_model(spread=0.3)
    pairs = dd.Pairs(model.blocks[0].ffn, N, MASKS[0], "cpu")
    w1, b1, w2 = model.blocks[0].ffn.weights()
    z = torch.randn(3, 5, CFG.d_model) @ w1.t() + b1
    h = F.gelu(z)
    y = F.linear(h, w2, model.blocks[0].ffn.down_b)
    u = dd.unit_noise((3, 5, CFG.d_model), 0, 0, "cpu")
    new, removed = dd.intervene("d", z, h, y, pairs, u=u)
    torch.testing.assert_close(removed, term(h, w2, MASKS[0]))
    torch.testing.assert_close((new - y + removed).norm(dim=-1), removed.norm(dim=-1))
    torch.testing.assert_close(u.norm(dim=-1), torch.ones(3, 5))
    torch.testing.assert_close(u, dd.unit_noise((3, 5, CFG.d_model), 0, 0, "cpu"), rtol=0, atol=0)
    assert not torch.equal(u, dd.unit_noise((3, 5, CFG.d_model), 1, 0, "cpu"))
    assert not torch.equal(u, dd.unit_noise((3, 5, CFG.d_model), 0, 1, "cpu"))
    with pytest.raises(ValueError, match="unknown"):
        dd.intervene("e", z, h, y, pairs)


def test_identical_copies_give_zero_change():
    """Right after the split the copies' inputs are equal: every condition leaves the NLL unchanged."""
    model = split_model()
    nll, _, _ = dd.score_conditions(model, TOKENS, np.ones((2, N), dtype=bool), N, "cpu", batch=4)
    check, passed = dd.zero_check(nll)
    assert passed and len(check) == 4 * 3
    assert max(c["max_abs"] for c in check.values()) == 0.0
    nll, _, _ = dd.score_conditions(split_model(spread=0.3), TOKENS, np.ones((2, N), dtype=bool), N, "cpu", batch=4)
    check, passed = dd.zero_check(nll)
    assert not passed


def test_atrophied_pairs_are_left_alone():
    model = split_model(spread=0.3)
    nll, sums, _ = dd.score_conditions(model, TOKENS, np.zeros((2, N), dtype=bool), N, "cpu", batch=4)
    for name, x in nll.items():
        np.testing.assert_array_equal(x, nll["clean"], err_msg=name)
    assert all((s[:, 1:3] == 0).all() for s in sums.values())


def test_batch_derangement():
    src = dd.batch_derangement(70, 32, seed=0)
    assert (src != np.arange(70)).all()
    assert (src // 32 == np.arange(70) // 32).all()
    for start in (0, 32, 64):
        block = src[start:start + 32] - start
        assert sorted(block) == list(range(len(block)))
        i, seen = 0, set()
        while i not in seen:      # one cycle through the whole batch
            seen.add(i)
            i = block[i]
        assert len(seen) == len(block)
    np.testing.assert_array_equal(src, dd.batch_derangement(70, 32, seed=0))
    assert not np.array_equal(src, dd.batch_derangement(70, 32, seed=1))
    with pytest.raises(ValueError, match="batch of one"):
        dd.batch_derangement(65, 32)


def test_group_labels_follow_2e():
    tokens = np.array([[1, 2, 1, 3, 1, 4, 5, 3]] * 2, dtype=np.int32)
    freq = np.zeros(37, dtype=np.int64)
    freq[[1, 2, 3, 4, 5]] = [500_000, 50_000, 5_000, 100, 444_900]
    distance, frequency = dd.group_labels(tokens, freq)
    full = gst.distance_bins(tokens)
    np.testing.assert_array_equal(distance, full[:, 3:])
    # targets 4..7 are tokens 1, 4, 5, 3 with ppm 5e5, 100, 4.449e5, 5000
    np.testing.assert_array_equal(frequency, [[3, 2, 3, 3]] * 2)
    np.testing.assert_array_equal(distance, [[1, 0, 0, 1]] * 2)


def test_summarize_bootstrap_and_shares():
    rng = np.random.default_rng(1)
    values = rng.normal(0.1, 1, (5, 6))
    distance = rng.integers(0, 3, (5, 6))
    frequency = rng.integers(0, 3, (5, 6))       # the top frequency group stays empty
    weights = rng.exponential(size=(7, 5))
    s = dd.summarize(values, distance, frequency, weights)
    assert s["all"]["mean"] == pytest.approx(values.mean())
    assert s["all"]["damage_share"] == pytest.approx(1)
    w = weights[:, :, None]
    boot = (w * values).sum(axis=(1, 2)) / (w * np.ones_like(values)).sum(axis=(1, 2))
    assert s["all"]["ci"] == pytest.approx(np.quantile(boot, [0.025, 0.975]).tolist())
    for field, labels in (("distances", distance), ("frequencies", frequency)):
        rows = s[field]
        assert sum(r["contribution"] for r in rows) == pytest.approx(values.mean())
        assert sum(r["damage_share"] for r in rows) == pytest.approx(1)
        for g, r in enumerate(rows):
            m = labels == g
            assert r["n"] == m.sum()
            if not m.any():
                assert r["mean"] is None and r["ci"] is None and r["contribution"] == 0
                continue
            assert r["mean"] == pytest.approx(values[m].mean())
            assert r["damage_share"] == pytest.approx(values[m].sum() / values.sum())
            boot = (w * values * m).sum(axis=(1, 2)) / (w * m).sum(axis=(1, 2))
            assert r["ci"] == pytest.approx(np.quantile(boot, [0.025, 0.975]).tolist())
    assert [r["group"] for r in s["frequencies"]] == list(gst.FREQUENCIES)


def test_parse_steps():
    assert dd.parse_steps("15259") == (15259,)
    assert dd.parse_steps("5341,15259") == (5341, 15259)
    for bad in ("", "15259,15259", "4578", "7630", "a"):
        with pytest.raises(Exception):
            dd.parse_steps(bad)


# ----------------------------------------------------------------------------- synthetic run tree

def _save(path, model, branch, seed, step, sig, trunk_path, data, noise):
    grow = "none" if branch == "B" else "split" if branch.startswith("center") else "expand"
    model_cfg = model.cfg.to_dict()
    oc = OC.to_dict()
    args = dict(out=path.parent, train_data=data / "train", init_seed=seed, noise_seed=noise,
                init_from=None if path == trunk_path else trunk_path, grow=grow, split_eps=0.05,
                split_mode="perp", split_delta=0.0, reset_moments=False, width_mult=1.0,
                expand_keep_old_lr=branch == "E_prime", new_warmup_frac=0.01)
    args = {k: str(v) for k, v in (args | sig | model_cfg | oc).items()}
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(dict(args=args, model_cfg=model_cfg, model=model.state_dict(), extra={"data": sig},
                    optim_cfg=oc, step=step), path)


def _tree(tmp_path, monkeypatch, grown_spread=0.0):
    """Two seeds, growth at step 1, analysis steps 2 and 3; 2e outputs made by p0b_gain_scores.run."""
    monkeypatch.setattr(gs, "CFG", ModelConfig(**CFG.to_dict()))
    for mod, values in ((gs, dict(STEPS=(1, 2, 3), PREFIX_LEN=12, N_DOCS=6)),
                        (gst, dict(STEPS=(1, 2, 3), N_DOCS=6, LENGTH=12, VOCAB=37, BATCH=64 * 16)),
                        (dd, dict(STEPS=(3, 2), BATCH=4))):
        for k, v in values.items():
            monkeypatch.setattr(mod, k, v)
    rng = np.random.default_rng(0)
    data = tmp_path / "data/fineweb_edu_neox"
    (data / "train").mkdir(parents=True)
    probe = data / "probe_fineweb_edu_10M.npz"
    np.savez(probe, tokens=rng.integers(0, 37, (8, 14)).astype(np.int32), lengths=np.full(8, 14, np.int32),
             doc_id=np.array([f"doc{i}" for i in range(8)]))
    monkeypatch.setattr(gs, "PROBE_SHA256", gs.sha256(probe))
    train = data / "train/000_00000.bin"
    rng.integers(0, 37, 3 * 64 * 17).astype(np.uint16).tofile(train)
    vnorm = {}                                    # the split checkpoints' |v|, as p0b_divergence.py records them
    for seed in (0, 1):
        sig = dict(data_seed=100 + seed, batch=64, micro_batch=16, deterministic=True,
                   files=[[train.name, train.stat().st_size]])
        run = tmp_path / "runs/p0b" / f"seed{seed}"
        trunk_path = run / "trunk/step000001.pt"
        for step in (1, 2, 3):
            for branch, noise in (("B", 1), ("center", seed + 1000), ("center_rep", seed + 2000),
                                  ("E", seed + 1000), ("E_prime", seed + 1000)):
                if branch == "B":
                    model = trunk(seed + 10 * (step - 1))
                elif branch.startswith("center"):
                    model = split_model(seed, noise, grown_spread if step == 1 else 0.1 * step)
                    vnorm[seed, branch, step] = np.stack([blk.ffn.weights()[2].detach().norm(dim=0).numpy()
                                                          for blk in model.blocks])
                else:
                    model = Transformer(ModelConfig(**CFG.to_dict() | dict(ffn_blocks=[[N, N]] * 2)))
                    model.init_weights(torch.Generator().manual_seed(noise + step))
                _save(gs.checkpoint_path(tmp_path, seed, branch, step), model, branch, seed, step, sig,
                      trunk_path, data, noise)
        div = run / "divergence"
        div.mkdir()
        for step in (2, 3):
            for k, branch in enumerate(("center", "center_rep")):
                freq = np.full((2, N), 0.5)
                freq[0, k + step] = freq[1, (3 * k + step) % N] = 0.001          # atrophied pairs
                np.savez(dd.divergence_path(tmp_path, seed, branch, step), D=np.full((2, N), 0.3),
                         D_half0=np.full((2, N), 0.3), D_half1=np.full((2, N), 0.3), freq_a=freq,
                         freq_b=np.full((2, N), 0.5), std_a=np.ones((2, N)), std_b=np.ones((2, N)),
                         vnorm_a=vnorm[seed, branch, step][:, :N], vnorm_b=vnorm[seed, branch, step][:, N:],
                         n_tokens=np.array(1000))
        gs.run(tmp_path, tmp_path / "gains" / f"seed{seed}", seed, torch.device("cpu"))
    return tmp_path / "gains"


def test_synthetic_run_and_report(tmp_path, monkeypatch):
    gains = _tree(tmp_path, monkeypatch)
    out = tmp_path / "diffdep"
    result = dd.run(tmp_path, gains, out, [0, 1], (3, 2), torch.device("cpu"))
    saved = json.loads((out / "result.json").read_text())
    assert saved == json.loads(json.dumps(result))
    assert saved["complete"] and saved["status"] == "complete" and saved["steps"] == [3, 2]
    for key in ("script_sha256", "plan_sha256"):
        assert len(saved[key]) == 64
    assert saved["script_sha256"] == gs.sha256(Path(dd.__file__))
    assert len(saved["git_head"]) == 40
    for name, digest in saved["outputs"].items():
        assert gs.sha256(out / name) == digest
    assert len(saved["outputs"]) == 2 * 2 * 3
    for seed in ("0", "1"):
        for branch in dd.BRANCHES:
            g = saved["grown"][seed][branch]
            assert g["passed"] and g["n_pairs"] == [N, N] and g["repro_2e"]["mean_abs"] <= 1e-6
            assert max(c["max_abs"] for c in g["checks"].values()) == 0.0
            for step in (2, 3):
                b = saved["results"][seed][str(step)][branch]
                with np.load(out / f"seed{seed}" / f"{branch}_step{step:06d}.npz") as z:
                    with np.load(dd.divergence_path(tmp_path, int(seed), branch, step)) as stats:
                        np.testing.assert_array_equal(z["masks"], effective({k: stats[k] for k in stats.files}))
                    assert z["masks"].sum() == 2 * N - 2 == sum(b["n_effective"])
                    assert all(z[k].dtype == np.float32 and z[k].shape == (6, 11)
                               for k in z.files if k not in ("masks", "source"))
                    k = dd.FIRST_TARGET - 1
                    assert b["clean_loss"] == pytest.approx(z["clean"][:, k:].astype(np.float64).mean())
                    a = z["a_all"][:, k:].astype(np.float64) - z["clean"][:, k:]
                    assert b["conditions"]["a_all"]["damage"]["all"]["mean"] == pytest.approx(a.mean())
                    ac = z["a_L1"][:, k:].astype(np.float64) - z["c_L1"][:, k:]
                    assert b["contrasts"]["a-c"]["L1"]["all"]["mean"] == pytest.approx(ac.mean())
    with pytest.raises(FileExistsError):
        dd.run(tmp_path, gains, out, [0], (3,), torch.device("cpu"))
    # the registered settings, but for the batch and first target this module patches
    assert {k: v for k, v in saved["settings"].items() if rep.SETTINGS[k] != v} == dict(first_target=4, batch=4)
    monkeypatch.setattr(rep, "SETTINGS", saved["settings"])

    # per-seed runs give the same numbers; the report merges them
    parts = [dd.run(tmp_path, gains, tmp_path / f"part{s}", [s], (3, 2), torch.device("cpu")) for s in (0, 1)]
    for s, part in zip(("0", "1"), parts):
        assert part["results"][s] == result["results"][s]
    merged = rep.merge([json.loads(json.dumps(p)) for p in parts])
    for p in parts:
        rep.validate(json.loads(json.dumps(p)))
    md = rep.render(merged, ["part0/result.json", "part1/result.json"])
    combined = rep.render(rep.merge([saved]), ["part0/result.json", "part1/result.json"])

    def strip(text):          # only the run record (devices, timings) and each run's git status differ
        return [line for line in text.split("\n") if not line.startswith(("运行记录", "运行时工作区"))]
    assert strip(md) == strip(combined) and md != combined
    assert "B−A" not in md and "B-A" not in md
    b = saved["results"]["1"]["3"]["center_rep"]
    for row in (b["conditions"]["d_L0"]["damage"]["all"], b["contrasts"]["a-d"]["all"]["all"],
                b["conditions"]["b_all"]["damage"]["frequencies"][3]):
        assert rep.est(row) in md
    assert f"{b['conditions']['c_L1']['rms']['1']['change']:.4f}" in md
    assert "第 3 步：按重复距离分组" in md and "第 2 步：按重复距离分组" not in md
    # single-layer groups (main step only): every condition's group mean [interval] / share, per layer
    for name in ("重复距离", "训练频率（每百万）"):
        assert md.count(f"第 3 步：按{name}分组（单层干预）") == 1 and f"第 2 步：按{name}分组（单层干预）" not in md
    for layer in (0, 1):
        for field, labels in (("distances", rep.DIST), ("frequencies", rep.FREQ)):
            for g, label in enumerate(labels.values()):
                cells = [b["conditions"][f"{k}_L{layer}"]["damage"][field][g] for k in rep.KIND]
                row = ["1", "R", f"第 {layer} 层", label, rep.pct(cells[0]["share"]),
                       *(f"{rep.est(x)} / {rep.pct(x['damage_share'])}" for x in cells)]
                assert "| " + " | ".join(row) + " |" in md.split("\n")
    # the run-time git status recorded in the JSON, once when the runs agree, else per run
    status = [f"`{s}`" for s in saved["git_status"]] or ["无"]
    line = next(x for x in md.split("\n") if x.startswith("运行时工作区"))
    assert all(s in line for s in status) and "种子" not in line
    merged["runs"][1]["git_status"] = ["?? other.py"]
    line = rep.git_status_line(merged)
    assert "种子 0：" in line and "种子 1：`?? other.py`" in line

    report = tmp_path / "report.md"
    for argv in (["--results", str(out / "result.json"), "--out", str(report)],
                 ["--results", str(tmp_path / "part0/result.json"), str(tmp_path / "part1/result.json"),
                  "--out", str(report)]):
        report.unlink(missing_ok=True)
        monkeypatch.setattr(sys, "argv", ["report_p0b_diffdep.py", *argv])
        rep.main()
        assert report.read_text(encoding="utf-8").startswith("# Phase 0b")
    with pytest.raises(SystemExit, match="refusing"):
        rep.main()
    with pytest.raises(ValueError, match="duplicate seeds"):
        rep.merge([saved, parts[0]])
    bad = json.loads(json.dumps(saved))
    bad["results"]["0"]["3"]["center"]["conditions"]["a_L0"]["damage"]["distances"][0]["contribution"] += 1e-3
    with pytest.raises(ValueError, match="contributions"):
        rep.validate(bad)
    for key, value in (("alpha", 0.1), ("bootstrap_reps", 1000), ("zero_tol", 1e-5)):
        bad = json.loads(json.dumps(saved))
        bad["settings"][key] = value
        with pytest.raises(ValueError, match="registered"):
            rep.validate(bad)


def test_report_settings_are_registered():
    """PLAN 2h values and the constants p0b_diffdep.py records (FIRST_TARGET is patched in this module)."""
    s = rep.SETTINGS
    assert (s["first_target"], s["zero_tol"], s["bootstrap_reps"], s["bootstrap_seed"], s["alpha"]) == (128, 1e-6, 5000,
                                                                                                         0, 0.05)
    assert s == dict(first_target=128, zero_tol=dd.ZERO_TOL, repro_tol=dd.REPRO_TOL, batch=dd.BATCH,
                     head_rows=dd.HEAD_ROWS, resample_seed=dd.RESAMPLE_SEED, direction_seed=dd.DIRECTION_SEED,
                     bootstrap_reps=gst.REPLICATES, bootstrap_seed=gst.RNG_SEED, alpha=gst.ALPHA, probe=dd.PROBE,
                     grown_pairs="all")


def test_failed_growth_check_stops(tmp_path, monkeypatch):
    gains = _tree(tmp_path, monkeypatch, grown_spread=0.3)
    out = tmp_path / "diffdep"
    with pytest.raises(SystemExit, match="growth-step check failed"):
        dd.run(tmp_path, gains, out, [0, 1], (3, 2), torch.device("cpu"))
    saved = json.loads((out / "result.json").read_text())
    assert saved["status"].startswith("stopped") and not saved["complete"] and not saved["results"]
    assert saved["grown"]["0"]["center"]["passed"] is False
    with pytest.raises(ValueError, match="not complete"):
        rep.validate(saved)


def test_rejects_stale_divergence(tmp_path):
    ck, div = tmp_path / "ck.pt", tmp_path / "div.npz"
    np.savez(div, D=np.zeros((2, N)))
    ck.write_bytes(b"x")
    os.utime(div, (1, 1))
    with pytest.raises(ValueError, match="older"):
        dd.load_masks(div, ck, 2, N, np.ones((2, 2 * N), np.float32))


def test_divergence_vnorm_must_match_checkpoint(tmp_path):
    """The divergence file's |v| must be the checkpoint's (as in p0b_direction.py), else the mask is refused."""
    ck, div = tmp_path / "ck.pt", tmp_path / "div.npz"
    ck.write_bytes(b"x")
    os.utime(ck, (1, 1))
    norms = np.random.default_rng(0).uniform(0.5, 1.5, (2, 2 * N)).astype(np.float32)
    stats = dict(D=np.full((2, N), 0.3), freq_a=np.full((2, N), 0.5), freq_b=np.full((2, N), 0.5),
                 std_a=np.ones((2, N)), std_b=np.ones((2, N)), vnorm_a=norms[:, :N], vnorm_b=norms[:, N:],
                 n_tokens=np.array(1000))
    stats["freq_b"][1, 2] = 0.001
    np.savez(div, **stats)
    masks, n_tokens = dd.load_masks(div, ck, 2, N, norms * (1 + 1e-6))      # within VNORM_RTOL
    np.testing.assert_array_equal(masks, effective(stats))
    assert n_tokens == 1000 and masks.sum() == 2 * N - 1
    for key, col in (("vnorm_a", 1), ("vnorm_b", N + 1)):
        other = norms.copy()
        other[1, col] *= 1 + 1e-4
        with pytest.raises(ValueError, match=f"{key} does not match the checkpoint"):
            dd.load_masks(div, ck, 2, N, other)
    with pytest.raises(ValueError, match="vnorm_a does not match the checkpoint"):     # copies swapped
        dd.load_masks(div, ck, 2, N, np.concatenate([norms[:, N:], norms[:, :N]], axis=1))
    with pytest.raises(ValueError, match="vnorm_b does not match the checkpoint"):     # another width
        dd.load_masks(div, ck, 2, N, np.concatenate([norms, np.ones((2, 2), np.float32)], axis=1))
