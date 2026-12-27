# GCA Starter V3.3.97 — Recheck late PP-OCR lifecycle results

## Finding

In the V3.3.96 Blarglike run, PP-OCR classified the 57.8-second screenshot as a restart screen from `MISSIONSUCCESS`. That result was published at monotonic 851357.778, after the 59.2-second decision had timed out at 851357.524. The 59.2-second current-state record remained active, so no recovery input was selected before episode expiry. The source and current screenshots match under the existing OCR-cache test (global similarity 1.0, no local change).

## Correction

The main loop now records a revision for each valid PP-OCR lifecycle publication. When a recovery result arrives after the first lifecycle check but while the current decision is collecting OCR evidence, it reassesses lifecycle on the main loop before applying score/indicator rewards or selecting gameplay input. Pending native execution still has priority. Measurements from a newly detected lifecycle transition are discarded before reward attribution.

## Validation

- A focused production decision-path regression first failed because lifecycle was checked only once, then passed after the correction. It verifies a delayed PP-OCR restart result is acted on in the same turn and terminal score evidence is not rewarded.
- Relevant tests: `.venv/bin/python -m pytest -q tests/test_gcastarter_gameplay_scripts.py tests/test_gcastarter_ppocr_service.py tests/test_gcastarter_start_restart.py tests/test_gcastarter_episode_memory.py tests/test_version_registry.py` — 368 passed.
- Matched benchmark: Blarglike raw 2 / normalized 0.0011098779; 61 actions; strategic response P50/P95 3.986987 / 5.336773 seconds. Artifact: `data/experiments/v3397-20261224_122034-gcastarter`.
- The run did not contain a late PP-OCR lifecycle result or a recovery event, so this correction was not exercised. It ties the best observed one-run score, but does not establish a gameplay improvement.

## Gameplay assessment

See `data/experiments/v3397-20261224_122034-gcastarter/gameplay_assessment.md` for the eight-area qualitative review. It records limited objective progress, a late-game score-reading defect now addressed in V3.3.98, and the absence of lifecycle evidence needed to exercise V3.3.97.
