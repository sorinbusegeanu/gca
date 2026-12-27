# GCA Starter V3.3.7 — Recovery request budget

## Root cause

The V3.3.6 Blarglike trace recorded a recovery request rejected at 3,200 estimated tokens with one screenshot. Recovery preparation reused the normal gameplay schema (including generated-script definitions) although recovery response handling only consumes `recovery_action`.

## Change

Recovery requests now use a recovery-only schema with a nullable key/click action, short recovery instructions, and at most the latest eight attempt records. The current screenshot, public controls, lifecycle state and attempt results remain included.

## Validation

- Focused gameplay-script, Start_Restart and version tests: 266 passed.
- Matched four-game 100-second run: `v337-20261222_233542-gcastarter`.
- Per-game raw/normalized: Asteroid Capitalist 330/0.057292; Blarglike 1/0.000000; Cavebots 89/0.148333; Off Line 47/0.060179.
- Aggregate normalized score: 0.066451, down from V3.3.6's 0.070890.
- The recovery-request budget failure did not recur. Nine ordinary Cavebots request preparations still failed at 3,081–3,832 estimated tokens; the request builder did not compact known objective regions or current gameplay feedback.
- Score impact of this change is unvalidated independently; the one matched run was lower overall.
