"""Analysis of PLAN 2l (single-neuron and linear read-out); called by scripts/p0b_probes.py analyze.

Classification per task uses the full-width best single neuron (kind "single"): A, E and E' are all 4,096 wide,
so A - E and A - E' compare equal candidate pools, and E / E' carry the pool-size effect of A - B (Carbon R2l
items 1-2). The size-matched random subsets (single_matched) and A's lineage-matched subsets (single_lineage) are
sensitivity readings only."""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
from p0b_probes import MODELS, TASKS  # noqa: E402

KINDS = ("single", "single_matched", "linear", "linear_matched")
N_CLASS, N_REPS = 5000, 1000
LIN_FLOOR, SINGLE_CEIL = 0.70, 0.97
ALPHA = 0.05
CONTRASTS = (("A", "B"), ("E", "B"), ("A", "E"), ("E_prime", "B"), ("A", "E_prime"), ("B", "trunk"))
CLASS_TEXT = {"clone": "A 特有", "capacity": "一般容量", "none": "未见增量", "other": "其他",
              "inconsistent": "种子间不一致"}
STATEMENT = {
    "clone": "按任务计，多数保留任务显示克隆分裂特有的单神经元可读性增量（A 高于 B、E 与 E′）",
    "capacity": "按任务计，多数保留任务显示一般容量效应（A、E 都高于 B，未检出 A 与 E 的差异）",
    "none": "按任务计，多数保留任务未见扩容带来的单神经元可读性增量",
    "mixed": "保留任务之间结果不一，未达任何一类过半，逐项列出",
    "na": "不可评（没有保留任务）",
}


def load(d: Path):
    res = json.loads((d / "result.json").read_text())
    if not res.get("complete"):
        raise ValueError(f"{d}: incomplete")
    if gs.sha256(d / "probes.npz") != res["outputs"]["probes.npz"]:
        raise ValueError(f"{d}: sha256 mismatch")
    st = res["settings"]
    if st["n_class"] != N_CLASS or st["n_reps"] != N_REPS or st["models"] != [m for m, _, _ in MODELS]:
        raise ValueError(f"{d}: not a full run ({st['n_class']}, {st['models']})")
    with np.load(d / "probes.npz") as z:
        reps = {k: z[k].astype(np.float64) for k in z.files if k.startswith("reps|")}
        cal = {k: z[k].astype(np.float64) for k in z.files if k.startswith("auc_cal|")}
        samples = {k: z[k] for k in z.files if not k.startswith(("reps|", "auc_"))}
    for k, v in reps.items():
        if not np.isfinite(v).all():
            raise ValueError(f"{d}: non-finite replicates {k}")
    return res, reps, cal, samples


def best_layer(res, reps, model, task, kind, n_layers=4):
    pts = [res["stats"][f"{model}|{task}|{l}|{kind}"]["auc"] for l in range(n_layers)]
    rr = np.stack([reps[f"reps|{model}|{task}|{l}|{kind}"] for l in range(n_layers)])
    return float(max(pts)), int(np.argmax(pts)), rr.max(0)


def ci(x):
    lo, hi = np.percentile(x, [100 * ALPHA / 2, 100 * (1 - ALPHA / 2)])
    return [float(lo), float(hi)]


def classify(c):
    ab, eb, ae, ap = c[("A", "B")]["ci"], c[("E", "B")]["ci"], c[("A", "E")]["ci"], c[("A", "E_prime")]["ci"]
    if ab[0] > 0 and ae[0] > 0 and ap[0] > 0:
        return "clone"
    if ab[0] > 0 and eb[0] > 0 and ae[0] <= 0 <= ae[1]:
        return "capacity"
    if ab[0] <= 0 and eb[0] <= 0:
        return "none"
    return "other"


