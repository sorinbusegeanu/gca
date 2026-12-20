# GCA Starter V2.0.36 — Strategic screenshot sampling and output limits

## Change

- Strategic screenshots are sampled once every three game observations. At the
  200ms observation cadence, samples are about 600ms apart. The latest ten remain
  the request context.
- Sampling uses the observation index when available and a per-episode counter
  otherwise.
- Strategic responses may propose up to four new scripts, with up to four steps
  each, and provide up to 100 words of findings.
- Existing limits remain: five gameplay recommendations, two start and two
  restart recommendations. Zero new scripts is valid.
- Both prompts, the response schema and runtime validation enforce the same limits.

## Validation

Focused regressions cover sampling by index and fallback counter, four new scripts
with four steps, the 100-word boundary and over-limit rejection. No gameplay
benchmark was run.
