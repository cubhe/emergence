"""Synthetic validation of the 2f-supplement proportional null model (p0b_propnull.py) and its report."""
import hashlib
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import p0b_gain_stats as gs  # noqa: E402
import p0b_propnull as pn  # noqa: E402
import report_p0b_propnull as rpn  # noqa: E402
from test_difficulty import synthetic  # noqa: E402

LAST, MID = pn.dif.LAST, pn.dif.CONSTANT_LR


def test_ratio_estimator_brute_force():
    """Point: sum of gains over sum of denominators per group. Replicate: document-weighted sums of both,
    then divided (not a mean of per-position ratios). Contrasts get the two-term Bonferroni interval."""
    rng = np.random.default_rng(1)
    shape = (11, 384)
    base = rng.uniform(0.5, 4, shape)
    gain = 0.01 * base ** 2 + rng.normal(0, 0.01, shape)  # the per-position ratio grows with the loss
    distance = rng.integers(0, 3, shape)
    freq = rng.integers(1, 4, shape)  # the first frequency bin stays empty
    difficulty = rng.integers(0, 5, shape)
    weights = rng.exponential(size=(17, shape[0]))
    out = pn.ratio_summary(gain, base, (distance, freq, difficulty), weights)
    w = weights[:, :, None]

    def check(row, m):
        assert row["n"] == m.sum()
        assert row["gain_sum"] == pytest.approx(gain[m].sum()) and row["base_sum"] == pytest.approx(base[m].sum())
        assert row["ratio"] == pytest.approx(gain[m].sum() / base[m].sum(), rel=1e-12)
        boot = (w * gain * m).sum((1, 2)) / (w * base * m).sum((1, 2))
        np.testing.assert_allclose(row["ci"], np.quantile(boot, [.025, .975]), rtol=1e-10)
        return boot

    check(out["all"], np.ones(shape, bool))
    labels = {"distance": distance, "frequency": freq, "difficulty": difficulty}
    assert [(r["margin"], r["label"]) for r in out["groups"]] == [(m, x) for m, xs in pn.MARGINS for x in xs]
    boots = {}
    for r in out["groups"]:
        m = labels[r["margin"]] == dict(pn.MARGINS)[r["margin"]].index(r["label"])
        if m.any():
            boots[r["label"]] = check(r, m)
        else:
            assert r["n"] == 0 and r["base_sum"] == 0 and r["ratio"] is None and r["ci"] is None
    rows = {r["label"]: r for r in out["groups"] if r["margin"] == "distance"}
    for c, (a, b) in pn.CONTRASTS.items():
        a, b = gs.DISTANCES[a], gs.DISTANCES[b]
        x = out["contrasts"][c]
        assert x["ratio"] == pytest.approx(rows[a]["ratio"] - rows[b]["ratio"], rel=1e-12)
        np.testing.assert_allclose(x["ci"], np.quantile(boots[a] - boots[b], [.0125, .9875]), rtol=1e-10)
    m = distance == 0
    assert abs(rows["never"]["ratio"] - (gain[m] / base[m]).mean()) > 1e-3


def memory_inputs(factors, n_doc=40, seed=0):
    """In-memory loss tables: L_B uniform, L_X = L_B (1 - factor[distance]) for A and R, E' halfway."""
    rng = np.random.default_rng(seed)
    tokens = rng.integers(0, 64, (n_doc, 512))
    docs = dict(tokens=tokens, lengths=np.full(n_doc, 512), doc_id=np.array([f"d{i}" for i in range(n_doc)]))
    distance = gs.distance_bins(tokens)[:, 127:]
    data = {}
    for s in pn.SEEDS:
        loss = {}
        for step in pn.STEPS:
            lb = rng.uniform(0.5, 5, distance.shape)
            loss[("B", step)] = lb
            for b in ("center", "center_rep"):
                loss[(b, step)] = lb * (1 - np.asarray(factors)[distance])
            loss[("E_prime", step)] = (lb + loss[("center", step)]) / 2
            loss[("E", step)] = lb
        data[s] = dict(loss=loss, freq={step: np.arange(1, 65) * step for step in pn.STEPS})
    return docs, data, rng.exponential(size=(50, n_doc))


