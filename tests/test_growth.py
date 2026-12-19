"""Phase 0b growth and training tests (PLAN v2.4, step 2b). Run on CPU in float32 unless noted."""
import copy
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from emergence.divergence import CopyPairMoments  # noqa: E402
from emergence.grow import expand, split  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402
from emergence.optim import OptimConfig, build_optimizer, set_lr, clip_grad_weighted  # noqa: E402
from emergence import train as T  # noqa: E402

TINY = dict(vocab_size=97, d_model=32, n_layers=2, n_heads=2, d_ff=16, ctx=16)


def tiny(seed=0):
    m = Transformer(ModelConfig(**TINY))
    m.init_weights(torch.Generator().manual_seed(seed))
    return m


def batches(n, seed=0, b=4):
    g = torch.Generator().manual_seed(seed)
    return [torch.randint(0, TINY["vocab_size"], (b, TINY["ctx"] + 1), generator=g) for _ in range(n)]


def step(model, opt, oc, tok, k):
    set_lr(opt, k, oc)
    _, loss = model(tok[:, :-1], tok[:, 1:])
    loss.backward()
    clip_grad_weighted(opt, oc.clip)
    opt.step()
    opt.zero_grad(set_to_none=True)


def clone(model, opt, oc):
    """Independent copy of model and optimizer (state and group settings)."""
    m2 = Transformer(ModelConfig(**copy.deepcopy(model.cfg.to_dict())))
    m2.load_state_dict(model.state_dict())
    o2 = build_optimizer(m2, oc)
    o2.load_state_dict(copy.deepcopy(opt.state_dict()))
    return m2, o2


def trained(oc, n=4):
    torch.manual_seed(0)
    m = tiny()
    opt = build_optimizer(m, oc)
    for k, tok in enumerate(batches(n, seed=1)):
        step(m, opt, oc, tok, k)
    return m, opt


@pytest.mark.parametrize("clip", [1e3, 1e-2])          # clipping inactive / active
def test_split_eps0_equals_B_for_three_steps(clip):
    oc = OptimConfig(lr=3e-3, weight_decay=0.1, warmup_steps=2, total_steps=20, clip=clip)
    m, opt = trained(oc)
    mb, ob = clone(m, opt, oc)
    oa = split(m, opt, oc, [0, 1], eps_rel=0.0, noise_seed=3)
    probe = batches(1, seed=9)[0][:, :-1]
    for k, tok in enumerate(batches(3, seed=2), start=4):
        step(m, oa, oc, tok, k)
        step(mb, ob, oc, tok, k)
        with torch.no_grad():
            la, lb = m(probe), mb(probe)
        torch.testing.assert_close(la, lb, atol=1e-5, rtol=1e-5)


def test_function_preserving_split_and_expand():
    oc = OptimConfig(total_steps=20)
    m, opt = trained(oc)
    probe = batches(1, seed=9)[0][:, :-1]
    with torch.no_grad():
        before = m(probe)
    for kind in ("perp", "parallel", "expand"):
        m2, o2 = clone(m, opt, oc)
        if kind == "expand":
            expand(m2, o2, oc, [0, 1], n_new=16, seed=5, step=4, warmup_len=2)
            assert all(float(b.ffn.down_w[1].abs().max()) == 0.0 for b in m2.blocks)
        else:
            split(m2, o2, oc, [0, 1], eps_rel=0.05, noise_seed=3, mode=kind)
        with torch.no_grad():
            after = m2(probe)
        diff = (after - before).abs()
        print(kind, "max abs", float(diff.max()), "max rel", float((diff / before.abs().clamp_min(1e-6)).max()))
        torch.testing.assert_close(after, before, atol=1e-5, rtol=1e-5)


def test_split_noise_orthogonal_and_scaled():
    oc = OptimConfig(total_steps=20)
    m, opt = trained(oc)
    v = m.blocks[0].ffn.down_w[0].detach().clone()
    n = v.shape[1]
    split(m, opt, oc, [0], eps_rel=0.05, noise_seed=3)
    w2 = m.blocks[0].ffn.down_w[0].detach().double()
    eps = (w2[:, :n] - w2[:, n:]) / 2
    half = (w2[:, :n] + w2[:, n:]) / 2
    torch.testing.assert_close(half, v.double() / 2, atol=1e-7, rtol=1e-6)
    cos = (eps * v.double()).sum(0) / (eps.norm(dim=0) * v.double().norm(dim=0))
    assert float(cos.abs().max()) < 1e-6
    torch.testing.assert_close(eps.norm(dim=0) / half.norm(dim=0), torch.full((n,), 0.05, dtype=torch.float64),
                               atol=1e-6, rtol=1e-5)


