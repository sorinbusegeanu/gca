# Improvements

**Counts by category**

CAPABILITY_GAP (2), INVESTIGATION (1), OPTIMIZATION (1)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

blarglike

**Evidence**

In the 60-second run, the first committed objective appeared at 30.23 seconds; actionable guidance was available at 29.95 seconds. Both exceeded the supplied 15-second objective and 20-second guidance targets. This repeats the registered initialization concern, but this single-game run does not establish a cause.

**Source**

E-05; first recorded objective timing; run blarg_v1028_recent_action_context_60s

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V12: adaptive reasoning budgets and progress-triggered reassessment may help, but the evidence does not establish this as a dependency.

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established by the supplied evidence.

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

blarglike

**Evidence**

The episode spent 21.21% of sampled lifecycle time uncertain while 70.03% was active. Screenshot pairs show an active game state during the sampled decisions, but the supplied evidence does not establish that uncertain lifecycle state caused inappropriate actions or reduced score.

**Source**

E-01; per-game lifecycle_state_percent; retained frames 40–72

**Roadmap milestone**

V10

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

Lifecycle confirmation was incomplete in this episode; the evidence does not identify why.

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

### V887-05 — Tactical recommendation latency and outcome evidence remain incomplete

**Category**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Affected games**

blarglike

**Evidence**

T-04 reports capture-to-arbitration p95 of 1.107 seconds and 160 successful requests out of 164. T-05 records seven changed CPU decisions but zero outcome records. The trace does not show a violated recommendation freshness limit or a correctness failure; the benchmark’s single episode is insufficient to determine whether latency or tactical influence affected score.

**Source**

T-04; T-05; R-06; tactical recommendation counters

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V12: adaptive reasoning budgets may be relevant to operational latency, but no dependency is established.

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No verified defect established. Outcome attribution is absent, and the operational latency may be worth reducing.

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

### V887-03 — Persistent strategic guidance has no demonstrated objective progress

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8, F9

**Affected games**

blarglike

**Evidence**

E-06 observed 38 applicable guidance events and zero followed by attributed objective progress within 20 seconds. The report explicitly describes temporal association only; V82 objective reward checks also have zero events. This does not establish that guidance caused the low score or that guidance itself was incorrect.

**Source**

E-06; V82-01 through V82-10; score 2 and normalized score 0.0011099

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V12: adaptive policy reassessment may be relevant if progress evidence becomes available; no dependency is demonstrated.

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved: the run lacks objective reward measurements and attributable outcomes needed to assess guidance effectiveness.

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
