# Cavebots local evaluator build

The competition bundle remains at `../index.html`, `../main.wasm` and
`../wasm_exec.js`. The local GGA adapter copies that bundle to its runtime cache and
replaces only the two Go/WASM runtime files with this locally instrumented build.
The original `../main.wasm` SHA-256 is
`f4b41f48dbe8b2b278db62e3baf2ef9cf39cf01282b35d2fddf9c1037243d21c` and remains
unchanged.

## Source and license

Local rebuild source is pinned to
[`quasilyte/cavebots-game` commit `15fb5980fb550dc7031a613918610aa8c91e46fe`](https://github.com/quasilyte/cavebots-game/tree/15fb5980fb550dc7031a613918610aa8c91e46fe),
with the minimal evaluator patch in `tools/cavebots/cavebots-evaluator.patch`. The
source is MIT licensed; see [LICENSE](LICENSE). The checked-in competition WASM is
stripped and does not embed a Git revision, so this pin identifies the auditable
source used for the local rebuild, not a cryptographic attestation of the original
binary's build commit. Its bundled `wasm_exec.js` is byte-identical to the pinned
upstream loader.

## Rebuild

Install Go 1.20.14 and run from the GCA repository root:

```bash
GO_BIN=/path/to/go1.20.14/bin/go tools/cavebots/build_local.sh
```

The script fetches the pinned source, applies the local patch, builds `GOOS=js
GOARCH=wasm` with `-ldflags='-s -w' -trimpath`, and writes `main.wasm` and the
matching Go runtime loader here. Module dependencies are cached under `.cache/`; the
compiled local runtime itself executes offline. Current hashes are:

- Instrumented `main.wasm`: `7751b639d2dc3a2d51da372b498065a781f293aa5fc7965ea9232416bf1772dd`
- Matching Go 1.20.14 `wasm_exec.js`: `da4261f1bf0918d28f2bffa2ec93435d3507e2f1053b61eaa5f8d4d1de5f1daa`

## Evaluator contract

The Go/WASM build publishes `window.__gcaCavebotsEvaluator` for the local benchmark
reader. It includes battle ID, current/terminal state, difficulty, creep-base level,
evolution rate, survival seconds and victory/defeat flags. Survival seconds are
`floor(creepBaseLevel / creepsEvolutionRate)` using 0.8, 1.0 or 1.25 for easy,
normal or hard. Victory is 600. A final score and level are frozen at the terminal
battle event; the source keeps updating for the game's four-second results transition,
but that post-defeat interval cannot increase the evaluator score. A newly opened
battle receives a new ID and starts from level zero. The Python evaluator retains the
maximum score across those battle IDs.

The player receives screenshots, public game instructions and actions. The evaluator
property is read only by `gca.gga_benchmark` and is never copied into a player
observation, prompt, or action record.
