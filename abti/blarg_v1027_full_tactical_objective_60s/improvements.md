# Improvements

**Counts by category**

CAPABILITY_GAP (3), INVESTIGATION (10), OPTIMIZATION (1)

**Counts by severity**

critical (1), high (4), low (4), medium (5)

**Counts by target version**

Unresolved (14)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-05 — Tactical recommendations lack attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Blarglike; prior register scope is all four games

**Evidence**

T-05 reports 190 recommendations, 6 changed CPU decisions, 216 dispatches, and zero associated outcomes. The supplied trace excerpts show recommendations sometimes selected and sometimes rejected, but do not establish beneficial or harmful effects attributable to the tactical model. Screenshot-supported judgments also do not establish causality.

**Source**

T-05; component_decision_windows; action_screenshot_pair

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical influence occurs, but outcome attribution is not sufficiently established in this run. The evidence does not show whether the missing outcomes result from attribution limits or ineffective actions.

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

### V10-01 — Spatial model does not establish player identity

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F2, F3, F4

**Affected games**

Blarglike

**Evidence**

S-02 reports zero repeated input-grounded player identity observations despite 296 spatial updates and 271 physical input events. S-01 establishes update timing and public-observation provenance only, not visual accuracy. The benchmark also reports no tracked entities or player identities in the supplied roadmap summary for V10.

**Source**

S-01; S-02

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The spatial model did not produce sufficiently confident, repeated input-grounded identity evidence in this episode; the visual cause is not established.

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

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F2, F7

**Affected games**

Blarglike; prior register scope is all four games

**Evidence**

The lifecycle was uncertain for 24.58% of sampled time, while active state occupied 65.32%. S-02 found no repeated input-grounded player identity. This run does show active gameplay recognition, so it does not reproduce total lifecycle uncertainty; it does show unresolved uncertainty intervals.

**Source**

Per-game lifecycle metrics; S-02

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The available evidence does not establish why lifecycle state remains uncertain during portions of the episode.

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

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5, F7

**Affected games**

Blarglike; broader cross-game scope remains open

**Evidence**

In this run, objective request began 10.06s after the first observation, validated objective arrived at 40.64s, and actionable guidance at 40.64s. The run’s objective was first recorded at 40.91s. These exceed the roadmap’s 2s request, 15s objective, and 20s guidance targets. One run shows timing, not cause or score impact.

**Source**

E-05; F1-01; E-04

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established by the supplied evidence. Initialization is delayed, but the trace does not identify which stage caused the delay.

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

## Required investigations

### V889-01 — Stagnation ends every CPU action trial and repeatedly cancels execution

**Category**

INVESTIGATION

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games in the register; this run covers Blarglike

**Evidence**

The register records a historical defect and code correction, but this run does not provide comparable cancellation totals establishing recurrence. The excerpts include completed physical dispatches and trial completions at maximum duration, not stagnation-driven cancellation evidence.

**Source**

Issue register; supplied action execution and trial events

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Current-run recurrence is not established; historical evidence alone cannot confirm whether the correction remains effective or regressed.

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

### V887-01 — Objective and indicator discovery does not reach measurement and reward learning

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Blarglike; prior register scope is all four games

**Evidence**

The run records no indicator discovery or objective reward events; V82-01 reports zero discovery events, and V82-02 through V82-10 have no measurement, attribution, or learning samples. The evidence does not establish whether discovery was never attempted, proposals were absent, or later stages failed.

**Source**

V82-01–V82-10; E-06

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. No runtime evidence identifies the failed pipeline stage.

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

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games in the register; this run covers Blarglike

**Evidence**

This run has no indicator discoveries, measurements, or objective reward events. Without a discovery event, it cannot establish a defect in downstream measurement of a discovered indicator.

**Source**

V82-01–V82-10; E-06

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9, V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No indicator was discovered in the supplied run, so downstream behavior is unobserved.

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

### V81-05 — Missing positive lifecycle confirmation and exhausted recovery

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F7

**Affected games**

Blarglike; prior register scope is all four games, especially Off Line

**Evidence**

This run reports active lifecycle state for 65.32% of sampled time and success for 8.08%, with uncertainty for 24.58%. It does not establish recovery exhaustion or whether the historical issue is resolved across the affected games.

**Source**

Per-game lifecycle metrics; issue register

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied single-game run cannot resolve the prior cross-game lifecycle finding.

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

### V81-06 — Recognized rejection cues do not yield penalties

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F4, F8, F9

**Affected games**

Blarglike; prior register scope is Cavebots

**Evidence**

The current run records zero action rejections and no rejection-attribution cues. It cannot validate or refute the historical Cavebots finding.

**Source**

Per-game action rejections; E-03; issue register

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection cue occurred in this run.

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

### V889-04 — ABTI opportunity, tactical influence and action cancellation accounting is incomplete

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Blarglike; prior register scope is all four games

**Evidence**

The current report provides CPU opportunity/action accounting with zero accounting faults and reports tactical recommendations, changed selections, dispatches, and outcomes separately. However, T-05 has zero outcomes, and R-13 has insufficient terminal-action evidence. This does not establish whether the registered accounting corrections are fully effective across the outstanding cases.

**Source**

R-12; R-13; T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Remaining gaps are evidence-specific; a functional accounting failure is not demonstrated by this run.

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

### V883-02 — Stale lifecycle OCR accepted across episodes

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F2, F7

**Affected games**

Cross-game runtime; historical concern involved Off Line

**Evidence**

The supplied evidence contains a Blarglike lifecycle success OCR reference from the current episode but no cross-episode stale-source test or event. It neither demonstrates recurrence nor validates isolation.

**Source**

Lifecycle event in supplied decision window; issue register

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Cross-episode OCR provenance is not exercised by the provided evidence.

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

### V883-04 — Cavebots missed-boundary cause unmeasured

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

This run is Blarglike only and records no missed decision boundaries. It provides no new evidence about the registered Cavebots phase attribution issue.

**Source**

R-04; issue register

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not applicable to the only game in this run; the prior Cavebots cause remains unresolved.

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

### V887-02 — Focused strategic requests dominate routine coaching

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Affected games**

Blarglike; prior register scope is all four games

**Evidence**

This run reports four model calls and a delayed objective initialization, but does not provide the request-type distribution needed to establish whether focused requests again dominated routine coaching.

**Source**

E-05; issue register

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence lacks request scheduling counts by request class.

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

### V887-03 — Diagnostic responses replace or expire persistent gameplay guidance

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7, F9

**Affected games**

Blarglike; prior register scope is all four games

**Evidence**

The supplied decision excerpts show no strategic guidance and no guidance effect, but do not include the diagnostic-response and persistent-guidance lifecycle evidence needed to determine whether replacement or expiry recurred.

**Source**

Component decision windows; issue register

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current trace excerpts do not establish the relevant guidance lifecycle.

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
