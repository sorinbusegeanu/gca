# GCA Starter V3.4.12 — gameplay evidence after lifecycle handoff

## Hypothesis

Asteroid Capitalist CPU gameplay continues after a completed start action yields input, but score, indicator and gameplay-text OCR are withheld while lifecycle remains unconfirmed. Allowing only source observations at or after that completed handoff should restore gameplay feedback without treating the lifecycle as active or admitting menu readings.

## Evidence

V3.4.11 run 8 (`data/experiments/v3411-20261225_205439-gcastarter/`) scored raw 200 / normalized 0.034722. Its 300 score reward events all report `missing_reading`. At observation `gga-1:asteroid_capitalist:1000`, about 50 seconds, the screenshot visibly shows `$180`, while targeted PP-OCR reports `5180`. The shared lifecycle evidence gate rejected score, indicator and text because lifecycle stayed `start` even though gameplay input had yielded. Full integrated assessment: `data/experiments/v3411-20261225_205439-gcastarter/gameplay_assessment.md`.

## Change

V3.4.12 records an evidence eligibility timestamp only after a physically completed lifecycle script is followed by a yielded-input `start` or `restart` result. The shared evidence buffer releases source-timestamped records at or after that boundary, keeps future timestamps deferred and excludes earlier records, including late OCR completions. A newly dispatched lifecycle recovery action closes the gate. Lifecycle state and `_gameplay_confirmed` remain unchanged.

## Validation

Focused regressions cover score, indicator and text evidence, a delayed pre-boundary completion, post-boundary source evidence, recovery gate closure and initial score baseline behavior. The focused trio passed 383 tests; the full repository suite passed 2550 tests with 14 skipped because retained external screenshots/client resources were unavailable.

Two matched 120-second V6 Qwen4 runs followed this correction: run 9 scored raw 220 / normalized 0.038194 and run 10 scored raw 120 / normalized 0.020833. The source-evidence gate was exercised in both. The final deterministic comparison pools both candidates: mean normalized score 0.0295139 (SD 0.0122762), versus six V3.4.11 runs at 0.0251736 (SD 0.00683508), difference +0.00434028, one-sided deterioration p=0.647257, decision retain. Against V3.4.10's single 0.0520833 run, the comparison remains inconclusive. Retain V3.4.12 provisionally for its tested functional correction; do not claim a score improvement. The `$210` / `5210` and `$30` / `530` screenshot/OCR mismatches remain unresolved; no value normalization heuristic is introduced.
