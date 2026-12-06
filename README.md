# GCA — Generalist Gaming Agent

## ABTI evaluation workflow

After V7.1, standard development evaluation uses the official four-game GGA suite
for 300 seconds per game, seed 67, once per game, headless. Run gameplay and ABTI
analysis together with `.venv/bin/python -m tools.abti.cli benchmark --version Vx.y`.
Analyse an existing run without repeating gameplay with
`.venv/bin/python -m tools.abti.cli analyse data/experiments/Vx.y/<run-id>`. ABTI
reports 15 deterministic checks, then runs one read-only GPT-6-Luna investigation and
writes benchmark, trace-analysis and improvement reports beside the run and under
`abti/<run-id>/`. See
[`docs/trace-analysis/ABTI.md`](docs/trace-analysis/ABTI.md).

GCA is an independent project using the Game2Player VLM Player, Codex CLI backend,
browser runtime, and evaluator as its V0 baseline. V0 benchmarks Memory Match and Simon
Sequence; V1 adds the four public GGA practice games.

## Architecture progression

Development follows an incremental, experiment-driven roadmap. Each stage builds on
measured results from the previous baseline.

| Version | Scope | Status |
|---|---|---|
| V0 | Game2Player baseline using Codex and GPT-6-Luna | Complete; reproducible results are documented in [`docs/experiments/V0.md`](docs/experiments/V0.md). |
| V1 | Official GGA practice integration and evaluation baseline | Implemented and measured; supplemental Cavebots scoring backfill gives 4/4 score coverage. See [`docs/experiments/V1.md`](docs/experiments/V1.md). |
| V1.1 | Architecture alignment, standard benchmark protocol, and Cavebots rendering/scoring repair | Cavebots repair validated and complete four-game baseline recorded. See [`docs/experiments/V1.1.md`](docs/experiments/V1.1.md). |
| V2 | Autonomous CPU adaptive explorer (F1, F2, F4, F6–F9) | Implemented and benchmarked on GGA practice plus DS-01 smoke; results in [`docs/experiments/V2.md`](docs/experiments/V2.md). |
| V3 | Model-independent asynchronous VLM + CPU hybrid controller (F5, F7) | Implemented; V3-A four-game baseline complete; V3-B/C SGLang profiles configured but local inference not yet validated |
| V4 | Compact action language and macros (F6, F7) | Implemented and measured; standard result in `docs/benchmark-results.md`; live GPT emitted no macros in the standard run |
| V4.1 | Macro-first contract and discrete-control correction | Implemented and standard benchmark complete at 0.165781; details in [`docs/experiments/V4.1.md`](docs/experiments/V4.1.md) |
| V5 | Temporal visual memory, action effects and persistent strategy | Implemented; 96.76% structured response validity; standard 4×600 s aggregate 0.094033 in [`docs/experiments/V5.md`](docs/experiments/V5.md). |
| V5.1 | Correctness, execution reliability and regression fixes | Implemented; 132 tests pass; corrected 4×600 s baseline complete at 0.127105 with 4/4 scoring coverage. See [`docs/experiments/V5.1.md`](docs/experiments/V5.1.md). |
| V6 | Runtime-generated closed-loop controllers (F4–F8) | Implemented and benchmarked at 0.130329; see [`docs/experiments/V6.md`](docs/experiments/V6.md). |
| V6.1 | Closed-loop correctness and runtime reliability | Ownership, lifecycle, validation, freshness and telemetry fixes implemented; 159-test suite passes. Benchmark artifacts are preserved; see [`docs/experiments/V6.1.md`](docs/experiments/V6.1.md). |
| V6.3 | Local Game2Player-4B compatibility | Native Qwen adapter and local benchmark work documented in [`docs/experiments/V6.3.md`](docs/experiments/V6.3.md); standard run requires a clean rerun after prompt-context corrections. |
| V6.4 | Local response protocols and controller arbitration | Native and compact structured smokes validated; all unit/regression tests pass. Compact macro generation remains unreliable and no standard benchmark was run. See [`docs/experiments/V6.4.md`](docs/experiments/V6.4.md). |
| V7 | Strategic coaching and event-driven reflection (F5, F8, F9) | Implemented and measured; Game2Player-4B 0.089392, GPT-6-Luna medium 0.113557; both below prior GPT baselines; see `docs/experiments/V7.md` |
| V7.1 | Typed macro contract and deterministic compilation (F6, F7) | Implemented and regression validated; GPT macro smoke passed 2/2; local 4B did not propose a macro; standard benchmark was stopped at owner request. See [`docs/experiments/V7.1.md`](docs/experiments/V7.1.md) |
| V8.0 | Structured objective understanding (F1) | Benchmarked; corrected four-game aggregate 0.124728. See [`docs/experiments/V8.0.md`](docs/experiments/V8.0.md). |
| V8.1 | Visual lifecycle management and action rejection feedback (F2, F4, F7–F9) | Two four-game benchmarks completed: 0.055141 and 0.086359. Remaining issues are tracked in [`docs/abti-issues.md`](docs/abti-issues.md). See [`docs/experiments/V8.1.md`](docs/experiments/V8.1.md). |
| V8.2 | Objective-aligned reward extraction (F8, F9) | Implemented and unit-tested; gameplay validation remains pending. Historical profile retained. See [`docs/experiments/V8.2.md`](docs/experiments/V8.2.md). |
| V8.3 | Contextual learning and active mechanics discovery (F4, F8, F9) | Implemented and unit-tested; gameplay validation remains pending. Historical profile retained. See [`docs/experiments/V8.3.md`](docs/experiments/V8.3.md). |
| V8.4 | Sustained execution and reactive visual control (F2, F6, F7) | Implemented and unit-tested; gameplay validation remains pending. See [`docs/experiments/V8.4.md`](docs/experiments/V8.4.md). |
| V8.5 | Adaptive strategy and controller selection (F5, F6, F8, F9) | Implemented and unit-tested; gameplay validation remains pending. See [`docs/experiments/V8.5.md`](docs/experiments/V8.5.md). |
| V8.6 | Real-time event-driven visual processing (F2, F3, F7) | Implemented with bounded frame processing and dual representations; runtime performance awaits benchmark validation. See [`docs/experiments/V8.6.md`](docs/experiments/V8.6.md). |
| V8.6.1 | Correct event-driven visual processing | Frame-consistent RAM observations, asynchronous archival, screencast fallback processing and independent visual workers; full unit suite passed. |
| V8.6.2 | Event-driven runtime corrections | Correct asynchronous archive fallback, source-frame evidence gating, fresh entity snapshots and reusable worker lifecycle. |
| V8.7 | Fast tactical VLM and dual-model arbitration | Implemented with deterministic mocked-backend tests; local Qwen/SGLang compatibility and gameplay effect await live validation. See [`docs/experiments/V8.7.md`](docs/experiments/V8.7.md). |
| V8.8 | Lightweight benchmark instrumentation and evidence retention | Lean and diagnostic profiles implemented and unit-tested; storage/overhead targets await benchmark measurement. See [`docs/experiments/V8.8.md`](docs/experiments/V8.8.md). |
| V8.8.1 | Runtime reliability and instrumentation corrections | Tactical fallback, RAM-backed inference, selective evidence and compact tracing corrections; full runtime targets await benchmark validation. See [`docs/experiments/V8.8.1.md`](docs/experiments/V8.8.1.md). |
| V8.8.2 | Tactical and lean-runtime corrections | Objective-aware tactical prompts, RAM frame leases, confirmed tactical dispatch attribution, bounded inference lifecycle and prioritized evidence retention. See [`docs/experiments/V8.8.2.md`](docs/experiments/V8.8.2.md). |
| V8.8.3 | Gameplay capability corrections and ABTI reliability | Fair objective/reward discovery, source-bound lifecycle OCR, rejection attribution deduplication, ABTI correctness and verified local Qwen/SGLang multimodal smoke. See [`docs/experiments/V8.8.3.md`](docs/experiments/V8.8.3.md). |
| V8.8.4 | Runtime and benchmark correctness | Source-frame rejection attribution, fair discovery retries, model identity readiness, lifecycle evidence arbitration, per-repetition score correctness and ABTI evidence handling. The current Git mirror is Markdown-only. See [`docs/experiments/V8.8.4.md`](docs/experiments/V8.8.4.md). |
| V8.8.5 | Lifecycle correctness and ABTI evidence reliability | Capture-time lifecycle verification, unified evidence arbitration, streaming gzip/multipart readers and credential-value scanning. The Git-tracked ABTI mirror contains Markdown reports only. See [`docs/experiments/V8.8.5.md`](docs/experiments/V8.8.5.md). |
| V8.8.6 | Objective-first CPU learning and causal action effects | Independent objective/novelty/control evidence, finite shared UCB and rejection filtering, repeated entity-effect relationships. See [`docs/experiments/V8.8.6.md`](docs/experiments/V8.8.6.md). |
| V8.8.7 | Strategic objective initialization, fair request scheduling and persistent guidance | Provisional objectives, early objective understanding, indicator-health-aware retries, diagnostic/gameplay state separation, and strategic startup/effectiveness ABTI checks. See [`docs/experiments/V8.8.7.md`](docs/experiments/V8.8.7.md). |
| V9 | Official Kaggle GGA runtime and shared agent adapter (F1–F9 execution foundation) | Implemented and protocol-tested; gameplay validation pending |
| V10 | Spatial understanding and world modelling (F2, F3) | Planned |
| V11 | Persistent skills and cross-game reuse (F4, F6, F9) | Planned |
| V12 | Performance and policy optimization (F5, F8, F9) | Planned |

