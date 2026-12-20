# GCA Starter V2.1.8 — Script continuity and native timing

## Scope

Correct five V2.1.7 defects in native execution timing, chunk progression, scroll verification and postmortem input activity. The V2 architecture, CPU selection, strategic prompts and inference cadence are unchanged.

## Changes

- A delayed observation no longer becomes a program termination frame. When the official runtime confirms an accepted program has reached `program_left_s == 0`, the terminal frame is derived from its confirmed start frame and native horizon. Running programs retain no terminal frame.
- Completed intermediate chunks report `pending` while the canonical step remains incomplete. A frame-quantized chunk that meets the canonical duration completes the step even when the initial chunk was marked non-final.
- Native scroll dispatch is verified as a discrete zero-duration impulse, avoiding a false duration shortfall.
- Postmortem input activity consumes persistent `held_keys` and `held_buttons` feedback. A confirmed hold without a release remains active through the episode end.

## Validation

Focused suites: execution verification, standalone V2 script progression, GGA adapter, postmortem and script consolidation. **234 passed.**

No gameplay benchmark was run. Score impact is unvalidated.
