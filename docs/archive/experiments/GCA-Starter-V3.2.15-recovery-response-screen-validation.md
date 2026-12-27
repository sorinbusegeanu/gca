# GCA Starter V3.2.15 — Recovery response screen validation

## Change

Fixes B30 by retaining the source screenshot path and observation ID with each strategic recovery recommendation. StartRestart compares the source screenshot with the current recovery screenshot using its existing global and local visual similarity checks before the recommendation can enter grounded candidate selection. A delayed response is therefore rejected after a screen change even when lifecycle state and recovery opportunity ID are unchanged. Existing recovery scheduling remains able to request assistance for the current screen.

Recovery ownership, gameplay behavior and reward calculation are unchanged.

## Validation

The focused delayed-response regression passes. Running `tests/test_gcastarter_start_restart.py` with `tests/test_gcastarter_gameplay_scripts.py` produced 198 passes and two failures in unrelated existing tests: one expects an unsupported `include_debug_execution_assessments` schema option, and one references the absent `_record_v2_execution_assessments` helper. No gameplay benchmark was run; gameplay impact is unvalidated.
