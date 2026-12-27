# GCA Starter V2.1.11 — Quantized hold verification

## Scope

Correct frame-quantized keyboard and mouse-button hold verification, prevent zero-duration script continuations, detect conflicting runtime held-input feedback, and respect explicit mouse coordinate spaces.

## Changes

- A physical hold is accepted when the next runtime frame boundary would satisfy its requested duration. Holds more than one frame short remain partial.
- Verification records expose cumulative `actual_hold_duration_ms`; V2 uses that value to calculate remaining script time.
- Script continuation rejects zero remaining duration. If evidence leaves no executable time but does not complete the step, the invocation is ended as incomplete rather than dispatching an empty continuation.
- Runtime-confirmed held keys and buttons are checked for inputs that contradict the requested step.
- Mouse coordinates use `coordinate_space` metadata. Requested script positions default to normalized coordinates; runtime physical input positions default to pixels.

## Validation

Focused verifier and standalone policy tests cover 60 ms and 120 ms holds quantized down by one frame, a genuinely insufficient hold, contradictory held-state evidence, pixel coordinates at `(1, 1)`, and zero-duration continuation rejection. Gameplay score impact is unvalidated; no gameplay benchmark was run.
