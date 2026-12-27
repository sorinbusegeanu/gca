# GCA Starter V2.4.6 — Start_Restart state retention

## Corrections

- Asynchronous OCR results are validated against the screenshot submitted with that OCR task. The original screenshot is retained as the cache source, and cached recognition is reused only after the existing visual similarity check. The same stale-source check applies during recovery; the existing initial-observation exception is preserved.
- Terminal execution feedback matched to the current recovery attempt remains deferred across OCR-pending and other early-return paths. It is cleared after the corresponding recovery processing or successful transition.
- The original recognized lifecycle screenshot remains the recovery comparison reference across retries and inconclusive active-transition observations.

The recognition heuristics, similarity thresholds, recovery controls and gameplay behavior are unchanged. Start_Restart remains an independent CPU feature.

## Validation

Focused regression coverage verifies OCR source provenance and stale-result rejection during recovery, terminal feedback retention while OCR is pending, and reference preservation across a retry and inconclusive active transition. The dedicated Start_Restart and evaluation unit suites are run for this correction. No gameplay evaluation or benchmark is run.
