# GCA Starter V2.0.37 — V2.0.33 strategic response headroom

## Change

- Restores the observed V2.0.33 response headroom of up to 30 new scripts and
  218 findings words per response.
- Keeps the four-step maximum for each new script and all other V2.0.36 response
  caps.
- Both prompt variants, the JSON response schema and runtime validation enforce
  the same limits.
- Preserves sampling every third game observation and the latest ten screenshot
  request context.

## Validation

Focused regressions cover the 30-script and 218-word boundaries, over-limit
rejection, screenshot cadence and prompt/schema/runtime agreement. No gameplay
benchmark was run.
