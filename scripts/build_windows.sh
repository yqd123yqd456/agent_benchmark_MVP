#!/usr/bin/env bash
# Build and validate composite tasks listed as "<first-pr> <last-pr>" per line (resumable).
# Usage: scripts/build_windows.sh <list-file> <log-dir>
set -uo pipefail
cd "$(dirname "$0")/.."
LIST="$1"; LOG="$2"; mkdir -p "$LOG"
while read -r first last; do
  [ -z "${first:-}" ] && continue
  id="w${first}_${last}"
  [ -f "$LOG/$id.done" ] && continue
  ( time python3 tasks/build_task.py --repo-dir .cache/sqlglot --window "$first" "$last" --base-runs 2 --runs 2 ${TASK_VERSION:+--task-version $TASK_VERSION} ) > "$LOG/build_task_$id.log" 2>&1
  rc=$?
  # Only a successful, valid build is marked done; a failed one is retried on the next call.
  if [ "$rc" = 0 ]; then echo 0 > "$LOG/$id.done"; rm -f "$LOG/$id.failed"; else echo "$rc" > "$LOG/$id.failed"; fi
done < "$LIST"
echo finished > "$LOG/ALL_DONE"
