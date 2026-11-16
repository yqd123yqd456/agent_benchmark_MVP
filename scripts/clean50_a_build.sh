#!/usr/bin/env bash
# Build and validate the clean50-A single-PR tasks one at a time (2 base + 2 reference runs each).
# A task is marked done only if the build is valid, so failed tasks are retried on the next call.
# Usage: scripts/clean50_a_build.sh <file-with-pr-numbers>
set -uo pipefail
cd "$(dirname "$0")/.."
LOG=logs/clean50_a/build; mkdir -p "$LOG"
while read -r pr; do
  [ -z "${pr:-}" ] && continue
  [ -f "$LOG/pr$pr.done" ] && continue
  ( time python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr "$pr" --base-runs 2 --runs 2 --task-version 1 ) > "$LOG/build_task_pr$pr.log" 2>&1
  rc=$?
  if [ "$rc" = 0 ]; then echo 0 > "$LOG/pr$pr.done"; rm -f "$LOG/pr$pr.failed"; else echo "$rc" > "$LOG/pr$pr.failed"; fi
done < "$1"
echo finished > "$LOG/ALL_DONE.$(basename "$1")"
