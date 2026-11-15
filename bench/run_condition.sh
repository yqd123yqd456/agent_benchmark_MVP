#!/usr/bin/env bash
# Run one benchmark condition (one model + one agent config) on a dataset, then grade it.
#
# Usage: bench/run_condition.sh <condition-name> <litellm-model-name> <dataset-name> [workers] [extra -c config ...]
# Example (single task, real model; requires the provider API key in the environment):
#   bench/run_condition.sh pilot_haiku anthropic/claude-haiku-5-5 smoke 1
#
# Resume: re-running the same command skips instances already present in runs/<name>/preds.json.
# To retry an instance, delete its entry from preds.json (score_run.py re-grades with --regrade).
set -euo pipefail
cd "$(dirname "$0")/.."
NAME="$1"; MODEL="$2"; DATASET="$3"; WORKERS="${4:-1}"; shift $(( $# < 4 ? $# : 4 ))
EXTRA=(); for c in "$@"; do EXTRA+=(-c "$c"); done

# Hard spending cap for this process (USD). Override with MSWEA_GLOBAL_COST_LIMIT=...
export MSWEA_GLOBAL_COST_LIMIT="${MSWEA_GLOBAL_COST_LIMIT:-5}"
export MSWEA_SILENT_STARTUP=1 MSWEA_CONFIGURED=true

mkdir -p "runs/$NAME" "logs/runs"
pip freeze 2>/dev/null | grep -iE '^(mini-swe-agent|litellm|datasets)==' > "runs/$NAME/versions.txt" || true
date -u +"start %Y-%m-%dT%H:%M:%SZ" >> "runs/$NAME/timing.txt"
mini-extra swebench --subset "dataset/$DATASET" --split test \
  -c bench/configs/sqlglot.yaml "${EXTRA[@]}" \
  -m "$MODEL" -w "$WORKERS" -o "runs/$NAME" 2>&1 | tee "logs/runs/$NAME.agent.log" | tail -n 15
date -u +"end   %Y-%m-%dT%H:%M:%SZ" >> "runs/$NAME/timing.txt"

python3 bench/score_run.py --run-dir "runs/$NAME" --dataset "dataset/$DATASET/test.jsonl" \
  --jobs "${EVAL_JOBS:-1}" 2>&1 | tee "logs/runs/$NAME.score.log" | tail -n 3
