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

### V102-01 — Reusable behavior selections fail to produce observable objective progress

**Consolidated issue IDs**

V102-01

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour, blarglike:reusable_behavior_not_arbitrated

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F3, F5, F6, F7, F8, F9

**Functional groups**

G2, G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

In the 60-second run, reusable behaviors were available in 132 candidate records, CPU-selected 23 times, finalized 22 times, and physically dispatched 22 times; zero progress or completion outcomes were recorded. Example: at observation gga-1:blarglike:1028, the follow_path behavior scored 0.615 but was not selected; CPU chose approach-target candidate action:semantic:approach:resource:pink_flower:entity:13e79da55d:pink_flower:2 instead (event 2d2f4d13495840af89ade7ae3c98283d). At observation gga-1:blarglike:640, CPU selected follow_path, dispatched it, and the paired frames show no clear progress (selection event 60d3e93a7de24bf492467d4732a944fc; observations gga-1:blarglike:640 and gga-1:blarglike:644). The episode ended with raw score 2 and normalized score 0.0011098779; the compatible V10.2.48 comparison was equal, while the historical V10.2 comparison is incompatible.

**Source functions**

Artifact trace: data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/trace.jsonl. Runtime source functions: harnesses/hybrid.py::_trace_behavior_dispatches records matched physical inputs; the CPU selection and behavior lifecycle emission are in the CPU decision path around lines 4690–4740. agents/gga_adapter.py emits input.dispatched and action.execution_feedback around line 952. These functions establish selection and dispatch evidence, but the reviewed evidence does not tie the observed movement or lack of nutrient collection to a specific action outcome.

**Root cause**

The evidence narrows the repeated zero-reward pattern for the 688 selection: CPU selection and final arbitration agreed, physical input was dispatched, and visible movement occurred, but no nutrient was collected in the inspected interval. That rules out arbitration suppression and missing dispatch for this sample. It does not establish why the movement failed to collect the flower or explain the whole run. For the 640 selection, dispatch is confirmed but the cited paired frame is unavailable here. The 1028 record shows CPU selecting another candidate, but does not establish that the rejected follow_path would have produced progress. No root cause spanning the reported zero-progress pattern is established; outcome attribution remains incomplete.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F5", "F6", "F7", "F8", "F9"], "justification": "The investigation resolves part of the requested arbitration-versus-dispatch question for one selected behavior: arbitration preserved it, it was dispatched, and visible movement followed without recorded reward in the reviewed interval. Evidence is insufficient to assign a general functional defect or to justify a V11 association. This is a proposal only and does not change the persistent register.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

For a future corrective change, trace an explicit per-observation final-arbitration record linking the CPU-selected candidate, final selected owner/candidate, execution ID, dispatch, and bounded post-action visual outcome. Preserve rejected candidate IDs and their rejection/suppression reasons. For objective-specific behaviors, record whether the target moved, was reached, disappeared, or yielded reward within a defined observation window. This would distinguish selection quality from execution and attribution without inferring counterfactual outcomes.

**Regression test**

Add focused trace-analysis regressions using synthetic sequences for: behavior candidate selected and dispatched with observed progress; candidate selected but superseded by arbitration; candidate dispatched with movement but no objective reward; and behavior candidate rejected in favor of another CPU candidate. Assert that each case retains candidate/trial/observation/execution correlations and classifies unknown outcomes as inconclusive. No test was run during this read-only investigation.

**Measurable acceptance criteria**

A retained trace regression must show, for each behavior candidate, the final selected candidate and owner, arbitration result/reason, dispatched action sequence and execution IDs, plus post-action observation IDs and outcome predicates. Cases with missing screenshots or reward attribution must remain inconclusive. At least 95% of selected behavior trials in a subsequent benchmark should have a trace-linked final arbitration and dispatch result; at least 90% should have a bounded post-action outcome or an explicit unavailable-evidence reason. Gameplay impact remains unvalidated until benchmarked.

**Remaining uncertainties**

The evidence package identifies additional trace event IDs, including 899e0c82c93044b8baf84ea8e4a038fd, 2d8fd388adac48588cb214c27640b74b, and 69920ea8f09d42dab939a4bd14fa5653, but their exact contents were not independently retrieved in this investigation. The supplied index references a 0.615 score for follow_path at observation 1028, whereas the inspected 640 CPU event records follow_path at 0.65; these are distinct observations and scores. The 640-to-644 screenshot pair is unavailable in the supplied screenshot references. The rationale/targeting quality of the dispatched behaviors, causal relation between movement and input, and reward attribution remain unproven.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 132 | 23 | 22 | 124 | 0 | 7 / 97 | 24 | 4 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=14; assessment_returned_unclear=2; not_sampled_within_assessment_budget=74.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:932`: reported `0`, score evidence lists 1 behavior candidates; refs: 5b599366db9c4973a5c987a933d9f23d, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:932`: reported `0`, score evidence lists 1 behavior candidates; refs: 4318f81d2c124386ac3dd98003ccbbdf, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1012`: reported `0`, score evidence lists 1 behavior candidates; refs: 41a5ed9d90814505a0d6ef3f5f077a27, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1012`: reported `0`, score evidence lists 1 behavior candidates; refs: f0c6e85d6c044f72b3357e15a5a7bce2, action:semantic:behavior:follow_path:region:primary:general.
