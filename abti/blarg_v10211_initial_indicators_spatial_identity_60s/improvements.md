# Improvements

**Counts by category**

CAPABILITY_GAP (2), INVESTIGATION (2), OPTIMIZATION (1)

**Counts by severity**

high (3), medium (2)

**Counts by target version**

Unresolved (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V886-03 — Visual difference does not establish action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Evidence**

The supplied trace includes visual-change measurements after CPU input, but reports no objective progress, tracked entity changes, or causal attribution. The run recorded zero objective reward events and zero attributed rewards; 135 indicator measurements were uncertain.

**Source**

T-05, V82-05, V82-10; action-effect record linked to observation gga-1:blarglike:52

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

The run does not establish reliable objective or entity-linked action effects, so visual change alone cannot support a stronger effectiveness claim.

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

### V889-05 — Tactical recommendations lack attributable outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

medium_potential

**Affected games**

Blarglike

**Evidence**

T-05 reports 139 recommendations, 120 selected, 9 changed CPU decisions, and zero outcomes. The available rejected recommendations have no recommendation-specific execution outcome.

**Source**

T-05; supplied tactical decision windows for observations gga-1:blarglike:40, :48, :52, :60, and :68

**Roadmap milestone**

V8.8.9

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

Recommendation influence is recorded, but this run does not establish whether tactical choices improve gameplay outcomes.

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

Blarglike

**Evidence**

The first committed objective was recorded at 61.76 seconds. Validated objective and actionable guidance delays were each about 61.48 seconds, against roadmap targets of 15 and 20 seconds. The run ended with an aggregate score of 0.0, but this single episode does not establish that initialization delay caused the score.

**Source**

E-04, E-05; run blarg_v10211_initial_indicators_spatial_identity_60s

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; the evidence establishes late initialization but does not establish why it occurred.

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

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Functional groups**

G3, G5

**Expected normalized-score impact (qualitative)**

medium_potential

**Affected games**

Blarglike

**Evidence**

The current run scored 0.0, matching the compatible V10.2.10 reference. A historical V10.2 run scored 0.1121 on Blarglike, but is explicitly incompatible. This run alone does not establish a regression cause.

**Source**

Benchmark references and per-game score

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

Unresolved; the compatible comparison shows no score change, and the historical comparison is not controlled.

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

### V889-04 — ABTI decision window conflicts with its referenced decision event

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

Blarglike

**Evidence**

The component window is labeled observation gga-1:blarglike:164, but its referenced agent.decision event has payload observation_id gga-1:blarglike:932 and source frame 932. The window also associates screenshots from frames 164 and 168. This conflicts with the supplied event data and makes that strategic decision window unreliable.

**Source**

Component decision window; event 5eaa1a97dab9463cb459733987fd6e54

**Roadmap milestone**

V8.8.9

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

Unresolved mismatch between the decision-window observation and the referenced event's payload and screenshot pair.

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
