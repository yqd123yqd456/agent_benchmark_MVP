#!/usr/bin/env bash
# Prepare one ephemeral GitHub Actions runner for ONE task: record the machine, install the locked
# host dependencies, build only the base image and the task image this task needs, and choose
# container limits that fit the runner. No API key is needed or read here.
#
# Usage: scripts/actions_prepare.sh <instance-id> <log-dir> <eval-workers> <eval-cpus> <eval-memory>
#   The three eval values are the round's settings; they are lowered (never raised) if the runner
#   is smaller. The chosen values are written to $GITHUB_ENV as EVAL_WORKERS / EVAL_CPUS / EVAL_MEMORY.
set -euo pipefail
cd "$(dirname "$0")/.."
IID="$1"; LOG_DIR="$2"; WANT_WORKERS="$3"; WANT_CPUS="$4"; WANT_MEM="$5"
mkdir -p "$LOG_DIR"

echo "== machine"
CPUS=$(nproc); MEM_KB=$(awk '/MemTotal/ {print $2}' /proc/meminfo)
uname -srm; echo "cpus=$CPUS mem_kb=$MEM_KB"; df -h . | tail -1
docker version --format 'docker server {{.Server.Version}}'
docker info --format 'storage={{.Driver}} cgroup={{.CgroupVersion}} ncpu={{.NCPU}} mem={{.MemTotal}}'

# Limits: never more pytest workers or CPUs than the runner has; memory cap at most 60% of RAM.
EVAL_CPUS=$(( WANT_CPUS < CPUS ? WANT_CPUS : CPUS ))
EVAL_WORKERS=$(( WANT_WORKERS < EVAL_CPUS ? WANT_WORKERS : EVAL_CPUS ))
WANT_MEM_MB=$(( ${WANT_MEM%g} * 1024 )); MAX_MEM_MB=$(( MEM_KB * 60 / 100 / 1024 ))
EVAL_MEM_MB=$(( WANT_MEM_MB < MAX_MEM_MB ? WANT_MEM_MB : MAX_MEM_MB ))
echo "eval limits: workers=$EVAL_WORKERS cpus=$EVAL_CPUS memory=${EVAL_MEM_MB}m (requested $WANT_WORKERS/$WANT_CPUS/$WANT_MEM)"
if [ -n "${GITHUB_ENV:-}" ]; then
  { echo "EVAL_WORKERS=$EVAL_WORKERS"; echo "EVAL_CPUS=$EVAL_CPUS"; echo "EVAL_MEMORY=${EVAL_MEM_MB}m"; } >> "$GITHUB_ENV"
fi

echo "== python environment (locked)"
python3 -c 'import sys; assert sys.version_info >= (3, 10), sys.version; print(sys.version)'
python3 -m venv .venv
.venv/bin/pip -q install -r requirements-host.lock.txt
.venv/bin/pip freeze > "$LOG_DIR/host_pip_freeze.txt"
grep -iE '^(mini-swe-agent|litellm|datasets)==' "$LOG_DIR/host_pip_freeze.txt"

echo "== images (only what $IID needs)"
BASE=$(python3 -c "import json,sys; print(json.load(open('tasks/instances/$IID.json'))['base_image'])")
[ -d .cache/sqlglot ] || git clone -q https://github.com/tobymao/sqlglot .cache/sqlglot
if [ "$BASE" = "sqlglot-bench-base:py312-legacy" ]; then scripts/build_base.sh legacy > "$LOG_DIR/build_base.log" 2>&1
else scripts/build_base.sh > "$LOG_DIR/build_base.log" 2>&1; fi
docker run --rm --network none "$BASE" cat /pip-freeze.txt > "$LOG_DIR/image_pip_freeze.txt"
python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr "${IID#sqlglot__pr}" --image-only | tee "$LOG_DIR/build_task.json"

python3 - "$IID" "$LOG_DIR" "$BASE" "$CPUS" "$MEM_KB" "$EVAL_WORKERS" "$EVAL_CPUS" "${EVAL_MEM_MB}m" <<'PY'
import hashlib, json, os, subprocess, sys
iid, log_dir, base, cpus, mem_kb, ew, ec, em = sys.argv[1:]
sh = lambda *c: subprocess.run(c, capture_output=True, text=True).stdout.strip()
rec = {
    "instance_id": iid, "cpus": int(cpus), "mem_total_kb": int(mem_kb), "uname": sh("uname", "-srm"),
    "disk_free_gb": round(os.statvfs(".").f_bavail * os.statvfs(".").f_frsize / 1e9, 1),
    "docker_server": sh("docker", "version", "--format", "{{.Server.Version}}"),
    "runner": {k: os.getenv(k) for k in ("RUNNER_NAME", "RUNNER_OS", "RUNNER_ARCH", "ImageOS", "ImageVersion")},
    "git_head": sh("git", "rev-parse", "HEAD"),
    "base_image": base, "base_image_id": sh("docker", "image", "inspect", base, "--format", "{{.Id}}"),
    "task_image_id": sh("docker", "image", "inspect", f"sqlglot-bench:pr{iid.split('pr')[-1]}", "--format", "{{.Id}}"),
    "image_pip_freeze_sha256": hashlib.sha256(open(f"{log_dir}/image_pip_freeze.txt", "rb").read()).hexdigest(),
    "host_pip_freeze_sha256": hashlib.sha256(open(f"{log_dir}/host_pip_freeze.txt", "rb").read()).hexdigest(),
    "eval_limits": {"pytest_workers": int(ew), "cpus": ec, "memory": em},
}
json.dump(rec, open(f"{log_dir}/machine.json", "w"), indent=1)
print(json.dumps(rec))
PY
