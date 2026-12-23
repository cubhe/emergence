#!/usr/bin/env python
"""PLAN 2n: 2l's best single neuron with an activity gate (descriptive; Carbon R2l-T items 3, 5 and 6).

Subcommands
  run      (GPU, one seed) The samples, activations and document-bootstrap weights of 2l (scripts/p0b_probes.py,
           rebuilt here with the same code and checked against 2l's stored samples before any model is loaded),
           models B, A (center), E and
           E_prime at step 15259. Per task, layer and model: every neuron's positive-activation rate (post-GELU > 0)
           on the calibration and evaluation samples; the single neuron chosen on calibration (largest |AUC - 1/2|,
           oriented) among all neurons ("ungated", which must reproduce 2l) and among neurons whose calibration
           positive rate is >= GATE ("gated"; stop if no neuron passes); evaluation AUC and replicates of each;
           positive rates stored in float64. Output: <out>/active.npz, <out>/result.json.
  analyze  (CPU) Both seeds. Verification against 2l (stop on failure): checkpoints and samples identical; per model,
           task and layer the ungated neuron equals 2l's and its evaluation AUC, replicates and evaluation positive
           rate agree within TOL (a bitwise reproduction on the same GPU architecture: one flipped pair moves the AUC
           by 2e-8); the ungated 2l rule gives 2l's per-seed classes and statement. Then:
           (i) how often the gate binds (the ungated neuron has calibration positive rate < GATE); (ii) the 2l rule
           with gated neurons (best layer by evaluation AUC, replicate-wise maximum over layers; 2l's retained tasks,
           contrasts, 95% intervals, classify and the majority statement); (iii) layer and neuron chosen jointly on
           calibration among gated neurons (layer with the largest calibration |AUC - 1/2| of its gated pick),
           evaluated once, same contrasts and classes; (iv) the 2l screening (B linear >= 0.70, B single <= 0.97)
           with the gated B single neuron; (v) for v2.5 decision 14 (Carbon R2n item 4): per seed the median and range
           over retained tasks of each contrast and the range of the seed difference per task; the v2.5 draft's
           candidate screen (B linear >= 0.70, B single <= 0.95, difference >= 0.05; stratum B linear >= 0.99); the
           classes with E' symmetric to E and with E' as the only control; active units per half width (E, E': old /
           new); best-layer neurons inactive on evaluation; E / E' winners that are new units; A's winner a copy of
           B's at B's calibration-best layer. Output: <out>/result.json and a report.
Descriptive: 2l's verdict is not changed.
Usage: p0b_probes_active.py run --seed S --out DIR | analyze --runs DIR0 DIR1 --out DIR --report REPORT.md
"""
import argparse
import json
import socket
import sys
import time
from pathlib import Path

import numpy as np
import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "scripts"))
import p0b_direction as pd  # noqa: E402
import p0b_gain_scores as gs  # noqa: E402
import p0b_probes as pb  # noqa: E402
import p0b_probes_analyze as pa  # noqa: E402
from emergence import readout as ro  # noqa: E402
from emergence.model import ModelConfig, Transformer  # noqa: E402

PROBES = Path("/global/scratch/users/cubhe/emergence/runs/p0b_probes_20261223")
MODELS = tuple(m for m in pb.MODELS if m[0] != "trunk")
NAMES = [m[0] for m in MODELS]
GATE = 0.01
TOL = 1e-9
KINDS = ("ungated", "gated")
CONTRASTS = (("A", "B"), ("E", "B"), ("A", "E"), ("E_prime", "B"), ("A", "E_prime"))
SOURCES = ("scripts/p0b_probes.py", "scripts/p0b_probes_analyze.py", "scripts/p0b_direction.py",
           "src/emergence/readout.py", "src/emergence/model.py")


def provenance() -> dict:
    head, modified = pd.git_state()
    return dict(script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
                git_head=head, git_modified=modified, source_sha256={s: gs.sha256(REPO / s) for s in SOURCES},
                started_utc=pd._now(), slurm_job_id=pd.os.getenv("SLURM_JOB_ID"), python=sys.version,
                numpy=np.__version__, torch=torch.__version__, hostname=socket.gethostname(),
                device=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None)


