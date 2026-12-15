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

### V81-02 — Blarglike action starvation and decision timeouts

**Consolidated issue IDs**

V81-02, blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8, F2, F6

**Functional groups**

G4, G5, G2, G3

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-09 records three starvation windows: 0.8–15.0s (observations gga-1:blarglike:16–292; event b25da4fdf9d74fee85d3e1ab5f136ea4), 15.4–26.4s (observations :308–520; event 252e4b2165714fec8470b6fc9ebeb91d), and 45.6–54.0s (observations :912–1068; event 223fe3c0760a4828b2f15ef518ee0d17). R-05 reports 41 decision timeouts, including events afae30595f6c4fcb9a3d49a947290bc2 and c151a74ad6924f809aab1d5147490fd6. R-12 reconciles 120 selected decisions, 25 dispatched actions, 7 completed actions and 251 physical inputs; R-13 has 120 started executions but no terminal execution evidence. The cause linking timeouts, gaps and execution state is not established.

The supplied G3 finding reports 34 behavior transitions but zero reusable-behavior candidates and zero sampled assessment windows. Its evidence references include events b25da4fdf9d74fee85d3e1ab5f136ea4, 04bcb8f4f83c49148730fcb323993306, 89b9a14fb28849ea871ea0d748477564 and dda236ad2e0047c090f626c195af21a0. component_decision_windows and attached_visual_evidence are empty, so no behavior window has paired pre/post screenshots or enough execution evidence for an outcome judgment. Reusable behaviors are disabled in this run.

**Source functions**

Supplied ABTI checks R-05, R-09, R-12 and R-13; artifact episodes/gga-1:blarglike/trace.jsonl. No repository source/function evidence was supplied to ground a source-level cause.

Supplied functional_diagnostics G3 and finding blarglike:visual_quality_not_assessed; evidence-package path data/experiments/V10.2.64-lumine2/lumine2_blarglike_60_seed67_corrected2/abti/lumine_protocol_fix/staged-investigation/evidence-package.json. No repository source/function evidence was supplied.

**Root cause**

Unresolved. Missing terminal execution evidence prevents determining whether gaps followed ongoing actions, cancellations, or decisions that failed to dispatch. The 41 timeouts and 97 valid empty actions are relevant evidence but do not establish the cause of the gaps.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

deferred

**Recommended correction**



**Regression test**



**Measurable acceptance criteria**



**Remaining uncertainties**

Unavailable

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 34 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=34.
