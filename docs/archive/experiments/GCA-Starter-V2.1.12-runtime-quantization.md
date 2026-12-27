# GCA Starter V2.1.12 — Runtime duration quantization

## Scope

Correct the V2.1.11 quantized-duration, held-input and lifecycle FPS defects while retaining the coordinate-space and zero-continuation fixes from V2.1.11.

## Changes

- Expected action duration is rounded to the nearest whole runtime frame, using half-up rounding. Verification compares actual execution and held duration against that quantized target rather than accepting a generic one-frame margin.
- Intermediate native chunks remain pending until cumulative confirmed duration reaches the quantized canonical duration. V2 subtracts only verified physical hold duration and does not dispatch zero-duration continuation.
- Held key/button matching begins when the requested combination is simultaneously held. Missing or extra input during that interval is a mismatch; an explicit release before the quantized endpoint yields an incomplete hold, and release at the endpoint is valid.
- Lifecycle verification takes FPS from `observation.public_info`, matching the gameplay execution path.

## Validation

Focused regressions cover 60 ms to 50 ms and 120 ms to 100 ms quantization, a 75 ms request rounding to 100 ms, positive physical hold requirements, mid-interval missing input, release boundaries, intermediate chunks and non-default lifecycle FPS. The verifier, policy and registry suites pass. Gameplay score impact is unvalidated; no gameplay benchmark was run.
