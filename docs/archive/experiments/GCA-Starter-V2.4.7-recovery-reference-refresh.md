# GCA Starter V2.4.7 — Recovery reference refresh

## Defect

A new lifecycle opportunity can be recognized while a native action is still pending. Start_Restart changed its state to `start` or `restart` and returned before candidate initialization. On the next observation, the state already matched, so initialization did not detect a context transition and retained `_recovery_from` from the previous opportunity.

## Correction

When active gameplay transitions to a recognized start or restart state, Start_Restart now captures the current screenshot and elapsed time immediately. The pending-execution gate and later candidate initialization remain unchanged. The current opportunity therefore has its own reference even if action selection must wait.

## Validation

A regression completes an initial start, recognizes a later restart while native execution is pending, and verifies the recovery reference is refreshed before the early return and remains current afterward. Focused Start_Restart, evaluator and version-registry unit tests pass. No gameplay evaluation or benchmark was run.
