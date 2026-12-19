# GCA Starter V2.0.2 post-mortem analysis

**Date:** 2026-12-19  
**Change type:** Evaluation reporting only  
**Gameplay benchmark:** Not run

## Purpose

Each completed GGA benchmark evaluation, including the GCA Starter fast-evaluation
path, now receives a post-mortem at
`<run>/postmortem/postmortem.md`, with structured evidence in
`<run>/postmortem/postmortem.json`. Reports are written per evaluated episode,
then combined into a run-level checklist.

## Analysis method

Trace metrics are deterministic. The analyzer deduplicates strategic model
requests, calculates successful response latency mean/P95/maximum, counts failed,
timed-out, invalid and unanswered calls, and records script validation/execution
failures and confirmed requested-versus-executed input discrepancies. It also
finds trace-backed input gaps and repeated-action runs as candidates for visual
review; those intervals count as active-play problems only when screenshot review
supports that interpretation.

GPT-6-Luna medium reviews up to 24 evenly sampled retained screenshots per
episode, paired with timestamped actions since the previous screenshot. Its strict
response schema classifies each screenshot as a start screen, menu, active
gameplay, death/restart or unknown, then reports concrete intervals with start,
end, duration, supporting screenshot IDs, executed action IDs and cause confidence.
Every problem must cite a supplied screenshot. Visual durations are approximate;
causes are marked confirmed only when the supplied evidence establishes them.

The post-mortem runs after gameplay and is kept outside gameplay inference
accounting. If screenshot review fails or no screenshots were retained, the run
still saves deterministic trace metrics and clearly marks visual analysis as
unavailable. Post-mortem errors do not alter benchmark execution status or score.

## Validation

- Seven targeted post-mortem tests cover deterministic metrics, input gaps, repeated
  actions, screenshot/action grounding, strict response validation and report
  generation using a mocked Codex client.
- Runner tests verify the post-mortem status and report path are appended to the
  evaluation output.
- The previous V2.0.0 fast-evaluation traces were used to verify the analyzer can
  select up to 24 screenshots per game and recover the three strategic response
  latencies in each episode. GPT-6-Luna medium visual post-mortems were then run
  for both retained episodes; the report is at
  `data/experiments/GCA-Starter/V2.0.0/gcastarter-20261219_165808/postmortem/postmortem.md`.
  This was analysis of the retained run, not a new gameplay evaluation.
- The full game benchmark was not run because this change affects evaluation
  analysis only.
