#!/usr/bin/env bash
# clean50-A batch 1 (5 tasks) x gpt-5.4-mini / Haiku / Luna on one Codespace.
# Same agent limits as earlier single-PR rounds; 1 agent worker per model (3 concurrent agents);
# grading with 2 concurrent scoring jobs. Builds missing task images (--image-only verifies the
# committed hidden material), grades every reference patch first, then starts bench/round.py detached.
# Usage: scripts/clean50a_run1_start.sh <run-id>
set -euo pipefail
cd "$(dirname "$0")/.."
export ANTHROPIC_API_KEY="${ANTHROPIC_API_KEY:-${CLAUDE_API_KEY:-}}"
RUN_ID="${1:?run id}"
mapfile -t INSTANCES < <(grep -v "^\s*$" tasks/rounds/clean50_a.txt | head -5)
LOG_DIR="logs/rounds/$RUN_ID"; mkdir -p "$LOG_DIR"
exec > >(tee -a "$LOG_DIR/start.log") 2>&1
echo "== machine"; hostname; nproc; free -g | sed -n 2p; df -h . | tail -1
git rev-parse --abbrev-ref HEAD; git rev-parse HEAD; git status --short | head
docker version --format 'docker server {{.Server.Version}}'
echo "== API keys (presence only)"
for k in OPENAI_API_KEY ANTHROPIC_API_KEY; do if [ -n "${!k:-}" ]; then echo "$k=present"; else echo "$k=MISSING"; exit 3; fi; done
echo "== instances"; printf '%s\n' "${INSTANCES[@]}"
echo "== images"
docker image inspect sqlglot-bench-base:py312 >/dev/null 2>&1 || scripts/build_base.sh > "$LOG_DIR/build_base.log" 2>&1
docker image inspect sqlglot-bench-base:py312-legacy >/dev/null 2>&1 || scripts/build_base.sh legacy > "$LOG_DIR/build_base_legacy.log" 2>&1
for iid in "${INSTANCES[@]}"; do
  pr="${iid#sqlglot__pr}"
  docker image inspect "sqlglot-bench:pr$pr" >/dev/null 2>&1 \
    || python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr "$pr" --image-only
done
docker images --format '{{.Repository}}:{{.Tag}} {{.ID}}' | grep sqlglot-bench:pr
echo "== reference patch check (must be resolved; no API calls)"
for iid in "${INSTANCES[@]}"; do
  python3 eval/evaluate.py --workers 4 --instance-id "$iid" --reference --out-dir "$LOG_DIR/reference_check/$iid" | tee "$LOG_DIR/reference_$iid.json"
  grep -q '"resolved": true' "$LOG_DIR/reference_$iid.json" || { echo "reference check failed for $iid; nothing started"; exit 4; }
done
echo "== starting orchestrator (detached)"
setsid nohup .venv/bin/python bench/round.py --run-id "$RUN_ID" --instances "${INSTANCES[@]}" \
  --condition mini54=openai/gpt-5.4-mini --condition haiku=anthropic/claude-haiku-5-5 --condition luna=openai/gpt-6-luna \
  --budget mini54=3 --budget haiku=1.5 --budget luna=1.5 --provider-budget 1.5 \
  --agent-workers 1 --agent-cpus 1 --agent-memory 3g \
  --eval-jobs 2 --eval-workers 2 --eval-cpus 2 --eval-memory 4g \
  --step-limit 40 --wall-time 900 \
  > "$LOG_DIR/orchestrator.log" 2>&1 < /dev/null &
echo "$!" > "$LOG_DIR/orchestrator.pid"
sleep 30; cat "$LOG_DIR/orchestrator.log"
echo "RUN_ID=$RUN_ID"
