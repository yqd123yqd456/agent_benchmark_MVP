#!/usr/bin/env bash
# Runs INSIDE a fresh evaluation container (no network). Inputs are copied to /eval:
#   /eval/model.patch        filtered model patch (may be empty)
#   /eval/hidden/tests.tar   hidden test files (post-fix versions of files under tests/)
#   /eval/hidden/deleted.txt test files deleted by the fix (one path per line)
# Outputs go to /eval/out. Usage: container_eval.sh <pytest_workers> <pytest_timeout_s>
set -u
WORKERS="$1"; TIMEOUT="$2"
OUT=/eval/out; mkdir -p "$OUT"
cd /testbed || { echo "no_testbed" > "$OUT/stage"; exit 0; }

# The agent image must start from a clean single-commit repository.
if [ -n "$(git status --porcelain)" ]; then echo "dirty_start" > "$OUT/stage"; exit 0; fi

# 1. Apply the model patch (strict first, then a whitespace-tolerant retry).
if [ -s /eval/model.patch ]; then
  if git apply --whitespace=nowarn /eval/model.patch > "$OUT/apply.log" 2>&1; then
    echo strict > "$OUT/apply_mode"
  elif git apply --whitespace=nowarn --ignore-whitespace --recount /eval/model.patch >> "$OUT/apply.log" 2>&1; then
    echo lenient > "$OUT/apply_mode"
  else
    echo "apply_failed" > "$OUT/stage"; exit 0
  fi
fi
git status --porcelain > "$OUT/changed_files.txt"

# 2. Install hidden tests on top (always overwrites whatever is in tests/).
while IFS= read -r f; do [ -n "$f" ] && rm -f -- "$f"; done < /eval/hidden/deleted.txt
tar -xf /eval/hidden/tests.tar -C /testbed || { echo "hidden_tests_failed" > "$OUT/stage"; exit 0; }

# 3. Run the whole unit test suite once and record per-test results.
timeout -k 15 "$TIMEOUT" python -m pytest tests \
  --ignore=tests/test_sqlglotc.py -p no:cacheprovider -q -n "$WORKERS" \
  --continue-on-collection-errors -o junit_family=xunit1 --junitxml="$OUT/junit.xml" \
  > "$OUT/pytest.log" 2>&1
echo $? > "$OUT/pytest_exit_code"
echo "tests_ran" > "$OUT/stage"
