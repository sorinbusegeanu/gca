# GCA Starter V1.4.2: normalized absolute mouse coordinates

## Change

The Qwen gameplay response now uses nullable `mouse_x` and `mouse_y` coordinates
normalized to 0..1000 across the screenshot. The adapter translates them into the
game viewport coordinate system. A null axis retains the observed cursor coordinate;
when the cursor is unknown, omitted coordinates leave it in place. For explicit
coordinates with a mouse button, the executor first moves the cursor in a zero-time
neutral sequence step, then runs six identical 33 ms button/action slices.

Confirmed Qwen actions in screenshot/action history use the new absolute-coordinate
JSON fields. The gameplay prompt, schema, validation and tests are updated. CPU
exploration, Agent57, score extraction, asynchronous inference, history and arbitration
remain in the same GCA Starter path.

## Validation

Targeted regressions cover schema ranges, null cursor preservation, normalized-to-
viewport scaling, cursor placement before button execution, native action compilation,
confirmed JSON history and the updated prompt. No gameplay benchmark was run; score
impact remains unvalidated.

## Profile

- Benchmark identifier: `V1.4.2-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
- Mouse coordinates: nullable integer axes in range 0..1000
- Button sequence: cursor positioning step followed by six 33 ms execution slices
