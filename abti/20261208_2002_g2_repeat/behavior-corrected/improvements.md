# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

high (2), low (1), medium (2)

**Counts by target version**

Unresolved (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V8.8.9-NEW-01 — CPU control testing repeatedly selects short probes without confirmed benefit

**Consolidated issue IDs**

V8.8.9-NEW-01

**Related findings / functional areas / groups**



**Category**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F2, F4, F7, F9

**Functional groups**

G2, G3, G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

At observation gga-1:blarglike:160, CPU selection event eb1ebcbf904f4532b6b109bdef23441c chose ArrowLeft for a 50 ms probe; execution 3d6621961a0d41c685de2c0bbd9f1548 links screenshots at frames 160 and 164. At gga-1:blarglike:404, event 8879ae2c8a5e4bab8c28a1d7c362d59c selected a 50 ms ArrowRight probe and execution 343c7dba27e54f97883b7822655996dc links frames 404 and 408. In both image pairs the player remains in the same region and the score is unchanged; the player appears near or against maze walls. Candidate availability, CPU selection, and physical execution are recorded, but final arbitration is not separately established in the supplied window. These probes did not demonstrate useful progress in the retained frames.

**Source functions**

harnesses/cpu/spatial.py (candidate scoring); tools/abti/analysis.py (behavior windows); docs/abti-issues.md (issue register)

**Root cause**

The CPU exploration policy assigns novelty reward to short discrete-control tests even when the screenshots show no useful change; this is an effectiveness opportunity, not a demonstrated contract violation.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

not_required

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Required investigations

### V887-01 — Objective reward changes are not attributed to actions

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Trace evidence**

The run recorded 103 objective reward events and 32 reward-change samples, but zero attributed rewards and zero learning updates (G5). E-06 found 0/88 applicable strategic guidance events followed by attributed progress. Events 5bdefc5e564f45328ee54f1522e5fdde and 87d59879e8184861ad89104028cbc161 are representative objective reward evidence. The run does not establish whether the missing links are caused by attribution logic, unavailable action-trial linkage, or this game's reward indicators.

**Source functions**

tools/abti/analysis.py (objective reward attribution and E-06 analysis); docs/abti-issues.md (V887-01)

**Root cause**

Unresolved: objective changes lack a confirmed link to a physical action, action trial, or learning update in this trace.

**Roadmap milestone**

V8.8.7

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

### V889-04 — Long inter-dispatch gaps and interrupted gameplay need causal interpretation

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Trace evidence**

There were five inter-dispatch gaps exceeding one second, five gameplay interruptions, and a maximum gap of 5.2 seconds (G4). The aggregate action totals report 251 dispatched and completed actions with no execution errors, while R-09 and R-10 passed. The supplied evidence does not show whether a held action covered these gaps or whether the decision path suppressed an executable action. Representative gap-related events include d2aaab6caa794a989e0a25d1e74e2fd0 and 195110108e0240ecb12ab6d12bc980ce.

**Source functions**

tools/abti/analysis.py (G4 long-gap finding); docs/abti-issues.md (V889-04)

**Root cause**

Unresolved: trace identifies gaps but does not establish whether they reflect an active held action, intentional lifecycle interruption, or a missed action opportunity.

**Roadmap milestone**

V8.8.9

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

### V10-01 — Spatial planning candidates can be selected without demonstrated objective progress

**Consolidated issue IDs**

V10-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F6, F7, F8

**Functional groups**

G2, G3, G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

At observation gga-1:blarglike:652, cpu.action_selection event 5791d5b32142405f816a5cde8fc4053a selected a spatial-plan wait candidate with predicted progress of -39.14 px. No execution is linked to that decision, so its realized outcome cannot be assessed. At gga-1:blarglike:500, event 208f1353afd547248cf5f062fe995236 selected a spatial-plan up candidate with predicted progress of 11.19 px, but the supplied behavioral window does not independently establish final arbitration and physical dispatch for that selection. Visual screenshots show the robot and maze but do not, by themselves, establish the planner's target or the selected action's counterfactual appropriateness.

**Source functions**

harnesses/cpu/spatial.py (spatial candidate generation and scoring; exact line not supplied); tools/abti/analysis.py (G3 behavior assessment)

**Root cause**

Unresolved: evidence shows predicted progress and CPU selection, but does not establish complete arbitration, dispatch, or attributable progress for the sampled decisions.

**Roadmap milestone**

V10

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

### V8.8.9-NEW-02 — Model inference failure and response rejection reduce strategic availability

**Consolidated issue IDs**

V8.8.9-NEW-02

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

R-06 reports one failed request, with 5 submitted and 4 completed requests. The rejection-reason totals include one expired response and one response_parse_error:invalid situation. Event c9e911c60b06447187d5260d1616e4de records the failed request. The 60-second run scored 2, but no evidence isolates the score effect of these request failures from CPU behavior or game dynamics.

**Source functions**

tools/abti/checks.py (R-06); harnesses/hybrid.py (strategic request and response handling; exact line not supplied)

**Root cause**

The trace confirms one request failure and one rejected response, but does not establish the underlying transport or contract cause, nor their gameplay effect.

**Roadmap milestone**

V8.8.9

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 7 / 107 | 21 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=6; not_sampled_within_assessment_budget=86.
