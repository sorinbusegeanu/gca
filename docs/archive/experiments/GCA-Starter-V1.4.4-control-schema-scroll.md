# GCA Starter V1.4.4: control-aware schema and one-shot scroll

## Change

The Qwen structured output schema now follows the active game's controls. In
keyboard-only games it permits no mouse coordinates, mouse buttons or scrolling.
Mouse-enabled games retain the absolute coordinate schema and button validation.
For scroll actions, the requested wheel delta is placed in the first 33 ms slice;
the remaining five slices carry zero wheel input.

## Validation

Targeted regressions cover keyboard-only schema constraints, one-shot scroll
execution and grounding, plus the existing absolute mouse action path. No gameplay
benchmark was run, so score impact remains unvalidated.

## Profile

- Benchmark identifier: `V1.4.4-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
