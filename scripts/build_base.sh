#!/usr/bin/env bash
# Build a shared base image.
# Usage: scripts/build_base.sh            -> sqlglot-bench-base:py312         (requirements.txt)
#        scripts/build_base.sh legacy     -> sqlglot-bench-base:py312-legacy  (requirements-legacy.txt)
# Behind a TLS-intercepting proxy set BENCH_CA_BUNDLE=/path/to/ca.crt (uses host network + proxy env).
set -euo pipefail
cd "$(dirname "$0")/../environment"
if [ "${1:-}" = "legacy" ]; then IMAGE="sqlglot-bench-base:py312-legacy"; REQS="requirements-legacy.txt"; CONS="expected-freeze-legacy.txt"
else IMAGE="sqlglot-bench-base:py312"; REQS="requirements.txt"; CONS="expected-freeze.txt"; fi
extra=(--build-arg "REQUIREMENTS=$REQS" --build-arg "CONSTRAINTS=$CONS")
if [ -n "${BENCH_CA_BUNDLE:-}" ]; then
  extra+=(--network host --secret "id=cacert,src=${BENCH_CA_BUNDLE}")
  for v in HTTPS_PROXY HTTP_PROXY NO_PROXY https_proxy http_proxy no_proxy; do
    [ -n "${!v:-}" ] && extra+=(--build-arg "$v=${!v}")
  done
fi
docker build "${extra[@]}" -f Dockerfile.base -t "$IMAGE" .
docker run --rm --network none "$IMAGE" sh -c 'python --version; git --version; cat /pip-freeze.txt'
docker image inspect "$IMAGE" --format 'image={{.Id}} size={{.Size}}'
