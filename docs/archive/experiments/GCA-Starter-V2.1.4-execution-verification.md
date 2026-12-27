# GCA Starter V2.1.4 — Execution verification corrections

## Corrections

- Direct accepted actions now attach the runtime-confirmed start frame without assuming a native sequence is active. A direct action replaced or dropped by GGA is recorded as interrupted rather than completed.
- The V2 pending native-execution branch initializes action metadata and retains the current script step while returning no new action. The adapter continues the native execution without duplicate input dispatch.
- Shared script verification measures confirmed input intervals from physical dispatch edges and terminal held-input evidence. A short press inside a longer native action is partial; missing release/held-state evidence is unverified.
- Verification now requires timing evidence for every completed native chunk. A timed chunk cannot mask an untimed chunk in the same step.
- Mouse coordinates are no longer carried forward from unrelated dispatches. Idle verification requires keyboard and mouse-button state evidence; pointer position alone does not prove idle.
- Lifecycle detection remains available when restart controls are declared even if public instructions contain no start cue. The initial screenshot establishes a reference; restart recovery becomes eligible after gameplay has visibly left and returned to that reference.

## Regression coverage

Added coverage for short input hold duration, missing release evidence, incomplete timing across native chunks, pointer-only idle evidence, stale pointer coordinates, direct execution frame confirmation, replaced direct actions, V2 pending execution, and title return detection with declared restart controls.

## Validation

- Focused adapter, verifier, V2 policy, Starter, post-mortem and consolidation suites: **287 passed**.
- Full repository suite: **2,016 passed, 14 skipped, 2 failed**. Failures are the absent retained V10.2.109 GameScaling trace fixture and a stale `scipy==1.18.1` lockfile expectation; neither is related to this change.
- No gameplay benchmark was run; score impact is unvalidated.
