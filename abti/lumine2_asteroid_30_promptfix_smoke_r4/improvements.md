# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

high (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### asteroid_capitalist:long_inter_dispatch_gap — Long gaps between physical action dispatches

**Consolidated issue IDs**

asteroid_capitalist:long_inter_dispatch_gap

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

The 30-second episode scored 0.0 and recorded four inter-dispatch gaps over 1 second, a maximum gap of 10.0 seconds, 65 selected decisions, 6 dispatched actions, 0 completed actions, 28 physical inputs, and 7 decision timeouts. The trace reports 65 executions started and no terminal execution events, so it does not establish whether actions were held through the gaps or whether executable actions were suppressed. Exact finding evidence event IDs: 9e84be6d787a439d8cfe1682a77b5ced, f4de94f6afcd4b5e99898c17f5cb0e8e, a263543b806d43e68edd1fd40bfa5b79, d7df3748359e411cbb6ee2da1a0eb971, dfb58d09fe614eacaa00756ba4f1e503, 689d2155387347c093f7fe60e78ee1a1, 78b9ebedd1f240108e97216a5a9eda14, 61a5c543d39e490fa5e7be8a173c3dae. R-13 independently reports no terminal action execution evidence.

**Source functions**

Supplied ABTI finding `asteroid_capitalist:long_inter_dispatch_gap` and checks R-12/R-13; no repository source reference was supplied.

**Root cause**

Unresolved: available evidence does not show whether a held action spans the gaps, or whether execution was interrupted or failed to produce terminal telemetry.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### asteroid_capitalist:visual_quality_not_assessed — Selected behavior visual outcomes were not assessed

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

ABTI reports 60 behavior transitions and 60 selected behaviors, but no reusable-behavior candidate observations or CPU-selected observations were sampled; zero assessment windows had paired screenshots. The supplied behavior-window list and attached visual evidence are empty, so selection and evaluator score cannot establish behavior effectiveness. Exact finding evidence event IDs: 169f8329ac1740a3a8d556dd836c96a1, fc47d835ab8a4289868bcca3444f57c1, 1f3656a9a32a49ae975e8fecda2f7e0c, e4d980a993094b989477842c08203ac5.

**Source functions**

Supplied ABTI finding `asteroid_capitalist:visual_quality_not_assessed`; no repository source reference was supplied.

**Root cause**

The run did not retain or sample exact pre-action and post-action screenshot pairs for representative behavior windows.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 60 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=60.