@pytest.mark.parametrize("factors,key,status", [
    ((.02, .02, .02), "compatible", {"never-near": "undecided", "never-far": "undecided"}),
    ((.01, .02, .02), "negative", {"never-near": "negative", "never-far": "negative"}),
    ((.03, .02, .02), "positive", {"never-near": "positive", "never-far": "positive"}),
    ((.02, .03, .01), "compatible", {"never-near": "negative", "never-far": "positive"}),
])
def test_planted_ratios_reach_the_registered_sentences(factors, key, status):
    docs, data, weights = memory_inputs(factors)
    seeds = {s: pn.analyze_seed(s, docs, data, weights) for s in pn.SEEDS}
    for s, step, p in product(pn.SEEDS, pn.STEPS, pn.DECISION_ITEMS):
        rows = {r["label"]: r for r in seeds[s]["steps"][str(step)]["items"][p]["groups"] if r["margin"] == "distance"}
        assert [rows[d]["ratio"] for d in gs.DISTANCES] == pytest.approx(factors, abs=1e-12)
        ep = seeds[s]["steps"][str(step)]["items"]["E_prime-center"]
        assert ep["denominator"] == "E_prime"
    v = pn.verdict(seeds)
    assert (v["step"], v["key"], v["contrasts"]) == (LAST, key, status)
    assert v["sentence"] == pn.SENTENCES[key]
    assert pn.verdict(seeds, MID)["key"] == key


def _verdict_seeds(value):
    """value(seed, pair, contrast) -> (point, lo, hi)."""
    seeds = {s: {"steps": {str(LAST): {"items": {p: {"contrasts": {}} for p in pn.DECISION_ITEMS}}}} for s in pn.SEEDS}
    for s, p, c in product(pn.SEEDS, pn.DECISION_ITEMS, pn.CONTRASTS):
        x, lo, hi = value
        seeds[s]["steps"][str(LAST)]["items"][p]["contrasts"][c] = dict(ratio=x, ci=[lo, hi])
    return seeds


def test_verdict_needs_all_four_groups_both_contrasts_and_the_point_sign():
    seeds = _verdict_seeds((-.002, -.003, -.001))
    assert pn.verdict(seeds)["key"] == "negative"
    cell = seeds["1"]["steps"][str(LAST)]["items"]["B-center_rep"]["contrasts"]["never-far"]
    for change, status in (({"ratio": .001}, "undecided"), ({"ci": [-.003, .001]}, "undecided"),
                           ({"ci": None}, "undecided"), ({"ratio": None}, "undecided")):
        old = dict(cell)
        cell.update(change)
        v = pn.verdict(seeds)
        assert v["contrasts"] == {"never-near": "negative", "never-far": status} and v["key"] == "compatible"
        assert v["sentence"] == "与比例零模型相容或未定"
        cell.update(old)
    assert pn.verdict(_verdict_seeds((.002, .001, .003)))["sentence"] == "未见组的相对收益高于比例零模型"


