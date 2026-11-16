#!/usr/bin/env bash
# Runs INSIDE a fresh evaluation container (no network). Inputs are copied to /eval:
#   /eval/model.patch        filtered model patch (may be empty)
#   /eval/allowed_prefixes.txt  path prefixes the patch may change, one per line (empty: no limit)
#   /eval/excluded_tests.txt    pytest node ids that are never run (stress tests), one per line
#   /eval/hidden/tests.tar   hidden test files (post-fix versions of files under tests/)
#   /eval/hidden/deleted.txt test files deleted by the fix (one path per line)
# Outputs go to /eval/out. Usage: container_eval.sh <pytest_workers> <pytest_timeout_s>
set -u
WORKERS="$1"; TIMEOUT="$2"
OUT=/eval/out; mkdir -p "$OUT"
cd /testbed || { echo "no_testbed" > "$OUT/stage"; exit 0; }

# The agent image must start from a clean single-commit repository.
if [ -n "$(git status --porcelain)" ]; then echo "dirty_start" > "$OUT/stage"; exit 0; fi

# Path guard: only paths under the prefixes in allowed_prefixes.txt may be changed by the patch.
# The grader already filters the patch text, but git decides what a patch touches, so the limit
# is enforced here as well: at apply time (--include) and by restoring everything else after it.
INCLUDE=(); OUTSIDE=()
if [ -s /eval/allowed_prefixes.txt ]; then
  OUTSIDE=(.)
  while IFS= read -r p; do
    [ -n "$p" ] && { INCLUDE+=("--include=${p}*"); OUTSIDE+=(":(exclude)${p%/}"); }
  done < /eval/allowed_prefixes.txt
fi

# 1. Apply the model patch (strict first, then a whitespace-tolerant retry).
if [ -s /eval/model.patch ]; then
  if git apply --whitespace=nowarn "${INCLUDE[@]}" /eval/model.patch > "$OUT/apply.log" 2>&1; then
    echo strict > "$OUT/apply_mode"
  elif git apply --whitespace=nowarn --ignore-whitespace --recount "${INCLUDE[@]}" /eval/model.patch >> "$OUT/apply.log" 2>&1; then
    echo lenient > "$OUT/apply_mode"
  else
    echo "apply_failed" > "$OUT/stage"; exit 0
  fi
  if [ ${#OUTSIDE[@]} -gt 0 ]; then
    git status --porcelain --untracked-files=all -- "${OUTSIDE[@]}" > "$OUT/reverted_files.txt"
    if [ -s "$OUT/reverted_files.txt" ]; then
      git checkout -q HEAD -- "${OUTSIDE[@]}" >> "$OUT/apply.log" 2>&1
      git clean -fdq -- "${OUTSIDE[@]}" >> "$OUT/apply.log" 2>&1
      if [ -n "$(git status --porcelain --untracked-files=all -- "${OUTSIDE[@]}")" ]; then
        echo "guard_failed" > "$OUT/stage"; exit 0
      fi
    fi
  fi
fi
git status --porcelain > "$OUT/changed_files.txt"

# 2. Install hidden tests on top (always overwrites whatever is in tests/).
while IFS= read -r f; do [ -n "$f" ] && rm -f -- "$f"; done < /eval/hidden/deleted.txt
tar -xf /eval/hidden/tests.tar -C /testbed || { echo "hidden_tests_failed" > "$OUT/stage"; exit 0; }

# 3. Run the whole unit test suite once and record per-test results.
DESELECT=()
if [ -s /eval/excluded_tests.txt ]; then
  while IFS= read -r t; do [ -n "$t" ] && DESELECT+=("--deselect=$t"); done < /eval/excluded_tests.txt
fi
TEST_PATHS=(tests)
if [ -s /eval/test_paths.txt ]; then
  TEST_PATHS=(); while IFS= read -r t; do [ -n "$t" ] && [ -e "$t" ] && TEST_PATHS+=("$t"); done < /eval/test_paths.txt
fi
timeout -k 15 "$TIMEOUT" python -m pytest "${TEST_PATHS[@]}" \
  --ignore=tests/test_sqlglotc.py "${DESELECT[@]}" -p no:cacheprovider -q -n "$WORKERS" \
  --continue-on-collection-errors -o junit_family=xunit1 --junitxml="$OUT/junit.xml" \
  > "$OUT/pytest.log" 2>&1
echo $? > "$OUT/pytest_exit_code"
echo "tests_ran" > "$OUT/stage"
