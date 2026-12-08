# Improvements

**Counts by category**

DEFECT (1)

**Counts by severity**

critical (1)

**Counts by target version**

V10.2.9 (1)

## Current-version corrections

### V1029-01 — Tactical submission exception skips every gameplay action

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F5, F7

**Affected games**

blarglike

**Evidence**

The trace records 298 runtime.failure events, each reporting TypeError: TacticalWorker.submit() got an unexpected keyword argument 'controls' and fallback 'return skip action'. It also records 298 CPU action selections, but the run reports zero effective actions and zero physical inputs. The episode score is 0.0. The trace contains no action_screenshot_pair records.

**Source**

data/experiments/V10.2.9/blarg_v1029_complete_tactical_controls_60s/episodes/blarg_v1029_complete_tactical_controls_60s_r01_01_blarglike_blarglike/trace.jsonl; supplied ABTI evidence, checks R-05, T-04 and T-05

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.7, V8.8.8

**Target version**

V10.2.9

**Blocks progression**

True

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The tactical worker submission call passes a controls keyword that TacticalWorker.submit() does not accept. The resulting decision exception falls back to skipping the action instead of allowing CPU execution to continue.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

No issues recorded.
