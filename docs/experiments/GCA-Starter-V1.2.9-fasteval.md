# GCA Starter V1.2.9 — Fast evaluation profile

## Change

Adds the optional `--fasteval` CLI profile to `tools.gcastarter`. It runs Asteroid Capitalist and Off Line for 60 seconds each, with seed 67 and one run, through the existing official GGA benchmark runner. An explicitly supplied `--duration` overrides the 60-second profile duration.

When Agent57 is enabled, fast evaluation uses a 3-second strategy selection window, 30-second reward history, and the existing 1.5-second score-reading interval. Other Agent57 settings are unchanged. The regular profile remains four official games at 300 seconds each, seed 67, one run.

The fast profile composes with model selection, debug capture, Agent57 enablement and gameplay / score prompt variants. Results retain the V1.2.9-GCA-Starter benchmark identity and existing scoring and debug pipelines.

## Validation

- Focused CLI tests verify the two-game profile, timing overrides, prompt/model/debug option composition, and unchanged standard defaults.
- Focused adaptive-controller test verifies configured window and history timings.
- No gameplay benchmark has been run; gameplay scores are unvalidated for V1.2.9.
