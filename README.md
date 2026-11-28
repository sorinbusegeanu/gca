# GCA — Generalist Gaming Agent

GCA is an independent project using the Game2Player VLM Player, Codex CLI backend,
browser runtime, and evaluator as its V0 baseline. V0 benchmarks Memory Match and Simon
Sequence; V1 adds the four public GGA practice games.

## Architecture progression

Development follows an incremental, experiment-driven roadmap. Each stage builds on
measured results from the previous baseline.

| Version | Scope | Status |
|---|---|---|
| V0 | Game2Player baseline using Codex and GPT-6-Luna | Complete; reproducible results are documented in [`docs/experiments/V0.md`](docs/experiments/V0.md). |
| V1 | Official GGA practice integration and evaluation baseline | Implemented locally; Cavebots score reading remains unavailable because the public package withholds its reader. See [`docs/experiments/V1.md`](docs/experiments/V1.md). |
| V2 | Local VLM integration and model comparison | Planned |
| V3 | Persistent reasoning and visual memory | Planned |
| V4 | Action macros | Planned |
| V5 | Runtime-generated Python controllers | Planned |
| V6 | Asynchronous reasoning and execution | Planned |
| V7 | Reusable visual algorithms | Planned |
| V8 | Reusable controllers and mechanics | Planned |
| V9 | Cross-game skill acquisition | Planned |
| V10 | Online learning and optimization | Planned |

## Windows setup

Prerequisites: Python 3.15, Node.js, an authenticated Codex CLI, and FFmpeg (`ffmpeg`
and `ffprobe` available on `PATH`). For this workstation, FFmpeg can be installed with
`winget install --id Gyan.FFmpeg.Essentials --exact`. From the repository root:

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-windows-py315.lock.txt
python -m playwright install chromium
codex login status
```

If script execution is restricted, use `\.venv\Scripts\python.exe` in place of
activating the environment. The project uses Python 3.15 because that is the runtime
available in the current Windows development environment; dependency upgrades in
`pyproject.toml` are selected and validated for this runtime.

Game2Player V0 recording finalization also requires `ffmpeg` and `ffprobe` on `PATH`.
On Ubuntu, install them with `sudo apt install ffmpeg`. The GGA Playwright video path
does not depend on these executables.

## Run and evaluate

Run the V0 benchmark across every task in both games:

```powershell
python -m gca.benchmark
```

The default is `gpt-6-luna` through Codex CLI, medium reasoning, seed 67, 100 decisions
per task, one worker, and paused inference. Override model, effort, games, tasks, seed,
budget, concurrency, or output as needed:

```powershell
python -m gca.benchmark --model gpt-6-luna --reasoning-effort medium --max-steps 100
python -m gca.benchmark --games 105_memory-match --tasks 105_01,105_02 --dry-run
```

The equivalent installed command is `gca-benchmark`. Results, configuration, per-task
recordings, and aggregate JSON/Markdown reports are written to
`data/experiments/V0/<run-id>/`. Use a new `--run-id` or `--output` for each run. Run
`python -m pytest` to execute the automated tests.

Run the GGA practice suite as a short smoke test or at its official ten-minute-per-game
duration. The same V0 Codex/GPT-6-Luna agent and medium reasoning configuration are
used for every game; each game receives a stable seed derived from the run seed.

```bash
python -m gca.benchmark --suite gga-practice --duration-s 20 --seed 67 --run-id gga-smoke
python -m gca.benchmark --suite gga-practice --seed 67 --model gpt-6-luna \
  --reasoning-effort medium --runs 1 --run-id gga-v1-baseline
```

Omit `--duration-s` for the official 600-second duration per game. Select individual
games with `--games asteroid_capitalist,blarglike,cavebots,off_line`. GGA results and
episode recordings are written to `data/experiments/V1/<run-id>/`. Codex cloud
inference is used for this development baseline and is not an offline competition
submission runtime. Cavebots is currently unscored (zero in the aggregate), because its
official reader is withheld and the bundled Go/WASM build does not expose the battle
clock to the evaluator.

## Project layout

- `agents/`, `harnesses/`, `env/`, `catalog/`, and selected `tools/` contain the vendored
  Game2Player baseline and GCA's small isolation/telemetry changes.
- `games/benchmark/` contains bundled Game2Player and GGA practice game builds.
- `benchmark/v0/evaluation.yaml` records the default benchmark configuration.
- `gca/benchmark.py` runs tasks and aggregates results; `tests/` covers key contracts.
- `docs/architecture.md`, `docs/roadmap.md`, and `docs/experiments/` document
  responsibilities, planned work, and measured baseline results.

The VLM player receives screenshots, game instructions, controls, and prior action
history. Evaluator state is captured separately for scoring and trajectory analysis.
Never put Codex credentials or private endpoints in source files. Upstream and game
licenses are retained in this repository.
