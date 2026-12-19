#!/bin/bash
#SBATCH --account=pc_alsrixs
#SBATCH --partition=es1
#SBATCH --qos=es_normal
#SBATCH --gres=gpu:A40:1        # 48 GB: 12-layer A block (19 GB) or, for rosetta_perm_exact, 100k-token b activations (20 GB) + 6-layer block (10 GB)
#SBATCH --exclude=n0005.es1,n0019.es1,n0020.es1,n0066.es1  # n0005 had uncorrectable ECC errors (2026-12-07); others flagged in earlier projects
#SBATCH --cpus-per-task=4       # QOS minimum is 2 per GPU; data loading is light
#SBATCH --mem=64G               # host-side model loading and result arrays
#SBATCH --time=10:00:00         # full 10M-token matching took 2.9-3.0 h on A40 (fp32)
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%j.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%j.err
# One Phase 0a job. Required env: CMD (python script and its arguments, relative to the repo).
# The output directory named after --out is checked by the script itself (it refuses to overwrite).
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
: "${CMD:?set CMD to the script and arguments}"

cd "$REPO"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
echo "CMD: $CMD"
# shellcheck disable=SC2086
"$PY" $CMD
