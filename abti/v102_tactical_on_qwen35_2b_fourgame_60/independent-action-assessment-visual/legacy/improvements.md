# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (3), INVESTIGATION (9)

**Counts by severity**

critical (2), high (14), medium (1)

**Counts by target version**

Unresolved (2), V8.1 (3), V8.8.3 (3), V8.8.6 (3), V8.8.7 (4), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Historically all four games, especially Off Line; current evidence covers Asteroid Capitalist and Cavebots

**Evidence**

The register records missing active confirmation and recovery exhaustion in earlier runs. Current lifecycle uncertainty remains high in Cavebots and present in Asteroid Capitalist; R-11 confirms telemetry coverage but not lifecycle recovery.

**Source**

Issue register V81-05; V10.2 supplied evidence: E-01; R-11

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1, V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence does not establish why current lifecycle classification remains uncertain.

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

critical

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist and Cavebots

**Evidence**

Lifecycle was uncertain for 39.9% of observed Asteroid Capitalist lifecycle time and 80.95% for Cavebots. Cavebots had 0.8 seconds active gameplay in a 4.2-second lifecycle window; E-01 warned that uncertainty exceeded its threshold.

**Source**

V10.2 supplied evidence: E-01; per_game.lifecycle_state_percent; per_game.active_gameplay_s

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run shows unresolved lifecycle classification, but does not establish which evidence source or transition caused the uncertainty.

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

### V883-01 — Objective and indicator discovery does not reach measured reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All configured games

**Evidence**

The run has no valid indicator discoveries or measurements, objective reward events, attributed rewards, learning updates, or offline reward/progress pairs (V82-01–V82-10). F1-01 also records a Cavebots primary-objective initialization failure.

**Source**

V10.2 supplied evidence: V82-01–V82-10; F1-01

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.3, V8.2

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence shows that the pipeline produced no observable measurement or learning evidence; it does not identify whether discovery, validation, extraction, attribution, or opportunity availability was the limiting cause.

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

### V886-03 — Visual difference does not establish causal action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All configured games

**Evidence**

S-01 and S-02 report spatial updates and input-grounded identity observations, but explicitly say visual accuracy requires annotated fixtures. The supplied evidence includes no confirmed action/entity relationship or causal action-effect validation.

**Source**

V10.2 supplied evidence: S-01; S-02; V82-05

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.8.6, V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run establishes an evidence gap for validated accuracy and causal relationships; it does not show whether the model's estimates were inaccurate.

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

### V887-01 — Objective indicator discovery does not reach healthy measurement and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All configured games

**Evidence**

The register records zero valid measurements, attributed rewards, and CPU updates in a prior run. Current V82-01–V82-07 again report no discoveries, measurements, reward events, attribution, or learning updates.

**Source**

Issue register V887-01; V10.2 supplied evidence: V82-01–V82-07

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7, V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Repeated absence of pipeline outputs is established, but the supplied evidence does not isolate the failing stage.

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

### V887-04 — Strategic objective and guidance initialization is too slow or incomplete

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Asteroid Capitalist and Cavebots; other configured games were not represented in recorded decisions

**Evidence**

Asteroid Capitalist's first recorded decision was at 13.76 seconds; validated objective and actionable guidance arrived at about 13.54 seconds. Cavebots had a provisional objective but no validated objective or actionable guidance in the supplied episode evidence; E-05 warned on strategic initialization latency.

**Source**

V10.2 supplied evidence: F1-01; E-04; E-05; per-game traces summarized in the evidence

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence establishes delayed or missing committed strategic state, but does not establish its underlying cause.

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

### V889-04 — Benchmark completion and required artifacts are missing

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

The run status is missing; 0/4 episodes were scored, aggregate score is null, and results.json is missing. B-02, B-03, and T-06 fail. The run configuration records zero episodes and zero duration despite traces containing gameplay events.

**Source**

V10.2 supplied evidence: run.status and metrics; B-02; B-03; T-06

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence establishes incomplete benchmark result artifacts and absent scoring coverage. It does not establish why the run failed to produce results.json or scores.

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

### V889-05 — Tactical recommendations lack initial outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

No successful tactical recommendation was recorded; configured four-game suite

**Evidence**

T-04 reports 0 successful tactical requests out of 2; T-05 reports zero recommendations, selections, dispatches, or outcomes. The tactical server also failed startup.

