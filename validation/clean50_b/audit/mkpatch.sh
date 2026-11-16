#!/bin/bash
# usage: mkpatch.sh <N> <edit.py> <out.patch>  -- runs edit.py in /testbed of the task image, writes the diff
docker run --rm -i --network none sqlglot-bench:pr$1 bash -c 'cd /testbed && cat > /tmp/edit.py && python /tmp/edit.py && git diff' < "$2" > "$3"
