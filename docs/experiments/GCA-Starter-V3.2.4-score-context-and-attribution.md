# GCA Starter V3.2.4 — Score context and attribution corrections

## Hypothesis

Rejecting isolated OCR decreases, excluding score observations outside confirmed active play, and correlating execution by overlap with the score measurement interval will remove false rewards and missed valid attribution without changing the reward formula.

## Changes

- A score decrease is logged as `score_decrease_ignored`; it does not replace the last valid score or its source timestamp. Lifecycle context invalidation remains responsible for resetting a baseline.
- The asynchronous score result queue is drained during start, menu, restart, success, defeat and other non-active states. The OCR worker and lifecycle result path remain available.
- A verified execution is a candidate when it starts no later than the score screenshot and completes after the prior score screenshot. Completion may occur after the new score screenshot.
- Reward amounts, arm credit rules and existing lifecycle reset handling are otherwise unchanged.

## Validation

- `.venv/bin/python -m pytest tests/test_gcastarter.py tests/test_gcastarter_v2_scripts.py tests/test_version_registry.py -q`: **193 passed**.
- Regression coverage includes temporary score OCR decrease and recovery, a recovery screen score being discarded, and an invocation finishing after the screenshot while overlapping the measured interval.
- No gameplay benchmark was run. Gameplay score impact is unvalidated.
