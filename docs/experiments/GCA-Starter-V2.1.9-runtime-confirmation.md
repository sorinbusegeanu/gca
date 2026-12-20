# GCA Starter V2.1.9 — Runtime-confirmed input and script timing

## Scope

Fix the five V2.1.8 runtime defects in program FPS propagation, non-final script
chunk progression, future input-edge confirmation, scroll verification and
postmortem held-input release handling. CPU selection, strategic inference,
prompts and script library are unchanged.

## Corrections

- Program initialization and continuation records carry runtime FPS. Native
  completion frames can therefore be derived from the accepted program horizon
  for both initial execution and continuation.
- The adapter retains scheduled input edges by physical dispatch ID and emits
  each edge only once its runtime frame is at or before the confirmed frame.
  Continuations share this pending state; interruption or rejection discards
  future unexecuted edges.
- Intermediate script chunks complete a canonical step only after measured
  frame duration reaches its requested duration. Frame rounding is handled by
  runtime frame measurement, so a 198 ms chunk quantized to 200 ms completes a
  200 ms step while a shorter chunk of a longer step remains pending.
- Wheel input is treated as an impulse even when pointer coordinates accompany
  it. Wheel magnitude and target coordinates are checked independently.
- Postmortem input activity consumes execution-feedback held-state snapshots
  even when `actual_input` is false, allowing a confirmed release to close an
  active hold interval.

## Validation

Regression tests exercise production `_tool_action` initialization and
continuation, future edge confirmation and interruption, scroll target
verification, 200 ms versus 500 ms script progression, and release-feedback
analysis.

Affected suites: `tests/test_gcastarter_execution_verification.py`,
`tests/test_gcastarter_v2_scripts.py`, `tests/test_gga_adapter.py`,
`tests/test_gga_postmortem.py` and `tests/test_gga_script_consolidation.py` —
**247 passed**.

No gameplay benchmark was run. Score impact is unvalidated.
