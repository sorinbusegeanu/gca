# BENCH-01 — DS-01 ten-game baseline

## Purpose

Record the first reproducible generalist-agent benchmark on the ten-game DS-01
browser collection. This establishes a baseline for later harness experiments; it
does not claim that every task was completed or that local Chromium is equivalent to
the official tournament host.

## Run configuration

| Setting | Value |
|---|---|
| Suite | `browser-dataset` |
| Agent | Existing GCA V0 screenshot-only Game2Player VLM player |
| Model / reasoning | GPT-6-Luna / medium |
| Seed | `20261129` |
| Games / tasks | Ten games, first catalog task per game |
| Episode budget | 600 seconds, with early task completion permitted |
| Inference behavior | Realtime; game continues during model inference |
| Minimum action-plan interval | 200 ms |
| Concurrency | 10 workers |
| Browser / recording | Headless Playwright Chromium, 30 FPS WebM |

The browser-dataset benchmark now defaults to realtime inference. This differs from
the legacy V0 suite, which retains its paused-inference default for compatibility.
An earlier attempt used the V0 pause mode for this dataset. It was stopped after the
bug was found, tagged invalid, and excluded from every result below. The fix was
checked with a 30-second Earth Defender smoke: it completed successfully with zero
paused seconds.

## Results

The complete run finished in 619.4 seconds. The aggregate is an equal-game mean of
task-target progress, expressed from 0 to 100. It is not the later
no-action/reference-normalized comparison metric.

- Mean task progress: **47.128 / 100**
- Task completion: **3 / 10 (30%)**
- Model calls: **474**
- Total tokens: **6,580,935** (3,743,488 cached input; 58,567 reasoning tokens)
- Mean observation latency: **0.255 s**
- Mean inference latency: **10.008 s**
- Mean action dispatch latency: **0.044 s**
- Mean observation-to-action latency: **10.476 s**
- Run status: **complete**, with no per-game execution errors

| Category | Game | Score | Task progress | Outcome | Calls | Mean observation-to-action |
|---|---|---:|---:|---|---:|---:|
| Shooter | Earth Defender | 1,760 | 100.0% | Success | 2 | 9.06 s |
| Simulation | You're the OS! | 10,083 | 20.166% | Timeout | 72 | 8.22 s |
| Arcade | Shadowsault | 0 | 0.0% | Timeout | 96 | 6.03 s |
| Racing | Screechy Rally | 0.25 | 25.0% | Timeout | 29 | 19.00 s |
| Platformer | Frantically Generated | 660 | 100.0% | Success | 31 | 10.19 s |
| Strategy | The Register · A Paper Campaign | 2 | 11.111% | Timeout | 32 | 18.75 s |
| RPG | WYRDLOOM | 0 | 0.0% | Timeout | 54 | 10.98 s |
| Adventure | Beauty and the Beast | 3 | 100.0% | Success | 36 | 15.55 s |
| Puzzle | PuzzlePuzzle | 75 | 75.0% | Timeout | 42 | 14.01 s |
| Sports and other | Lonely Paddle | 400 | 40.0% | Timeout | 80 | 7.11 s |

Per-game `normalized_score` in the raw benchmark means task progress divided by its
task target, clamped to 0–100. For the separate no-action/reference normalization,
seven games have a usable baseline (the reference score beats no-action). It remains
unavailable for Earth Defender (no-action 5,980 vs. policy 1,760), Shadowsault (both
0), and WYRDLOOM (both 0).

## Game-specific issues

These are benchmark outcomes and preparation notes, not current environment launch
failures. All ten games passed the offline/headless startup, observation, input,
scoring and reset validation. Every episode in the completed benchmark has
`execution_status=complete` and no execution error.

### Agent performance and scoring observations

- **Shadowsault** and **WYRDLOOM** made no scored progress during their time budgets.
- **Screechy Rally** reached 25% progress and had the highest mean
  observation-to-action latency (19.00 s; p95 29.14 s).
- **The Register** reached 11.111%; its mean observation-to-action latency was
  18.75 s (p95 27.45 s), and validation screenshot capture was the slowest of the
  ten at 1.673 s.