The V1.1 F1–F9 implementation map and design decisions are in
[`docs/design/functional-mapping.md`](docs/design/functional-mapping.md) and
[`docs/design/architecture-decisions.md`](docs/design/architecture-decisions.md).
The authoritative milestone scopes, dependencies and acceptance criteria are in
[`docs/roadmap.md`](docs/roadmap.md).
Local VLM benchmarking and browser-game dataset acquisition remain independent
workstreams; model training is outside the current roadmap.

The independent browser-game dataset workstream is tracked separately from the agent
roadmap. It uses Game2Player Scout/Builder and is documented in
[`docs/datasets/README.md`](docs/datasets/README.md). DS-01 targets one validated
game per genre; the 200-game quotas and commands are in
[`datasets/browser_games_v1/README.md`](datasets/browser_games_v1/README.md).
The DS-01 pilot has ten validated games and a completed realtime GPT-6-Luna/medium
baseline (47.128/100 mean task progress, 3/10 completed); see
[`docs/datasets/DS-01.md`](docs/datasets/DS-01.md) for per-game scores and latency.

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
submission runtime. The original V1 run left Cavebots unscored; a supplemental V1-config
rerun backfilled its score. V1.1 preserves the official bundle and adds a separate
evaluator-instrumented Go/WASM runtime; the local reader now measures the official
battle clock. See the Cavebots build notes and benchmark results in
[`docs/experiments/V1.1.md`](docs/experiments/V1.1.md).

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
[`docs/experiments/V2.md`](docs/experiments/V2.md).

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
installed automatically. See [`docs/experiments/V3.md`](docs/experiments/V3.md).
The completed V3-A result is recorded in [`docs/benchmark-results.md`](docs/benchmark-results.md),
with per-game metrics, traces and limitations in [`docs/experiments/V3.md`](docs/experiments/V3.md).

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