def test_same_direction_across_eps_levels():
    oc = OptimConfig(total_steps=20)
    dirs = []
    for e in (0.01, 0.2):
        m, opt = trained(oc)
        n = m.blocks[0].ffn.width
        split(m, opt, oc, [0], eps_rel=e, noise_seed=3)
        w2 = m.blocks[0].ffn.down_w[0].detach().double()
        d = (w2[:, :n] - w2[:, n:])
        dirs.append(d / d.norm(dim=0, keepdim=True))
    torch.testing.assert_close(dirs[0], dirs[1], atol=1e-5, rtol=1e-4)


def test_bf16_copies_differ_at_eps_001():
    oc = OptimConfig(total_steps=20)
    m, opt = trained(oc)
    n = m.blocks[0].ffn.width
    split(m, opt, oc, [0], eps_rel=0.01, noise_seed=3)
    w2 = m.blocks[0].ffn.down_w[0].detach().bfloat16()
    frac_differ = float((w2[:, :n] != w2[:, n:]).float().mean())
    assert frac_differ > 0.5, frac_differ


def test_eps0_copies_stay_identical():
    oc = OptimConfig(lr=3e-3, total_steps=20, warmup_steps=2)
    m, opt = trained(oc)
    n = m.blocks[0].ffn.width
    opt = split(m, opt, oc, [0, 1], eps_rel=0.0, noise_seed=3)
    for k, tok in enumerate(batches(5, seed=2), start=4):
        step(m, opt, oc, tok, k)
    for b in m.blocks:
        w, v = b.ffn.up_w[0].detach(), b.ffn.down_w[0].detach()
        assert torch.equal(w[:n], w[n:]) and torch.equal(v[:, :n], v[:, n:])


def test_split_moments_and_settings():
    oc = OptimConfig(total_steps=20, weight_decay=0.1, eps=1e-8)
    m, opt = trained(oc)
    st_w = {k: v.clone() for k, v in opt.state[m.blocks[0].ffn.up_w[0]].items()}
    st_v = {k: v.clone() for k, v in opt.state[m.blocks[0].ffn.down_w[0]].items()}
    opt = split(m, opt, oc, [0], eps_rel=0.05, noise_seed=3)
    ffn = m.blocks[0].ffn
    sw, sv = opt.state[ffn.up_w[0]], opt.state[ffn.down_w[0]]
    torch.testing.assert_close(sw["exp_avg"], torch.cat([st_w["exp_avg"] / 2] * 2))
    torch.testing.assert_close(sw["exp_avg_sq"], torch.cat([st_w["exp_avg_sq"] / 4] * 2))
    torch.testing.assert_close(sv["exp_avg"], torch.cat([st_v["exp_avg"]] * 2, 1))
    assert float(sw["step"]) == float(st_w["step"]) == 4
    g = {gr["name"]: gr for gr in opt.param_groups}
    assert g["blocks.0.ffn.up_w.0"]["eps"] == 5e-9 and g["blocks.0.ffn.down_w.0"]["lr_mult"] == 0.5
    assert g["blocks.0.ffn.down_w.0"]["weight_decay"] == pytest.approx(0.2)
    assert g["blocks.1.ffn.down_w.0"]["lr_mult"] == 1.0          # layer 1 not split


