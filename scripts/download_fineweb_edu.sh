#!/bin/bash
# Download the FineWeb-Edu 10B-token sample (14 parquet files, 28.5 GB per the HuggingFace file list
# checked on 2026-12-19) for Phase 0b / Phase 1. Approved by the user on 2026-12-19.
# Public dataset; no credentials used.
set -euo pipefail

SCRATCH=/global/scratch/users/cubhe/emergence
HF_BIN=/global/scratch/users/cubhe/conda_envs/jsmt/bin/hf
DEST="$SCRATCH/data/fineweb_edu"
export HF_HOME="$SCRATCH/hf_home"
export HF_HUB_DISABLE_TELEMETRY=1

mkdir -p "$DEST"
"$HF_BIN" download HuggingFaceFW/fineweb-edu --repo-type dataset --include "sample/10BT/*" --local-dir "$DEST"
du -sh "$DEST/sample/10BT"
ls "$DEST/sample/10BT" | wc -l
echo "done"
