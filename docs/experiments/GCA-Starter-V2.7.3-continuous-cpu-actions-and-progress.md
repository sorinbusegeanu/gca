# GCA Starter V2.7.3 — Continuous CPU actions and verified script progress

## Changes

- `NotebookExplorer.select_action()` returns the executable action for its selected arm on every call. It selects a new arm with the existing UCB rule when the age or decaying random reselection condition is met; otherwise it repeats the current arm and increments its age.
- V2 no longer resets arm age when registering a dispatched script.
- Script progress uses verified input-hold duration for keyboard and mouse-button steps. Idle, pointer-movement and wheel steps use verified elapsed duration. The same selection rule computes progress before dispatch and when processing execution feedback, so a positive elapsed duration with zero verified hold cannot advance a held-input step.

## Validation

Focused CPU selection, V2 script progress, Start_Restart, PP-OCR/debug, capability-health and version tests pass. No gameplay evaluation or benchmark was run; score impact is unvalidated.