See [`docs/experiments/V4.md`](docs/experiments/V4.md) for the standard result, observed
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
distinguished in [`docs/experiments/V5.1.md`](docs/experiments/V5.1.md).

V6 adds a persistent, network-disabled Docker worker for model-generated visual
controllers. The controller receives current and recent screenshots, public instructions,
and actual execution outcomes; it returns validated keyboard/mouse proposals through the
same `ActionExecutor` used by the CPU explorer and macros. Run a V6 experiment with
`.venv/bin/python -m gca.benchmark --suite gga-practice --agent hybrid --hybrid-config V6`.
The default profile is GPT-6-Luna/medium. See [`docs/experiments/V6.md`](docs/experiments/V6.md)
for sandbox limits, reproducible commands, validation evidence and benchmark status.

For local Game2Player-4B compatibility checks, use `--hybrid-config V6.4-4B-Native`
for upstream Qwen computer-use output, or `V6.4-4B-Structured` for the compact
candidate-guidance JSON schema. The profile chooses response mode, thinking and output
budget; explicit `--hybrid-response-mode`, `--model-thinking` and `--model-max-tokens`
flags override those defaults. See [`docs/experiments/V6.4.md`](docs/experiments/V6.4.md).

All new V0 automated-session and GGA benchmark episodes also include `trace.jsonl`,
model request/response records, screenshot references, `trace-report.md` and
`timeline.html`. Open the HTML file locally to inspect events, screenshots, prompts,
responses, ownership and score samples. To regenerate reports and a run-level timeline
from existing artifacts:

