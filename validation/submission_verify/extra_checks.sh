#!/usr/bin/env bash
# Extra no-API checks used by submission/VERIFY.md (in addition to scripts/reproduce_one.sh).
# Usage: validation/submission_verify/extra_checks.sh base            -> pip freeze of both base images vs expected
#        validation/submission_verify/extra_checks.sh task <instance> -> leak checks on a rebuilt task image
# Reads the COMMITTED hidden/<instance>/ material; writes nothing except stdout.
set -uo pipefail
cd "$(dirname "$0")/../.."
rc=0
if [ "$1" = base ]; then
  for pair in "py312:expected-freeze.txt" "py312-legacy:expected-freeze-legacy.txt"; do
    tag="${pair%%:*}"; exp="environment/${pair##*:}"
    docker image inspect "sqlglot-bench-base:$tag" --format "image sqlglot-bench-base:$tag id={{.Id}} created={{.Created}}"
    if diff <(docker run --rm --network none "sqlglot-bench-base:$tag" pip freeze | tr -d '\r' | sort -f) <(tr -d '\r' < "$exp" | sort -f); then
      echo "OK   sqlglot-bench-base:$tag pip freeze == $exp ($(wc -l < "$exp") lines, order ignored)"
    else echo "DIFF sqlglot-bench-base:$tag pip freeze vs $exp"; rc=1; fi
    docker run --rm --network none "sqlglot-bench-base:$tag" python --version
  done
  exit $rc
fi
IID="$2"; H="hidden/$IID"; IMG=$(python3 -c "import json,sys;print(json.load(open('$H/spec.json'))['image_name'])")
TASK_BASE=$(python3 -c "import json;print(json.load(open('tasks/instances/$IID.json'))['base_image'])")
echo "instance=$IID image=$IMG id=$(docker image inspect "$IMG" --format '{{.Id}}') committed_base_image=$TASK_BASE"
ok() { if [ "$2" = "$3" ]; then echo "OK   $1 ($2)"; else echo "FAIL $1 (got $2, want $3)"; rc=1; fi; }
r() { docker run --rm --network none "$IMG" bash -c "$1"; }
ok "git commits in image" "$(r 'cd /testbed && git rev-list --count --all')" 1
ok "git refs in image" "$(r 'cd /testbed && git for-each-ref | wc -l')" 1
ok "git remotes/stash/reflog extras" "$(r 'cd /testbed && { git remote; git stash list; } | wc -l')" 0
ok "dirty files" "$(r 'cd /testbed && git status --porcelain | wc -l')" 0
ok "pip-installed sqlglot packages" "$(r "pip list 2>/dev/null | grep -ci '^sqlglot' || true")" 0
ok "sqlglot imported from" "$(r 'python -c "import sqlglot;print(sqlglot.__file__)"')" /testbed/sqlglot/__init__.py
ok "*.patch/*.diff/*.orig/*.rej/tests.tar/spec.json files in image (outside site-packages)" \
   "$(r "find / -xdev \( -path /proc -o -path /sys -o -path '*/site-packages/*' -o -path '/usr/share/*' -o -path '/usr/lib/*' -o -path '/usr/local/lib/*' -o -path '/usr/src/*' \) -prune -o -type f \( -name '*.patch' -o -name '*.diff' -o -name '*.orig' -o -name '*.rej' -o -name 'tests.tar' -o -name 'spec.json' -o -name 'reference*' \) -print | wc -l")" 0
# Reference patch: must apply cleanly forward and must NOT be already applied.
ok "reference.patch applies to image (git apply --check)" "$(docker run --rm -i --network none "$IMG" bash -c 'cd /testbed && git apply --check /dev/stdin >/dev/null 2>&1; echo $?' < "$H/reference.patch")" 0
ok "reference.patch not already present (git apply -R --check must fail)" "$(docker run --rm -i --network none "$IMG" bash -c 'cd /testbed && git apply -R --check /dev/stdin >/dev/null 2>&1 && echo present || echo absent' < "$H/reference.patch")" absent
# Hidden tests: every file in tests.tar must be absent from the image or differ from the image's copy.
same=$(docker run --rm -i --network none "$IMG" bash -c 'mkdir /tmp/h && tar -xf - -C /tmp/h && cd /tmp/h && n=0; t=0; while read -r f; do t=$((t+1)); [ -f "/testbed/$f" ] && cmp -s "$f" "/testbed/$f" && { n=$((n+1)); echo "identical: $f" >&2; }; done < <(find . -type f | sed "s|^\./||"); echo "$n/$t"' < "$H/tests.tar")
ok "hidden test files identical to a file in the image / files in tests.tar" "$same" "0/${same##*/}"
exit $rc
