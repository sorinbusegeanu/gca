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

### blarglike:long_inter_dispatch_gap — Repeated long gaps between physical action dispatches

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

ABTI R-09 reports three starvation windows: 0.8–15.0 s (observations gga-1:blarglike:16–292; event b25da4fdf9d74fee85d3e1ab5f136ea4), 15.4–26.4 s (observations :308–520; event 252e4b2165714fec8470b6fc9ebeb91d), and 45.6–54.0 s (observations :912–1068; event 223fe3c0760a4828b2f15ef518ee0d17). R-05 records 41 decision timeouts, while R-12 reports 120 selected decisions, 25 dispatched actions, and 7 completed actions. The run scored 0.0. These totals establish gaps and timeouts but do not establish why actions were not dispatched throughout each window.

**Source functions**

agents/gga_adapter.py:_wait_future (lines 932–937), official decision timeout and skip path (lines 1595–1618); agents/lumine2.py:Lumine2Policy.decide (lines 295–369).

**Root cause**

Unresolved. Timeouts and a 200 ms decision budget are observed, but available evidence does not attribute the long dispatch gaps to timeout handling, empty actions, delayed inference, or another cause.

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

### blarglike:visual_quality_not_assessed — Selected behavior outcomes lack visual assessment evidence

**Consolidated issue IDs**

blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F6, F8

**Functional groups**

G2, G3, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

ABTI G3 records 34 behavior transitions and selected-behavior entries, but zero reusable-behavior candidates, zero sampled assessments, and zero windows with retained pre/post screenshots. The supplied component_decision_windows and attached_visual_evidence are empty. Thus the run does not establish candidate availability, CPU selection, final arbitration, physical dispatch, or visual progress for these behavior transitions. The run's zero evaluator score is not evidence of a particular behavior's quality.

**Source functions**

data/experiments/V10.2.64-lumine2/lumine2_blarglike_60_seed67_corrected2/abti/lumine_protocol_fix/staged-investigation/evidence-package.json; no behavior decision event or paired screenshot references were supplied.

**Root cause**

Evidence is insufficient to determine whether reusable behaviors were available or executed; the profile explicitly disables reusable_behaviors and dynamic_cpu_candidates, and no decision windows or visual pairs were retained in the supplied assessment evidence.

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 34 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=34.
