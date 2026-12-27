# GCA Starter V1.2.1 — Async inference dumps

## Hypothesis

An opt-in `--debug` mode can retain the exact inference request and returned
response for each game without performing JSON serialization or filesystem writes
on the gameplay thread.

## Implementation

- Added `--debug`, disabled by default, and passed it through the official runner's
  agent configuration.
- GameScaling and optional Agent57 score-reader requests queue their raw request
  bodies and JSON responses to a per-game background writer. Codex app-server calls
  queue the system instructions and complete `turn/start` parameters with the
  collected turn and items.
- Each raw prompt and answer is a compact JSON file. At the end of the run the CLI
  zips all game dumps, writes `sysout.md` as the unmodified visible stdout lines,
  and copies both files to `abti/<run-id>--V1.2.1-GCA-Starter/`.
- Default Starter execution is unchanged when `--debug` is absent.

## Validation and limits

Focused tests cover asynchronous queue draining, raw JSON preservation, CLI opt-in,
stdout capture, archive contents, and the ABTI mirror. Gameplay was not run, so
score and timing impact are unvalidated. Debug archives can be large because raw
GameScaling request bodies include embedded screenshot data.
