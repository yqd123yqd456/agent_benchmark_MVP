#!/usr/bin/env bash
# Build and validate a list of PRs one after another (resumable: finished PRs are skipped).
# Usage: scripts/build_many.sh <file-with-pr-numbers> <log-dir>
set -uo pipefail
cd "$(dirname "$0")/.."
LIST="$1"; LOG="$2"; mkdir -p "$LOG"
while read -r pr; do
  [ -z "$pr" ] && continue
  if [ -f "$LOG/pr$pr.done" ]; then continue; fi
  ( time python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr "$pr" --base-runs 1 --runs 2 ) > "$LOG/build_task_pr$pr.log" 2>&1
  echo "$?" > "$LOG/pr$pr.done"
done < "$LIST"
echo finished > "$LOG/ALL_DONE"
