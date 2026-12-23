# GCA Starter V3.3.9 — Final input-budget fallback

## Root cause

V3.3.8's section-aware compaction still left 12 active-play requests over the 3,000-token ceiling: three in Blarglike and nine in Cavebots. The scheduler retried these preparations, but no model request was submitted for those deadlines.

## Change

When regular section reductions remain too large, the final fallback retains game rules and controls, the latest screenshot index, and the newest indicator, failure-feedback and objective records. It removes optional catalogue and historical prose. The current screenshot image remains included by the existing fitter.

## Validation

- Focused budget and objective-preservation regression tests: passed (268 tests in the affected GCA Starter suite).
- Matched four-game 100-second run: complete, `v339-20261223_000254-gcastarter`.
- Scores: Asteroid Capitalist 310 raw / 0.053819 normalized; Blarglike 2 / 0.001110; Cavebots 99 / 0.165000; Off Line 46 / 0.058899. Aggregate normalized score: 0.069707.
- No strategic request-preparation failures were recorded. Blarglike and Cavebots still had frequent script validation failures; the available trace evidence showed existing catalogue IDs returned as new scripts, which the validator rejected. This supports a prompt-clarification experiment, not a validator defect.
- Compared with V3.3.8 (0.071600), aggregate decreased by 0.001893. The budget fallback removed preparation failures but did not improve aggregate score.
- Full results: [`results.md`](../../data/experiments/v339-20261223_000254-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v339-20261223_000254-gcastarter/postmortem/postmortem.md).
