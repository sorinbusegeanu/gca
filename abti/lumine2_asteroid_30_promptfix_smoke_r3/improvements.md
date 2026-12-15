# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

high (1), low (1), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### NEW-02 — Six long inter-dispatch gaps lack evidence explaining whether actionable input continued

**Consolidated issue IDs**

NEW-02

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

The G4 finding asteroid_capitalist:long_inter_dispatch_gap reports six gaps over one second and a maximum gap of 5.2 seconds. Its evidence references are 2cf566e6e52241febf2dff7e700c66e5, 435c2939a40c411babf1fbe1da953d65, 60f9be4e48a948d6ac4a03e20514963f, aff9f6bd09ef41cd9c93bd420962d487, 7be2a398ddeb4df28220dd71cc550321, 05c6eb13d6ba41c483fc26f7fa36febb, fac23ac136724220a798f2ab71c14fdb, df36848c34b546ac96d1526419ed800e. The evidence does not establish whether a confirmed held action spanned these gaps.

**Source functions**

Not established by supplied evidence; repository-relative implementation references were not supplied.

**Root cause**

Unresolved. The gaps are observed, but available evidence does not show whether they represent a wait/suppressed action or an action that remained physically held.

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

### NEW-01 — Dispatched actions have no terminal execution evidence and no recorded completions

**Consolidated issue IDs**

NEW-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

ABTI R-12 reports 64 selected CPU decisions, 12 dispatched actions, 0 completed actions, and 0 effective actions. R-13 reports 64 executions started and no terminal executions. R-05 records nine timeout/error event IDs: 631b00005a1e4121b83a35fdebc5bfbc, 09cd7b119bae4b01a23b6f1ecfe46f41, 91879e1bb4b04fb3833e70152d8d6462, d4f5925662b440409f5d5468d957f4cf, 9551ea96885e4f6bbab969665722106f, 0f8962dff5af4bb88e2151f657240093, b4b6a502c365458dbaabb8d7205a55e2, d1853e45ffdb4d82a0e4270089f6ba5d, e1ec9272f7694bfe873d09465d60d0ec. The trace reports 125 physical inputs but does not provide terminal execution evidence linking them to completed commands.

**Source functions**

Not established by supplied evidence; repository-relative implementation references were not supplied.

**Root cause**

Unresolved. The available counters show missing terminal feedback and long dispatch gaps, but do not distinguish trace instrumentation loss, cancellation, unfinished execution, or an execution-path defect.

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

### NEW-03 — Behavior decision outcomes cannot be visually assessed from supplied windows

**Consolidated issue IDs**

NEW-03

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

The supplied component_decision_windows and attached_visual_evidence are empty. The G3 finding asteroid_capitalist:visual_quality_not_assessed reports 61 behavior transitions but zero reusable-behavior candidate observations, zero sampled assessments, and zero windows with pre/post screenshots. The selected-behavior samples contain event_id, behavior, behavior_type, target, and expected_effect as None. No exact decision or observation IDs or action screenshot pairs are supplied.

**Source functions**

Not established by supplied evidence; repository-relative implementation references were not supplied.

**Root cause**

The supplied evidence package contains no decision windows or retained screenshot pairs that establish candidate availability, CPU selection, arbitration, physical dispatch, or observed progress for representative behaviors.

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 61 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=61.
