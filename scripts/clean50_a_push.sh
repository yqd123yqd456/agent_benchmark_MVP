#!/usr/bin/env bash
# Commit and push a group of finalized clean50-A tasks (plus the batch-level files) to this branch.
# Usage: scripts/clean50_a_push.sh "<commit subject>" sqlglot__prN ...
set -euo pipefail
cd "$(dirname "$0")/.."
SUBJECT="$1"; shift
paths=(tasks/rounds/clean50_a.json tasks/rounds/clean50_a.txt tasks/rounds/clean50_a_pool.json tasks/rounds/clean50_a_shortlist.json
       tasks/select_clean50_a.py tasks/clean50_a_finalize.py tasks/clean50_a_coverage_audit.py scripts/clean50_a_build.sh scripts/clean50_a_push.sh)
for extra in tasks/rounds/clean50_a_selection.md tasks/rounds/clean50_a_build_order.txt tasks/rounds/clean50_a_build_order2.txt \
             validation/clean50_a/coverage logs/clean50_a/coverage_audit.log; do [ -e "$extra" ] && paths+=("$extra"); done
for iid in "$@"; do
  pr="${iid#sqlglot__pr}"
  paths+=("tasks/instances/$iid.json" "tasks/prompts/$iid.md" "tasks/prompts/$iid.examples.json" "hidden/$iid"
          "validation/clean50_a/empty_patch/$iid" "logs/clean50_a/build/build_task_pr$pr.log" "logs/clean50_a/build/pr$pr.done")
done
if grep -rIlE 'sk-ant-[A-Za-z0-9_-]{8,}|sk-proj-[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{20,}' "${paths[@]}" 2>/dev/null; then
  echo "possible credential in the files above; nothing committed"; exit 5
fi
git add -- "${paths[@]}"
git commit -q -m "$SUBJECT

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Uk2vj6zXgGrLwapgVynsRC"
git push -q -u origin claude/clean50-a 2>&1 | grep -v 'negotiation\|acknowledg\|^remote:\|^$' || true
git log --oneline -1 | cat
