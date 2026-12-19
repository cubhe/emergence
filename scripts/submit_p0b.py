#!/usr/bin/env python
"""Submit Phase 0b runs (PLAN v2.4 step 2c) as scripts/slurm/p0b_train.sh jobs.

  lr      three 1,000-step runs of the trunk setting (seed 0) at the registered peak learning rates
  trunk   the trunk of one seed: steps 0-4,578 (0.3B tokens), checkpoint at the growth step
  branch  the 12 branches of one seed from its trunk checkpoint (afterok dependency on --after)
  divergence  copy-pair statistics (scripts/p0b_divergence.py) of every saved checkpoint of the split
          branches of one seed on both probes (afterany dependency on the comma-separated job ids in --after)
Seeds: init seed s, data seed 100 + s, split-noise seed 1000 + s (center) and 2000 + s (center replicate).
--dry-run prints the sbatch commands only.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

S = Path("/global/scratch/users/cubhe/emergence")
REPO = Path(__file__).resolve().parents[1]
TOKENS_PER_STEP = 64 * 1024
TOTAL = 15259                     # 0.3B + 0.7B tokens
GROW = 4578                       # 0.3B tokens
ANALYSIS_TOKENS = [0.01e9, 0.05e9, 0.1e9, 0.2e9, 0.4e9, 0.7e9]
ANALYSIS_STEPS = [GROW + round(t / TOKENS_PER_STEP) for t in ANALYSIS_TOKENS]
ANALYSIS_STEPS[-1] = TOTAL
DECAY_START = TOTAL - round(0.2 * TOTAL)        # 12,207 (+0.5B): separates stable-phase divergence from the decay
SAVE_STEPS = sorted(set(ANALYSIS_STEPS + [DECAY_START]))
EPS0_SHORT_STOP = GROW + round(0.05e9 / TOKENS_PER_STEP)
PROBES = [S / "data/fineweb_edu_neox/probe_fineweb_edu_10M.npz", S / "data/probe_pile_val_10M.npz"]
NOT_SPLIT = ("B", "E", "E_prime")


def common(seed: int, lr: float) -> list[str]:
    return ["--train-data", str(S / "data/fineweb_edu_neox/train"), "--eval-data", str(S / "data/fineweb_edu_neox/eval"),
            "--eval-every", "500", "--eval-batches", "64", "--log-every", "50", "--ckpt-every", "500",
            "--init-seed", str(seed), "--data-seed", str(100 + seed), "--total-steps", str(TOTAL),
            "--lr", str(lr), "--deterministic"]


def branches(seed: int) -> dict[str, list[str]]:
    c, r = str(1000 + seed), str(2000 + seed)
    sp = ["--grow", "split", "--split-mode", "perp"]
    return {
        "center": sp + ["--split-eps", "0.05", "--noise-seed", c],
        "center_rep": sp + ["--split-eps", "0.05", "--noise-seed", r],
        "eps0.01": sp + ["--split-eps", "0.01", "--noise-seed", c],
        "eps0.2": sp + ["--split-eps", "0.2", "--noise-seed", c],
        "eps_parallel": ["--grow", "split", "--split-mode", "parallel", "--split-eps", "0.05", "--noise-seed", c],
        "delta0.01": sp + ["--split-eps", "0", "--split-delta", "0.01", "--noise-seed", c],
        "delta0.05": sp + ["--split-eps", "0", "--split-delta", "0.05", "--noise-seed", c],
        "reset_moments": sp + ["--split-eps", "0.05", "--noise-seed", c, "--reset-moments"],
        "B": ["--grow", "none"],
        "E": ["--grow", "expand", "--noise-seed", c],
        "E_prime": ["--grow", "expand", "--noise-seed", c, "--expand-keep-old-lr"],
        "eps0_short": sp + ["--split-eps", "0", "--noise-seed", c, "--stop-step", str(EPS0_SHORT_STOP)],
    }


def sbatch(name: str, args: list[str], dry: bool, after: str | None = None, wrapper: str = "p0b_train.sh",
           var: str = "ARGS", dep: str = "afterok") -> str:
    cmd = ["sbatch", "--parsable", f"--job-name=emg_p0b_{name}", f"--export=ALL,{var}={' '.join(args)}"]
    if after:
        cmd.append(f"--dependency={dep}:{after.replace(',', ':')}")
    cmd.append(str(REPO / "scripts/slurm" / wrapper))
    if dry:
        print(" ".join(cmd))
        return "DRY"
    out = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout.strip()
    print(name, out)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=("lr", "trunk", "branch", "divergence"))
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--lr", type=float, default=None, help="peak learning rate chosen by the lr runs")
    ap.add_argument("--after", default=None, help="job id the branches depend on (the trunk)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    root = S / "runs/p0b"
    if a.what == "lr":
        for lr in (5e-4, 1e-3, 2e-3):
            sbatch(f"lr{lr:g}", common(0, lr) + ["--out", str(root / f"lr_select/lr{lr:g}"), "--stop-step", "1000"], a.dry_run)
        return
    tag = f"seed{a.seed}"
    if a.what == "divergence":
        ckpts = []
        for name in branches(a.seed):          # center and center_rep first: they decide V1 / V2
            if name in NOT_SPLIT:
                continue
            steps = [s for s in SAVE_STEPS if name != "eps0_short" or s <= EPS0_SHORT_STOP]
            ckpts += [str(root / tag / name / f"step{s:06d}.pt") for s in steps]
        args = ["scripts/p0b_divergence.py", "--ckpts", *ckpts, "--probes", *map(str, PROBES),
                "--out", str(root / tag / "divergence")]
        sbatch(f"div_{tag}", args, a.dry_run, after=a.after, wrapper="p0a_one.sh", var="CMD", dep="afterany")
        return
    if a.lr is None:
        raise SystemExit("--lr is required for trunk and branch runs")
    if a.what == "trunk":
        sbatch(f"trunk_{tag}", common(a.seed, a.lr) + ["--out", str(root / tag / "trunk"), "--stop-step", str(GROW),
                                                        "--save-steps", str(GROW)], a.dry_run)
        return
    trunk_ck = root / tag / "trunk" / f"step{GROW:06d}.pt"
    for name, extra in branches(a.seed).items():
        args = common(a.seed, a.lr) + ["--out", str(root / tag / name), "--init-from", str(trunk_ck),
                                       "--save-steps", *map(str, SAVE_STEPS)] + extra
        sbatch(f"{name}_{tag}", args, a.dry_run, after=a.after)


if __name__ == "__main__":
    main()
