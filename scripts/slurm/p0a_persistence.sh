#!/bin/bash
#SBATCH --job-name=emg_p0a_persist
#SBATCH --account=pc_alsrixs
#SBATCH --partition=es1
#SBATCH --qos=es_normal
#SBATCH --gres=gpu:A40:1        # 5 checkpoints in bf16 (~4 GB) plus 5 fp32 activation copies per batch
#SBATCH --exclude=n0005.es1,n0019.es1,n0020.es1,n0066.es1  # n0005 had uncorrectable ECC errors (2026-12-07); others flagged in earlier projects
#SBATCH --cpus-per-task=4       # QOS minimum is 2 per GPU
#SBATCH --mem=64G
#SBATCH --time=10:00:00         # ~5 forward passes per batch; estimate 2-4 h at 10M tokens on A40
#SBATCH --array=0-1
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.err
# Same-index activation correlation across checkpoints, one training run per array task.
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
SCRATCH=/global/scratch/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
PROBE="$SCRATCH/data/probe_pile_val_10M.npz"
RUNS=(pythia-410m pythia-410m-seed1)
STEPS=(0 1000 10000 25000 143000)
NUM_TOKENS="${NUM_TOKENS:-10000000}"
TAG="${TAG:-full}"

run="${RUNS[$SLURM_ARRAY_TASK_ID]}"
out="$SCRATCH/runs/p0a_rosetta/$TAG/persistence_$run.npz"
if [ -e "$out" ]; then echo "refusing to overwrite $out" >&2; exit 1; fi
ckpts=(); labels=()
for s in "${STEPS[@]}"; do ckpts+=("$SCRATCH/models/$run/step$s"); labels+=("step$s"); done
"$PY" "$REPO/scripts/rosetta_persistence.py" --checkpoints "${ckpts[@]}" --labels "${labels[@]}" \
  --probe "$PROBE" --num-tokens "$NUM_TOKENS" --out "$out"
