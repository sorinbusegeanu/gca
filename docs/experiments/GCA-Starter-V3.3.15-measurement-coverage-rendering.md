# GCA Starter V3.3.15 — Render measurement coverage from reconstructed executions

## Evidence and root cause

The V3.3.14 Blarglike postmortem JSON reports 74 reconstructed eligible
executions and 73 confirmed physical executions. Its Markdown measurement table
shows `0/0`: the renderer uses the recorded A03 eligibility list for that
separate outcome-assessment table, but V3.3.14 ran without debug A03 events. It
then reused the A03 denominator for measurement coverage even though the
reconstructed measurement population was available.

## Change

The measurement table now sums `measurement_coverage.eligible_execution_count`
per episode. Recorded GPT/A03 outcome coverage remains a separate population.

## Validation

- A regression test reproduces a populated measurement population with an empty
  A03 population and verifies `3/4` physical confirmation renders correctly.
- Full postmortem suite: 88 passed; version registry: 11 passed.
- Four-game 100-second evaluation: `v3315-20261223_015625-gcastarter`.
- Scores: Asteroid Capitalist 500 / 0.086806 normalized; Blarglike 2 / 0.001110; Cavebots 99 / 0.165000; Off Line 43 / 0.055058. Aggregate: 0.076993; model response P50 6.75 s, P95 8.62 s.
- The rendered report now shows physical execution coverage of 54/55, 85/85, 60/68 and 181/181 for the four games. It remains separate from the intentionally empty recorded-A03 assessment population. Gameplay impact is not expected.
- Results: [`results.md`](../../data/experiments/v3315-20261223_015625-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v3315-20261223_015625-gcastarter/postmortem/postmortem.md).
