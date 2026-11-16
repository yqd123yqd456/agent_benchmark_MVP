#!/usr/bin/env bash
# Round 3: Haiku only, the same two development tasks as round 2, runtime v2.
# Checks the checkout and the machine, runs the zero-API runtime tests, verifies both reference
# patches with this round's grading resources, then starts the orchestrator detached.
# Does NOT start Luna and does NOT touch logs/rounds/LATEST.
#
# Run from the worktree that has the grading-refinement branch checked out, in a login shell:
#   bash -lc 'cd <worktree> && scripts/round3_haiku_start.sh'
# Options (environment): SKIP_TESTS=1 skips bench/test_runtime.py; ALLOW_BUSY=1 starts even if
# other benchmark containers or an orchestrator are running; EXPECT_BRANCH overrides the branch check.
set -euo pipefail
cd "$(dirname "$0")/.."
export ANTHROPIC_API_KEY="${ANTHROPIC_API_KEY:-${CLAUDE_API_KEY:-}}"   # value is never printed
RUN_ID="${1:-r3_haiku_runtime_v2_$(date -u +%Y%m%d_%H%M%S)}"
EXPECT_BRANCH="${EXPECT_BRANCH:-grading-refinement}"
INSTANCES=(sqlglot__pr9088 sqlglot__pr8007)
LOG_DIR="logs/rounds/$RUN_ID"
[ -e "runs/$RUN_ID" ] || [ -e "$LOG_DIR" ] && { echo "run id $RUN_ID already exists; nothing started"; exit 2; }
mkdir -p "$LOG_DIR"
exec > >(tee -a "$LOG_DIR/start.log") 2>&1

echo "== checkout"
echo "dir=$(pwd)"
echo "branch=$(git rev-parse --abbrev-ref HEAD) head=$(git rev-parse HEAD)"
git worktree list
dirty="$(git status --porcelain --untracked-files=no | grep -v " logs/rounds/$RUN_ID/" || true)"
if [ "$(git rev-parse --abbrev-ref HEAD)" != "$EXPECT_BRANCH" ]; then
  echo "this checkout is not on $EXPECT_BRANCH; nothing started"; exit 2
fi
if [ -n "$dirty" ]; then echo "tracked files are modified; commit first so the run is traceable:"; echo "$dirty"; exit 2; fi
grep -q 'sqlglot-runtime-v2' bench/mini_swebench_live.py || { echo "runtime v2 is not in this checkout"; exit 2; }
grep -q -- '--include=' eval/container_eval.sh || { echo "grader path guard is not in this checkout"; exit 2; }
{ git rev-parse HEAD; git rev-parse --abbrev-ref HEAD; pwd; } > "$LOG_DIR/code_version.txt"

echo "== machine"
hostname; uname -srm; echo "cpus=$(nproc)"; free -g | sed -n 2p; df -h . | tail -1
docker version --format 'docker server {{.Server.Version}}'
echo "-- running containers"; docker ps --format '{{.Names}} {{.Image}} {{.Status}}'
echo "-- load: $(cut -d' ' -f1-3 /proc/loadavg)"
busy="$(docker ps --format '{{.Image}}' | grep -c '^sqlglot-bench' || true)"
orch="$(pgrep -fc 'bench/round.py' || true)"
if [ "$busy" != 0 ] || [ "$orch" != 0 ]; then
  echo "other benchmark work is running (containers=$busy, orchestrators=$orch)"
  [ "${ALLOW_BUSY:-0}" = 1 ] || { echo "nothing started; wait for it or set ALLOW_BUSY=1"; exit 5; }
fi

echo "== API key (presence only)"
if [ -n "${ANTHROPIC_API_KEY:-}" ]; then echo "ANTHROPIC_API_KEY=present"; else
  echo "ANTHROPIC_API_KEY=MISSING (also no CLAUDE_API_KEY). Use a login shell: bash -lc '...'. Nothing started."; exit 3; fi

echo "== python environment"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip -q install -r requirements-host.txt
.venv/bin/pip freeze | grep -iE '^(mini-swe-agent|litellm)=='

