# GCA Starter V2.7.9 — Start_Restart lifecycle ownership

## Scope

Make Start_Restart the sole owner of lifecycle recognition, candidate selection,
native action dispatch and transition verification. Keep strategic script
selection and generation focused on gameplay.

## Changes

- Removed all 28 predefined `start-*` and `restart-*` entries from the persistent
  script library; its 124 remaining entries are gameplay seeds.
- Removed episode-start lifecycle script generation and the lifecycle reserve
  from strategic catalogue selection.
- Removed lifecycle recommendations from the response schema, validation model
  and all strategic prompt profiles.
- Kept lifecycle actions dynamic in Start_Restart and retained the shared native
  execution verification path.
- Updated script consolidation seeds to produce gameplay scripts only.

## Validation

Focused tests cover the gameplay-only response schema and prompt, full-capacity
catalogue selection, absence of lifecycle seeds, and Start_Restart candidate
selection. No FastEval3 or gameplay benchmark was run; score impact is
unvalidated.
