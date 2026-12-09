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

### V887-01 — Objective rewards remain unattributed to actions

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run recorded 56 objective rewards and 238 valid indicator measurements, but zero attributed rewards and zero objective-learning updates. The reward pipeline recorded `reward_has_no_action_execution_or_trial_link` once. E-06 found 0/89 applicable guidance events followed by attributable progress; this is temporal association evidence, not proof of cause. Relevant events include `reward.objective_event` 58fa5655a65a476f9ddb04fdd0e92e93 at observation gga-1:blarglike:1124 and 573b60b6492046b3b5966400265cabe1 at observation gga-1:blarglike:960.

**Source functions**

Supplied ABTI evidence; prior issue details in docs/abti-issues.md (V887-01). No function-level source reference was supplied.

**Root cause**

The run establishes missing action/trial links, but does not establish why the links were absent or whether the attribution path, event timing, or available execution evidence caused the gap. A functional defect cannot yet be assigned to a specific implementation component.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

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

### V887-03 — Strategic guidance has no attributed progress evidence

**Consolidated issue IDs**

V887-03

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 observed 89 applicable guidance events and zero followed by attributable objective progress within 20 seconds. Its 32 reported associations contain no objective-progress events. The analysis explicitly describes these as temporal associations and makes no causal claim. The run completed with raw score 1 and normalized score 0.0.

**Source functions**

Supplied ABTI evidence; prior issue details in docs/abti-issues.md (V887-03). No function-level source reference was supplied.

**Root cause**

No attributable progress evidence was available to judge guidance effectiveness. The run does not establish whether guidance was poor, not followed, or whether reward-to-action attribution failed upstream.

**Roadmap milestone**

V8.8.5

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 7 / 86 | 24 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=14; assessment_returned_unclear=1; not_sampled_within_assessment_budget=64.
