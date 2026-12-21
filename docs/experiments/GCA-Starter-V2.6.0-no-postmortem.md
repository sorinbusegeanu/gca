# GCA Starter V2.6.0 — No post-game analysis mode

## Change

Adds the opt-in `--no-postmortem` CLI flag. Gameplay and the evaluator complete normally. The benchmark runner then skips the post-game postmortem call, which also skips script consolidation and its model analysis. It still writes evaluation results and the CLI prints per-game scores, aggregate normalized score, and model-response-time P50/P95. CPU-only runs report response-time values as unavailable when no model calls occurred.

Without the flag, the existing post-game analysis path is unchanged.

## Validation

Targeted CLI, benchmark-boundary, skip-analysis and version-registry regression tests pass. No gameplay evaluation or benchmark was run; score impact is unvalidated.
