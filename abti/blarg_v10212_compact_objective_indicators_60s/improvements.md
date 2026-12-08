# Improvements

**Counts by category**

CAPABILITY_GAP (1), INVESTIGATION (5), OPTIMIZATION (1)

**Counts by severity**

high (6), medium (1)

**Counts by target version**

Unresolved (7)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V886-03 — Visual difference is insufficient to establish action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

medium_potential

**Affected games**

blarglike

**Evidence**

S-02 reports zero confirmed player identities despite 296 spatial updates. The trace’s action trials record maximum-duration completion without confirming an expected effect; V82-10 marks all 388 measurements uncertain. The supplied evidence does not establish reliable action-to-entity attribution.

**Source**

V10.2.12 run; S-02, action trial events, and V82-10

**Roadmap milestone**

V8.8.6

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

The run did not establish input-grounded identity or confirmed action/entity relationships, limiting action-effect assessment.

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

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

The objective request began 10.26s after the first observation; validated objective and actionable guidance arrived at 42.68s. The run’s E-05 check compares those delays with 15s objective and 20s guidance targets. The benchmark completed with a normalized score of 0.0, but one run does not establish that initialization latency caused the score.

**Source**

V10.2.12 run blarg_v10212_compact_objective_indicators_60s; E-05 and F1-01

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The supplied evidence establishes late initialization, not its implementation cause or causal effect on score.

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

### V887-01 — Objective indicator discovery does not reach healthy measurement and reward learning

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

V82-01 through V82-04 report one valid indicator discovery and 388 internally consistent measurements, but V82-05 through V82-07 report no attributed rewards or learning updates. V82-10 reports 388 uncertain measurements and no reward events. This run does not establish whether the indicator signal was accurate or why attribution did not occur.

**Source**

V10.2.12 run; V82-01–V82-07 and V82-10

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Measurement records exist, but the evidence package does not establish reward attribution or learning influence.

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

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

Unlike the historical issue description, this run records 388 indicator measurements and one valid discovery. However, it records no attributed reward events or learning updates, and the measurements are all marked uncertain by V82-10.

**Source**

ABTI issue register V889-03; V10.2.12 V82-01–V82-10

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

The historical no-measurement symptom is not reproduced; reward attribution and measurement certainty remain unresolved in this run.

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

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

medium_potential

**Affected games**

blarglike

**Evidence**

T-05 reports 172 recommendations, 4 changed CPU decisions, and 0 outcomes. The supplied decision windows mostly say recommendations were rejected without an execution outcome. One title-screen recommendation changed the selected action, but no attributable objective outcome is supplied.

**Source**

V10.2.12 run; T-05 and component_decision_windows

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

Unresolved. The trace shows limited influence and missing outcome attribution; it does not establish whether the recommendations were appropriate or effective in gameplay.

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

### V889-04 — ABTI tactical influence and action outcome accounting remains incomplete

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

medium_potential

**Affected games**

blarglike

**Evidence**

The run reports 297 CPU opportunities, 297 selected decisions, 271 dispatched and completed actions, and zero accounting faults. T-05 separately reports four tactical changes and zero attributable outcomes.

**Source**

ABTI issue register V889-04; V10.2.12 R-12 and T-05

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

Deterministic action accounting reconciles, while tactical outcome attribution remains absent; the evidence does not identify a functional accounting defect.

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

### V889-01 — Stagnation ends CPU action trials and can cancel execution

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F9

**Functional groups**

G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Evidence**

The register records historical stagnation-driven trial endings and cancellations. In this run, visible CPU trials at observations 40, 48, and 56 ended at maximum duration; the supplied evidence does not report a stagnation-driven cancellation. Current-run execution errors and decision timeouts are both zero.

**Source**

ABTI issue register V889-01; V10.2.12 R-05 and supplied action-trial events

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

The historical defect is recorded as corrected in code, but this run does not verify the correction or show a recurrence.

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