**Source**

V10.2 supplied evidence: T-04; T-05; tactical server_error

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9, V8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

This run provides no recommendation outcome evidence. The server startup failure explains the observed lack of operational tactical output in this run, but does not establish the historical issue's general cause or tactical effectiveness.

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

### V81-06 — Recognized rejection cues do not yield verified penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Historically Cavebots; current rejection opportunities absent

**Evidence**

The issue register records historical recognized rejection cues without penalties. Current evidence has zero qualifying cues (E-03) and no rejection penalty attribution opportunity (F9-04 not applicable), so it neither confirms nor resolves the issue.

**Source**

Issue register V81-06; V10.2 supplied evidence: E-03; F9-04

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1, V8.8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the current run contains no qualifying cue opportunity.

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

### V883-02 — Lifecycle evidence freshness across episodes

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Historically Off Line and cross-game runtime; current evidence covers Asteroid Capitalist and Cavebots

**Evidence**

The register records a prior stale OCR issue and its correction. Current lifecycle uncertainty remains, but this run does not show stale or cross-episode OCR evidence; R-08 reports no ownership conflicts or release failures.

**Source**

Issue register V883-02; V10.2 supplied evidence: E-01; R-08

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Current evidence does not establish stale evidence as the cause of lifecycle uncertainty.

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

### V883-03 — Tactical model server fails during startup

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

All configured games; tactical service failed before gameplay

**Evidence**

The Qwen3.5-2B SGLang server exited during startup (exit code 2); warmup remained pending and no tactical recommendations succeeded (0/2).

**Source**

V10.2 supplied evidence: tactical server configuration; T-04; server_error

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

Not established by the supplied evidence. The prior V883-03 fix concerned a missing ninja path for a different local backend smoke; this startup failure does not establish that the same cause recurred.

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

### V886-01 — Objective reward influence on candidate selection remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All configured games

**Evidence**

No objective reward events or learning updates were recorded (V82-04–V82-07); V82-10 has zero alignment pairs. The run therefore cannot establish objective reward's effect on selection.

**Source**

V10.2 supplied evidence: V82-04–V82-07; V82-10

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.8.6, V8.2

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No reward evidence was available to assess influence; the cause of missing reward evidence is not established.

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

### V886-02 — Rejection eligibility effect remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All configured games

**Evidence**

No qualifying rejection-attribution opportunities were recorded (E-03 reports zero cues; F9-04 is not applicable). This run cannot validate rejection penalties or their effect on candidate selection.

**Source**

V10.2 supplied evidence: E-03; F9-04

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying cue opportunities occurred in the available evidence; runtime defect or effectiveness is not established.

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

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All configured games

**Evidence**

The register records a prior imbalance in strategic request types. This run reports three model calls, two completed requests, and strategic initialization delays, but does not provide current request-type counts sufficient to confirm scheduling starvation.

**Source**

Issue register V887-02; V10.2 supplied evidence: trace agent_metrics; E-05

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Current evidence does not establish request-scheduling imbalance or its cause.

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

### V887-03 — Persistent strategic guidance has no demonstrated objective-progress influence

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Asteroid Capitalist

**Evidence**

83 applicable guidance events were observed and none were followed by attributable objective progress within the 20-second association window. The report explicitly characterizes this as temporal association, not causality.

**Source**

V10.2 supplied evidence: E-06

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7, V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No causal cause is established. Objective progress may be absent, unmeasured, or not associated within the configured window.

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

### V883-04 — Cavebots decision-boundary cost attribution

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The register records historical Cavebots missed-boundary attribution as unresolved. The current run reports zero missed boundaries (R-04), so it provides no new phase attribution evidence.

**Source**

Issue register V883-04; V10.2 supplied evidence: R-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical phase attribution remains unresolved; current symptom was not observed.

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

### V81-02 — Decision boundary overruns

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Historically Cavebots and Asteroid Capitalist; current run includes both

**Evidence**

The register records historical missed boundaries. In this run R-04 reports zero missed decision boundaries and R-09 reports no action-starvation gaps, so the prior issue was not reproduced here.

**Source**

Issue register V81-02; V10.2 supplied evidence: R-04; R-09

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical cause remains unresolved; current evidence does not reproduce the symptom.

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
