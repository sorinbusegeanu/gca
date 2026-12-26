# GCA Starter V3.4.15 — recent failure attribution

## Hypothesis

Failure-message attribution currently considers input-bearing executions across the full strategic interval. Several distinct older actions can make a directly observed recent failed click ambiguous, preventing CPU penalty and allowing the same target to be selected again. A short source-time window should preserve high-confidence recent attribution while keeping overlapping recent actions ambiguous.

## Evidence

V3.4.14 run 4, `data/experiments/v3414-20261225_225557-gcastarter/`, scored Cavebots raw 299 / normalized 0.498333. At observation `gga-1:cavebots:152` (7.6 s), the saved screenshot shows `Error: can't dig here` at the mouse target. The click execution `1539faaf3cf54682ade6fdefc716dde2` targeted normalized `[0.125, 0.6]`. Its failure event included older executions at `[0.875, 0.8]` inside the configured 15-second strategic interval; the event became `ambiguous_multiple_executions` and no `gcastarter.cpu_failure_feedback` penalty event was emitted. The same `[0.125, 0.6]` CPU click script was physically repeated five times through 11.2 seconds while the error remained visible. Full four-game assessment is at `data/experiments/v3414-20261225_225557-gcastarter/gameplay_assessment.md`.

## Change

V3.4.15 caps failure attribution's source-time lookback at 0.5 seconds, also respecting any shorter strategic interval. A directly preceding completed action can be uniquely attributed without unrelated older clicks. Two or more recent overlapping input actions remain ambiguous and receive no penalty.

## Validation

A regression reproduces one old click at 6.8 s and the failed target click at 7.6 s under a 15-second strategic cadence. Before the fix, attribution was ambiguous; after the fix, only the recent click is attributed. Existing regressions retain ambiguity when multiple actions overlap the short window and cover asynchronous completion. Focused, full-suite and matched four-game results will be appended after validation.

The regression failed before the correction and passes afterward; focused gameplay/version tests passed 301 tests. The full repository suite passed 2,553 tests and skipped 14 cases that require unavailable retained evidence or optional local resources. Two additional lifecycle integration assertions passed after that suite; runtime source was unchanged.

## Matched benchmark evidence

Run 5 used the exact four-game 300-second command and scored Asteroid Capitalist 160 / 0.027778, Blarglike 1 / 0, Cavebots 142 / 0.236667 and Off Line 46 / 0.058899; aggregate 0.080836. Its complete gameplay assessment is `data/experiments/v3415-20261225_232833-gcastarter/gameplay_assessment.md`. The integrated postmortem comparison against current V3.4.14 and best V3.4.12 is inconclusive. Debug evidence records 13 unique failure penalties. The repeated Cavebots target immediately after the first penalty is temporally ambiguous because the follow-up physical execution may have been scheduled before OCR feedback was applied; no further selection change is justified from this trace. Score impact remains unvalidated. Run 6 is the next matched V3.4.15 repetition.

Run 6 used the same command, seed and per-game duration. Scores were Asteroid Capitalist 400 / 0.069444, Blarglike 1 / 0, Cavebots 128 / 0.213333 and Off Line 46 / 0.058899; aggregate 0.085419. Full assessment: `data/experiments/v3415-20261225_235804-gcastarter/gameplay_assessment.md`. The deterministic comparison is inconclusive. Blarglike recovery works but objective progress remains absent; Cavebots has two confirmed recoveries and visible resource gains, with no score effect established. No new harness defect is isolated; V3.4.15 remains unchanged for the next matched repetition.

Run 7 repeated the same command and scored Asteroid Capitalist 190 / 0.032986, Blarglike 1 / 0, Cavebots 241 / 0.401667 and Off Line 46 / 0.058899; aggregate 0.123388. Comparison against V3.4.15 run 6 and V3.4.12 is inconclusive. Cavebots had two confirmed recoveries and Stone increased to 6, while Iron remained 0. Repeated unreachable and can't-dig OCR messages do not prove reselection after feedback. No additional correction is justified; full assessment is `data/experiments/v3415-20261226_002344-gcastarter/gameplay_assessment.md`.

Run 8 repeated the same command and scored Asteroid Capitalist 230 / 0.039931, Blarglike 1 / 0, Cavebots 184 / 0.306667 and Off Line 46 / 0.058899; aggregate 0.101374. The postmortem comparison against V3.4.15 run 7 and best V3.4.12 is inconclusive. Blarglike recovery is confirmed without objective progress; Cavebots confirms one of two recovery opportunities. No new defect is isolated. Full assessment: `data/experiments/v3415-20261226_004853-gcastarter/gameplay_assessment.md`.

Run 9 repeated the command and scored Asteroid Capitalist 190 / 0.032986, Blarglike 2 / 0.001110, Cavebots 100 / 0.166667 and Off Line 46 / 0.058899; aggregate 0.064915. The postmortem comparison remains inconclusive. Blarglike's screenshot at observation `gga-1:blarglike:3968` shows a nutrient pickup and Score/Nutrients 2; the action causing the pickup is not established. Cavebots has three confirmed recovery actions but raw score 100 and Iron 0. No new harness defect is isolated. Run 10 will test repeatability; full assessment is `data/experiments/v3415-20261226_011415-gcastarter/gameplay_assessment.md`.

Run 10 scored Asteroid Capitalist 170 / 0.029514, Blarglike 1 / 0, Cavebots 146 / 0.243333 and Off Line 46 / 0.058899; aggregate 0.082937. The Blarglike pickup did not repeat. Six V3.4.15 candidate runs have means (sample SD) Asteroid 0.038773 (0.015593), Blarglike 0.000185 (0.000453), Cavebots 0.261389 (0.082398), Off Line 0.058899 (0), and aggregate 0.089811 (0.020140). V3.4.12 baseline aggregate is 0.086200. Comparisons against baseline and the single V3.4.14 run remain inconclusive. Cavebots mean is near baseline with high variance; Off Line never changes. No score improvement is validated. Run 10 assessment: `data/experiments/v3415-20261226_014011-gcastarter/gameplay_assessment.md`.
