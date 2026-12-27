# GCA Starter V3.7.2 — V7 strategic plan integration

## Scope

V3.7.2 corrects V7 integration within the existing GCA Starter architecture.
The strategic contract uses the existing bounded `gameplay_plan` field, preserves
its last accepted value when a response omits or invalidates a replacement, and
provides extracted objective and strategy text to the CPU selector. Script IDs
and descriptions provide bounded lexical relevance evidence to the existing UCB
selector alongside recommendation preference, learned effectiveness and
exploration. Existing applicability and spatial freshness checks remain the
execution gate.

The simplified V7 prompt uses the existing response fields and sends progress
feedback through its existing feedback section. It omits an execution-history
section. Score and indicator changes and repeated gameplay execution without
measurable progress are summarized for the next strategic request. CPU selection
and execution remain independent of pending strategic inference.

## Validation

- Focused GCA Starter, gameplay, memory and version suites: 474 passed.
- Full repository suite: 2,636 passed, 14 skipped, 2 failed. One failure was
  `test_runtime_yields_gameplay_after_completed_start_while_transition_is_assessed`,
  where PP-OCR CUDA initialization failed with GPU out-of-memory (the user has
  previously asked to ignore GPU tests). The other was the unrelated
  `test_lumine_submission_obeys_capture_and_remaining_gameplay_deadline`, whose
  `0.1` second assertion received `0.10000000009313226`; it failed again alone.
- `git diff --check` passed.

No gameplay benchmark was run; gameplay score impact is unvalidated.
