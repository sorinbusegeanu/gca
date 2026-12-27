# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (1), low (1), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### benchmark:V4.0.0-GCA-Starter:action_accounting — Completed action feedback exceeds selected action count

**Consolidated issue IDs**

benchmark:V4.0.0-GCA-Starter:action_accounting

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

low

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Check R-12 reports 76 selected action decisions and 76 completed execution IDs, but 77 completed actions in aggregate feedback; effective actions are 76. The supplied evidence does not identify the extra completion event or its producer, so it cannot distinguish a telemetry accounting defect from an unrelated completion record.

**Source functions**

`agents/gga_adapter.py::_action_outcome` emits the accepted no-input completion record when `execution_events` is empty (lines 817–838). `tools/abti/runtime_evidence.py::episode_runtime` counts all completed feedback records without filtering out `actual_input=false` or empty execution IDs (around lines 140–142). `tools/abti/checks.py` uses this aggregate in R-12.

**Root cause**

ABTI aggregation counts every `action.execution_feedback` record whose state is completed, including the adapter’s accepted no-input completion sentinel for a skip. This is an aggregation mismatch: the event is not a duplicate selected action or evidence of an extra physical completion.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace resolves the discrepancy to R-12 counting a skip-associated no-input completion as an action. This supports a low-severity accounting defect correction; no authoritative roadmap milestone is established by the supplied evidence.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "V4.0.0-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Adjust action accounting to count completed actionable executions separately from accepted no-input completions. Exclude feedback with `actual_input=false` and no execution ID from the completed-action total used for selected-action reconciliation; retain it in a separately named no-input completion count so the trace remains represented.

**Regression test**

Add a synthetic `episode_runtime`/R-12 regression case with one selected skip and one completed feedback record having `actual_input=false` and an empty execution ID, alongside 76 matched selected/actionable completions. Assert the no-input completion is reported separately, actionable completed count remains 76, and R-12 does not report an excess completion.

**Measurable acceptance criteria**

On the supplied artifact, R-12 reports 76 actionable completed executions against 76 selected action decisions, with 1 separately reported no-input completion and no completion-count excess fault. On synthetic regression data, the same accounting distinction holds; existing feedback with actionable IDs remains counted and matched normally.

**Remaining uncertainties**

The supplied trace and source establish the event type and the counting mismatch. No runtime or gameplay defect is indicated. No screenshot is needed to establish this accounting cause; no semantic gameplay decision assessment is made.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:long_inter_dispatch_gap — Long gaps between physical input dispatches

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The supplied finding reports frequency 75 and high_potential score impact, but explicitly says the gaps need interpretation. The run records 76 effective actions across 249.45 seconds, 129 decision timeouts, and no execution errors. These totals do not establish that the gaps were avoidable or caused by a specific component. Finding evidence references: cf905fbde62d420d8e637e7851e65099, ad5237abd0c44f38a71bc1e4c63c5b1f, 28f00f4f826246dabf3d3e3445ffd8c1, 3593eca7a0494fb28a8e460d4c27d594, 5a284744beca4e6da7ce6dad9cfac6d0, 4319b52286b0437c9d195def096f7693, 87b0ae1995434ee9966adf53afd0f180, 2a13a105c8fb4d5d9432ac94234839fa.

**Source functions**

Relevant trace: data/experiments/V4.0.0-GCA-Starter/v400-blarglike-verified/episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/trace.jsonl, cited rows 3037–3330 and correlated decision/feedback rows inspected selectively. Relevant source candidates: agents/gga_adapter.py::_emit_agent_decision_event and GcaStarterGameplayMixin::_trace_strategic_scheduler_state; the precise delay/suppression-producing function is not established. Screenshot supplied for observation gga-1:blarglike:4516: episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/screenshots/frame-000004516.jpg. No exact pre/post screenshot pair supports a semantic decision assessment.

**Root cause**

Partially resolved: the cited multi-second intervals include time with no confirmed held input after execution completion. The trace rows inspected show a later sequence action being selected, but do not establish why that next decision took several seconds to arrive or whether an executable CPU action was suppressed during the interval. Thus they support an idle decision interval, not a confirmed wait response or suppression defect.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace rules out continued confirmed input for the cited completed intervals, but does not identify whether inference delay, lifecycle suppression, or another scheduler condition caused the idle time. The evidence does not justify reclassifying this as a defect or assigning a roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument each interval from confirmed program completion to the next selected/dispatched action with a bounded reason and timestamps: pending inference, lifecycle ownership/suppression, explicit wait, or no eligible action. Then correct the specific measured branch if it shows an executable action was suppressed or delayed; do not change sequence duration based on these rows alone.

**Regression test**

Add a deterministic regression test around the existing dispatch/decision path: complete a program with held_keys empty, make an executable action available, and verify the next action is dispatched without an unexplained scheduler gap. Add companion cases for a deliberate wait and lifecycle suppression, asserting each emits its distinct reason and that no input is reported held after completion.

**Measurable acceptance criteria**

For the regression cases, every completion-to-next-decision interval is attributed to exactly one reason; available executable actions dispatch within one normal decision cycle, with zero unexplained gaps over 1.0 s. Deliberate waits and lifecycle suppression are separately identified, and completed feedback reports no held keys when the program terminates. Gameplay score impact remains unvalidated absent a benchmark.