- **PuzzlePuzzle** reached 75% but did not complete the objective. Its no-action
  board begins at 62.5% task progress (five of eight tiles already correct).
- **Lonely Paddle** and **You're the OS!** timed out at 40% and 20.166% progress.
- **Earth Defender** completed the task early, but its 1,760 policy score was below
  the 5,980 no-action score recorded over the full no-action episode. Its normalized
  baseline comparison is therefore undefined.
- **Beauty and the Beast** has some no-action story progression (score 1); the agent
  completed the task with score 3. Earth Defender and Frantically Generated also
  progress without input, so their no-action scores are not zero.

Mean observation-to-action latency across the benchmark was 10.476 seconds. This is
far longer than the 200 ms action-plan interval: the interval limits action-plan
frequency, while realtime gameplay continues through inference. It is a major
control bottleneck for games requiring rapid reactions.

### Preparation issues that were recovered

- **Screechy Rally** and **PuzzlePuzzle:** the upstream Builder exceeded its wall-time
  budget after producing artifacts. Structural recovery checks and standard GCA
  validation passed.
- **Earth Defender** and **You're the OS!:** the upstream isolated shell check could
  not finish; direct GCA runtime validation passed.
- **Shadowsault, WYRDLOOM, and Beauty and the Beast:** Builder rejected task metadata
  with shorthand score-field paths. The score/progress paths were corrected, and
  artifact checks plus standard GCA validation passed.

These overrides and evidence are preserved in
`datasets/browser_games_v1/candidates.json`; they are not claims that Builder's
original review passed unchanged.

## Validation and reproducibility

Ten selected games each passed a 600-second no-action validation episode in offline,
headless Chromium, including screenshot capture, permitted probe input, isolated
scoring and reset verification. Across the selected ten, validation wall time had a
609.2-second median (601.7–616.6 s); screenshot capture had a 170.9 ms median, and
probe input dispatch had a 65.7 ms median. Per-game validation traces and recordings
are in `datasets/browser_games_v1/recordings/`.

Re-run the complete policy benchmark from the repository root:

```bash
.venv/bin/python -m tools.dataset.pipeline reference \
  --games 5899365_earth-defender_58cbe54c,7308302_you-re-the-os_6e4b8ed6,575989_shadowsault_079175b0,16718374_screechy-rally_fde1a6fb,11196000_frantically-generated_a99de0f8,710414_the-register-a-paper-campaign_099e8ef4,2054598_wyrdloom_1e2146e3,15058706_beauty-and-the-beast_e48e924e,15076798_puzzlepuzzle_e4d53e36,13825660_lonely-paddle_d1bdfc3a \
  --model gpt-6-luna --reasoning-effort medium --jobs 10 \
  --seed 20261129 --runs 1 --duration-s 600 \
  --run-id ds01-gpt6-luna-medium-realtime-20261129
```

The runner persists the complete per-game scores, latency/token telemetry and
recording paths in
[`results.json`](../datasets/browser_games_v1/reference_runs/ds01-gpt6-luna-medium-realtime-20261129/results.json)
and [`results.md`](../datasets/browser_games_v1/reference_runs/ds01-gpt6-luna-medium-realtime-20261129/results.md).
The dataset count, no-action baseline and reference-normalized values are in
[`report.json`](../datasets/browser_games_v1/report.json). The invalid interrupted
paused-inference attempt is labeled in its run directory and must not be aggregated.

The full test suite passed (65 tests), `git diff --check` passed, and the V0 benchmark
dry-run still selected the existing 12 tasks with its paused-inference setting.

## Limits

Local execution uses realtime headless Chromium and the host scheduler; it is not the
official competition's deterministic lockstep host. The run requests a 600-second
budget, but task success can end an episode early and timeout finalization can exceed
the budget slightly. Gameplay recordings are retained; missing system `ffprobe` can
limit video metadata probing/trimming. The model and benchmark artifacts are local to
this evaluation and do not establish an offline competition runtime.

See [DS-01](datasets/DS-01.md) for dataset acquisition, provenance, exclusions and
the experiment record, and [the dataset report](../datasets/browser_games_v1/report.md)
for current campaign counts.
