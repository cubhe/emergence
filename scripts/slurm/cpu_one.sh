#!/bin/bash
#SBATCH --account=pc_alsrixs
#SBATCH --partition=lr7
#SBATCH --qos=lr_normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4       # numpy-only bookkeeping (pair lists, reports)
#SBATCH --mem=32G               # loads the matches.npz files of all checkpoints
#SBATCH --time=01:00:00
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%j.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%j.err
# One CPU-only step of the emergence pipeline. Required env: CMD (python script and arguments, relative to the repo).
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
: "${CMD:?set CMD to the script and arguments}"

cd "$REPO"
echo "CMD: $CMD"
# shellcheck disable=SC2086
"$PY" $CMD
