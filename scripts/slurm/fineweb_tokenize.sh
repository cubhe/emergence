#!/bin/bash
#SBATCH --account=pc_alsrixs
#SBATCH --partition=lr7
#SBATCH --qos=lr_normal
#SBATCH --job-name=emg_fw_tok
#SBATCH --array=0-13            # one task per parquet file of sample/10BT
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16      # tokenizers encode_batch threads (RAYON_NUM_THREADS)
#SBATCH --mem=48G               # one 4096-document batch plus id/offset lists of ~0.7M documents
#SBATCH --time=04:00:00         # ~0.75B tokens per file [not measured]
#SBATCH --output=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.out
#SBATCH --error=/global/scratch/users/cubhe/emergence/logs/%x_%A_%a.err
# Tokenize one FineWeb-Edu parquet file (PLAN v2.4 step 2a). Re-running skips files already done.
set -euo pipefail

REPO=/global/home/users/cubhe/emergence
PY=/global/scratch/users/cubhe/conda_envs/jsmt/bin/python
SRC=/global/scratch/users/cubhe/emergence/data/fineweb_edu/sample/10BT
OUT=/global/scratch/users/cubhe/emergence/data/fineweb_edu_neox
TOKENIZER=/global/scratch/users/cubhe/emergence/models/pythia-410m/tokenizer/tokenizer.json

mapfile -t FILES < <(ls "$SRC"/*.parquet | sort)
PARQUET="${FILES[$SLURM_ARRAY_TASK_ID]}"
export RAYON_NUM_THREADS="$SLURM_CPUS_PER_TASK"
cd "$REPO"
echo "file: $PARQUET"
"$PY" -I scripts/prepare_fineweb_edu.py shard --parquet "$PARQUET" --tokenizer "$TOKENIZER" --out-dir "$OUT"
