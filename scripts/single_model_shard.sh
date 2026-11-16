#!/usr/bin/env bash
# SINGLE-MODEL SHARD VARIANT of scripts/round3_start_shard.sh. Only the model and budget arguments differ:
#   SM_CONDITION (default mini54=openai/gpt-5.4-mini) is the only condition; R3_BUDGET caps it.
#   Task list and workers come from R3_INSTANCES_FILE and R3_AGENT_WORKERS as before.
# SHARD VARIANT: Luna + Haiku only; task list, workers and budget come from R3_* variables.
# Derived from scripts/round3_start.sh.
# Round 3: three real models x 15 development tasks in three difficulty tiers (45 agent runs, 6 concurrent), then grading.
# Prepares the machine if needed, verifies the reference patches on this platform, then starts
# the orchestrator detached (it survives the SSH session) and prints how to watch it.
#
# Usage: scripts/round3_start.sh [run-id]     (task list: tasks/rounds/r3_instances.txt)
# Requires OPENAI_API_KEY and ANTHROPIC_API_KEY in the environment of THIS shell.
set -euo pipefail
cd "$(dirname "$0")/.."
# Accept the user's existing Codespaces secret name without printing its value.
export ANTHROPIC_API_KEY="${ANTHROPIC_API_KEY:-${CLAUDE_API_KEY:-}}"
RUN_ID="${1:-r3_$(date -u +%Y%m%d_%H%M%S)}"
SM_CONDITION="${SM_CONDITION:-mini54=openai/gpt-5.4-mini}"; SM_NAME="${SM_CONDITION%%=*}"
mapfile -t INSTANCES < <(grep -v "^\s*$" "${R3_INSTANCES_FILE:?}")
LOG_DIR="logs/rounds/$RUN_ID"; mkdir -p "$LOG_DIR"
exec > >(tee -a "$LOG_DIR/start.log") 2>&1

echo "== machine"
hostname; uname -srm; nproc; free -g | sed -n 2p; df -h . | tail -1
git rev-parse --abbrev-ref HEAD; git rev-parse HEAD; git status --short | head -20
docker version --format 'docker server {{.Server.Version}}'

echo "== API keys (presence only)"
missing=0
for k in OPENAI_API_KEY ANTHROPIC_API_KEY; do
  if [ -n "${!k:-}" ]; then echo "$k=present"; else echo "$k=MISSING"; missing=1; fi
done
if [ "$missing" = 1 ]; then
  echo "A key is missing in this shell. Nothing was started."
  echo "Codespaces secrets are usually only loaded in login shells: retry through 'bash -lc' (see docs/round2_runbook.md)."
  exit 3
fi

echo "== python environment"
PY=python3; "$PY" -c 'import sys; assert sys.version_info >= (3, 10), sys.version'
[ -x .venv/bin/python ] || "$PY" -m venv .venv
.venv/bin/pip -q install -r requirements-host.txt
.venv/bin/pip freeze | grep -iE '^(mini-swe-agent|litellm|datasets)=='

echo "== images"
[ -d .cache/sqlglot ] || git clone -q https://github.com/tobymao/sqlglot .cache/sqlglot
docker image inspect sqlglot-bench-base:py312 >/dev/null 2>&1 || scripts/build_base.sh > "$LOG_DIR/build_base.log" 2>&1
docker image inspect sqlglot-bench-base:py312-legacy >/dev/null 2>&1 || scripts/build_base.sh legacy > "$LOG_DIR/build_base_legacy.log" 2>&1
for iid in "${INSTANCES[@]}"; do
  pr="${iid#sqlglot__pr}"
  docker image inspect "sqlglot-bench:pr$pr" >/dev/null 2>&1 \
    || python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr "$pr" --image-only
done
docker images --format '{{.Repository}}:{{.Tag}} {{.ID}}' | grep sqlglot-bench

echo "== reference patch check on this machine (must be resolved; no API calls)"
for iid in "${INSTANCES[@]}"; do
  python3 eval/evaluate.py --workers 4 --instance-id "$iid" --reference --out-dir "$LOG_DIR/reference_check/$iid" | tee "$LOG_DIR/reference_$iid.json"
  grep -q '"resolved": true' "$LOG_DIR/reference_$iid.json" || { echo "reference check failed for $iid; nothing started"; exit 4; }
done

echo "== starting orchestrator (detached)"
setsid nohup .venv/bin/python bench/round.py --run-id "$RUN_ID" \
  --instances "${INSTANCES[@]}" \
  --condition "$SM_CONDITION" \
  --budget "$SM_NAME=${R3_BUDGET:?}" \
  --provider-budget "${R3_BUDGET:?}" --agent-workers "${R3_AGENT_WORKERS:?}" --agent-cpus 1 --eval-workers 2 \
  --eval-jobs 1 --eval-cpus 2 --eval-memory 4g \
  --step-limit 40 --wall-time 900 \
  > "$LOG_DIR/orchestrator.log" 2>&1 < /dev/null &
echo "$!" > "$LOG_DIR/orchestrator.pid"
echo "$RUN_ID" > logs/rounds/LATEST
sleep 8; cat "$LOG_DIR/orchestrator.log"
echo
echo "RUN_ID=$RUN_ID"
echo "status : .venv/bin/python bench/status.py $RUN_ID"
echo "log    : tail -n 20 $LOG_DIR/orchestrator.log"
echo "done?  : test -f runs/$RUN_ID/DONE && cat runs/$RUN_ID/report.md"
