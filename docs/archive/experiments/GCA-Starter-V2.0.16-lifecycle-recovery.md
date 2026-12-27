# GCA Starter V2.0.16 — Bounded lifecycle recovery and strategic recommendations

## Change

- Keeps pending strategic queue entries during title-screen recovery and restores
  an interrupted gameplay script after recovery or timeout.
- Adds strict `lifecycle_recommendations.start` and `.restart` response arrays.
  Existing and newly validated scripts may be recommended. CPU recovery candidates
  are tried first; LLM lifecycle recommendations follow when those candidates fail.
- Adds supported gameplay keys as start fallbacks when instructions say any key
  starts the game.
- Bounds recovery with `gcastarter_lifecycle_recovery_timeout_s` (default 10s),
  resets transition evidence when the title reappears, and prevents immediate
  retries while the same title screen remains visible after timeout.

## Validation

- Targeted tests: `tests/test_gcastarter_v2_scripts.py` and
  `tests/test_gcastarter.py`.
- Gameplay benchmark: not run. Score impact is unvalidated.
