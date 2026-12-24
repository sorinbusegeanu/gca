# GCA Starter V3.3.100 — Adjacent score crops

## Finding and change

V3.3.99 still produced partial targeted OCR because the model's adjacent `Floor` and `Score` boxes cut across a single HUD row. A retained trace produced `score:1 | Hig` from one crop and `SCOTE:O` from the other. V3.3.100 groups horizontally adjacent, vertically aligned score-kind boxes and recognizes their union, allowing PP-OCR to see the full score/high-score context.

## Verification

- Added a `_regions_and_text()` plus `extract_capabilities()` regression where separate crops read only `High Score: 2`, while their union reads `Score: 0 | High Score: 2`; the expected current score is 0 and high score is 2.
- `.venv/bin/pytest -q tests/test_gcastarter_ppocr_service.py tests/test_version_registry.py` — 58 passed.
- Exact matched 60-second Blarglike command completed. Raw score 2, normalized score 0.0011098779, 81 actions. Model response P50 4.608460 s, P95 5.990607 s.
- The trace contains combined HUD recognition such as `Floor: :2 | score:2`, and the postmortem records peak/final gameplay score 2. The run ties prior best single-run scores; it does not establish a score improvement.

Qualitative assessment: `data/experiments/v33100-20261224_124245-gcastarter/gameplay_assessment.md`.
