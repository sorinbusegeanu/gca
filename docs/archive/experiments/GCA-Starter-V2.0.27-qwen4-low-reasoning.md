# GCA Starter V2.0.27 — Qwen4 low reasoning

## Change

GCA Starter sends the Strata-supported top-level `reasoning_effort: "low"` field
for requests made by `--qwen4`. Qwen3.8 endpoint requests omit the field, and
Codex app-server continues to use its existing medium effort configuration.
Effective effort is carried into runtime configuration and strategic request and
response trace events.

## Validation

- Added an HTTP client regression that verifies `reasoning_effort: low` in the
  structured request body.
- Updated CLI regressions to verify `--qwen4` selects low and `--qwen3.8` leaves
  reasoning effort unset.
- No gameplay benchmark was run; output-token and gameplay effects remain
  unvalidated.
