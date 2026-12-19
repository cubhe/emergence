#!/bin/bash
#SBATCH --account=pc_alsrixs
#SBATCH --partition=es1
#SBATCH --qos=es_normal
#SBATCH --gres=gpu:A40:1        # 0b model (38-47M parameters) fits easily; one run per GPU (PLAN section 4)
#SBATCH --exclude=n0005.es1,n0019.es1,n0020.es1,n0066.es1  # n0005 had uncorrectable ECC errors (2026-12-07); others flagged in earlier projects
#SBATCH --cpus-per-task=4       # data loading: 16 pread threads that mostly wait on GPFS, plus one prefetch thread
#SBATCH --mem=32G               # chunk permutation of the 9.85B-token train split (~150 MB) plus checkpoints
#SBATCH --time=08:00:00         # a full branch (10,681 steps) at <=2 s/step; runs resume from ckpt_latest.pt
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%j.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%j.err
# One Phase 0b training run. Required env: ARGS (arguments of emergence.train, including --out).
# Re-submitting the same ARGS resumes from <out>/ckpt_latest.pt.
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
: "${ARGS:?set ARGS to the emergence.train arguments}"

cd "$REPO"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
echo "ARGS: $ARGS"
export CUBLAS_WORKSPACE_CONFIG=:4096:8          # deterministic cuBLAS (exact resume / branching)
export PYTORCH_ALLOC_CONF=expandable_segments:True
# shellcheck disable=SC2086
PYTHONPATH=src "$PY" -m emergence.train $ARGS
