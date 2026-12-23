#!/bin/bash
#SBATCH --account=pc_alsrixs
#SBATCH --cpus-per-task=14       # es2_normal requires 14 CPU cores per GPU (QOSMinCpuNotSatisfied otherwise)
#SBATCH --mem=64G
#SBATCH --time=00:30:00
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%j.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%j.err
# Phase 1 throughput measurement (scripts/bench_phase1.py), timing only. Partition, QOS and GPU type are given
# to sbatch on the command line. Required env: TAG (output directory suffix). Optional: EXTRA (arguments appended
# to both runs, e.g. --deterministic; a --micro-batches in it also overrides the real run's 32), REAL=0 to skip the
# real-data reading check.
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
OUT=/global/scratch/users/cubhe/emergence/runs/bench_phase1_${TAG:?set TAG}
cd "$REPO"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
export CUBLAS_WORKSPACE_CONFIG=:4096:8          # as in scripts/slurm/p0b_train.sh
export PYTORCH_ALLOC_CONF=expandable_segments:True
# shellcheck disable=SC2086
"$PY" scripts/bench_phase1.py --out "$OUT/synthetic" ${EXTRA:-}
if [ "${REAL:-1}" = 1 ]; then
  # shellcheck disable=SC2086
  "$PY" scripts/bench_phase1.py --out "$OUT/real" --data real --configs narrow --micro-batches 32 ${EXTRA:-}
fi
