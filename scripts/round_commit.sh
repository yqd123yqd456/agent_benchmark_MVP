#!/usr/bin/env bash
# Commit and push the outputs of one round (after a credential scan). Nothing else is staged.
# Usage: scripts/round_commit.sh [run-id]     (default: the latest round)
set -euo pipefail
cd "$(dirname "$0")/.."
RUN_ID="${1:-$(cat logs/rounds/LATEST)}"
paths=("runs/$RUN_ID" "results/$RUN_ID" "logs/rounds/$RUN_ID" "dataset/$RUN_ID")
if grep -rIlE 'sk-ant-[A-Za-z0-9_-]{8,}|sk-proj-[A-Za-z0-9_-]{8,}|sk-[A-Za-z0-9]{32,}|x-api-key: *[A-Za-z0-9]|Bearer [A-Za-z0-9_-]{20,}' "${paths[@]}" 2>/dev/null; then
  echo "Possible credential found in the files listed above. Nothing committed."; exit 5
fi
du -sh "${paths[@]}"
git add -- "${paths[@]}"
git commit -q -m "Add raw outputs of validation round $RUN_ID"
git push origin "$(git rev-parse --abbrev-ref HEAD)"
git log --oneline -1
