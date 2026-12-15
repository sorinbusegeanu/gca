# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

medium (2)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### asteroid_capitalist:long_inter_dispatch_gap — Cause of long physical-dispatch gaps is unresolved

**Consolidated issue IDs**

asteroid_capitalist:long_inter_dispatch_gap

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**



**Functional groups**



**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

Three inter-dispatch gaps exceeded 1 second; the maximum was 9.8 seconds. The run recorded 65 CPU opportunities and selections, 7 dispatched actions, 146 physical input events, 0 completed actions, and no terminal execution events. The supplied evidence does not show whether a held action spanned the gaps or whether the decision path returned wait or suppressed an executable action. Evidence event IDs: 371ed9b92d184b5e9b339df38d2b510b, de351883f06542a5a2bf7ac3fc8c7e18, ad0aec093b2e4acf9f776548ba252df1, 4833b2bfc3554207b3ed932427eb6bd2, f9987a4491be4a25a415ec873c4a3d2b, 02a8c4ffd32d4389914965f735d36464.

**Source functions**

Repository-relative source file and function/line references were not included in the supplied evidence.

**Root cause**

Unresolved: the trace summary does not reconcile the gaps with confirmed held-action intervals or the decision and dispatch path.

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



**Functional groups**



**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

The finding reports 42 behavior transitions and 42 selected behaviors, but 0 reusable-behavior candidate observations, 0 CPU-selected observations, and 0 sampled assessment windows. The supplied component_decision_windows and attached_visual_evidence are empty, so no exact behavior decision event, outcome observation, or pre/post screenshot pair is available for visual judgment. Finding references: 287c1d697bd545439fd0e20294baf2a8, 42bf739cf3604e5fa87b54150f829305, 3bfec67d899e46dbb5496c85952d24cc, 31ac827ed135474896c58b3fb8e49f5f.

**Source functions**

Repository-relative source file and function/line references were not included in the supplied evidence.

**Root cause**

The supplied artifact summary does not retain assessment windows or linked screenshots for the selected behaviors; behavior quality and outcome therefore remain unknown.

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 42 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=42.