def test_expand_groups_and_warmup():
    oc = OptimConfig(lr=1e-3, total_steps=100, warmup_steps=2)
    m, opt = trained(oc)
    opt = expand(m, opt, oc, [0, 1], n_new=16, seed=5, step=4, warmup_len=10)
    g = {gr["name"]: gr for gr in opt.param_groups}
    assert g["blocks.0.ffn.down_w.1"]["lr_mult"] == 0.5 and g["blocks.0.ffn.down_w.0"]["lr_mult"] == 0.5
    set_lr(opt, 4, oc)
    assert g["blocks.0.ffn.up_w.1"]["lr"] == pytest.approx(1e-4) and g["blocks.0.ffn.up_w.0"]["lr"] == pytest.approx(1e-3)
    assert m.blocks[0].ffn.up_w[1] not in opt.state           # new neurons: empty state (step 0)
    opt2 = expand(*clone(m, opt, oc), oc, [0], n_new=8, seed=5, step=4, warmup_len=10, mup_old=False)
    g2 = {gr["name"]: gr for gr in opt2.param_groups}
    assert g2["blocks.0.ffn.down_w.0"]["lr_mult"] == 0.5      # already halved by the first expand
    m3, o3 = trained(oc)
    o3 = expand(m3, o3, oc, [0], n_new=8, seed=5, step=4, warmup_len=10, mup_old=False)
    g3 = {gr["name"]: gr for gr in o3.param_groups}
    assert g3["blocks.0.ffn.down_w.0"]["lr_mult"] == 1.0 and g3["blocks.0.ffn.down_w.1"]["lr_mult"] == 0.5


def test_copy_pair_sums_match_numpy():
    rng = np.random.default_rng(0)
    a = rng.standard_normal((5000, 7)) * 3 + 10
    b = 0.6 * a + rng.standard_normal((5000, 7))
    acc = CopyPairMoments(7, "cpu")
    for idx in np.array_split(np.arange(5000), 6):
        acc.update(torch.from_numpy(a[idx]).float(), torch.from_numpy(b[idx]).float())
    r = acc.finalize()
    ref = np.array([np.corrcoef(a[:, i], b[:, i])[0, 1] for i in range(7)])
    np.testing.assert_allclose(r["corr"].numpy(), ref, atol=1e-6)
    np.testing.assert_allclose(r["freq_a"].numpy(), (a > 0).mean(0))
    np.testing.assert_allclose(r["mean_b"].numpy(), b.mean(0), rtol=1e-6)


# ---------- end-to-end through train.main (CPU, float32) ----------

def write_tokens(path: Path, n=40000, seed=0, high=50277) -> np.ndarray:
    tok = np.random.default_rng(seed).integers(0, high, n).astype(np.uint16)
    tok.tofile(path)
    return tok


def common(out, data):
    return ["--out", str(out), "--train-data", str(data), "--device", "cpu", "--vocab-size", "50304",
            "--d-model", "32", "--n-layers", "2", "--n-heads", "2", "--d-ff", "16", "--ctx", "16", "--batch", "4",
            "--total-steps", "40", "--warmup-steps", "3", "--lr", "3e-3", "--ckpt-every", "1000", "--log-every", "1"]


def final_state(out: Path):
    ck = torch.load(out / "ckpt_latest.pt", map_location="cpu", weights_only=False)
    return ck


def assert_same_ckpt(c1, c2):
    assert c1["step"] == c2["step"]
    for k in c1["model"]:
        assert torch.equal(c1["model"][k], c2["model"][k]), k
    s1, s2 = c1["opt"]["state"], c2["opt"]["state"]
    assert s1.keys() == s2.keys()
    for i in s1:
        for k in s1[i]:
            assert torch.equal(s1[i][k], s2[i][k]), (i, k)
    for g1, g2 in zip(c1["opt"]["param_groups"], c2["opt"]["param_groups"]):
        assert g1 == g2


def test_micro_batching_matches_full_batch(tmp_path):
    data = tmp_path / "train.bin"
    write_tokens(data)
    T.main(common(tmp_path / "m4", data) + ["--stop-step", "5", "--micro-batch", "4"])
    T.main(common(tmp_path / "m1", data) + ["--stop-step", "5", "--micro-batch", "1"])
    c4, c1 = final_state(tmp_path / "m4"), final_state(tmp_path / "m1")
    for k in c4["model"]:
        torch.testing.assert_close(c4["model"][k], c1["model"][k], atol=1e-5, rtol=1e-4)


def test_resume_refuses_changed_data_settings(tmp_path):
    data = tmp_path / "train.bin"
    write_tokens(data)
    T.main(common(tmp_path / "r", data) + ["--stop-step", "3"])
    with pytest.raises(SystemExit):
        T.main(common(tmp_path / "r", data) + ["--stop-step", "5", "--data-seed", "7"])
    with pytest.raises(SystemExit):
        T.main(common(tmp_path / "r", data) + ["--stop-step", "5", "--micro-batch", "2"])
    with pytest.raises(SystemExit):
        T.main(common(tmp_path / "r", data) + ["--stop-step", "5", "--lr", "1e-3"])


