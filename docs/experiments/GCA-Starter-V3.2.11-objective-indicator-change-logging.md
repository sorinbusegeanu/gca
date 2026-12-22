# GCA Starter V3.2.11 — Objective indicator change logging

## Hypothesis

Source-correlated logging of valid resource changes will show whether PP-OCR can identify resource indicators, whether their numeric values increased or decreased, and which verified scripts overlapped the measurement interval. This evidence supports later outcome assessment without changing gameplay decisions.

## Changes

- The PP-OCR worker passes the existing `GetHealth` result and source screenshot evidence to the gameplay policy.
- Per-indicator numeric baselines are episode-local. Missing or invalid readings leave the previous valid value intact; lifecycle context invalidation clears baselines and queued readings.
- Change events report indicator name, previous/current value and maximum, deltas, numeric direction, both observation IDs and timestamps, and verified script/execution intervals overlapping the readings.
- Postmortem output reports which indicators changed, numeric increases/decreases, and the count with execution overlap. Direction is not interpreted as gameplay benefit.
- Score reward calculation, CPU script selection and strategic LLM behavior are unchanged.

## Validation

- Focused PP-OCR worker, indicator tracking, capability-health, postmortem and version registry tests: **204 passed**.
- No gameplay benchmark was run; gameplay impact is unvalidated.
