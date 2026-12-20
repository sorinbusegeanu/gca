# GCA Starter V2.1.3 — Execution verification and script progression

## Corrections

- GGA action outcomes now retain action-start timing, calculate scheduled action termination from the canonical duration, and preserve observation-arrival timing separately. A click ending at frame 11 remains a 50 ms action even when the next screenshot arrives at frame 14.
- The shared verifier ignores observation-arrival timestamps as termination evidence, uses explicitly identified action termination times/frames or confirmed press/release intervals, and applies one-frame tolerance to requested duration.
- Requested keyboard, mouse-button and pointer states must match physical evidence. Idle completion checks held inputs and rejects unexpected presses/movement. A terminal response without usable timing evidence is `unverified`.
- `ScriptExecutionRecord` identifies a still-running native execution. V2 waits with no new action until that execution is terminal; `GGAAgentAdapter` continues it with `skip`. A completed final step advances immediately when the shared verifier accepts its frame-quantized duration.
- CPU reward attribution, strategic history, post-mortem and consolidation continue to call the shared verification functions.

## Regression coverage

Added tests for a 50 ms click observed 200 ms later, idle unexpected keypress, a 1 ms hold against a 100 ms request, missing timing evidence, a 120 ms step accepted at 100 ms with a 50 ms frame quantum, and pending native continuation without duplicate dispatch.

## Validation

- Focused adapter, verifier, V2 policy, Starter, post-mortem and consolidation suites: **276 passed**.
- Full repository suite: **2,005 passed, 14 skipped, 2 failed**. The two failures are the missing retained V10.2.109 trace fixture and stale dependency-lock expectation; neither concerns this change.
- No gameplay benchmark was run; score impact is unvalidated.
