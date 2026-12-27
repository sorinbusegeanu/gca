# GCA Starter V3.3.31 — Single-game CLI selection

## Change

The GCA Starter CLI rejected `--game cavebots` because it exposed only fixed
official-suite and FastEval game selections. Added `--game` with the official
practice game IDs as choices. A selected game overrides the suite list and is
passed as a one-element game tuple to the existing benchmark runner. Duration,
model, reasoning and other runtime settings are unchanged. Existing suite and
repetition selection remain in effect when `--game` is omitted.

## Validation

- Added `test_gcastarter_game_option_runs_only_selected_official_game`.
- Gameplay benchmark: not run; score impact is unvalidated.

## Version

- GCA Starter version: `V3.3.31`
- Benchmark profile label: `V3.3.31-GCA-Starter`
