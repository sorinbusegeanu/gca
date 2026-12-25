# GCA Starter V3.3.117 — withhold actions paired with an invalid V5 plan

## Hypothesis

When the required V5 plan exceeds its contract, GCA currently clears it before script validation but still registers new scripts and accepts recommendations. Those actions then bypass plan alignment. Withholding those action proposals while preserving independently valid indicators and memory should prevent execution of an unreviewable decision batch.

## Confirmed root cause

In V3.3.116, Cavebots request `537483bd93e1450b9c60ee50f94e4401` included an over-limit plan whose next step was to scroll to the Core, plus a new left-click dig script. `gameplay.py` recorded the invalid plan and replaced it with an empty string before `validate_response`; with no active direction to compare, the new dig script was registered. The source path is `agents/_gcastarter/gameplay.py` in strategic response harvesting, followed by the plan-direction filter in `agents/_gcastarter/strategic_scripts.py`.

## Change

For V5 responses only, if the required gameplay plan is invalid, V3.3.117 withholds proposed/recommended scripts and records their count in `rejected_auxiliary_fields`. Independently valid objective indicators and episode-memory updates continue through their existing validation and atomic application paths. A valid plan retains existing behavior.

## Validation and benchmark

- Targeted GCA suite: 248 passed; independent review clear after adding malformed `None` action-field coverage.
- Matched Cavebots run: raw 98 / normalized 0.163333, artifact `data/experiments/v33117-20261224_230017-gcastarter`.
- The guard was exercised in 7 responses; all had over-limit plans and nonempty action proposals. Those proposals were withheld while memory admission remained active.
- Comparison to V3.3.116 (0.201667) and V3.3.112 (0.185): both inconclusive, n=1 per version. Provisionally retain V3.3.117 as current working because the confirmed response-validation defect is corrected and exercised; no gameplay score improvement is claimed. V3.3.112 remains the best-performing reference; V3.3.115 raw 129 / normalized 0.215 remains best observed, not validated.
- Integrated ten-area assessment: `data/experiments/v33117-20261224_230017-gcastarter/gameplay_assessment.md`.