echo "== task material"
[ -d .cache/sqlglot ] || git clone -q https://github.com/tobymao/sqlglot .cache/sqlglot
docker image inspect sqlglot-bench-base:py312 >/dev/null 2>&1 || scripts/build_base.sh > "$LOG_DIR/build_base.log" 2>&1
docker image inspect sqlglot-bench-base:py312-legacy >/dev/null 2>&1 || scripts/build_base.sh legacy > "$LOG_DIR/build_base_legacy.log" 2>&1
for iid in "${INSTANCES[@]}"; do
  pr="${iid#sqlglot__pr}"
  for f in "tasks/prompts/$iid.md" "hidden/$iid/spec.json" "hidden/$iid/tests.tar" "hidden/$iid/reference.patch"; do
    [ -s "$f" ] || { echo "missing $f; nothing started"; exit 4; }
  done
  # Rebuilds the image only if absent; always checks that the committed hidden material is
  # byte-identical to what the upstream clone produces (same base commit, same hidden tests).
  if docker image inspect "sqlglot-bench:pr$pr" >/dev/null 2>&1; then echo "$iid image present"; else
    python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr "$pr" --image-only; fi
  echo "$iid image=$(docker image inspect "sqlglot-bench:pr$pr" --format '{{.Id}}') prompt_sha=$(sha256sum "tasks/prompts/$iid.md" | cut -c1-16) tests_sha=$(sha256sum "hidden/$iid/tests.tar" | cut -c1-16)"
done
OLD=r2_codespace_20261115_222042
if [ -f "dataset/$OLD/test.jsonl" ]; then
  .venv/bin/python - "$OLD" "${INSTANCES[@]}" <<'PY'
import json, sys
old = {json.loads(l)["instance_id"]: json.loads(l) for l in open(f"dataset/{sys.argv[1]}/test.jsonl") if l.strip()}
for iid in sys.argv[2:]:
    prompt = open(f"tasks/prompts/{iid}.md", encoding="utf-8").read().strip()
    task = json.load(open(f"tasks/instances/{iid}.json"))
    same = iid in old and old[iid]["problem_statement"] == prompt and old[iid]["base_commit"] == task["base_commit"] \
        and old[iid]["image_name"] == task["image_name"]
    print(f"{iid} same prompt/base/image name as {sys.argv[1]}: {same}")
    if not same:
        raise SystemExit("task definition differs from the previous round; nothing started")
PY
else echo "previous round dataset not in this checkout; prompt/base comparison skipped"; fi

if [ "${SKIP_TESTS:-0}" != 1 ]; then
  echo "== runtime behaviour tests (no API calls)"
  RUN_DOCKER_TESTS=1 .venv/bin/python -m unittest discover -s bench -p test_runtime.py -v 2>&1 | tee "$LOG_DIR/test_runtime.log"
  tail -3 "$LOG_DIR/test_runtime.log" | grep -q '^OK' || { echo "runtime tests failed; nothing started"; exit 6; }
fi

echo "== reference patches with this round's grading resources (1 worker, 1 CPU, 3 GiB)"
for iid in "${INSTANCES[@]}"; do
  .venv/bin/python eval/evaluate.py --instance-id "$iid" --reference --workers 1 --cpus 1 --memory 3g \
    --out-dir "$LOG_DIR/reference_check/$iid" | tee "$LOG_DIR/reference_$iid.json"
  grep -q '"resolved": true' "$LOG_DIR/reference_$iid.json" || { echo "reference check failed for $iid; nothing started"; exit 4; }
done

echo "== starting orchestrator (detached, Haiku only)"
setsid nohup .venv/bin/python bench/round.py \
  --run-id "$RUN_ID" \
  --instances "${INSTANCES[@]}" \
  --condition haiku=anthropic/claude-haiku-5-5 \
  --provider-budget 1.5 \
  --agent-workers 2 --agent-cpus 1 --agent-memory 3g \
  --eval-jobs 1 --eval-workers 1 --eval-cpus 1 --eval-memory 3g \
  --step-limit 40 --wall-time 900 --poll-seconds 2 \
  > "$LOG_DIR/orchestrator.log" 2>&1 < /dev/null &
echo "$!" > "$LOG_DIR/orchestrator.pid"
echo "$RUN_ID" > "$LOG_DIR/run_id.txt"
sleep 8; cat "$LOG_DIR/orchestrator.log"
echo
echo "RUN_ID=$RUN_ID  PID=$(cat "$LOG_DIR/orchestrator.pid")"
echo "status : .venv/bin/python bench/status.py $RUN_ID"
echo "done?  : test -f runs/$RUN_ID/DONE && cat runs/$RUN_ID/report.md"
echo "compare: .venv/bin/python scripts/round3_report.py --old $OLD --new $RUN_ID --condition haiku"
