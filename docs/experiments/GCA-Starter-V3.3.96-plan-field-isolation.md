# GCA Starter V3.3.96 — Isolate invalid optional gameplay plans

## Finding

In the V3.3.95 Blarglike trace, strategic responses 8 and 9 contained useful game-state advice, but the `gameplay_plan` field exceeded the response contract's 50-word limit. The runtime validated the whole response atomically, so a malformed optional plan could discard otherwise valid scripts, recommendations and objective indicators.

## Correction

Before response validation, an optional plan that is not a string or exceeds 50 words / 700 characters is now omitted from the staged response. The prior plan is retained by the existing plan-retention path, and the response event names the rejected auxiliary field. Missing required plan fields and other core schema failures still reject the response.

## Validation

- Regression uses the production response-harvest path with a valid recommendation and generated script, one malformed indicator, over-budget memory and a 51-word plan. It verifies that valid gameplay content is registered, the prior plan is kept and all rejected auxiliary fields are recorded.
- Focused tests: 357 passed across gameplay scripts, episode memory, strategic prompt and version registry modules.
- Benchmark: `data/experiments/v3396-20261224_120017-gcastarter`; raw 2, normalized 0.0011098779, response P50 4.3718s / P95 5.3397s.
- The run had eight completed responses and one pending at episode expiry. Every returned plan was 40–45 words, so this correction was not exercised. The run's single score ties V3.3.92, V3.3.93 and V3.3.95; it does not establish a score gain.
- Qualitative review: `data/experiments/v3396-20261224_120017-gcastarter/gameplay_assessment.md`.
