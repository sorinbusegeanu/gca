# GCA Starter V3.3.98 — Reject adjacent labeled values in targeted score OCR

## Finding

The V3.3.97 Blarglike trace shows the screenshot header `Floor: 1 | Score: 2`. The strategic score indicator crop covered `[400, 0, 560, 40]`; PP-OCR returned `I Floor:1| sco` at confidence 0.738. `extract_capabilities()` saw that the complete word `Score` was absent, took the first number in the crop, and returned score `1`. Replaying the retained OCR regions reproduced this result while the screenshot visibly showed score `2`.

## Correction

An unlabeled numeric score fallback now accepts only numeric text (plus whitespace and numeric punctuation). A targeted score crop containing adjacent labels or partial text is marked uncertain instead of attributing another field's number to score. Fully labeled score readings and numeric-only target crops retain their existing paths.

## Validation

- Added `test_targeted_score_does_not_promote_adjacent_labeled_value_from_partial_text`; it failed before the correction (`value='1'`) and passes after.
- Existing retained Blarglike targeted-score recovery and ambiguous numeric score tests pass.
- Relevant tests: `.venv/bin/python -m pytest -q tests/test_gcastarter_ppocr_service.py tests/test_gcastarter_gameplay_scripts.py tests/test_version_registry.py` — 280 passed.
- Matched V3.3.98 benchmark: Blarglike raw 1 / normalized 0.0; 61 actions; strategic response P50/P95 4.626488 / 5.540505 seconds. Artifact: `data/experiments/v3398-20261224_122727-gcastarter`.
- The guard was exercised by many partial score crops and prevented parsing an unrelated digit; the available run still did not show a gameplay score improvement. Its score was below the best one-run score, but score impact is inconclusive from one sample.
- Expected benefit: avoid false score baselines and false attribution from neighboring counters. Gameplay score improvement remains unvalidated.

## Gameplay assessment

See `data/experiments/v3398-20261224_122727-gcastarter/gameplay_assessment.md`.