def test_end_to_end_files_cli_and_report(tmp_path, monkeypatch):
    """test_difficulty.synthetic plants a gain of 0.5 on never targets and 0.1 elsewhere for A and R (L_B
    uniform on [1, 5]), so R_never is higher: positive."""
    gains, extra = synthetic(tmp_path, monkeypatch)
    out = tmp_path / "out"
    monkeypatch.setattr(sys, "argv", ["p0b_propnull.py", "--gains", str(gains), "--extra", str(extra), "--out", str(out)])
    pn.main()
    result = json.loads((out / "result.json").read_text())
    assert result["verdicts"]["main"]["key"] == "positive" and result["verdicts"]["parallel"]["key"] == "positive"
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
    assert result["script_sha256"] == sha(pn.__file__)
    assert result["plan_sha256"] == sha(pn.REPO / "docs/PLAN.md")
    assert result["difficulty_sha256"] == sha(pn.dif.__file__) and result["gain_stats_sha256"] == sha(gs.__file__)
    assert len(result["git_head"]) == 40 and isinstance(result["git_modified"], list)
    files = result["inputs"]["files"]
    assert len(files) == 16 and all(sha(p) == h for p, h in files.items())
    assert {Path(p).name for p in files} == {"meta.json", "docs.npz", "step004578.npz", "step015259.npz",
                                             "step007630.npz", "step012207.npz"}
    assert result["n_targets"] == 60 * 384
    with pytest.raises(SystemExit):  # the output directory must not exist
        pn.main()
    # the frequency margin follows the step: synthetic training counts are uniform, so one bin holds everything
    for step in pn.STEPS:
        n = [r["n"] for r in result["seeds"]["0"]["steps"][str(step)]["items"]["B-center"]["groups"]
             if r["margin"] == "frequency"]
        assert n == [0, 0, 0, 60 * 384]
    md_path, summary_path = tmp_path / "report.md", tmp_path / "summary.txt"
    monkeypatch.setattr(sys, "argv", ["report", "--result", str(out / "result.json"),
                                      "--out", str(md_path), "--summary", str(summary_path)])
    rpn.main()
    md, summary = md_path.read_text(), summary_path.read_text().strip()
    assert md.split("\n")[2] == summary
    assert summary.startswith("按登记判据，第 15,259 步记“未见组的相对收益高于比例零模型”。")
    x = result["seeds"]["1"]["steps"][str(LAST)]["items"]["B-center_rep"]["contrasts"]["never-far"]
    assert f"种子 1 的 B−R 为 {100 * x['ratio']:.3f} [{100 * x['ci'][0]:.3f}, {100 * x['ci'][1]:.3f}]" in summary
    assert "97.5%" in md and "E′−A（分母 L_E′）" in md and "第 12,207 步" in summary
    for block in md.split("\n\n"):
        if block.startswith("|"):
            assert len({s.count("|") for s in block.splitlines()}) == 1
    with pytest.raises(SystemExit):  # the report refuses to overwrite as well
        rpn.main()


def test_report_rejects_tampering(tmp_path, monkeypatch):
    gains, extra = synthetic(tmp_path, monkeypatch, "mixed")
    clean = json.dumps(pn.analyze(gains, extra))
    result = json.loads(clean)
    rpn.validate(result)
    assert result["verdicts"]["main"]["key"] == "compatible"
    result["verdicts"]["main"] = dict(result["verdicts"]["main"], key="positive", sentence=pn.SENTENCES["positive"])
    with pytest.raises(ValueError, match="main verdict"):
        rpn.validate(result)
    result = json.loads(clean)
    result["seeds"]["0"]["steps"][str(LAST)]["items"]["B-center"]["groups"][0]["ratio"] += 1e-4
    with pytest.raises(ValueError, match="ratio"):
        rpn.validate(result)
    result = json.loads(clean)
    result["seeds"]["1"]["steps"][str(MID)]["items"]["B-center"]["contrasts"]["never-near"]["ratio"] += 1e-4
    with pytest.raises(ValueError, match="never-near"):
        rpn.validate(result)


def test_report_checks_the_registered_layout(tmp_path, monkeypatch):
    """last_target, frequency_edges and n_docs are asserted against the registered values (511, [10, 100, 1000],
    2048; the synthetic run patches n_docs), not only for consistency with each other."""
    assert (gs.LENGTH - 1, list(pn.dif.FREQUENCY_EDGES)) == (511, [10, 100, 1000])
    assert gs.N_DOCS == 2048
    gains, extra = synthetic(tmp_path, monkeypatch, "mixed")
    clean = json.dumps(pn.analyze(gains, extra))
    rpn.validate(json.loads(clean))
    for key, value, match in (("last_target", 510, "last_target"),
                              ("frequency_edges", [10, 100, 2000], "frequency_edges")):
        result = json.loads(clean)
        result["settings"][key] = value
        with pytest.raises(ValueError, match=match):
            rpn.validate(result)
    result = json.loads(clean)                   # n_docs and n_targets changed together: still caught
    result["n_docs"] += 1
    result["n_targets"] = result["n_docs"] * 384
    with pytest.raises(ValueError, match="n_docs"):
        rpn.validate(result)
