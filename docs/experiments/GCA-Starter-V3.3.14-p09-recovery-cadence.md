# GCA Starter V3.3.14 — Measure request cadence across request types

## Evidence and root cause

The V3.3.13 Blarglike trace contains one strategic recovery request and regular
gameplay requests, followed by a second recovery request. Consecutive actual
submission timestamps are about 5.75–10.51 seconds apart. The postmortem's P09
calculation grouped requests by `request_type`, so it paired the two recovery
requests across intervening gameplay submissions and reported a false 97.74
second interval.

## Change

P09 now uses consecutive strategic HTTP submission timestamps regardless of
whether a request was for gameplay or recovery. The scheduler remains unchanged.

## Validation

- Added a regression test with four submissions 10 seconds apart, alternating
  recovery and gameplay request types; it fails on the previous implementation.
- Gameplay impact is not expected.
- Four-game 100-second evaluation: `v3314-20261223_014212-gcastarter`.
- Scores: Asteroid Capitalist 1060 / 0.184028 normalized; Blarglike 2 / 0.001110; Cavebots 99 / 0.165000; Off Line 49 / 0.062740. Aggregate: 0.103219; model response P50 7.44 s, P95 8.55 s.
- Postmortem P09 now reports the expected observed maxima: 10.31 s Asteroid, 10.24 s Blarglike, 10.48 s Cavebots, 10.00 s Off Line. Gameplay impact of this reporting correction is not expected.
- Results: [`results.md`](../../data/experiments/v3314-20261223_014212-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v3314-20261223_014212-gcastarter/postmortem/postmortem.md).
