# GCA Starter V2.7.6 — Recovery click verification

## Root cause

In the retained Asteroid Capitalist run, `restart-click-play` was dispatched at `(820, 616)`. The physical trace contains a left-button press at frame 2952 and release at frame 2953, and the later screenshot shows active gameplay with score `$120`. The click was correctly targeted and physically executed, but the execution verifier reported a zero-millisecond hold and `mismatch`: a running-state feedback snapshot with empty held buttons at the same frame as the press was interpreted as an intervening release.

Start_Restart consequently treated the click as a failed attempt and exhausted its candidate list. The actual visual transition was not credited to the recovery action.

## Correction

When runtime feedback reports `actual_input=True` with an empty held snapshot on the exact frame of a physical key or mouse press, the verifier now relies on the more precise dispatched press/release edges at that boundary. Explicit contradictory snapshots on later frames continue to be checked. The verified one-frame Play click is now completed, allowing Start_Restart's existing transition check and bounded retry behavior to work.

## Verification

- Added a regression reproducing the retained click's one-frame press/release and same-frame empty running feedback; it failed before the correction and passes afterward.
- Replayed the retained Asteroid trace through `verify_trace_script_steps`: both the opening Play click and later restart click now verify as `completed`, each with 50 ms hold.
- No gameplay benchmark was run; score impact is unvalidated.