**Remaining uncertainties**

Previously established: The evidence does not include a per-interval scheduler reason or proof that an alternative action was eligible during each gap. The screenshot path is available, but no exact pre/post pair was supplied or inspected, so no semantic action-quality conclusion is supported.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### benchmark:V4.0.0-GCA-Starter:profile_model_mismatch — Run model does not match the declared benchmark profile

**Consolidated issue IDs**

benchmark:V4.0.0-GCA-Starter:profile_model_mismatch

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Check B-01 fails because the run used qwen4-35b-a3b-compact while the declared profile expected gpt-6-luna. The run is a custom_game_subset, so the supplied evidence does not establish whether this was an intentional configuration override or a benchmark launch error. The run's score is therefore not a clean profile-matched comparison.

**Source functions**

data/experiments/V4.0.0-GCA-Starter/v400-blarglike-verified/config.json (model, benchmark_scope, model_profile_path, model_profile_sha256); v400-blarglike-verified_r01_01_blarglike.official-runner.log (run completion). No launcher source file or source reference was included in the compact evidence index.

**Root cause**

Unresolved. The artifacts confirm a custom subset run with an explicitly recorded Qwen model and no resolved profile path, but do not establish whether the operator intentionally supplied that configuration or the launcher failed to apply V4.0.0’s registered profile.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The artifacts establish the configuration mismatch but cannot distinguish an intentional override from launcher behavior; retain this as an investigation proposal pending launch provenance.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For custom subset launches, preserve and report the resolved profile plus the source of any model override (CLI, config, environment, or default). Warn or fail when the resolved model differs from the registered profile unless an explicit override is recorded. Do not treat this run as a profile-matched comparison.

**Regression test**

Add launcher tests covering (1) custom subset with no model override resolves to the registered V4.0.0 model, and (2) an explicit Qwen override is preserved and recorded with its provenance. Assert that an unlabelled mismatch is rejected or clearly marked as an override-required configuration error.

**Measurable acceptance criteria**

A repeat custom-subset launch records the registered profile model when no override is given. With an explicit override, its value and provenance appear in the run config and the mismatch is clearly marked. An unlabelled mismatch cannot be reported as profile-matched.

**Remaining uncertainties**

Previously established: No trace event, observation ID, screenshot, launch argument record, or source function is linked to this configuration issue. The supplied trace IDs and screenshots concern other runtime findings and do not establish model-selection intent. No semantic decision assessment is supported or included.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

### blarglike:visual_quality_not_assessed — Reusable behavior outcomes lack visual assessment

**Consolidated issue IDs**

blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The supplied finding reports 152 behavior transitions but zero sampled visual judgments and recommends exact pre/post assessment before a policy change. The sample window for observation gga-1:blarglike:52 includes event 4d9477a6f53e4d7985784c7f1a7cf7ac and retained pre/post frames 52 and 56. Those frames appear unchanged. However, the supplied record does not establish a CPU-selected reusable behavior candidate or unambiguously connect the listed input dispatch event to that decision, so it cannot establish a reusable-behavior defect or optimization.

**Source functions**

Artifact trace: episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/trace.jsonl, exact events listed above. Screenshots: episodes/v400-blarglike-verified_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg, frame-000000060.jpg, and frame-000000072.jpg. No source functions can be identified from the supplied artifact references; source_references is empty.

**Root cause**

The reported zero visual judgments reflects missing assessment coverage: this trace contains at least two assessable, physically linked transitions that the supplied finding did not judge. These samples show visual progress, so they do not establish an ineffective reusable behavior or a policy defect. Source-level cause is unresolved because source_references is empty.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7"], "justification": "The evidence resolves two sample transitions as visually progressing, but does not establish a reusable-behavior defect or an authoritative roadmap association. The broader visual assessment coverage gap remains an investigation finding.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Update the ABTI visual assessment path to count and judge transitions only when candidate selection, final arbitration, verified physical execution, and an exact retained pre/post screenshot pair are linked by observation and execution IDs. Report stage-by-stage coverage and leave transitions missing any required link unjudged; do not recommend a behavior policy change from this finding alone.

**Regression test**

Add a focused regression using trace fixtures for: (1) a fully linked selected CPU behavior with verified physical execution and retained pre/post frames, which must be emitted for visual judgment; (2) an intermediate pending execution such as observation 56, which must not be counted as a completed transition; and (3) missing candidate, arbitration, execution verification, or screenshot linkage, each of which must remain unjudged. Check that the report preserves the relevant trace and screenshot references.

**Measurable acceptance criteria**

On the retained V4.0.0 artifact, the assessment identifies the 52→60 and 60→72 transitions as eligible, links each to its CPU selection, final arbitration, verified execution, and exact screenshots, and records visual progress judgments. The frame-56 pending state is not counted as a completed transition. In fixtures, 100% of fully linked transitions are surfaced for judgment and 0% of incomplete transitions receive a visual judgment.

**Remaining uncertainties**

Previously established: The trace does not establish whether the visual destruction advances the game's scored objective, nor does this two-transition sample support a conclusion about the other reported transitions. Source functions remain unidentified because no source references were supplied.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 152 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_returned_unclear=1; not_sampled_within_assessment_budget=151.
