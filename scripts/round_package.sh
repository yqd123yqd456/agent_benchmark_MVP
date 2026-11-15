#!/usr/bin/env bash
# Pack everything of one round into handoff/<run-id>.tar.gz (after checking for credentials).
# Usage: scripts/round_package.sh [run-id]     (default: the latest round)
set -euo pipefail
cd "$(dirname "$0")/.."
RUN_ID="${1:-$(cat logs/rounds/LATEST)}"
paths=("runs/$RUN_ID" "results/$RUN_ID" "logs/rounds/$RUN_ID" "dataset/$RUN_ID" bench/configs/sqlglot.yaml docs/round2_runbook.md)
if grep -rIlE 'sk-ant-[A-Za-z0-9_-]{8,}|sk-proj-[A-Za-z0-9_-]{8,}|sk-[A-Za-z0-9]{32,}|x-api-key: *[A-Za-z0-9]|Bearer [A-Za-z0-9_-]{20,}' "${paths[@]}" 2>/dev/null; then
  echo "Possible credential found in the files listed above. Not packaging."; exit 5
fi
mkdir -p handoff
tar -czf "handoff/$RUN_ID.tar.gz" "${paths[@]}"
ls -l "handoff/$RUN_ID.tar.gz"
