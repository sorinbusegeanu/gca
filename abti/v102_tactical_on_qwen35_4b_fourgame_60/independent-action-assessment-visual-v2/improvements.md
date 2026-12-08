# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (3), INVESTIGATION (5)

**Counts by severity**

high (8), medium (4)

**Counts by target version**

Unresolved (3), V10 (1), V8.7 (1), V8.8.6 (1), V8.8.7 (2), V8.8.9 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V10-01 — Spatial model gameplay effectiveness and player tracking remain unestablished

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F8

**Affected games**

All four games

**Evidence**

The supplied S-02 check records 141 confirmed identity observations in Asteroid Capitalist, but its explanation says accuracy requires annotated fixtures. The supplied roadmap states the corrected V10 run produced no player tracks or navigation paths and left gameplay-effectiveness acceptance open. This run's aggregate is 0.056507; comparisons are single-run outcomes and do not establish causality.

**Source**

Supplied S-02, benchmark summary, and docs/roadmap.md V10 status

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10

**Target version**

V10

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Current evidence verifies update timing and input-grounded identity signals, not spatial accuracy, navigation output, or gameplay benefit.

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

### V886-03 — Visual change does not establish action-effect causality

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

The supplied action-effect records contain no tracked entities, objective progress is null, and attribution confidence is 0.0. Asteroid Capitalist traces show tiny frame differences during dispatched inputs; Cavebots shows effectively zero pixel change. These records do not confirm an action/entity relationship.

**Source**

Supplied component_decision_windows and V886-03 register entry

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence relies on generic visual-change/stagnation signals without confirmed action-to-entity or objective relationships.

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

### V887-04 — Strategic objective and guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Validated objective delays were 18.31s, 32.93s, 24.44s, and 29.21s; actionable guidance delays were 18.31s, 32.94s, 24.44s, and 29.21s. Each exceeds at least one supplied E-05 target. Provisional objectives preceded the first decision in every episode.

**Source**

Supplied E-04 and E-05; docs/abti-issues.md register entry V887-04

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence establishes delayed validated objectives and guidance but does not isolate request scheduling, inference, or validation as the cause.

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

### V889-01 — Stagnation-driven action trials and repeated execution

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F9

**Affected games**

Asteroid Capitalist, Cavebots; historical evidence across all four games

**Evidence**

In the supplied run, action trials recorded maximum-duration/stagnation while the controller continued the same candidate across successive observations. The register records 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations in historical V8.8.8 traces; this run does not establish whether the V8.8.9 correction works.

**Source**

Supplied T-01, R-12, and component_decision_windows; docs/abti-issues.md register entry V889-01

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.3, V8.4

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence shows repeated candidate continuation amid stagnation, but does not isolate the responsible runtime mechanism or establish whether the registered correction is active.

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

### V889-02 — Lifecycle remains uncertain during apparent gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

Lifecycle was uncertain for 27.95% of Asteroid Capitalist and 97.98% of Blarglike; Cavebots was uncertain for 5.72%. Blarglike had 0 active gameplay seconds in the supplied summary. Nearby retained frames show a Cavebots playfield and Asteroid Capitalist title screen, but are not exact decision-time images.

**Source**

Supplied E-01, per-game lifecycle summary, and screenshot_context; docs/abti-issues.md register entry V889-02

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.1

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace records uncertainty and no positive gameplay/lifecycle evidence; supplied material does not establish why the runtime did not confirm lifecycle state.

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

### V889-03 — Objective indicators do not produce attributed rewards or learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The supplied checks report zero attributed reward events and zero learning updates; all 14 objective events had uncertain measurements. V82-01–04 pass discovery/record integrity checks, which does not demonstrate useful measurements or reward attribution.

**Source**

Supplied V82-01–10, E-03, E-06, and V889-03 register entry

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence shows missing measurement confidence and attribution downstream; it does not establish a specific underlying defect.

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

### V889-05 — Tactical recommendations lack outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

T-05 reports 35 recommendations, 7 selected, 2 changing the CPU decision, 9 dispatched, and zero outcomes. The decision windows supplied contain no tactical recommendation payload.

**Source**

Supplied T-05 and V889-05 register entry

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendation-to-outcome attribution is absent in this run; the evidence does not show whether the missing outcomes result from execution, observation, or attribution.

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

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-03 — Persistent guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F9

**Affected games**

Asteroid Capitalist and other episodes represented in the supplied E-06 sample

**Evidence**

E-06 reports 453 applicable guidance events and zero followed by attributed progress. Its 32 listed associations are explicitly temporal and have no objective-progress events. The checks do not establish harmful guidance or causal ineffectiveness.

**Source**

Supplied E-06; docs/abti-issues.md register entry V887-03

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributable objective-progress evidence is available to assess whether guidance improves gameplay.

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

### R-09-01 — Blarglike has a prolonged action-starvation interval

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Blarglike

**Evidence**

R-09 reports a 17-second gap from gameplay time 8.4s to 25.4s despite valid action proposals. The sample is marked lifecycle_owned=false; R-10 and R-11 show no qualifying lifecycle ownership gap and complete lifecycle telemetry.

**Source**

Supplied R-09, R-10, and R-11

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.9, V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

A cause for the gap is not identified by the supplied checks; lifecycle ownership is not supported as the cause.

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

### R-06-01 — Model requests fail in all four episodes

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

R-06 reports four failed requests among 19 submitted, 15 completed, and zero parse failures. They occurred at or just after each 60-second episode boundary, so the supplied evidence does not establish in-episode impact.

**Source**

Supplied R-06

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied check does not state failure types or confirm whether requests were cancelled at episode end.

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

### T-04-01 — Tactical recommendation capture-to-arbitration latency exceeds target

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

T-04 reports capture-to-arbitration p95 of 1.924s against a 2.0s configured recommendation TTL, while inference p95 is 2.329s across 176 successful requests. The check fails, but does not provide the specific stale/expired recommendation events or establish gameplay harm.

**Source**

Supplied T-04 and tactical configuration

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

V8.7

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The measured recommendation age approaches the configured freshness limit; the supplied evidence does not isolate queueing, preprocessing, or inference as the cause.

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

### V81-03 — Benchmark score regressions remain unexplained

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

The supplied current run is below both cited V10.2 reference aggregates (0.052904 and 0.176492 versus 0.056507), with per-game declines against the latter in Asteroid Capitalist, Blarglike, and Off Line. The supplied comparison evidence is single-run and does not establish causes; the run configuration also identifies a V10.2 benchmark profile, not a roadmap milestone.

**Source**

Supplied benchmark references and docs/abti-issues.md register entry V81-03

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10, V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Score differences are observed, but no controlled causal analysis links them to a component or roadmap capability.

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
