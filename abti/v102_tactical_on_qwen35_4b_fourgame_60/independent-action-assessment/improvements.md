# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (2), INVESTIGATION (7)

**Counts by severity**

high (6), low (1), medium (5)

**Counts by target version**

Unresolved (4), V10 (1), V4 (1), V8.1 (1), V8.2 (1), V8.8.7 (2), V8.8.8 (1), V8.8.9 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation remains uncertain during gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike; previously all four games, especially Off Line

**Evidence**

Blarglike was classified uncertain for 58.2 of 59.4 seconds, with zero active gameplay seconds. Asteroid Capitalist and Cavebots had 72.05% and 94.28% active time respectively; Off Line had 71.72% active and no uncertain time. This run therefore shows a serious Blarglike confirmation gap but not a universal failure.

**Source**

E-01; per-game lifecycle state and active gameplay summaries; prior issue register V81-05, V883-02 and V889-02

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence identifies missing positive lifecycle confirmation in Blarglike but does not identify its runtime cause.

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

### V887-01 — Objective indicators produce no measured or attributed rewards

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Fourteen objective reward events had uncertain measurements; zero were attributed, and there were zero objective-reward learning updates. No offline reward/progress pairs were available. Indicator discovery and measurement-integrity checks passed, showing that valid discovery and measurement records alone did not produce usable reward learning.

**Source**

V82-05 through V82-10; E-06; prior issue register V887-01 and V889-03

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace contains no attributed reward events or reward-learning updates; the supplied evidence does not isolate why extraction, attribution, or learning failed.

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

### V887-02 — Strategic initialization and guidance arrive late

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Validated objectives arrived 18.31–32.93s after the first observation; actionable guidance arrived 18.31–32.94s after it. Three of four guidance delays exceeded the 20-second target, and all validated-objective delays exceeded the 15-second target. Strategic initialization warnings cover all four episodes.

**Source**

E-04; E-05; prior issue register V887-04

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

Provisional objectives were available earlier, but validated objective and actionable guidance required substantially more time. The supplied evidence does not attribute the delay to a particular request or processing stage.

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

### V887-06 — Tactical recommendations are stale and rarely change CPU selection

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

Tactical capture-to-arbitration p95 was 1.924s against a 2.0s recommendation TTL, while inference p95 was 2.329s and 176/178 requests succeeded. Of 35 recommendations, seven were selected, two changed the CPU decision, nine were dispatched, and none had an attributed outcome. The run records zero tactical-memory effect or mechanic updates.

**Source**

T-04; T-05; per-episode tactical memory metrics; prior issue register V889-05

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**

V8.8.8

**Target version**

V8.8.8

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendations have limited observed influence and no attributed outcomes; stale age and the absent outcome evidence do not establish whether timing or recommendation quality is the limiting cause.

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

### V887-05 — Strategic model requests fail during gameplay

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Four of 19 strategic inference requests failed during gameplay, with one recorded in each game. Fifteen requests completed; no response parse failures were recorded.

**Source**

R-06; per-game model-call counts; prior issue register strategic-request and response-lifecycle findings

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

The evidence establishes request failures but does not identify the transport, backend, or runtime cause. No parsing failures were observed.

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

### V10-02 — Aggregate and per-game score regressions versus compatible references

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

The aggregate was 0.056507, down 0.007021 from one compatible V10.2 reference and 0.119985 from another. Against the latter, Asteroid Capitalist fell by 0.088542, Blarglike by 0.110988, and Off Line by 0.280410. Cavebots matched both references. Each comparison has one episode per game; the evidence does not establish cause or significance.

**Source**

Controlled-comparison references and per-game regressions in the supplied benchmark finding

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Undetermined. This is a score outcome shared across several games without evidence assigning it to one runtime capability or mechanism.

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

### V81-02 — Decision-boundary latency and unexplained action starvation

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Blarglike; prior findings also include Cavebots and Asteroid Capitalist

**Evidence**

This run records a 17-second Blarglike gap with valid action proposals (8.4–25.4s). Separately, 4 strategic model requests failed, and the tactical inference p95 was 2.329s with capture-to-arbitration p95 of 1.924s. Benchmark decision latency and observation-to-action latency passed, so these observations do not establish a shared cause.

**Source**

R-09; R-06; T-04; prior issue register V81-02 and V883-04; 17-second Blarglike starvation interval recorded in this run

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Undetermined. The starvation finding is not lifecycle-owned, and the evidence does not show it was caused by the model or tactical latency.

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

### V887-03 — Strategic guidance has no observed associated objective progress

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

Among 453 applicable strategic-guidance events, none was followed by attributed objective progress within the 20-second window. The report explicitly describes this as temporal association, not causal evidence. Zero reward events were attributed in V82-05.

**Source**

E-06; V82-05; prior issue register V887-03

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

No attributable progress was observed after applicable guidance in this run; because reward attribution is also absent, the evidence cannot determine whether guidance was ineffective or progress measurement and attribution failed.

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

### V10-01 — Spatial model lacks verified gameplay-effectiveness evidence

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3, F8

**Affected games**

Asteroid Capitalist benchmark evidence; spatial model is enabled across all four games

**Evidence**

The spatial model processed 1,187 updates with p95 processing time 29.35ms, and input-grounded identity evidence was recorded. The check states that this does not establish visual accuracy; its explanation calls for annotated fixtures. Spatial modelling is enabled, but no entity-track or navigation-path results are provided here. The run aggregate is below both compatible V10.2 references, but those aggregate differences do not establish a spatial-model cause.

**Source**

S-01; S-02; compatible V10.2 reference comparisons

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

The supplied evidence validates processing and input-grounding telemetry but does not establish perception accuracy or gameplay benefit.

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

### V889-01 — Stagnation-driven action trial termination and cancellations

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

This run reports 163 terminal executions with cancelled fraction 0.0, 932 effective actions and no action execution errors. The run summary does not report stagnation-driven trial endings, so it does not confirm or refute the prior defect's specific historical behavior.

**Source**

R-13; run metrics; prior issue register V889-01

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

Prior register identifies stagnation-driven trial termination and repeated cancellation; current evidence lacks the corresponding trial-end counts needed to assess recurrence.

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

### V889-06 — Generated action macros are rejected before acceptance

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Six macros were generated and all six were rejected; none was accepted or completed. Rejections cite scene or episode invalidity, applicability-condition failure, and expiry. Typed compilation succeeded for all six, while macro compilation success was zero. The macro rejection-reason check found no records and reports insufficient evidence.

**Source**

T-03 trace-writer agent metrics; F6-04; prior issue register macro lifecycle and rejection findings

**Roadmap milestone**

V4

**Candidate future roadmap associations**

V4

**Target version**

V4

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence provides rejection categories but no specific rejection records sufficient to identify the operative cause or establish whether compilation or acceptance logic is at fault.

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

### V889-04 — ABTI accounting and coverage checks still expose evidence gaps

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F2, F6, F8

**Affected games**

All four games

**Evidence**

Trace integrity and persistence checks pass with no dropped events. However, F2-01 inspected zero retained screenshots, F6-04 had zero rejection records to assess, and V82-09 had zero extraction-latency samples. These are specific evidence gaps; the run does not establish a trace persistence failure.

**Source**

F2-01; F6-04; V82-09; T-01 through T-03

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

Several ABTI checks lack the source records needed to assess screenshot integrity, specific macro rejection reasons, and objective extraction runtime.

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
