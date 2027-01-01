# GCA — Generalist Gaming Agent

## ABTI evaluation workflow

After V7.1, standard development evaluation uses the official four-game GGA suite
for 300 seconds per game, seed 67, once per game, headless. Run gameplay and ABTI
analysis together with `.venv/bin/python -m tools.abti.cli benchmark --version Vx.y`.
Analyse an existing run without repeating gameplay with
`.venv/bin/python -m tools.abti.cli analyse data/experiments/Vx.y/<run-id>`. ABTI
runs deterministic checks and staged investigations and
writes benchmark, trace-analysis and improvement reports beside the run and under
`abti/<run-id>/`. See
[`docs/trace-analysis/ABTI.md`](docs/trace-analysis/ABTI.md).

GCA is an independent project using the Game2Player VLM Player, Codex CLI backend,
browser runtime, and evaluator as its V0 baseline. V0 benchmarks Memory Match and Simon
Sequence; V1 adds the four public GGA practice games.

## Architecture and development

The current system architecture, functional capabilities (F1–F9), execution flow and validation status are described in [docs/gca-architecture.md](docs/gca-architecture.md).

GCA V4 evaluation and competition read transferable memory. A programmatic V4
training caller can enable verified lesson consolidation by passing
`gcastarter_training_memory: true` in the agent configuration. See the
[GCA V4 architecture](docs/gca_v4_architecture.md#21-instructions-and-memory).

Current development follows gameplay results, confirmed implementation defects and project-owner requests. Historical plans and experiment notes are preserved in [`docs/archive/`](docs/archive/); implementation history is in Git and experimental evidence is in ABTI reports and [benchmark results](docs/benchmark-results.md).

Local VLM benchmarking and browser-game dataset acquisition remain independent
workstreams; model training is outside the current development scope.

The independent browser-game dataset workstream has its own planning document. It uses Game2Player Scout/Builder and is documented in
[`docs/datasets/README.md`](docs/datasets/README.md). DS-01 targets one validated
game per genre; the 200-game quotas and commands are in
[`datasets/browser_games_v1/README.md`](datasets/browser_games_v1/README.md).
The DS-01 pilot has ten validated games and a completed realtime GPT-6-Luna/medium
baseline (47.128/100 mean task progress, 3/10 completed); see
[`docs/datasets/DS-01.md`](docs/datasets/DS-01.md) for per-game scores and latency.

For V4 learning experiments, pass `--v4-ablation E01` through `--v4-ablation E09`
to `gca.benchmark`. E01–E03 vary action selection, E04–E06 vary strategic updates
and episode memory, and E07–E09 vary persistent memory. E08 and E09 require
`--v4-memory-snapshot PATH` for the frozen input. The official GCA V4 runner
supports the practice games. Experiments on held-out games need a compatible
runtime and scoring protocol.

Use `--v4-architecture-variant E01`, `E02` or `E03` for a matched comparison
of Full, Lightweight and Reactive GCA V4. Each variant keeps strategic policy,
selective perception and episode memory. Lightweight omits advanced prediction
and graph recovery. Reactive also omits action learning and UCB selection.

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

The locked dependency set includes NetworkX for GCA V4's learned transition graph
and A* navigation.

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
`.venv/bin/python -m pytest -q` to execute the retained V4 and shared-runtime tests.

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
submission runtime. The original V1 run left Cavebots unscored; a supplemental V1-config
rerun backfilled its score. V1.1 preserves the official bundle and adds a separate
evaluator-instrumented Go/WASM runtime; the local reader now measures the official
battle clock. See the Cavebots build notes and benchmark results in
[`docs/archive/experiments/V1.1.md`](docs/archive/experiments/V1.1.md).

V2 adds the model-free CPU visual controller. It uses only the public brief and
screenshots, adapts UCB action trials from visual changes, and reports zero model calls
and tokens. Run a four-game smoke or the standard ten-minute suite with:

```bash
.venv/bin/python -m gca.benchmark --suite gga-practice --agent cpu-explorer \
  --duration-s 20 --seed 67 --run-id v2-cpu-smoke
.venv/bin/python -m gca.benchmark --suite gga-practice --agent cpu-explorer \
  --seed 67 --benchmark-version V2-next --run-id v2-standard
.venv/bin/python -m gca.benchmark --suite cpu-smoke --agent cpu-explorer \
  --duration-s 15 --seed 67 --run-id v2-ds01-smoke
```

The standard run records score, capture/decision/action latency distributions,
scheduling jitter, missed 200 ms boundaries, model usage, traces, screenshots and WebM
recordings under `data/experiments/V1/<run-id>/`. The completed V2-final baseline used
the corrected screen-relative menu targets and is recorded in
[`docs/benchmark-results.md`](docs/benchmark-results.md); retain its label when comparing
later versions. The DS-01 command checks all ten registered games for startup, visual
capture and at least one input; it is an integration smoke, not a normalized performance
comparison. Controller algorithms and measured limitations are described in
[`docs/archive/experiments/V2.md`](docs/archive/experiments/V2.md).

V3 keeps this CPU controller running while GPT-6-Luna or a local Game2Player model
provides structured strategy asynchronously. Run a smoke or the standard V3-A suite:

```bash
.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid \
  --hybrid-config V3-A --games asteroid_capitalist --duration-s 20 --seed 67
.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid \
  --hybrid-config V3-A --seed 67 --runs 1 --benchmark-version V3
```

V3-B/C use existing Game2Player profiles. SGLang is installed in the isolated
`.venv-sglang` environment. With local model weights and free GPU memory available,
launch one server using `.venv-sglang/bin/python -m tools.serve_model --model game2player-4b`
or `game2player-9b`, then select `--hybrid-config V3-B` or `V3-C`. The default server
endpoint is `http://127.0.0.1:30000/v1`; override it with `--model-endpoint`. Profile
thinking can be selected with `--model-thinking off|on`. No model-serving package is
installed automatically. See [`docs/archive/experiments/V3.md`](docs/archive/experiments/V3.md).
The completed V3-A result is recorded in [`docs/benchmark-results.md`](docs/benchmark-results.md),
with per-game metrics, traces and limitations in [`docs/archive/experiments/V3.md`](docs/archive/experiments/V3.md).

V4 adds optional action programs to V3-A. They use a bounded DSL (`tap`, `hold`, `click`,
`move`, `drag`, `wait`) and run through the same `ActionExecutor` while the CPU explorer
and visual loop continue. The default program horizon is five seconds and can be reduced
with `--macro-horizon-s`:

```bash
.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid \
  --hybrid-config V3-A --macro-horizon-s 5 --games off_line --duration-s 20 --seed 67
.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid \
  --hybrid-config V3-A --macro-horizon-s 5 --seed 67 --runs 1 --benchmark-version V4
```

See [`docs/archive/experiments/V4.md`](docs/archive/experiments/V4.md) for the standard result, observed
regression from V3-A, macro validation and limitations. V4 scored 0.113274 versus V3-A's
0.176639; the standard GPT run emitted no action programs, while a deterministic browser
smoke completed one forced macro.

V4.1 preserves that strategic mode and adds a versioned macro-first contract. Game controls
now select discrete presses versus continuous holds; Blarglike's repeated arrows are sent
as separate presses, with a 200 ms default down-to-down interval. The seeded headless
diagnostic confirms that repeated presses are delivered and `R` restarts a depleted run.
Run V4.1's standard benchmark with:

```bash
.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid \
  --hybrid-config V3-A --hybrid-response-mode macro-first \
  --discrete-key-interval-ms 200 --macro-horizon-s 5 \
  --seed 67 --runs 1 --benchmark-version V4.1 --run-id v4.1-standard
```

The measured aggregate is 0.165781, with 82 of 90 generated macros completed and 1.38%
gameplay time under macro control. Seventy-three model notes failed the JSON contract and
fell back to CPU control; see the experiment report for per-game scores, latency and
limitations.

V5 adds bounded episode-local temporal screenshots, actual action-effect history and
persistent strategic objectives. GPT uses Codex CLI strict JSON Schema output through a
dedicated `gameplay_response` tool; the shared contract also has provider-specific
decoding for OpenAI-compatible and Qwen response envelopes. Run the standard V5 baseline:

```bash
.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid \
  --hybrid-response-mode v5-structured --model gpt-6-luna \
  --reasoning-effort medium --seed 67 --runs 1 \
  --benchmark-version V5 --run-id v5-standard
```

Use `--games <comma-separated-ids> --duration-s 30` for a short integration run.
V5 limits each request to six images total, including the current frame (up to five
historical images); memory resets between games and never includes evaluator state.

V5.1 restores CPU candidate preferences and trial-duration guidance, ties visual effects
to dispatched execution IDs, stages strategic updates until validation, and makes macro
applicability and lifecycle metrics auditable. Select `--hybrid-config V5.1` for the
corrected structured contract; individual V5.1 capabilities can be toggled with the
`--v51-*` options. The corrected full-duration run and the superseded diagnostic run are
distinguished in [`docs/archive/experiments/V5.1.md`](docs/archive/experiments/V5.1.md).

Historically, V6 added a persistent, network-disabled Docker worker for model-generated
visual controllers. That executable-code capability was removed from the active runtime
in V10.2.58. Current strategic outputs are declarative and validated; native reusable
behaviors and typed macros are executed by GCA's existing action path. Historical V6
artifacts and archived experiment notes remain available for reference; V6 controller
commands describe the retired runtime and are no longer executable.

The active runtime uses declarative visual entity definitions and validated native
behavior plans rather than model-generated executable code. V10.2.59 adds targeted
failure corrections and bounded per-game knowledge persistence with current-frame
revalidation. V10.2.60 adds priority and resumable sequential behavior-plan execution
with fresh spatial predicates. See [`docs/archive/experiments/V10.2.60.md`](docs/archive/experiments/V10.2.60.md)
for behavior composition; adaptation and memory are documented in
[`docs/archive/experiments/V10.2.59.md`](docs/archive/experiments/V10.2.59.md). The controller migration is documented in
[`docs/archive/experiments/V10.2.58.md`](docs/archive/experiments/V10.2.58.md).

For local Game2Player-4B compatibility checks, use `--hybrid-config V6.4-4B-Native`
for upstream Qwen computer-use output, or `V6.4-4B-Structured` for the compact
candidate-guidance JSON schema. The profile chooses response mode, thinking and output
budget; explicit `--hybrid-response-mode`, `--model-thinking` and `--model-max-tokens`
flags override those defaults. See [`docs/archive/experiments/V6.4.md`](docs/archive/experiments/V6.4.md).

All new V0 automated-session and GGA benchmark episodes also include `trace.jsonl`,
model request/response records, screenshot references, `trace-report.md` and
`timeline.html`. Open the HTML file locally to inspect events, screenshots, prompts,
responses, ownership and score samples. To regenerate reports and a run-level timeline
from existing artifacts:

```bash
.venv/bin/python -m tools.trace.render data/experiments/V1/<run-id>
```

The renderer marks legacy reconstructions where original trace fields were not recorded.
See [`docs/archive/experiments/V6.5.md`](docs/archive/experiments/V6.5.md) for trace semantics and
measured CPU-smoke overhead.

V6.6 adds a local live dashboard and historical replay on top of the same trace schema.
It runs separately from gameplay, tails `trace.jsonl`, and exposes full prompts,
responses and generated source only when an event is selected. Start it with:

```bash
.venv/bin/python -m tools.trace.dashboard --root data/experiments --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765/`. The dashboard discovers new/completed runs, streams
events with SSE recovery, and supports screenshot navigation, event filters and replay.
See [`docs/archive/experiments/V6.6.md`](docs/archive/experiments/V6.6.md) for limitations and validation.

V7 adds prioritized event-driven coaching, persistent strategy trials and reflection on
actual execution effects. The standard local profile uses Game2Player-4B through the
configured SGLang endpoint with thinking disabled and 1,024 output tokens. Run the
standard four-game baseline with:

```bash
.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid \
  --hybrid-config V7 --seed 67 --runs 1 --benchmark-version V7
```

V7 event cooldown, periodic review and approximate context budget are configurable with
`--strategic-event-cooldown-s`, `--strategic-periodic-s`, and
`--strategic-context-token-budget`. See [`docs/archive/experiments/V7.md`](docs/archive/experiments/V7.md)
for validation evidence, results and remaining limitations.

V8.8.9 is the canonical complete-system profile: all implemented entity discovery,
tracking, dynamic CPU candidates, semantic learning, reusable behaviours,
productive persistence, mechanics experiments, continuous capture, objective
reward/coaching and tactical inference are enabled. It uses the corrected V8.1b
strategic coaching contract, GPT-6-Luna medium, a separate Qwen/Qwen3.5-0.8B
tactical model, four official games, one 300-second run per game, seed 67 and
headless execution, with lean artifact retention by default. Both `.venv/bin/python -m tools.abti.cli benchmark` and the
explicit `--version V8.8.9` command select this profile. Use `--runs N` for explicit
repetitions and `--no-tactical-vlm` for a controlled ablation. V8.8.8 compares A
(tactical disabled), B (numeric 384px baseline) and C (structured proposals with
a 384px overview and selective 512/768px crops). Validated new action, entity and
spatial proposals join the shared CPU candidate pool; contextual authority is
updated only from physical dispatch and attributed outcomes. Start the local
tactical server with `.venv/bin/python -m tools.serve_model --model
qwen3.5-0.8b-tactical --port 30001`, or configure `GCA_TACTICAL_ENDPOINT` / the
`--tactical-endpoint` benchmark option. The benchmark warms the endpoint before
timed games. The isolated SGLang/Qwen environment passed a local BF16 multimodal
structured-output smoke with strict JSON-schema decoding while HF Hub access was
disabled. This verifies backend compatibility, not in-game effectiveness. A warm-up
failure is recorded and the CPU agent continues. V8.2a/b/c
remain optional reward ablations (observe, learn, coach). ABTI reports tactical
latency, request validity, recommendation age, actual CPU decision influence,
attributed outcomes and dispatched actions
when present. V8.8.9 corrects action trial cancellation, lifecycle confirmation, anchored objective measurement and full-trace ABTI accounting. Its code and unit tests are complete, but gameplay validation was not rerun. `--artifact-profile diagnostic` enables recordings, full model records and detailed visual evidence; `--artifact-profile lean` is the default. Lean runs retain up to 100 event-selected screenshots per episode and render timelines on demand with `python -m tools.trace.render`. See
[`docs/archive/experiments/V8.7.md`](docs/archive/experiments/V8.7.md), the V8.6.2 foundation
[`docs/archive/experiments/V8.6.2.md`](docs/archive/experiments/V8.6.2.md),
and [`docs/archive/experiments/V8.8.3.md`](docs/archive/experiments/V8.8.3.md),
[`docs/archive/experiments/V8.8.4.md`](docs/archive/experiments/V8.8.4.md),
[`docs/archive/experiments/V8.8.5.md`](docs/archive/experiments/V8.8.5.md),
[`docs/archive/experiments/V8.8.7.md`](docs/archive/experiments/V8.8.7.md),
[`docs/archive/experiments/V8.8.8.md`](docs/archive/experiments/V8.8.8.md),
[`docs/archive/experiments/V8.8.9.md`](docs/archive/experiments/V8.8.9.md),
[`docs/archive/experiments/V8.6.md`](docs/archive/experiments/V8.6.md), the historical
[`docs/archive/experiments/V8.5.md`](docs/archive/experiments/V8.5.md),
[`docs/archive/experiments/V8.3.md`](docs/archive/experiments/V8.3.md),
[`docs/archive/experiments/V8.2.md`](docs/archive/experiments/V8.2.md), and the linked V8.2
ablation records.

To run the latest profile for a different per-game duration, use the positive
integer `--duration` option. For example:

```bash
.venv/bin/python -m tools.abti.cli benchmark --duration 600
```

This runs one 600-second episode per official game. The selected duration is
saved in the benchmark configuration and results; ABTI marks references with a
different duration as contextual rather than protocol-compatible.

For a focused run, list the official game IDs with `--list-games`, then select one
or more with comma-separated `--games`. For example:

```bash
.venv/bin/python -m tools.abti.cli benchmark --games off_line
```

This runs and analyses only Off Line using the current version's execution profile. Such runs are marked
`custom_game_subset` and are excluded from the cumulative four-game benchmark
table; ABTI comparisons are compatible only with the same selected game set.

## V9 official GGA runtime

New GGA benchmarks use the official Kaggle runtime (harness commit
`5069720c6bd5b522081fedc2257be4952b14ae92`, protocol API `1.3`) and the shared
[`agents/gga_adapter.py`](agents/gga_adapter.py). The source checkout is expected
at `official_kaggle_gga/` or the path in `GCA_GGA_RUNTIME_PATH`; the checkout,
game assets and browser binaries are local inputs and are not tracked by Git.
The reference notebook is [`docs/gga-starter.ipynb`](docs/gga-starter.ipynb).

Run the V9 standard benchmark with the usual ABTI command:

```bash
.venv/bin/python -m tools.abti.cli benchmark --version V9
```

The local official runner owns browser/game lifecycle, observations, action
execution and official scoring. `gca-only` is the default route. Set
`GCA_GGA_ROUTING=submission` to use the four starter notebook specialists on
their published games and GCA elsewhere. For a temporary historical comparison,
pass `--runtime legacy` to the ABTI command. Historical legacy-runtime scores
remain recorded but are contextual rather than controlled runtime comparisons.
The adapter is protocol-tested; a gameplay benchmark is still required before
claiming local runtime or Kaggle performance validation.

## Project layout

- `agents/`, `harnesses/`, `env/`, `catalog/`, and selected `tools/` contain the vendored
  Game2Player baseline and GCA's small isolation/telemetry changes.
- `games/benchmark/` contains bundled Game2Player and GGA practice game builds.
- `benchmark/v0/evaluation.yaml` records the default benchmark configuration.
- `gca/benchmark.py` runs tasks and aggregates results; `tests/` covers key contracts.
- `docs/gca-architecture.md` and `docs/benchmark-results.md` document
  architecture and benchmark results. Historical planning and experiment notes are
  preserved under `docs/archive/`.

The VLM player receives screenshots, game instructions, controls, and prior action
history. Evaluator state is captured separately for scoring and trajectory analysis.
Never put Codex credentials or private endpoints in source files. Upstream and game
licenses are retained in this repository.
