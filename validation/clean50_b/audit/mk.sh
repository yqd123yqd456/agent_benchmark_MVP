#!/bin/bash
# usage: mk.sh N name  -> writes sqlglot__prN/name.patch from edit_name.py applied in the task image
D=$(dirname "$0")/sqlglot__pr$1
docker run --rm -i --network none sqlglot-bench:pr$1 bash -c 'cd /testbed && cat > /tmp/e.py && python /tmp/e.py && git diff' < $D/edit_$2.py > $D/$2.patch
