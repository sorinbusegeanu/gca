# GCA Starter V3.3.20 — Spatial findings freshness

## Hypothesis

Some stale recommendations survive V3.3.19 because the postmortem recognizes both mouse-target scripts and scripts derived from spatial findings as spatial, while the runtime expiry predicate recognizes only mouse-target scripts. Applying the same classification in both places should prevent stale key-only routes from remaining eligible after the configured strategic interval.

## Change

`_spatial_recommendation_is_stale()` now treats a recommendation as spatial when its source request contains spatial findings or any script step specifies a mouse position. The existing interval and lifecycle behavior are unchanged. The same helper continues to govern CPU candidate exclusion and expiration at native chunk boundaries.

## Validation

- Focused regression first failed for a stale key-only route derived from spatial findings, reproducing the mismatch.
- Relevant unit tests: 266 passed (`test_gcastarter_gameplay_scripts.py`, `test_gcastarter.py`, and `test_version_registry.py`).
- Four-game 100-second run `v3320-20261223_034406-gcastarter` completed: aggregate normalized 0.063240 (Asteroid Capitalist 0.038194; Blarglike 0.001110; Cavebots 0.165000; Off Line 0.048656).
- Compared with V3.3.19's 0.065038, the aggregate decreased by 0.001798. The saved postmortem used mixed elapsed clocks and reported 1 stale Asteroid and 22 stale Cavebots executions. Recalculation with monotonic source and execution timestamps gives 1 stale Asteroid and 15 stale Cavebots executions; V3.3.21 now uses this consistent clock basis.
- The trace shows the capture and execution clocks diverge: Cavebots source observation `gga-1:cavebots:348` was recorded at elapsed 17.4s and monotonic 735430.415; native execution began at elapsed 28.17s and monotonic 735438.956. The 10.77s elapsed-field difference is not comparable to the 8.54s monotonic difference.
