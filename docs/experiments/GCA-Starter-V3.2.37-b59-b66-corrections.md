# GCA Starter V3.2.37 — B59–B66 corrections

## Scope

This patch corrects postmortem evidence handling, strategic request context validation,
cross-game memory deduplication, and PP-OCR worker resilience. No gameplay benchmark
was run; runtime score impact is unvalidated.

## Changes

- Postmortem prompts include the OCR text records once.
- Failed or incomplete GPT execution-assessment batches are retried once. Each
  execution still lacking a valid assessment receives an `uncertain` fallback with
  its failure reason and `assessment_source` (`gpt` or `fallback`).
- Script invocation and native action IDs, elapsed times, monotonic timestamps and
  statuses are retained separately. Outcome assessments resolve to invocation IDs;
  native dispatch records are typed as native actions.
- Repeated-action findings are rejected only when every cited invocation has an
  accepted `effective` assessment. Unrelated visual or score changes do not erase
  an `ineffective` finding.
- Memory consolidation retains overlapping lessons that introduce new actionable
  details.
- Prepared strategic requests are checked against episode, context generation,
  lifecycle state and recovery ID. A newer screenshot in the same context does not
  discard work already prepared. Context reset emits a terminal response for the
  active request before submission metadata is cleared.
- PP-OCR publication and performance trace exceptions are isolated to the current
  result; the worker continues consuming jobs and can flush and close.

## Validation

- Focused regression suites: 250 passed.
- Full repository suite: 2,303 passed, 14 skipped.
- Gameplay benchmark: not run.
