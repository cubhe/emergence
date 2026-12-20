"""CPU-only synthetic coverage of the gain report and its prespecified decision rule."""
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import report_p0b_gains as report  # noqa: E402


def _row(n, total, ci=None, **extra):
    row = {
        "n": n,
        "share": n / total,
        "gain": 0.0,
        "contribution": 0.0,
        "improvement": 0.0,
        "regression": 0.0,
        "ci": ci,
    }
    row.update(extra)
    return row


def _matched(mode):
    eligible = 2048 * 384 // 3
    ds = report.DIST if mode == "triple" else mode.split("-")
    means = {"far": .035, "near": .01, "never": .02}
    m = {
        "n_strata": 24,
        "n_kept": 18,
        "evaluable": True,
        "coverage": {d: 0.5 for d in ds},
        "eligible": {d: eligible for d in ds},
        "retained": {d: eligible // 2 for d in ds},
        "gain": {d: means[d] for d in ds},
        "ci": {d: [.003, .055] for d in ds},
    }
    for gap in (report.GAPS if mode == "triple" else (mode,)):
        a, b = gap.split("-")
        m[gap if mode == "triple" else "gap"] = dict(gain=means[a] - means[b],
                                                      ci=[.005, .04] if a == "far" else [-.02, -.005])
    return m


def _contrast(total, primary_last):
    base, extra = divmod(total, 12)
    combos = [(d, f) for d in report.DIST for f in report.FREQ]
    cells = [
        _row(base + (1 if i < extra else 0), total, distance=d, frequency=f)
        for i, (d, f) in enumerate(combos)
    ]
    distances = [
        _row(sum(c["n"] for c in cells if c["distance"] == d), total, distance=d)
        for d in report.DIST
    ]
    frequencies = [
        _row(sum(c["n"] for c in cells if c["frequency"] == f), total, frequency=f)
        for f in report.FREQ
    ]
    transitions = [
        _row(total // 4, total, transition=t, delta_p=0.0)
        for t in ("00", "01", "10", "11")
    ]
    if primary_last:
        for r in distances + frequencies:
            r["ci"] = [-.01, .01]
    return {
        "all": _row(total, total, ci=[-0.01, 0.01] if primary_last else None),
        "cells": cells,
        "transitions": transitions,
        "distances": distances,
        "frequencies": frequencies,
        "matched": {k: _matched(k) for k in (*report.GAPS, "triple")} if primary_last else None,
    }


def fixture():
    total = 2048 * 511
    first = str(report.STEPS[0])
    last = str(report.STEPS[-1])
    seeds = {}
    for seed in report.SEEDS:
        seeds[seed] = {}
        for step in report.STEPS:
            key = str(step)
            entry = {
                "branches": {
                    br: {"loss": 4.0, "accuracy": 0.5} for br in report.BRANCHES
                },
                "contrasts": {
                    c: _contrast(total, key == last and c in report.ANALYZED)
                    for c in report.PAIRS
                },
            }
            if key == first:
                entry["jump"] = {br: 0.0 for br in report.BRANCHES if br != "B"}
            seeds[seed][key] = entry
    return {
        "n_docs": 2048,
        "n_targets": total,
        "length": 512,
        "steps": list(report.STEPS),
        "contrasts": list(report.PAIRS),
        "seeds": seeds,
        "settings": dict(jump_tol=.0001, alpha=.05, matched_alpha=.0125, bootstrap_reps=5000,
                         bootstrap_seed=0, min_docs=10, min_coverage=.5),
    }


def matched(data, seed="1", key="B-center_rep"):
    return data["seeds"][seed][report.LAST]["contrasts"][key]["matched"]


def test_cli(tmp_path, monkeypatch):
    source, doc, short = (tmp_path / s for s in ("result.json", "report.md", "summary.txt"))
    data = fixture()
    source.write_text(json.dumps(data))
    monkeypatch.setattr(sys, "argv", ["report", "--result", str(source), "--out", str(doc), "--summary", str(short)])
    report.main()
    md, summary = doc.read_text(), short.read_text().strip()
    assert summary in md and summary.count("远组突出") == 2
    assert "远−未见稳定为正、远−近稳定为正" in summary
    assert "1,046,528" in md and "131072/262144 (50.000%)" in md
    assert "E′−R" in md and "0.01500 [0.00500, 0.04000]" in md
    assert "R−A" in md and "近−未见" in md and "三组交集" in md
    assert "错→对" in md and "25.000% / 0.00000" in md
    assert "98.75%" in md and "95%" in md
    for block in md.split("\n\n"):
        if block.startswith("|"):
            assert len({s.count("|") for s in block.splitlines()}) == 1


@pytest.mark.parametrize("delta,lo,answer", [
    (.01, .001, "稳定为正"), (.009999, .001, "未定"), (.02, 0., "未定"), (.02, -.001, "未定"),
])
def test_single_rep_changes_only_its_own_comparison(delta, lo, answer):
    data = fixture()
    m = matched(data)["far-never"]
    m["gain"]["never"] = m["gain"]["far"] - delta
    m["gap"].update(gain=delta, ci=[lo, .04])
    report.validate(data)
    by_base = report.decisions(data)
    assert by_base["B"] == ({"far-never": answer, "far-near": "稳定为正"}, answer == "稳定为正")
    assert by_base["E_prime"][1] is True


@pytest.mark.parametrize("key", report.DECISION_GAPS)
@pytest.mark.parametrize("lower", [-.0001, 0., .0001])
def test_both_contrasts_positive_check_absolute_ci(key, lower):
    data = fixture()
    matched(data)[key]["ci"]["far"][0] = lower
    report.validate(data)
    signs, prominent = report.decisions(data)["B"]
    assert set(signs.values()) == {"稳定为正"} and prominent == (lower > 0)
    assert report.decisions(data)["E_prime"][1] is True


def test_negative_and_discordant():
    data = fixture()
    for seed in report.SEEDS:
        for key in ("E_prime-center", "E_prime-center_rep"):
            m = matched(data, seed, key)
            m["far-never"]["gain"] = {"far": -.01, "never": 0}
            m["far-near"]["gain"] = {"far": -.01, "near": .02}
            m["far-never"]["gap"] = dict(gain=-.01, ci=[-.03, -.001])
            m["far-near"]["gap"] = dict(gain=-.03, ci=[-.04, -.001])
    report.validate(data)
    signs, prominent = report.decisions(data)["E_prime"]
    assert set(signs.values()) == {"稳定为负"} and prominent is False
    for gap in report.DECISION_GAPS:
        matched(data, "0", "E_prime-center")[gap] = _matched(gap)
    assert set(report.decisions(data)["E_prime"][0].values()) == {"未定"}


def remove_support(m, triple):
    m["evaluable"] = False
    m["n_kept"] = 0
    for name in ("retained", "coverage", "gain", "ci"):
        m[name] = dict.fromkeys(m["eligible"], 0 if name in ("retained", "coverage") else None)
    for gap in (report.GAPS if triple else ("gap",)):
        m[gap] = dict(gain=None, ci=None)


@pytest.mark.parametrize("mode", ["far-near", "near-never", "triple"])
def test_missing_support(mode):
    data = fixture()
    for key in report.ANALYZED:
        m = matched(data, key=key)
        remove_support(m["triple"], True)
        if mode != "triple":
            remove_support(m[mode], False)
    md, summary = report.render(data, "synthetic")
    assert "| B−A | 1 | — | — | — | — | — | — |" in md
    assert summary.count("远−未见稳定为正") == 2
    if mode == "far-near":
        assert summary.count("远−近不可评") == 2 and "远组是否突出不可评" in summary
    else:
        assert report.decisions(data)["B"][1] is True


def test_below_coverage_with_estimates():
    data = fixture()
    for key in report.ANALYZED:
        for mode in ("far-near", "triple"):
            m = matched(data, key=key)[mode]
            m["evaluable"] = False
            m["retained"]["near"] -= 1
            m["coverage"]["near"] = m["retained"]["near"] / m["eligible"]["near"]
    report.validate(data)
    assert report.decisions(data)["B"] == ({"far-never": "稳定为正", "far-near": "不可评"}, None)


@pytest.mark.parametrize("problem", ["net", "duplicate", "accuracy", "nll", "ci", "coverage", "jump"])
def test_corruption(problem):
    data = fixture()
    block = data["seeds"]["0"][report.LAST]
    c = block["contrasts"]["B-center"]
    if problem == "net":
        c["cells"][0]["regression"] = .001
    elif problem == "duplicate":
        c["frequencies"][1]["frequency"] = "0-10"
    elif problem == "accuracy":
        block["branches"]["E"]["accuracy"] = .6
    elif problem == "nll":
        block["branches"]["B"]["loss"] += .1
    elif problem == "ci":
        c["matched"]["far-near"]["gap"]["ci"][0] = float("nan")
    elif problem == "coverage":
        c["matched"]["far-near"]["evaluable"] = False
    elif problem == "jump":
        data["seeds"]["0"]["4578"]["jump"]["E"] = .2
    with pytest.raises(ValueError):
        report.validate(data)


def test_jump_threshold():
    data = fixture()
    jump = data["seeds"]["1"]["4578"]["jump"]
    jump["center"] = 1e-4
    assert report.checks_passed(data)
    jump["center"] = 1.001e-4
    assert "核验失败" in report.conclusion(data)
    assert report.decisions(data)["B"][1] is None
