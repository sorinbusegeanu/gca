# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (1)

**Counts by severity**

high (1)

**Counts by target version**

Unresolved (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V886-03 — Repeated discrete-control trials show little visible progress

**Consolidated issue IDs**

V886-03

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Across the supplied windows, CPU selections repeatedly test Arrow keys with 0.05-second presses. In the supplied screenshot pairs, the robot position appears unchanged between frames 168/172, 276/280, and 1124/1128; later frames show battery depletion and score remaining 1. Yet selection, dispatch, and apparent lack of movement do not establish whether this is incorrect action-effect attribution, game timing, or ineffective policy. Dynamic candidate evaluation reports zero candidates in these examples. The run’s objective reward pipeline recorded 133 objective events but zero attributed rewards or learning updates; ABTI finding blarglike:objective_reward_unattributed supports that evidence gap.

**Source functions**

harnesses/cpu/behaviors.py; harnesses/cpu/adaptive_explorer.py; tools/abti/analysis.py (exact function/line references unavailable in supplied evidence). Trace events: cpu.action_selection c75770f9da184fdb89e5a2eb5b9549b4 at observation gga-1:blarglike:1124; 296ad7b6eabd4e75b4c7737b2c8ec06e at gga-1:blarglike:168; 030b6f86c6614299a66eb266624128ff at gga-1:blarglike:276. Dispatch and feedback for the first pair: execution 745f41bc5158492b81382f9c563416ad, associated observation gga-1:blarglike:1124; other provided windows similarly record completed CPU feedback. Objective-reward finding references include bee636e55b1d4166bd130e15a63d4f80 and a706848d885445efa146e4ceed57401b.

**Root cause**

Unresolved whether the repeated control tests are ineffective choices or whether the observed lack of movement reflects game mechanics, timing, or missing action-effect attribution. The visual pairs and trace support investigating the repeated behavior and reward attribution, but do not establish a specific implementation defect.

**Roadmap milestone**

V8.3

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 5 / 43 | 12 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=8; assessment_returned_unclear=1; not_sampled_within_assessment_budget=29.
