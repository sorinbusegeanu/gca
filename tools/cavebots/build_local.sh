#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
GO_BIN="${GO_BIN:-go}"
SOURCE_REVISION="15fb5980fb550dc7031a613918610aa8c91e46fe"
SOURCE_DIR="${ROOT}/.cache/cavebots-build/cavebots-game"
OUTPUT_DIR="${ROOT}/games/benchmark/gga-practice/cavebots/local_evaluator"

if ! "${GO_BIN}" version | rg -q '^go version go1\.20\.14 '; then
  echo "Cavebots local evaluator build requires Go 1.20.14; set GO_BIN to that toolchain." >&2
  exit 2
fi

mkdir -p "$(dirname "${SOURCE_DIR}")" "${OUTPUT_DIR}" "${ROOT}/.cache/go-mod-cavebots"
if [[ ! -d "${SOURCE_DIR}/.git" ]]; then
  git clone --no-checkout https://github.com/quasilyte/cavebots-game.git "${SOURCE_DIR}"
fi
git -C "${SOURCE_DIR}" fetch --depth 1 origin "${SOURCE_REVISION}"
git -C "${SOURCE_DIR}" checkout --detach FETCH_HEAD
git -C "${SOURCE_DIR}" reset --hard "${SOURCE_REVISION}"
git -C "${SOURCE_DIR}" clean -fdx
git -C "${SOURCE_DIR}" apply "${SCRIPT_DIR}/cavebots-evaluator.patch"

export GOTOOLCHAIN=local
export GOMODCACHE="${ROOT}/.cache/go-mod-cavebots"
export GOPROXY="${GOPROXY:-https://proxy.golang.org}"
(
  cd "${SOURCE_DIR}"
  GOOS=js GOARCH=wasm "${GO_BIN}" build \
    -ldflags='-s -w' -trimpath \
    -o "${OUTPUT_DIR}/main.wasm" ./cmd/game
)
GOROOT="$("${GO_BIN}" env GOROOT)"
cp "${GOROOT}/misc/wasm/wasm_exec.js" "${OUTPUT_DIR}/wasm_exec.js"
printf 'Built local Cavebots evaluator bundle from %s\n' "${SOURCE_REVISION}"
printf 'Output: %s\n' "${OUTPUT_DIR}"
