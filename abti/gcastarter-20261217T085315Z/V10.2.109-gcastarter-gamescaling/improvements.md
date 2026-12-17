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

### G4-long-inter-dispatch-gap — Long physical dispatch gaps have unresolved cause

**Consolidated issue IDs**

G4-long-inter-dispatch-gap

**Related findings / functional areas / groups**

cavebots:long_inter_dispatch_gap, off_line:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

cavebots, off_line

**Trace evidence**

Cavebots reports 40 inter-dispatch gaps over one second and a maximum 5.4-second gap; Off Line reports 17 and a maximum 6.0 seconds. Findings cite Cavebots event IDs 9074faf6143446dead88ef33db1c4a17, 3c51ac18365947b0907b7131a77bcb3c, d44a9276650840d68158515808df80d5, e01193f809e14ca3bdfbbbc0d7e2cf95, 2793860837644303b8c8e0d7a620f259, 998229939db943afb4da9314cfe6e1e5, a066f379b1324f7b998442ce38eeb149; Off Line event IDs 175c7f8ea94a4242aeb0868398523157, 2e2399cd31ab47bb9d6b8278102f1fa6, 6858974273ef4164a30dae8ff1486b57, 1dfac3019e5a4bdb8021a4d6a0cbc43b, 21469c47c1994ef99e97a942fc8f4c7a, 3d0d79104fc144c387694f891ea80b0d, 0b8b032106154235bb2bc062a5170c03, df33b2f917cd4d5fa22ff81ee8185d2a. Supplied evidence does not establish whether a confirmed held action spans these gaps or whether decision logic returned wait/suppressed an executable action.

**Source functions**

Supplied ABTI functional_diagnostics G4 and findings; no repository source paths or function/line references were supplied.

**Root cause**

Unresolved: dispatch-gap evidence alone does not show whether an action remained physically held or an executable action was omitted.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### G3-visual-quality-assessment — Reusable behavior outcomes lack visual assessment evidence

**Consolidated issue IDs**

G3-visual-quality-assessment

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed, blarglike:visual_quality_not_assessed, cavebots:visual_quality_not_assessed, off_line:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F4, F7, F8

**Functional groups**

G2, G3, G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The G3 findings report 1,172, 1,308, 1,228 and 1,353 behavior transitions respectively, but zero reusable-behavior candidates, CPU-selected observations, sampled windows, or pre/post screenshot pairs. Findings cite event IDs 1bc144e29de24fdc96f9cd3eeaaa7839, f2c2dfee406d463aa5b648344e9c0a62, a1a6c3999b9a4a73acd04e2cb71cbffd, 39e1d78972774246998afcf22edf41ca (Asteroid); ac333c459a1644b2a37dfd827a28a4e6, ca0adc2477d94d42b5abac4d5c7381f9, 37ddad750910420db075769a915cca85, e21713631b4e46a5ac04fc2fcc1abb1e (Blarglike); 88012538db444050bc73c89fd0067bab, 5ecc6c00ecda4f31bb6b0dc2d276de8f, 162d830ebb0e4ec4ab4cfd6318720e95, c5ee8bded8154595bf27bffb26a50715 (Cavebots); b7ff7666e9c94421beaf614bb74d6cf5, 301f27404ad84bf683a77089d4ec6ea0, 6e0b22d127634c8485825666580f7455, bdb92a5e14f24fe8989b6a819d2f9158 (Off Line). component_decision_windows and attached_visual_evidence are empty, so no behavior can be judged.

**Source functions**

Artifact root gcastarter-20261217T085315Z: supplied event IDs and referenced screenshot files. Runtime evidence aggregation is in tools/abti/analysis.py::_functional_diagnostics (around lines 1727 and 2451–2870), which separately correlates behavior.lifecycle, cpu.action_selection, arbitration, input.dispatched, progress/completion, and sampled visual pairs. Visual-window selection is in tools/abti/analysis.py::_component_trace_windows (around line 3967). Regression coverage includes tests/test_abti_functional.py::test_reusable_behavior_pipeline_correlates_candidate_selection_dispatch_and_progress and ::test_visual_assessment_budget_prioritizes_reusable_behavior_transitions.

**Root cause**

Confirmed evidence gap: the retained representative windows are startup or generic decision samples, not trace-linked reusable-behavior windows with matched candidate, arbitration, dispatch, and post-action evidence. The artifact evidence supplied cannot distinguish whether reusable behaviors were unavailable, not selected, rejected in arbitration, or executed. The screenshot pair inspected supports that conclusion only for the Asteroid Capitalist startup window; the rest of the episodes remain unresolved.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7", "F8"], "justification": "No runtime defect is demonstrated. The evidence confirms that the indexed samples are inadequate to determine behavior availability, arbitration, dispatch, or progress; retain the investigation pending behavior-linked representative windows.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For the next evidence collection or analysis pass, select actual reusable-behavior lifecycle/CPU-selection observations, then retain the same observation's candidate IDs, arbitration outcome and reason, execution ID, confirmed input.dispatched event, and exact pre/post screenshots. Ensure the visual-assessment budget samples these windows and reports any missing link explicitly. No policy change is justified by this artifact.

**Regression test**

Add or extend a deterministic ABTI fixture covering candidate_available → CPU selected → final arbitration → physical dispatch → progress, with exact observation/candidate/trial/execution correlation and retained pre/post screenshot references. Include negative fixtures for unavailable candidates, arbitration rejection, and missing dispatch or screenshot evidence; assert the pipeline labels each stage separately and never infers execution or visual progress from transition counts.

**Measurable acceptance criteria**

On a retained artifact or deterministic fixture, each sampled behavior window identifies candidate availability, CPU selection, final arbitration outcome, and confirmed physical dispatch by correlated IDs; where dispatch is confirmed, both exact pre/post screenshot references resolve. Report per-stage counts and explicit missing-evidence reasons. Visual judgment remains inconclusive when either screenshot or the trace link is absent.

**Remaining uncertainties**

No complete candidate/arbitration/dispatch lifecycle window was present in the supplied compact index. The inspected Asteroid Capitalist frames are startup screens, and the supplied trace IDs are not proof that candidate events were absent elsewhere in the episodes. No semantic behavior effectiveness or causal outcome classification is supported.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 1172 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1308 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1228 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 1353 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1172.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1308.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1228.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1353.
