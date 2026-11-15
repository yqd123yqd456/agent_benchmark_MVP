#!/usr/bin/env bash
# Rebuild and re-validate ONE task on this machine and compare with the committed results.
# Nothing under hidden/ or tasks/instances/ is overwritten: outputs go to validation/<platform>/.
#
# Usage: scripts/reproduce_one.sh <pr-number> <platform-name>      e.g. scripts/reproduce_one.sh 9088 local
set -euo pipefail
cd "$(dirname "$0")/.."
PR="$1"; PLATFORM="$2"; IID="sqlglot__pr$PR"
OUT="validation/$PLATFORM"; LOG="logs/$PLATFORM"; mkdir -p "$OUT" "$LOG"

{ echo "== platform"; uname -srm; python3 --version; docker version --format 'docker client={{.Client.Version}} server={{.Server.Version}}';
  docker info --format 'cpus={{.NCPU}} mem={{.MemTotal}} os={{.OperatingSystem}} arch={{.Architecture}}'; } | tee "$LOG/platform.txt"

[ -d .cache/sqlglot ] || git clone https://github.com/tobymao/sqlglot .cache/sqlglot
docker image inspect sqlglot-bench-base:py312 >/dev/null 2>&1 || scripts/build_base.sh 2>&1 | tee "$LOG/build_base.log"
docker image inspect sqlglot-bench-base:py312-legacy >/dev/null 2>&1 || scripts/build_base.sh legacy 2>&1 | tee "$LOG/build_base_legacy.log"

( time python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr "$PR" \
    --hidden-root "$OUT/hidden" --tasks-dir "$OUT/instances" ) 2>&1 | tee "$LOG/build_task_pr$PR.log"
( time python3 eval/selfcheck.py --instance-id "$IID" --hidden-root "$OUT/hidden" \
    --out-dir "$OUT/selfcheck" ) 2>&1 | tee "$LOG/selfcheck_pr$PR.log" | cut -c1-200

python3 - "$IID" "$OUT" <<'PY' | tee "$LOG/compare_pr$PR.txt"
import json, sys, hashlib
iid, out = sys.argv[1], sys.argv[2]
a = json.load(open(f"hidden/{iid}/spec.json")); b = json.load(open(f"{out}/hidden/{iid}/spec.json"))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
rows = {
  "FAIL_TO_PASS identical": a["FAIL_TO_PASS"] == b["FAIL_TO_PASS"],
  "PASS_TO_PASS identical": a["PASS_TO_PASS"] == b["PASS_TO_PASS"],
  "reference_not_passing identical": a["reference_not_passing"] == b["reference_not_passing"],
  "reference.patch identical": sha(f"hidden/{iid}/reference.patch") == sha(f"{out}/hidden/{iid}/reference.patch"),
  "tests.tar identical": sha(f"hidden/{iid}/tests.tar") == sha(f"{out}/hidden/{iid}/tests.tar"),
}
sc = json.load(open(f"{out}/selfcheck/{iid}/selfcheck_summary.json"))
rows["selfcheck all cases OK"] = sc["failed"] == 0
for k, v in rows.items(): print(f"{'OK  ' if v else 'DIFF'} {k}")
print("committed: f2p=%d p2p=%d | here: f2p=%d p2p=%d" % (len(a["FAIL_TO_PASS"]), len(a["PASS_TO_PASS"]), len(b["FAIL_TO_PASS"]), len(b["PASS_TO_PASS"])))
print("durations here (s):", [r["duration_s"] for r in b["validation"]["summary"]])
print("REPRODUCED" if all(rows.values()) else "MISMATCH")
PY
