#!/usr/bin/env bash
# Build the shared base image. Usage: scripts/build_base.sh
# Behind a TLS-intercepting proxy set BENCH_CA_BUNDLE=/path/to/ca.crt (uses host network + proxy env).
set -euo pipefail
cd "$(dirname "$0")/../environment"
IMAGE="${BENCH_BASE_IMAGE:-sqlglot-bench-base:py312}"
extra=()
if [ -n "${BENCH_CA_BUNDLE:-}" ]; then
  extra+=(--network host --secret "id=cacert,src=${BENCH_CA_BUNDLE}")
  for v in HTTPS_PROXY HTTP_PROXY NO_PROXY https_proxy http_proxy no_proxy; do
    [ -n "${!v:-}" ] && extra+=(--build-arg "$v=${!v}")
  done
fi
docker build "${extra[@]}" -f Dockerfile.base -t "$IMAGE" .
docker run --rm --network none "$IMAGE" sh -c 'python --version; git --version; cat /pip-freeze.txt'
docker image inspect "$IMAGE" --format 'image={{.Id}} size={{.Size}}'
