#!/bin/bash
#SBATCH --job-name=emg_p0a_match
#SBATCH --account=pc_alsrixs
#SBATCH --partition=es1
#SBATCH --qos=es_normal
#SBATCH --gres=gpu:A40:1        # 48 GB holds the 12-layer A block (19 GB fp32) plus activations
#SBATCH --exclude=n0005.es1,n0019.es1,n0020.es1,n0066.es1  # n0005 had uncorrectable ECC errors (2026-12-07); others flagged in earlier projects
#SBATCH --cpus-per-task=4       # QOS minimum is 2 per GPU; data loading is light
#SBATCH --mem=64G               # host-side model loading and result arrays
#SBATCH --time=10:00:00         # smoke test extrapolates to ~4.2 h per pair at 10M tokens on A40 (fp32)
#SBATCH --array=0-4
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.err
# Cross-seed Rosetta matching, pythia-410m vs pythia-410m-seed1, one checkpoint per array task.
# Overrides: NUM_TOKENS, TAG, EXTRA_ARGS (e.g. "--tf32").
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
SCRATCH=/global/scratch/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
PROBE="$SCRATCH/data/probe_pile_val_10M.npz"
STEPS=(0 1000 10000 25000 143000)
NUM_TOKENS="${NUM_TOKENS:-10000000}"
TAG="${TAG:-full}"
EXTRA_ARGS="${EXTRA_ARGS:-}"

step="${STEPS[$SLURM_ARRAY_TASK_ID]}"
out="$SCRATCH/runs/p0a_rosetta/$TAG/match_step$step"
if [ -e "$out/summary.json" ]; then echo "refusing to overwrite $out" >&2; exit 1; fi
mkdir -p "$out"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
# shellcheck disable=SC2086
"$PY" "$REPO/scripts/rosetta_match.py" \
  --model-a "$SCRATCH/models/pythia-410m/step$step" \
  --model-b "$SCRATCH/models/pythia-410m-seed1/step$step" \
  --probe "$PROBE" --num-tokens "$NUM_TOKENS" --out "$out" $EXTRA_ARGS