def run_analyze(runs, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=False)
    data, cals, samp = {}, {}, {}
    for d in runs:
        res, reps, cal, samples = load(Path(d))
        data[str(res["seed"])] = (res, reps)
        cals[str(res["seed"])], samp[str(res["seed"])] = cal, samples
    if sorted(data) != ["0", "1"]:
        raise ValueError(f"need seeds 0 and 1, got {sorted(data)}")
    if samp["0"].keys() != samp["1"].keys() or any(not np.array_equal(samp["0"][k], samp["1"][k]) for k in samp["0"]):
        raise ValueError("the two seeds were run on different samples")
    models = [m for m, _, _ in MODELS]
    result = dict(version=1, runs=[str(r) for r in runs], provenance=dict(
        script_sha256=gs.sha256(Path(__file__)), driver_sha256=gs.sha256(REPO / "scripts/p0b_probes.py"),
        plan_sha256=gs.sha256(REPO / "docs/PLAN.md"), started_utc=pd._now()),
        settings=dict(lin_floor=LIN_FLOOR, single_ceil=SINGLE_CEIL, alpha=ALPHA), tasks={}, seeds={})
    for seed, (res, reps) in data.items():
        block = dict(tasks=res["tasks"], best={}, layers={}, contrasts={})
        for task in TASKS:
            for model in models:
                for kind in KINDS:
                    p, layer, _ = best_layer(res, reps, model, task, kind)
                    block["best"][f"{model}|{task}|{kind}"] = dict(auc=p, layer=layer)
                    block["layers"][f"{model}|{task}|{kind}"] = [res["stats"][f"{model}|{task}|{l}|{kind}"]["auc"]
                                                                  for l in range(4)]
            for kind in ("single_matched", "linear_matched", "single", "linear"):
                for x, y in CONTRASTS:
                    px, _, rx = best_layer(res, reps, x, task, kind)
                    py, _, ry = best_layer(res, reps, y, task, kind)
                    block["contrasts"][f"{task}|{kind}|{x}-{y}"] = dict(diff=px - py, ci=ci(rx - ry))
            # descriptive (Carbon R2l items 1, 5): A's lineage-matched single neuron against B; single - linear
            # (does the single neuron gain more than the whole layer?); single at B's calibration-best layer
            if f"A|{task}|0|single_lineage" in res["stats"]:
                px, _, rx = best_layer(res, reps, "A", task, "single_lineage")
                py, _, ry = best_layer(res, reps, "B", task, "single")
                block["contrasts"][f"{task}|single_lineage|A-B"] = dict(diff=px - py, ci=ci(rx - ry))
            gap = {}
            for model in models:
                ps, _, rs = best_layer(res, reps, model, task, "single")
                pl, _, rl = best_layer(res, reps, model, task, "linear")
                gap[model] = (ps - pl, rs - rl)
            for x, y in CONTRASTS:
                block["contrasts"][f"{task}|gap|{x}-{y}"] = dict(diff=gap[x][0] - gap[y][0], ci=ci(gap[x][1] - gap[y][1]))
            cal_b = [np.abs(cals[seed][f"auc_cal|B|{task}|{l}"] - 0.5).max() for l in range(4)]
            lb = int(np.argmax(cal_b))
            block.setdefault("fixed_layer", {})[task] = lb
            for x, y in CONTRASTS:
                kx, ky = f"reps|{x}|{task}|{lb}|single", f"reps|{y}|{task}|{lb}|single"
                block["contrasts"][f"{task}|single_fixed|{x}-{y}"] = dict(
                    diff=res["stats"][f"{x}|{task}|{lb}|single"]["auc"] - res["stats"][f"{y}|{task}|{lb}|single"]["auc"],
                    ci=ci(reps[kx] - reps[ky]))
            block.setdefault("pos_rate", {})[task] = {
                m: [res["stats"][f"{m}|{task}|{l}|single"].get("pos_rate_eval") for l in range(4)] for m in models}
        result["seeds"][seed] = block
    retained, classes = [], {}
    for task in TASKS:
        keep = task != "control"
        info = {}
        for seed, block in result["seeds"].items():
            lin = block["best"][f"B|{task}|linear"]["auc"]
            single = block["best"][f"B|{task}|single"]["auc"]
            info[seed] = dict(B_linear=lin, B_single=single)
            keep &= lin >= LIN_FLOOR and single <= SINGLE_CEIL
        per_seed = {}
        for seed, block in result["seeds"].items():
            c = {(x, y): block["contrasts"][f"{task}|single|{x}-{y}"] for x, y in CONTRASTS}
            per_seed[seed] = classify(c)
        cls = per_seed["0"] if per_seed["0"] == per_seed["1"] else "inconsistent"
        result["tasks"][task] = dict(retained=bool(keep), screen=info, class_per_seed=per_seed, cls=cls)
        if keep:
            retained.append(task)
            classes[task] = cls
    if not retained:
        key = "na"
    else:
        counts = {k: sum(c == k for c in classes.values()) for k in ("clone", "capacity", "none", "other", "inconsistent")}
        main = {k: counts[k] for k in ("clone", "capacity", "none")}
        best = max(main, key=main.get)
        key = best if main[best] * 2 > len(retained) else "mixed"
        result["counts"] = counts
    result["retained"] = retained
    result["statement"] = dict(key=key, text=STATEMENT[key])
    pd.write_json(out / "result.json", result)
    return result
