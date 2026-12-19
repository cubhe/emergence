#!/bin/bash
#SBATCH --job-name=emg_p0a_perm
#SBATCH --account=pc_alsrixs
#SBATCH --partition=es1
#SBATCH --qos=es_normal
#SBATCH --gres=gpu:A40:1        # 100k-token b activations in bf16 (20 GB) + 6-layer correlation block (10 GB)
#SBATCH --exclude=n0005.es1,n0019.es1,n0020.es1,n0066.es1  # n0005 had uncorrectable ECC errors (2026-12-07); others flagged in earlier projects
#SBATCH --cpus-per-task=4       # QOS minimum is 2 per GPU
#SBATCH --mem=64G               # model loading and result arrays
#SBATCH --time=03:00:00         # 7 runs per checkpoint; one 100k-token run took 3.0-4.7 min in the regression test
#SBATCH --array=0-4
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.err
# PLAN v2.3 item 1a(3): exact permutation nulls on the first 100k probe tokens, one checkpoint per task:
# real matching (no permutation), global permutation x 3 seeds, within-token-ID permutation x 3 seeds.
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
SCRATCH=/global/scratch/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
PROBE="$SCRATCH/data/probe_pile_val_10M.npz"
STEPS=(0 1000 10000 25000 143000)
NUM_TOKENS="${NUM_TOKENS:-100000}"
step="${STEPS[$SLURM_ARRAY_TASK_ID]}"
base="$SCRATCH/runs/p0a_rosetta/perm_exact_100k/step$step"
mkdir -p "$base"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader

run() {  # $1: output name, $2: perm seed, $3: perm mode
  if [ -e "$base/$1/summary.json" ]; then echo "skip $base/$1 (exists)"; return; fi
  "$PY" "$REPO/scripts/rosetta_perm_exact.py" \
    --model-a "$SCRATCH/models/pythia-410m/step$step" \
    --model-b "$SCRATCH/models/pythia-410m-seed1/step$step" \
    --probe "$PROBE" --num-tokens "$NUM_TOKENS" --perm-seed "$2" --perm-mode "$3" --out "$base/$1"
}
run real -1 global
for seed in 1 2 3; do run "global_s$seed" "$seed" global; done
for seed in 1 2 3; do run "within_token_s$seed" "$seed" within_token; done
