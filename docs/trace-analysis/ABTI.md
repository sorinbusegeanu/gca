# ABTI: Lightweight benchmark analysis

ABTI is the post-benchmark workflow for GCA. It runs the existing GGA benchmark, performs a small deterministic trace and score review, and starts one read-only Codex investigation to explain gameplay behaviour and recommend engineering changes. It never puts evaluator data in gameplay-agent observations.

## Run

From the repository root:

```bash
.venv/bin/python -m tools.abti.cli benchmark --version V8
.venv/bin/python -m tools.abti.cli analyse data/experiments/V8/<run-id> --reference data/experiments/V7-300s/<run-id>
```

The standard benchmark is the four public GGA games, 300 seconds per game, one run, seed 67, headless, GPT-6-Luna/medium, using the runner's profile for the requested version. Set `--run-id` or `--output` to choose the artifact destination. `analyse` reads an existing completed run and does not repeat gameplay. Both commands run the deterministic checks and one Codex investigation; analysis defaults to GPT-6-Luna/medium and a 720-second timeout, independently of the gameplay model settings.

The run writes `benchmark-report.md`, `trace-analysis.md`, and `improvements.md` in both `data/experiments/<version>/<run-id>/abti/` and `abti/<run-id>/`. `analysis.json` beside the run reports stores compact comparisons, per-game summaries, check results, and investigation duration/token usage. Historical report files are archived once under each report directory's `legacy/` subfolder when a report set is regenerated. Benchmark configuration, scores, traces, screenshots and recordings are not changed by analysis.

## Deterministic checks

The 15 checks are `B-01`–`B-04` (configuration, game coverage, scoring and reference compatibility), `T-01`–`T-03` (trace schema, event identity/order and persistence), and `R-01`–`R-08` (capture/decision/action latency, missed boundaries, execution errors/timeouts, inference/parsing, lifecycle reconciliation and input ownership/cleanup). Checks distinguish correctness failures from latency or runtime warnings and return insufficient evidence when the artifacts cannot support a conclusion. Latency thresholds default to 0.5 seconds for screenshot capture and 2 seconds for decision and observation-to-action latency; configuration can override them through the analysis API.

ABTI extracts official per-game scores and aggregate, evaluator score progression for diagnosis only, action counts/durations, model calls/tokens, latency metrics, errors and timeouts. Reference comparison checks protocol compatibility and labels incompatible runs as contextual. It does not estimate missing measurements.

## Codex investigation

A single `CodexSession` runs with the repository as its read-only working root and reads the original traces, screenshots, recordings, prompts/responses, benchmark configuration, deterministic checks, and specified historical references directly. The prompt includes `docs/design/GCA-reference-design-v0.2.md` and `docs/design/functional-mapping.md` as the F1–F9 guide. Codex is instructed to investigate all four games, establish root causes only when supported, distinguish confirmed defects from hypotheses and gameplay weaknesses, and give concrete source locations, changes, regression tests and acceptance criteria. It cannot edit the benchmarked source or artifacts. Investigation failure is recorded while the deterministic and benchmark reports are still generated.

## Extending ABTI

Add a deterministic predicate only when the trace or benchmark artifact makes its result reproducible; test valid, violating and missing evidence. Keep semantic gameplay diagnosis in Codex investigation. Prefer adding essential telemetry to the existing trace writer rather than building a second retrieval/indexing subsystem. Keep evaluator-side score events outside agent observations.
