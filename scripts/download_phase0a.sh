#!/bin/bash
# Download Phase 0a inputs: Pythia-410M (seed 0 = original release) and PolyPythias seed1
# at the checkpoints used in Dravid et al. (2026) Table 4, plus the Pile validation split.
# Approved by the user on 2026-12-18 ("开始"). Public sources only; no credentials used.
set -euo pipefail

SCRATCH=/global/scratch/users/cubhe/emergence
HF_BIN=/global/scratch/users/cubhe/conda_envs/jsmt/bin/hf
MODELS_DIR="$SCRATCH/models"
DATA_DIR="$SCRATCH/data/pile_uncopyrighted"
export HF_HOME="$SCRATCH/hf_home"
export HF_HUB_DISABLE_TELEMETRY=1

REPOS=(EleutherAI/pythia-410m EleutherAI/pythia-410m-seed1)
STEPS=(0 1000 10000 25000 143000)

mkdir -p "$MODELS_DIR" "$DATA_DIR"
for repo in "${REPOS[@]}"; do
  name="${repo#EleutherAI/}"
  for step in "${STEPS[@]}"; do
    dest="$MODELS_DIR/$name/step$step"
    if [ -s "$dest/pytorch_model.bin" ] || [ -s "$dest/model.safetensors" ]; then
      echo "skip $dest (exists)"; continue
    fi
    # fp16 pytorch_model.bin is the only weight format present for every PolyPythias revision
    "$HF_BIN" download "$repo" config.json pytorch_model.bin --revision "step$step" --local-dir "$dest"
  done
done
# tokenizer is identical across revisions; take it once from the final checkpoint
"$HF_BIN" download EleutherAI/pythia-410m tokenizer.json tokenizer_config.json special_tokens_map.json \
  --revision step143000 --local-dir "$MODELS_DIR/pythia-410m/tokenizer"
"$HF_BIN" download monology/pile-uncopyrighted val.jsonl.zst --repo-type dataset --local-dir "$DATA_DIR"
echo "done"
