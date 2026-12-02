# dataset_v1 gameplay capture

`tools.prompt_eval.dataset_capture` records the fixed V8.1 dataset protocol using the GGA benchmark runner. Importing the module and running `plan` or `validate` never launches gameplay. Only the explicit `capture` command starts episodes.

## Protocol

- Four official games: Asteroid Capitalist, Blarglike, Cavebots and Off Line.
- V8.1 hybrid harness, GPT-6-Luna, medium reasoning.
- One fresh, headless 300-second episode per game, seed 67.
- 200 ms decision cadence.
- Gameplay artifacts are stored beneath `data/prompt-eval/dataset_v1/runs/<run-id>/benchmark/`; each episode is in the runner's `episodes/` directory.
- Evaluator state remains in the benchmark runner's evaluator artifacts and is not copied into model prompts.

## Commands

Preview the exact runner command without launching it:

```bash
.venv/bin/python -m tools.prompt_eval.dataset_capture plan [--run-id ID]
```

Start a new capture explicitly:

```bash
.venv/bin/python -m tools.prompt_eval.dataset_capture capture [--run-id ID]
```

Validate a saved capture without rerunning gameplay:

```bash
.venv/bin/python -m tools.prompt_eval.dataset_capture validate data/prompt-eval/dataset_v1/runs/<run-id>/benchmark
```

The run ID defaults to local time in `YYYYMMDD_HHMM` format. The dataset root can be redirected with `--dataset-root`. Capture refuses to reuse a non-empty run directory and does not pass `--benchmark-version`, so it does not append to the standard benchmark results table.

## Persisted evidence

The runner stores ordered observations and screenshots, action and execution logs, evaluator-side scores, trace events, and model response records. During dataset capture, assembled model prompts, context entries, response contracts and screenshot references are journaled before inference, so cancelled requests still have their inputs recorded. Request and response IDs are reconciled by the validator.

After successful validation, the collector writes `manifest.json` with the resolved recording configuration, source revision, runner configuration and per-game artifact counts. `games.json` preserves the public game descriptions and controls. Validation checks protocol configuration, four-game coverage, completed episode duration, chronological observations, screenshot paths and PNG headers, prompt presence, and request/response lifecycle consistency. Invalid or incomplete artifacts remain on disk for diagnosis; validation does not modify gameplay results.

This document describes the capture workflow. It does not assert that any particular run completed validation; use the run's manifest or the `validate` command for its actual status.