def test_schedule_reaches_zero_at_last_step():
    oc = OptimConfig(total_steps=100, warmup_steps=10, decay_frac=0.2)
    from emergence.optim import schedule
    assert schedule(79, oc) == 1.0 and schedule(80, oc) == 1.0 and schedule(99, oc) == 0.0
    assert 0 < schedule(90, oc) < 1


def test_uint16_tokens_roundtrip(tmp_path):
    tok = write_tokens(tmp_path / "a.bin", n=17 * 50)
    assert tok.max() > 32767                      # values above int16 range survive
    d = T.ChunkData([tmp_path / "a.bin"], ctx=16, batch=2, seed=0)
    got = torch.cat([d.get(k) for k in range(d.n_batches)]).numpy()
    chunks = tok[: (len(tok) // 17) * 17].reshape(-1, 17)
    np.testing.assert_array_equal(np.sort(got, axis=0), np.sort(chunks[d.perm[:len(got)]], axis=0))
    assert got.max() < 50304


def test_parallel_prefetch_reads_equal_serial_reads(tmp_path):
    a = write_tokens(tmp_path / "a.bin", n=17 * 40 + 5)  # trailing partial chunk is dropped
    b = write_tokens(tmp_path / "b.bin", n=17 * 23, seed=1)
    chunks = np.concatenate([a[: 40 * 17].reshape(-1, 17), b.reshape(-1, 17)]).astype(np.int64)
    serial = T.ChunkData([tmp_path / "a.bin", tmp_path / "b.bin"], ctx=16, batch=3, seed=5, workers=0)
    fast = T.ChunkData([tmp_path / "a.bin", tmp_path / "b.bin"], ctx=16, batch=3, seed=5, workers=4, ahead=3)
    assert serial.n_batches == fast.n_batches == 63 // 3
    for k in [0, 1, 2, 7, 3, 3, 20, 19, 5, 6, 7, 8]:  # in order, repeats, jumps, backwards
        np.testing.assert_array_equal(fast.get(k).numpy(), serial.get(k).numpy())
        np.testing.assert_array_equal(serial.get(k).numpy(), chunks[serial.perm[3 * k:3 * k + 3]])
    with pytest.raises(IndexError):
        fast.get(21)


def test_B_branch_equals_uninterrupted_and_resume_is_bitwise(tmp_path):
    data = tmp_path / "train.bin"
    write_tokens(data)
    # uninterrupted trunk to step 12
    T.main(common(tmp_path / "full", data) + ["--stop-step", "12"])
    # trunk to 6, then branch B (no growth) from its step-6 checkpoint to 12
    T.main(common(tmp_path / "trunk", data) + ["--stop-step", "6", "--save-steps", "6"])
    T.main(common(tmp_path / "B", data) + ["--init-from", str(tmp_path / "trunk" / "step000006.pt"), "--stop-step", "12"])
    assert_same_ckpt(final_state(tmp_path / "full"), final_state(tmp_path / "B"))
    # split branch: uninterrupted to 9 vs. interrupted right after growth (stop at 6) and resumed
    split_args = ["--init-from", str(tmp_path / "trunk" / "step000006.pt"), "--grow", "split", "--split-eps", "0.05"]
    T.main(common(tmp_path / "A1", data) + split_args + ["--stop-step", "9"])
    T.main(common(tmp_path / "A2", data) + split_args + ["--stop-step", "6"])
    T.main(common(tmp_path / "A2", data) + split_args + ["--stop-step", "7"])
    T.main(common(tmp_path / "A2", data) + split_args + ["--stop-step", "9"])
    assert_same_ckpt(final_state(tmp_path / "A1"), final_state(tmp_path / "A2"))
    # expand branch, same check
    exp_args = ["--init-from", str(tmp_path / "trunk" / "step000006.pt"), "--grow", "expand"]
    T.main(common(tmp_path / "E1", data) + exp_args + ["--stop-step", "9"])
    T.main(common(tmp_path / "E2", data) + exp_args + ["--stop-step", "6"])
    T.main(common(tmp_path / "E2", data) + exp_args + ["--stop-step", "9"])
    assert_same_ckpt(final_state(tmp_path / "E1"), final_state(tmp_path / "E2"))