def build_samples(gains, seed):
    """2l's samples, union of positions and evaluation documents (same code as p0b_probes.run)."""
    meta, docs = pb.gst.load_seed(gains / f"seed{seed}", seed)
    fw = docs["tokens"].astype(np.int64)
    pile = pb.pile_docs()
    tab = pb.token_tables(ModelConfig().vocab_size)
    labels = pb.task_labels(fw, tab)
    fw_split = np.arange(len(fw)) % 2
    samples = {}
    for ti, task in enumerate(pb.TASKS):
        for split in (0, 1):
            rng = np.random.default_rng([2, ti, split])
            if task == "code":
                lab = np.repeat(pile["code"][:, None], pb.LENGTH - 1, 1).astype(np.int8)
                lab[:, 0] = -1
                samples[(task, split)] = pb.sample(lab, np.flatnonzero(pile["split"] == split), rng, pb.N_CLASS)
            else:
                samples[(task, split)] = pb.sample(labels[task], np.flatnonzero(fw_split == split), rng, pb.N_CLASS)
    union = {}
    for corpus in ("fw", "pile"):
        keys = [(d, k) for (task, split), (d, k, y) in samples.items() if (task == "code") == (corpus == "pile")]
        dk = np.unique(np.concatenate([d * pb.LENGTH + k for d, k in keys]))
        union[corpus] = (dk // pb.LENGTH, dk % pb.LENGTH, dk)
    eval_docs = {"fw": np.flatnonzero(fw_split == 1), "pile": np.flatnonzero(pile["split"] == 1)}
    return fw, pile, samples, union, eval_docs


def run(root, gains, out, seed, device):
    t0 = time.monotonic()
    out.mkdir(parents=True, exist_ok=False)
    result = dict(version=1, complete=False, seed=seed, settings=dict(
        gate=GATE, models=NAMES, n_class=pb.N_CLASS, n_reps=pb.N_REPS, boot_seed=pb.BOOT_SEED, tf32=False),
        provenance=provenance(), checkpoints={}, stats={})
    fw, pile, samples, union, eval_docs = build_samples(gains, seed)
    with np.load(PROBES / f"seed{seed}" / "probes.npz") as z:   # fail early if the samples are not 2l's
        for (t, s), vals in samples.items():
            for fld, v in zip(("doc", "pos", "y"), vals):
                if not np.array_equal(z[f"{t}_{s}_{fld}"], v):
                    raise RuntimeError(f"sample {t} {s} {fld} differs from 2l")
    n_eval_docs = {c: len(v) for c, v in eval_docs.items()}
    w = {c: torch.as_tensor(np.random.default_rng([pb.BOOT_SEED, i]).exponential(size=(pb.N_REPS, n)), device=device)
         for i, (c, n) in enumerate(n_eval_docs.items())}
    signature = pd.data_signature(root, seed)
    arrays = {f"{t}_{s}_{f}": v for (t, s), vals in samples.items() for f, v in zip(("doc", "pos", "y"), vals)}
    stats = result["stats"]

    def log(msg):
        print(f"seed {seed} {time.monotonic() - t0:7.1f}s {msg}", flush=True)

    for name, branch, step in MODELS:
        ck, digest = pd.load_checkpoint(root, seed, branch, step, signature)
        result["checkpoints"][f"{branch}_{step}"] = digest
        model = Transformer(ModelConfig(**ck["model_cfg"]))
        model.load_state_dict(ck["model"])
        del ck
        model = model.to(device).eval().requires_grad_(False)
        acts = {c: pb.activations(model, fw if c == "fw" else pile["tokens"], union[c][0], union[c][1], device)
                for c in union}
        log(f"{name}: activations")
        for task in pb.TASKS:
            c = "pile" if task == "code" else "fw"
            rows = {}
            for split in (0, 1):
                d, k, y = samples[(task, split)]
                doc_index = d if split == 0 else np.searchsorted(eval_docs[c], d)
                rows[split] = (torch.as_tensor(np.searchsorted(union[c][2], d * pb.LENGTH + k), device=device),
                               torch.as_tensor(y, device=device).bool(), torch.as_tensor(doc_index, device=device))
            for layer in range(len(model.blocks)):
                xc, xe = acts[c][layer][rows[0][0]], acts[c][layer][rows[1][0]]
                yc, ye, de = rows[0][1], rows[1][1], rows[1][2]
                a_cal = ro.auc(xc, yc)
                rate_cal, rate_eval = (xc > 0).double().mean(0), (xe > 0).double().mean(0)
                active = torch.nonzero(rate_cal >= GATE).flatten()
                if not len(active):
                    raise RuntimeError(f"{name} {task} layer {layer}: no neuron passes the gate")
                picks = {"ungated": ro.pick(a_cal), "gated": ro.pick(a_cal, active)}
                for kind, (j, sign) in picks.items():
                    p, reps = pb.boot_auc(sign * xe[:, j].double(), ye, de, n_eval_docs[c], w[c])
                    stats[f"{name}|{task}|{layer}|{kind}"] = dict(
                        auc=p, neuron=int(j), sign=int(sign), cal_dev=float(abs(float(a_cal[j]) - 0.5)),
                        rate_cal=float(rate_cal[j]), rate_eval=float(rate_eval[j]), n_active=int(len(active)))
                    arrays[f"reps|{name}|{task}|{layer}|{kind}"] = reps.cpu().numpy().astype(np.float64)
                arrays[f"rate_cal|{name}|{task}|{layer}"] = rate_cal.cpu().numpy()
                arrays[f"rate_eval|{name}|{task}|{layer}"] = rate_eval.cpu().numpy()
            log(f"{name} {task}")
        del model, acts
        torch.cuda.empty_cache()
        pd.write_json(out / "result.json", result)
    result["outputs"] = {"active.npz": pd.write_npz(out / "active.npz", arrays)}
    result.update(complete=True, elapsed_seconds=time.monotonic() - t0, ended_utc=pd._now(),
                  max_memory_bytes=torch.cuda.max_memory_allocated() if device.type == "cuda" else None)
    pd.write_json(out / "result.json", result)
    log("complete")


# ----------------------------------------------------------------------------- analyze
def load_run(d: Path):
    res = json.loads((d / "result.json").read_text())
    if not res.get("complete") or gs.sha256(d / "active.npz") != res["outputs"]["active.npz"]:
        raise SystemExit(f"{d}: incomplete or sha256 mismatch")
    st = res["settings"]
    if st["models"] != NAMES or st["gate"] != GATE or st["n_class"] != pb.N_CLASS or st["n_reps"] != pb.N_REPS:
        raise SystemExit(f"{d}: settings differ")
    with np.load(d / "active.npz") as z:
        arr = {k: z[k] for k in z.files}
    if not all(np.isfinite(v).all() for k, v in arr.items() if k.startswith("reps|")):
        raise SystemExit(f"{d}: non-finite replicates")
    return res, arr


def verify(seed, res, arr):
    """Samples, checkpoints, ungated neurons, AUCs, replicates and positive rates must match 2l's run of this seed."""
    ref = json.loads((PROBES / f"seed{seed}" / "result.json").read_text())
    for k, v in res["checkpoints"].items():
        if ref["checkpoints"].get(k) != v:
            raise SystemExit(f"seed {seed}: checkpoint {k} differs from 2l")
    with np.load(PROBES / f"seed{seed}" / "probes.npz") as z:
        for k in z.files:
            if not k.startswith(("reps|", "auc_")) and not np.array_equal(z[k], arr[k]):
                raise SystemExit(f"seed {seed}: sample {k} differs from 2l")
        worst = 0.0
        for name in NAMES:
            for task in pb.TASKS:
                for layer in range(4):
                    mine, theirs = res["stats"][f"{name}|{task}|{layer}|ungated"], ref["stats"][f"{name}|{task}|{layer}|single"]
                    if mine["neuron"] != int(theirs["extra"]):
                        raise SystemExit(f"seed {seed} {name} {task} {layer}: neuron {mine['neuron']} vs 2l {theirs['extra']}")
                    d = max(abs(mine["auc"] - theirs["auc"]), abs(mine["rate_eval"] - theirs["pos_rate_eval"]),
                            float(np.abs(arr[f"reps|{name}|{task}|{layer}|ungated"] - z[f"reps|{name}|{task}|{layer}|single"]).max()))
                    worst = max(worst, d)
    if not worst <= TOL:
        raise SystemExit(f"seed {seed}: ungated results differ from 2l by {worst}")
    return worst


def best(res, arr, model, task, kind, rule):
    """(point, replicates, layer) under rule 'eval' (2l: best layer by evaluation AUC, replicate-wise max) or 'cal'
    (the layer whose pick of this kind has the largest calibration |AUC - 1/2|, evaluated once)."""
    if rule not in ("eval", "cal"):
        raise ValueError(rule)
    pts = [res["stats"][f"{model}|{task}|{l}|{kind}"]["auc"] for l in range(4)]
    rr = np.stack([arr[f"reps|{model}|{task}|{l}|{kind}"] for l in range(4)])
    if rule == "eval":
        return float(max(pts)), rr.max(0), int(np.argmax(pts))
    l = int(np.argmax([res["stats"][f"{model}|{task}|{l}|{kind}"]["cal_dev"] for l in range(4)]))
    return float(pts[l]), rr[l], l


def classify_sym(c):
    """2l's classes with E' treated like E (v2.5 draft, P2: E' symmetric)."""
    ab, eb, qb, ae, aq = (c[k]["ci"] for k in (("A", "B"), ("E", "B"), ("E_prime", "B"), ("A", "E"), ("A", "E_prime")))
    if ab[0] > 0 and ae[0] > 0 and aq[0] > 0:
        return "clone"
    if ab[0] > 0 and eb[0] > 0 and qb[0] > 0 and ae[0] <= 0 <= ae[1] and aq[0] <= 0 <= aq[1]:
        return "capacity"
    if ab[0] <= 0 and eb[0] <= 0 and qb[0] <= 0:
        return "none"
    return "other"


def classify_eprime(c):
    """Classes with E' as the only random-growth control (v2.5 decision 8)."""
    ab, qb, aq = (c[k]["ci"] for k in (("A", "B"), ("E_prime", "B"), ("A", "E_prime")))
    if ab[0] > 0 and aq[0] > 0:
        return "clone"
    if ab[0] > 0 and qb[0] > 0 and aq[0] <= 0 <= aq[1]:
        return "capacity"
    if ab[0] <= 0 and qb[0] <= 0:
        return "none"
    return "other"


CLASSIFIERS = {"2l": pa.classify, "sym": classify_sym, "eprime": classify_eprime}
CLF_TEXT = {"2l": "2l 的分类", "sym": "E′ 与 E 对称", "eprime": "只用 E′ 作对照"}
V25_SINGLE_CEIL, V25_MARGIN, V25_STRATUM = 0.95, 0.05, 0.99   # v2.5 draft, P2 (R2l-T item 5): candidates, not frozen
HALF = 2048


def statement(classes, retained):
    counts = {k: sum(classes[t] == k for t in retained) for k in ("clone", "capacity", "none", "other", "inconsistent")}
    main = {k: counts[k] for k in ("clone", "capacity", "none")}
    top = max(main, key=main.get)
    key = top if main[top] * 2 > len(retained) else "mixed"
    return dict(counts=counts, statement=key, statement_text=pa.STATEMENT[key])


def analyze(runs, out: Path, report: Path | None):
    if out.exists() or (report is not None and report.exists()):
        raise SystemExit("output exists; refusing to overwrite")
    if len(runs) != 2:
        raise SystemExit("need exactly two run directories")
    data = {}
    for d in runs:
        res, arr = load_run(Path(d))
        data[str(res["seed"])] = (res, arr)
    if sorted(data) != ["0", "1"]:
        raise SystemExit(f"need seeds 0 and 1, got {sorted(data)}")
    an2l = json.loads((PROBES / "analysis" / "result.json").read_text())
    retained = an2l["retained"]
    head, modified = pd.git_state()
    result = dict(version=1, runs=[str(r) for r in runs], settings=dict(
        gate=GATE, tol=TOL, retained_2l=retained, v25_single_ceil=V25_SINGLE_CEIL, v25_margin=V25_MARGIN,
        v25_stratum=V25_STRATUM), provenance=dict(
        script_sha256=gs.sha256(Path(__file__)), plan_sha256=gs.sha256(REPO / "docs/PLAN.md"),
        analysis_2l_sha256=gs.sha256(PROBES / "analysis" / "result.json"), git_head=head, git_modified=modified,
        started_utc=pd._now(), run_jobs={s: r["provenance"]["slurm_job_id"] for s, (r, _) in data.items()},
        run_devices={s: [r["provenance"].get("hostname"), r["provenance"].get("device")] for s, (r, _) in data.items()}),
        verification={}, seeds={}, rules={})
    for seed, (res, arr) in data.items():
        result["verification"][seed] = verify(int(seed), res, arr)
        cells = [res["stats"][f"{m}|{t}|{l}|ungated"] for m in NAMES for t in pb.TASKS for l in range(4)]
        blk = dict(gate_binds=[int(sum(c["rate_cal"] < GATE for c in cells)), len(cells)], best_layer_binds={},
                   n_active={}, halves={}, dead_eval={}, new_unit_winner={}, sibling={})
        for m in NAMES:
            n = 0
            for t in retained:
                _, _, l = best(res, arr, m, t, "ungated", "eval")
                n += res["stats"][f"{m}|{t}|{l}|ungated"]["rate_cal"] < GATE
            blk["best_layer_binds"][m] = [int(n), len(retained)]
            na = [res["stats"][f"{m}|{t}|{l}|gated"]["n_active"] for t in pb.TASKS for l in range(4)]
            blk["n_active"][m] = [int(min(na)), int(max(na))]
            if m != "B":   # active units in the first and second half (E, E': old, new; A: copy 1, copy 2)
                h = [((arr[f"rate_cal|{m}|{t}|{l}"][:HALF] >= GATE).sum(), (arr[f"rate_cal|{m}|{t}|{l}"][HALF:] >= GATE).sum())
                     for t in pb.TASKS for l in range(4)]
                blk["halves"][m] = [float(np.median([x for x, _ in h])), float(np.median([y for _, y in h]))]
        for kind, rule in (("ungated", "eval"), ("gated", "eval"), ("gated", "cal")):
            n = 0
            for m in NAMES:
                for t in retained:
                    _, _, l = best(res, arr, m, t, kind, rule)
                    n += res["stats"][f"{m}|{t}|{l}|{kind}"]["rate_eval"] < GATE
            blk["dead_eval"][f"{kind}|{rule}"] = [int(n), len(NAMES) * len(retained)]
        for m in ("E", "E_prime"):
            n = 0
            for t in retained:
                _, _, l = best(res, arr, m, t, "gated", "cal")
                n += res["stats"][f"{m}|{t}|{l}|gated"]["neuron"] >= HALF
            blk["new_unit_winner"][m] = [int(n), len(retained)]
        n = 0
        for t in retained:
            _, _, lb = best(res, arr, "B", t, "gated", "cal")
            n += res["stats"][f"A|{t}|{lb}|gated"]["neuron"] % HALF == res["stats"][f"B|{t}|{lb}|gated"]["neuron"]
        blk["sibling"] = [int(n), len(retained)]
        result["seeds"][seed] = blk
    for rule in ("eval", "cal"):
        for kind in KINDS:
            key = f"{kind}|{rule}"
            tasks = {}
            for task in pb.TASKS:
                classes = {k: {} for k in CLASSIFIERS}
                contrasts, screen = {}, {}
                for seed, (res, arr) in data.items():
                    b = {m: best(res, arr, m, task, kind, rule) for m in NAMES}
                    c = {(x, y): dict(diff=b[x][0] - b[y][0], ci=pa.ci(b[x][1] - b[y][1])) for x, y in CONTRASTS}
                    contrasts[seed] = {f"{x}-{y}": v for (x, y), v in c.items()}
                    contrasts[seed]["layers"] = {m: b[m][2] for m in NAMES}
                    contrasts[seed]["auc"] = {m: b[m][0] for m in NAMES}
                    for k, fn in CLASSIFIERS.items():
                        classes[k][seed] = fn(c)
                    lin = an2l["tasks"][task]["screen"][seed]["B_linear"]
                    screen[seed] = dict(B_linear=lin, B_single=b["B"][0],
                                        v25=bool(lin >= pa.LIN_FLOOR and b["B"][0] <= V25_SINGLE_CEIL and lin - b["B"][0] >= V25_MARGIN),
                                        ceiling=bool(lin >= V25_STRATUM))
                keep = task != "control" and all(s["B_linear"] >= pa.LIN_FLOOR and s["B_single"] <= pa.SINGLE_CEIL
                                                  for s in screen.values())
                keep25 = task != "control" and all(s["v25"] for s in screen.values())
                tasks[task] = dict(classes={k: dict(per_seed=v, cls=v["0"] if v["0"] == v["1"] else "inconsistent")
                                            for k, v in classes.items()},
                                   contrasts=contrasts, screen=screen, retained_if_rescreened=bool(keep),
                                   retained_v25=bool(keep25), ceiling_both=all(s["ceiling"] for s in screen.values()))
            clf = {k: statement({t: tasks[t]["classes"][k]["cls"] for t in retained}, retained) for k in CLASSIFIERS}
            med, gap = {}, {}
            for x, y in CONTRASTS:
                k = f"{x}-{y}"
                med[k] = {s: [float(np.median([tasks[t]["contrasts"][s][k]["diff"] for t in retained])),
                              float(min(tasks[t]["contrasts"][s][k]["diff"] for t in retained)),
                              float(max(tasks[t]["contrasts"][s][k]["diff"] for t in retained))] for s in data}
                g = [abs(tasks[t]["contrasts"]["0"][k]["diff"] - tasks[t]["contrasts"]["1"][k]["diff"]) for t in retained]
                gap[k] = [float(min(g)), float(max(g))]
            result["rules"][key] = dict(tasks=tasks, classifiers=clf, medians=med, seed_gap=gap,
                                        retained_v25=[t for t in pb.TASKS if tasks[t]["retained_v25"]],
                                        retained_v25_ceiling=[t for t in pb.TASKS if tasks[t]["retained_v25"] and tasks[t]["ceiling_both"]])
    ref = result["rules"]["ungated|eval"]
    for task in pb.TASKS:   # the ungated 2l rule must give 2l's classes and statement
        if ref["tasks"][task]["classes"]["2l"]["per_seed"] != an2l["tasks"][task]["class_per_seed"]:
            raise SystemExit(f"{task}: ungated classes differ from 2l")
    if ref["classifiers"]["2l"]["statement"] != an2l["statement"]["key"]:
        raise SystemExit("ungated statement differs from 2l")
    out.mkdir(parents=True)
    (out / "result.json").write_text(json.dumps(result, indent=1, allow_nan=False))
    if report is not None:
        write_report(result, out, report)
    return result


def f(x, d=3):
    return "—" if x is None else f"{x:.{d}f}"


RULE_TEXT = {"ungated|eval": "2l 原规则（不加门槛；评价集选层）", "gated|eval": "加门槛，评价集选层（2l 的选层方式）",
             "ungated|cal": "不加门槛，校准集联合选层与神经元", "gated|cal": "加门槛，校准集联合选层与神经元（R2l-T 第 5 项）"}
SHOW = ("A-B", "E-B", "E_prime-B", "A-E", "A-E_prime")
CNAME = {"A-B": "A−B", "E-B": "E−B", "E_prime-B": "E′−B", "A-E": "A−E", "A-E_prime": "A−E′"}


def write_report(r, out, report):
    s01 = ["0", "1"]
    S = r["seeds"]
    two = lambda g: " / ".join(g(S[s]) for s in s01)
    frac = lambda x: f"{x[0]}/{x[1]}"
    L = ["# 2n：加活跃度门槛后的 2l 单神经元结果（描述）\n",
         f"由 `scripts/p0b_probes_active.py` 从 `{out}/result.json` 生成。数值依次为种子 0 / 1。描述项，不改 2l 的判定。\n",
         f"运行溯源：git {(r['provenance']['git_head'] or '')[:12]}，工作树改动 {len(r['provenance']['git_modified'] or [])} 个文件，"
         f"分析脚本 sha256 {r['provenance']['script_sha256'][:12]}，作业 {r['provenance']['run_jobs']['0']} / {r['provenance']['run_jobs']['1']}"
         f"（{' / '.join(str(x[0]) + '，' + str(x[1]) for x in r['provenance']['run_devices'].values())}）。\n",
         f"核验：检查点与样本与 2l 相同；不加门槛时每个（模型、任务、层）选出的神经元与 2l 相同，评价 AUC、重抽样复本与正激活率的最大差为 "
         f"{r['verification']['0']:.1e} / {r['verification']['1']:.1e}（容差 {r['settings']['tol']:g}，同 GPU 架构下的逐位复现）；"
         "不加门槛、按 2l 规则得到的逐种子分类与陈述与 2l 相同。\n",
         f"门槛：校准样本上正激活率 ≥ {r['settings']['gate']}。保留任务沿用 2l 的 {len(r['settings']['retained_2l'])} 个：{'、'.join(r['settings']['retained_2l'])}。"
         "两个种子共用文档重抽样权重，区间不含训练种子的波动。\n",
         "## 门槛与候选池\n",
         f"- 全部（模型 × 任务 × 层）格中，不加门槛选出的神经元校准正激活率低于门槛的：{two(lambda b: frac(b['gate_binds']))}。",
         "- 2l 规则所选最佳层上（保留任务）：" + "；".join(f"{m} {two(lambda b: frac(b['best_layer_binds'][m]))}" for m in NAMES) + "。",
         "- 所选最佳层单神经元在评价样本上正激活率 < 0.01 的格（保留任务 × 4 个模型）：" + "；".join(
             f"{RULE_TEXT[k]} {two(lambda b: frac(b['dead_eval'][k]))}" for k in S["0"]["dead_eval"]) + "。",
         "- 每层活跃单元数（最少–最多）：" + "；".join(f"{m} {two(lambda b: str(b['n_active'][m][0]) + '–' + str(b['n_active'][m][1]))}" for m in NAMES) + "。",
         "- 前、后半宽的活跃单元数（任务 × 层的中位数；E、E′ 为旧、新单元，A 为两组副本）：" + "；".join(
             f"{m} {two(lambda b: f(b['halves'][m][0], 0) + '、' + f(b['halves'][m][1], 0))}" for m in ("A", "E", "E_prime")) + "。",
         "- 加门槛、校准集选层时，E、E′ 选中新单元的保留任务数：" + "；".join(f"{m} {two(lambda b: frac(b['new_unit_winner'][m]))}" for m in ("E", "E_prime")) + "。",
         f"- 在 B 的校准最佳层上（加门槛），A 选中的神经元是 B 选中神经元的副本的保留任务数：{two(lambda b: frac(b['sibling']))}。",
         "", "## 各规则下的分类与陈述（保留任务）\n",
         "| 规则 | 分类口径 | A 特有 | 一般容量 | 未见增量 | 其他 | 种子间不一致 | 陈述 |", "|---|---|---|---|---|---|---|---|"]
    for key, x in r["rules"].items():
        for k, v in x["classifiers"].items():
            c = v["counts"]
            L.append(f"| {RULE_TEXT[key]} | {CLF_TEXT[k]} | {c['clone']} | {c['capacity']} | {c['none']} | {c['other']} | {c['inconsistent']} | {v['statement_text']} |")
    L += ["", "## 保留任务上的对比中位数（种子 0 / 1；括号内为最小、最大）与同任务的种子间差（最小–最大）\n",
          "| 规则 | " + " | ".join(CNAME[k] for k in SHOW) + " |", "|---|" + "---|" * len(SHOW)]
    for key, x in r["rules"].items():
        L.append(f"| {RULE_TEXT[key]} | " + " | ".join(
            " / ".join(f"{f(x['medians'][k][s][0])}（{f(x['medians'][k][s][1])}, {f(x['medians'][k][s][2])}）" for s in s01)
            + f"；差 {f(x['seed_gap'][k][0])}–{f(x['seed_gap'][k][1])}" for k in SHOW) + " |")
    L += ["", f"## v2.5 草案候选筛选规则下的保留集（B 线性 ≥ 0.70、B 单神经元 ≤ {r['settings']['v25_single_ceil']}、两者之差 ≥ {r['settings']['v25_margin']}；"
          f"B 线性沿用 2l 的值）\n", "| 规则 | 保留任务 | 其中两种子 B 线性都 ≥ 0.99 |", "|---|---|---|"]
    for key, x in r["rules"].items():
        L.append(f"| {RULE_TEXT[key]} | {'、'.join(x['retained_v25']) or '无'}（{len(x['retained_v25'])} 个） | {'、'.join(x['retained_v25_ceiling']) or '无'} |")
    L.append("")
    for key, x in r["rules"].items():
        L.append(f"## {RULE_TEXT[key]}\n")
        L.append("| 任务 | 2l 分类（种子 0 / 1 → 合并） | B / A / E / E′ 的 AUC | " + " | ".join(f"{CNAME[k]} [95%]" for k in SHOW)
                 + " | 所选层 B / A / E / E′ | 按 2l 重筛保留 |")
        L.append("|---|---|---|" + "---|" * len(SHOW) + "---|---|")
        for task, t in x["tasks"].items():
            mark = "（2l 保留）" if task in r["settings"]["retained_2l"] else ""
            cs, cl = t["contrasts"], t["classes"]["2l"]
            cell = lambda k: " / ".join(f"{f(cs[s][k]['diff'])} [{f(cs[s][k]['ci'][0])}, {f(cs[s][k]['ci'][1])}]" for s in s01)
            L.append(f"| {task}{mark} | {pa.CLASS_TEXT[cl['per_seed']['0']]} / {pa.CLASS_TEXT[cl['per_seed']['1']]} → {pa.CLASS_TEXT[cl['cls']]} | "
                     + " / ".join("、".join(f(cs[s]['auc'][m]) for m in NAMES) for s in s01) + " | "
                     + " | ".join(cell(k) for k in SHOW) + " | "
                     + " / ".join("、".join(str(cs[s]['layers'][m]) for m in NAMES) for s in s01) + f" | {'是' if t['retained_if_rescreened'] else '否'} |")
        L.append("")
    report.write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("run")
    a.add_argument("--root", type=Path, default=pb.ROOT)
    a.add_argument("--gains", type=Path, default=pb.GAINS)
    a.add_argument("--seed", type=int, required=True, choices=pb.SEEDS)
    a.add_argument("--out", type=Path, required=True)
    b = sub.add_parser("analyze")
    b.add_argument("--runs", type=Path, nargs="+", required=True)
    b.add_argument("--out", type=Path, required=True)
    b.add_argument("--report", type=Path)
    args = ap.parse_args()
    if args.cmd == "run":
        if not torch.cuda.is_available() or pd.os.getenv("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE") == "1":
            raise RuntimeError("need CUDA without a TF32 override")
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        torch.set_float32_matmul_precision("highest")
        run(args.root, args.gains, args.out, args.seed, torch.device("cuda"))
    else:
        analyze(args.runs, args.out, args.report)


if __name__ == "__main__":
    main()
