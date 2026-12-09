# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (6)

**Counts by severity**

high (2), medium (4)

**Counts by target version**

Unresolved (6)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10-IDENTITY-01 — Player identity and position remain unresolved in spatial state

**Consolidated issue IDs**

V10-IDENTITY-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F6

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The G2 summary reports 297 spatial snapshots but null player position and identity confidence 0 in its summarized state. S-02 separately records four motion-based identity confirmations, while the finding `blarglike:player_identity_unresolved` reports unresolved identity at frequency 297. These signals do not establish whether reacquisition failed continuously or only in the summarized state.

**Source functions**

ABTI evidence in the supplied run: S-02; functional diagnostics G2; finding `blarglike:player_identity_unresolved`. `docs/roadmap.md` revision 2.31 identifies V10.2.31 identity matching work, but the supplied evidence has no source function or line references.

**Root cause**

The evidence conflicts between intermittent motion-based confirmations and unresolved spatial position; the failure point is not established.

**Roadmap milestone**

V10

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

### V887-01 — Objective rewards remain unattributed and do not update CPU learning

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

The run produced 51 objective reward events, 0 attributed rewards, and 0 objective-learning updates. The trace also records one reward with stop reason `reward_has_no_action_execution_or_trial_link`; V82-05 and V82-06 report insufficient evidence. The earlier V887-01 register entry remains unresolved.

**Source functions**

ABTI evidence in the supplied run: V82-05, V82-06; functional diagnostics G5; `docs/abti-issues.md` entry V887-01. Exact source function or line was not supplied.

**Root cause**

Reward-to-action attribution failure is observed, but the evidence does not establish why rewards lack execution or trial links.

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

### V10-BEHAVIOR-01 — Enabled reusable behavior pipeline produced no behavior candidates

**Consolidated issue IDs**

V10-BEHAVIOR-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F6, F9

**Functional groups**

G3, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Reusable behaviors were enabled, but the G3 diagnostics report zero dynamic candidates in all 298 evaluations, zero reusable-behavior candidate observations, and zero selected reusable behaviors. The 35 behavior transitions were generic discrete-control tests; supplied windows show no behavior candidate available for arbitration.

**Source functions**

ABTI evidence in the supplied run: functional diagnostics G3 and its candidate-pool reconciliations. The supplied evidence has no source function or line references.

**Root cause**

The run establishes that no reusable behavior candidates were produced, but not whether the cause is eligibility, retrieval, or candidate generation.

**Roadmap milestone**

V11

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

### V10-TACTICAL-01 — Tactical recommendations rarely changed CPU selection and lack outcome evidence

**Consolidated issue IDs**

V10-TACTICAL-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

T-05 reports 293 recommendations, one selected, zero changed CPU decisions, two dispatches, and zero outcomes. The supplied tactical windows do not include the recommendation contents, so their state-specific appropriateness cannot be assessed.

**Source functions**

ABTI evidence in the supplied run: T-05 and tactical decision windows at observations `gga-1:blarglike:392`, `400`, `408`, `424`, `920`, `924`, `928`, and `932`. Exact source function or line was not supplied.

**Root cause**

Low observed decision influence and absent outcome attribution are confirmed; recommendation quality and the reason influence remained low are not established.

**Roadmap milestone**

V8.7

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

### V10-TEMPORAL-01 — Indicator temporal consistency check failed once

**Consolidated issue IDs**

V10-TEMPORAL-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F8, F9

**Functional groups**

G2, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

V82-03 reports one invalid temporal-consistency record among 51 reward events, event `b824c462a55d4611bdf4115d6a012787` at observation time 54.4 seconds; duplicate IDs were zero. The supplied evidence does not include the record payload needed to determine which temporal invariant was violated.

**Source functions**

ABTI evidence in the supplied run: V82-03 event `b824c462a55d4611bdf4115d6a012787`; exact repository source function or line was not supplied.

**Root cause**

A single temporal-consistency failure is confirmed, but the invalid ordering or reference is not included in the supplied evidence.

**Roadmap milestone**

V8.2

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

### V887-03 — Strategic guidance had no observed objective progress association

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

E-06 reports 80 applicable guidance events and zero followed by attributed objective progress within the 20-second horizon. Its interpretation explicitly states this is temporal association, not a causal claim. The earlier V887-03 register entry remains unresolved.

**Source functions**

ABTI evidence in the supplied run: E-06; `docs/abti-issues.md` entry V887-03. Exact source function or line was not supplied.

**Root cause**

No guidance-to-progress association was observed, but the evidence does not establish whether guidance was ineffective, not followed, or progress was not attributable.

**Roadmap milestone**

V8.7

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 35 | 13 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; confirmed_execution_not_linked_to_decision=2; not_sampled_within_assessment_budget=22.