```bash
.venv/bin/python -m tools.trace.render data/experiments/V1/<run-id>
```

The renderer marks legacy reconstructions where original trace fields were not recorded.
See [`docs/experiments/V6.5.md`](docs/experiments/V6.5.md) for trace semantics and
measured CPU-smoke overhead.

V6.6 adds a local live dashboard and historical replay on top of the same trace schema.
It runs separately from gameplay, tails `trace.jsonl`, and exposes full prompts,
responses and generated source only when an event is selected. Start it with:

```bash
.venv/bin/python -m tools.trace.dashboard --root data/experiments --host 127.0.0.1 --port 8765
```

Open `http://127.0.0.1:8765/`. The dashboard discovers new/completed runs, streams
events with SSE recovery, and supports screenshot navigation, event filters and replay.
See [`docs/experiments/V6.6.md`](docs/experiments/V6.6.md) for limitations and validation.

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
`--strategic-context-token-budget`. See [`docs/experiments/V7.md`](docs/experiments/V7.md)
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
[`docs/experiments/V8.7.md`](docs/experiments/V8.7.md), the V8.6.2 foundation
[`docs/experiments/V8.6.2.md`](docs/experiments/V8.6.2.md),
and [`docs/experiments/V8.8.3.md`](docs/experiments/V8.8.3.md),
[`docs/experiments/V8.8.4.md`](docs/experiments/V8.8.4.md),
[`docs/experiments/V8.8.5.md`](docs/experiments/V8.8.5.md),
[`docs/experiments/V8.8.7.md`](docs/experiments/V8.8.7.md),
[`docs/experiments/V8.8.8.md`](docs/experiments/V8.8.8.md),
[`docs/experiments/V8.8.9.md`](docs/experiments/V8.8.9.md),
[`docs/experiments/V8.6.md`](docs/experiments/V8.6.md), the historical
[`docs/experiments/V8.5.md`](docs/experiments/V8.5.md),
[`docs/experiments/V8.3.md`](docs/experiments/V8.3.md),
[`docs/experiments/V8.2.md`](docs/experiments/V8.2.md), and the linked V8.2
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
- `docs/architecture.md`, `docs/roadmap.md`, and `docs/experiments/` document
  responsibilities, planned work, and measured baseline results.

The VLM player receives screenshots, game instructions, controls, and prior action
history. Evaluator state is captured separately for scoring and trajectory analysis.
Never put Codex credentials or private endpoints in source files. Upstream and game
licenses are retained in this repository.
