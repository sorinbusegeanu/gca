# GCA Starter V3.3.94 — Standalone restart-label recognition

## Finding

The V3.3.93 final Blarglike screenshot displayed “MISSION SUCCESS — Press 'R' to restart!” (`frame-000001084.jpg`). For observation `gga-1:blarglike:1180`, PP-OCR returned `restartl`; lifecycle replay returned unknown. The existing one-character matcher now checks the standalone `restart` label.

## Validation

- The exact `restartl` regression failed before the change and passes after.
- Focused StartRestart, version and gameplay-script tests: 316 passed.
- Supplied 60-second Blarglike benchmark completed at `data/experiments/v3394-20261224_114306-gcastarter`: raw 1, normalized 0.0.
- Runtime exercised the fix at ~41s: lifecycle recognized restart and physically dispatched the declared R input. A visibly changed screen followed, but the controller did not record positive active-transition confirmation; one recovery was unconfirmed. Score impact is inconclusive with one run and no matched repetitions.
- Assessment: `data/experiments/v3394-20261224_114306-gcastarter/gameplay_assessment.md`.
