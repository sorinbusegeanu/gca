# GCA Starter V1.2.13 — Fast evaluation duration

## Change

The `--fasteval` profile now defaults to 100 seconds per game for Asteroid
Capitalist and Off Line. An explicit `--duration` still overrides this value.
Standard runs remain four games at 300 seconds each. The fast profile's seed,
run count and Agent57 timing settings are unchanged.

## Validation

- CLI regression verifies the 100-second fast default and an explicit 73-second
  override.
- Standard-profile regression continues to verify four games at 300 seconds.
- Focused GCA Starter tests pass; no gameplay benchmark was run.

## Identity

- Starter version: `V1.2.13`
- Benchmark profile: `V1.2.13-GCA-Starter`
- Prior profile: `V1.2.12-GCA-Starter`
