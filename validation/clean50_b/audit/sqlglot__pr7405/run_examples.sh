#!/bin/bash
# usage: run_examples.sh N name
# applies ../sqlglot__prN/name.patch in the task image and runs the prompt examples
H=$(cd "$(dirname "$0")" && pwd); A=$(dirname "$H"); R=$(cd "$A/../../.." && pwd); T=sqlglot__pr$1
docker run --rm --network none \
  -v "$A/$T/$2.patch":/tmp/p.patch:ro \
  -v "$R/tasks/prompts/$T.examples.json":/tmp/examples.json:ro \
  -v "$H/run_examples_inner.py":/tmp/run.py:ro \
  sqlglot-bench:pr$1 bash -c 'cd /testbed && patch -s -p1 < /tmp/p.patch && python /tmp/run.py 2>&1 | grep -v __version__'
