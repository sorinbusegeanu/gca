# GCA Starter V1.4.8: relative Qwen mouse movements

## Change

Restored the V1.4.0 action fields `mouse_dx` and `mouse_dy`. Values are signed
viewport-pixel movements from the current cursor position, clamped at the game
viewport edge. The adapter calculates one endpoint per action and uses that same
absolute endpoint across its six 33 ms execution slices, so relative movement is
applied once per 200 ms window. Mouse-button actions first position the cursor at
the endpoint. Confirmed Qwen action history retains the relative JSON values;
other confirmed mouse actions are serialized as deltas from the prior pointer.

Keyboard-only games constrain both deltas to zero in the structured schema and
reject nonzero values during validation. Game rules and lifecycle controls remain
sourced and admitted as in V1.4.7.

## Validation

Targeted tests cover signed deltas, endpoint clamping and reuse across six slices,
mouse-button positioning, keyboard-only schema and validation, one-shot scroll,
and confirmed-action serialization. No gameplay benchmark was run; score impact
remains unvalidated.

## Profile

- Benchmark identifier: `V1.4.8-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
