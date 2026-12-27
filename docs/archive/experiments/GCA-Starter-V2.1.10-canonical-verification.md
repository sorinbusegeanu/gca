# GCA Starter V2.1.10 — Canonical sequence and verification consistency

## Scope

Fix four V2.1.9 defects in input-event reconstruction, physical hold verification,
online/offline start-frame selection and postmortem inactivity reporting. The V2
architecture, CPU selection strategy, inference cadence, prompts and script
library remain unchanged.

## Corrections

- The adapter builds a canonical input timeline once per native execution ID,
  anchored to the runtime-confirmed start frame. Runtime program slices are
  correlated with canonical action/slice indices; continuations drain pending
  events without rebuilding or shifting timestamps. Simultaneous input changes
  release prior keys/buttons before pressing the next set.
- Intermediate and final script-step completion both require verified physical
  keyboard/button hold duration to reach the requested duration. Frame-quantized
  runtime measurements still allow a 200 ms step to complete at 200 ms.
- The shared verifier selects the runtime-confirmed start frame when submission
  and execution start frames both appear in evidence. Online and offline analysis
  use the same verifier and evidence fields.
- Empty held-state feedback still closes a hold interval, but only actual input
  contributes an activity point or confirmed-input count. Repeated empty updates
  therefore leave one continuous inactivity interval.

## Validation

Regression tests cover duplicate/shifted sequence edges across continuations,
short key holds in intermediate and final chunks, frame-quantized completion,
runtime-confirmed start precedence in online and offline analysis, and repeated
empty postmortem feedback.

Affected suites: `tests/test_gga_adapter.py`,
`tests/test_gcastarter_execution_verification.py`,
`tests/test_gcastarter_v2_scripts.py`, `tests/test_gga_postmortem.py`,
`tests/test_gga_script_consolidation.py` and `tests/test_version_registry.py` —
**252 passed**.

No gameplay benchmark was run. Score impact is unvalidated.
