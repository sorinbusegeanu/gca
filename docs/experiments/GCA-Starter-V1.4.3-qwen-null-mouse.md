# GCA Starter V1.4.3: null mouse coordinates

## Change

Qwen actions with both `mouse_x` and `mouse_y` null no longer include pixel
coordinates in generated execution steps, even when the current cursor position is
known. This preserves cursor state while allowing keyboard-only action chunks to
pass grounding in keyboard-controlled games. Absolute coordinates still map to the
viewport and mouse button actions still position the cursor before their six
33 ms action slices. Existing mouse-control validation remains active.

## Validation

Targeted regressions cover null-coordinate keyboard actions and absolute-coordinate
mouse button actions. No gameplay benchmark was run, so score impact remains
unvalidated.

## Profile

- Benchmark identifier: `V1.4.3-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
- Null/null mouse coordinates: omit execution `x` and `y`
