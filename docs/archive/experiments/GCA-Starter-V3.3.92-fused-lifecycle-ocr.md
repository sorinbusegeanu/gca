# GCA Starter V3.3.92 — Fused lifecycle OCR

## Hypothesis

Accepting a single OCR character error in a fused lifecycle phrase will let StartRestart recognize completion banners that PP-OCR emits without spaces and with one neighboring glyph attached.

## Evidence and correction

The V3.3.90 Blarglike frame `frame-000000960.jpg` visibly contains `MISSION SUCCESS — Press 'R' to restart!`. Runtime arbitration remained active and recorded no recovery opportunity. Replaying the exact frame through production PP-OCR showed a primary pass with a punctuation-only `==` region and a contrast retry returning `MISSIONSUCCESSF`. The lifecycle regex rejected the trailing `F`; the phrase matcher saw one fused token and could not match its two-word target.

`_fuzzy_phrase()` now also checks compact character windows for long known lifecycle phrases, with a maximum one-character edit. The regression covers the fused/trailing-character phrase and a nearby unrelated phrase. Ordinary OCR and contrast recognition remain unchanged.

## Validation

- Focused lifecycle and PP-OCR tests: passed as part of the 138-test focused suite (`test_gcastarter_start_restart.py`, `test_gcastarter_ppocr_service.py`, `test_version_registry.py`).
- Production PP-OCR replay on the retained terminal screenshot: `restart`, with fused text retained.
- Supplied 60-second Blarglike benchmark completed at `data/experiments/v3392-20261224_112746-gcastarter`: raw score 2, normalized 0.0011098779. The single V3.3.90 baseline run scored raw 1 / normalized 0.0. This is one observation per version, so score significance cannot be established.
- The candidate did not reach a lifecycle screen. The score difference cannot be attributed to the lifecycle OCR correction.
- Candidate qualitative assessment: `data/experiments/v3392-20261224_112746-gcastarter/gameplay_assessment.md`.
- Gameplay score impact of this lifecycle correction remains unvalidated.
