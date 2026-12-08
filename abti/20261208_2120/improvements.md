# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (1)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (1), V10.2.37 (2)

## Current-version corrections

### V889-03 — Objective indicators produced no measurements or attributed rewards

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:no_valid_objective_measurements

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

G5 reports four registered indicators, zero measurements, zero objective rewards, and zero learning updates; all 188 measurement skips cite lifecycle_state_not_applicable:success. E-06 reports 0 of 81 applicable guidance events followed by attributed progress. The run scored 0.0011098779.

**Source functions**

`harnesses/lifecycle.py:37` defines `_SUCCESS`; `harnesses/lifecycle.py:1096-1098` classifies matching text as success. `harnesses/rewards.py:1539-1557` implements lifecycle applicability, defaulting to active and returning `lifecycle_state_not_applicable:<state>`. `harnesses/hybrid.py:4033` passes lifecycle state into the reward pipeline and `harnesses/hybrid.py:4077` emits skip events.

**Root cause**

The skips follow an erroneous lifecycle `success` classification. The reward engine intentionally defaults indicators to lifecycle `active` and rejects other states; its applicability gate is behaving as configured. Lifecycle OCR classification accepts the broad standalone `success` regex, and the trace shows that uncertain-timestamp OCR results were repeatedly treated as success despite no positive active confirmation. The exact OCR text for frames 980/992 and a screenshot of observation 1012 are not retained in the supplied evidence, so the specific OCR misread cannot be confirmed.

**Roadmap milestone**

V8.8.9

**Recommended target version**

V10.2.37

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "The trace attributes all measurement skips to a success lifecycle state, while retained frames show ongoing gameplay and lifecycle evidence reports no positive gameplay confirmation. The active-only measurement gate itself is consistent with configured applicability. A lifecycle correction is warranted, but the precise OCR trigger remains uncertain.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V10.2.37"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Require fresh, current-frame, sufficiently specific terminal evidence before accepting OCR-only success, especially when capture timestamps are uncertain; otherwise preserve an uncertain/active-eligible state and allow the existing indicator applicability and extraction path to run. Keep terminal safeguards and explicit skip reasons. Validate extraction independently with an active-play screenshot replay containing visible indicator anchors.

**Regression test**

Add lifecycle regression cases for active gameplay HUD/screens containing incidental OCR text matching `success`, uncertain capture timestamps, and genuine explicit victory screens. Add a reward-engine replay with active state and visible anchors proving supported indicators produce valid measurements, plus a non-active state case proving intentional skips remain.

**Measurable acceptance criteria**

On deterministic replay, incidental or stale OCR `success` must not yield lifecycle success without fresh terminal evidence; explicit terminal evidence must still classify success. With lifecycle active and indicator anchors visible, each supported indicator must produce at least one valid measurement. All skips must retain an accurate reason. In a retained benchmark replay, show nonzero valid measurements and no false success classification during visually active play; this is capability validation, not proof of gameplay-score causality.

**Remaining uncertainties**

No retained screenshot or OCR text is available for exact skipped observation 1012 or source frames 980/992. Frame 444 is clear active-play evidence but is not the exact pre/post screenshot pair for the skip. No action effectiveness or score causality is assessed.

### V889-05 — Reusable behavior candidates were not selected

**Consolidated issue IDs**

V889-05

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour, blarglike:reusable_behavior_not_selected

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F6, F9

**Functional groups**

G3, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Finding blarglike:reusable_behavior_not_selected is an observed failure with frequency 2 and high-potential expected score impact. Its evidence references are 4f4ecdecd7de40f08787bd890f453284, 80c27d227e8541569288643b8bb34cb8, dec555620a86453c9218fda11ff75fd1, 27a41e1e171843f2b15901b99e5e7658, 845d9584fb5c41d39d0d3b105b6a9a4d, d36eecec45af4e3db74f6dd14a0b93c1, 5c676b9d1fc742259ab3a0d275f0047f, and 152d5c0dae0d43cc86e4a652cfe6c92b.

**Source functions**

ABTI aggregation: `tools/abti/analysis.py::_functional_diagnostics` (candidate/selected ID sets and `candidate_count > selected_count` finding gate). Selection: `harnesses/cpu/adaptive_explorer.py::_score_candidate` (behavior preference and switching-cost calculation) and `_select_from_assessment` (eligible candidate arbitration). Trace event score serialization: `harnesses/hybrid.py` CPU action-selection emission. The source score trace omits the behavior preference as a separately named component, although it contributes to the total score.

**Root cause**

The reported failure is a false positive in ABTI’s aggregation, not evidence that reusable behaviors were categorically excluded. `tools/abti/analysis.py::_functional_diagnostics` compares the number of distinct candidate IDs seen in `candidate_available` events with the number of distinct IDs ever seen in `selected` events. Since a selection chooses among multiple eligible alternatives, candidate count exceeding selected count is expected and does not establish a selection defect. The CPU scorer selected a behavior in each cited decision window; alternatives lost on score, including the 0.035 switching cost.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F6", "F9"], "justification": "The trace demonstrates a candidate-versus-selection aggregation defect in ABTI. The evidence does not tie this diagnostic correction to a specific authoritative roadmap milestone, so the milestone remains Unresolved. This is a proposed classification only; it does not modify the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.37"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Correct the ABTI finding gate to evaluate candidates per observation and selection opportunity. Do not classify the existence of unselected alternatives as a failure. Emit a finding only when a behavior is shown eligible but no behavior is selected, or when a particular candidate repeatedly loses without a recorded score/arbitration explanation. Include the winner, candidate score, relevant score components and selection rationale in the finding evidence.

**Regression test**

Read-only investigation; no tests were run. Add a focused `_functional_diagnostics` regression fixture with one observation containing multiple eligible behavior candidates and one selected behavior; assert it does not emit `reusable_behavior_not_selected`. Add a second fixture with an eligible behavior omitted from selection and no winning behavior or arbitration record; assert the finding includes the observation, candidate, winner/absence, score and reason. Include these four retained trace windows as a regression fixture or compact extracted event fixture.

**Measurable acceptance criteria**

For the four cited observations, the diagnostic recognizes a behavior selection in 4/4 windows and emits no `reusable_behavior_not_selected` finding solely because more candidates were available than selected. The intentional failure fixture still triggers and reports a specific candidate-level reason. Gameplay effectiveness remains unvalidated; the screenshots and trace do not establish causal score impact.

**Remaining uncertainties**

The available screenshots are not sufficient to map every tracked target ID to a visually confirmed entity or establish that the selected behavior was better than its alternatives. No complete pre/post action outcome evidence was assessed, and the 0.035 switching cost explains the recorded score gap but does not establish gameplay harm. No gameplay or score-causality claim is made.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V889-01 — Lifecycle-owned action starvation during the latter half of the episode

**Consolidated issue IDs**

V889-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F9

**Functional groups**

G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-09 and R-10 report the same 31.2-second gap, 28.6–59.8s, with lifecycle_owned=true; the gap spans observations gga-1:blarglike:572 through gga-1:blarglike:1196. R-12 records 169 CPU suppressions and only 127 dispatched actions from 296 opportunities. The run scored 0.0011098779; the compatible V10.2.36 run scored 0.0, while the historical V10.2 comparison is not compatible.

**Source functions**

harnesses/lifecycle.py: VisualLifecycleManager.observe() (terminal-state action selection and key validation); agents/gga_adapter.py: _public_control_profile() (public lifecycle-key derivation); harnesses/hybrid.py: arbitration records execution_lifecycle_owner and cpu_suppressed_by_lifecycle. Roadmap milestone V8.8.9 is authoritative, but this investigation does not establish a corrective defect against it.

**Root cause**

Lifecycle state success owned execution and suppressed CPU actions throughout the reported gap. That arbitration was consistent with the visible terminal screen. The lifecycle decision carried action=null, so no restart was dispatched. Source function VisualLifecycleManager.observe() derives a restart key from OCR, then accepts it only if it is in the allowed controls or lifecycle-key set. The trace does not record those sets or the OCR text used to derive the action, so it cannot establish why R was unavailable. The evidence therefore does not confirm erroneous lifecycle classification or establish that restart was required by the benchmark contract.

**Roadmap milestone**

V8.8.9

**Recommended target version**

V10.2.37

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "The reported ownership and suppression are confirmed, but the state matches the visible mission-success screen. Evidence does not establish that restart was required or why the visible R instruction did not become an allowed lifecycle action, so a DEFECT classification and corrective target version are not supported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

If continued play after success is intended, derive and authorize a lifecycle restart key from the current visible restart instruction, then dispatch it through the existing public-action validator. Preserve suppression of ordinary CPU actions while terminal evidence remains valid. First confirm that the benchmark contract expects restart after success; the supplied evidence alone does not establish that requirement.

**Regression test**

Add a deterministic VisualLifecycleManager regression fixture with a success screenshot/OCR message “Press R to restart!”, R absent from ordinary gameplay controls, and explicit lifecycle restart authorization. Verify success remains correctly classified, ordinary CPU input stays suppressed, and R is dispatched only when the public instruction and lifecycle-key policy authorize it. Also verify no restart is emitted when the instruction or authorization is absent.

**Measurable acceptance criteria**

In the deterministic fixture, an explicitly authorized visible restart instruction produces exactly one validated R dispatch within the next lifecycle decision; absent authorization produces zero restart dispatches. Terminal success remains classified as success and ordinary CPU actions remain suppressed. Runtime acceptance, if restart is required, should show zero lifecycle-owned no-action intervals longer than 1.0s after a recognized restart instruction across at least 10 terminal-state episodes; report gameplay score impact only after a compatible benchmark, without attributing causality from score changes alone.

**Remaining uncertainties**

Previously established: The trace lacks the effective allowed_keys/lifecycle_keys and full OCR text at the lifecycle decision. It also does not establish whether restarting after success is required or beneficial under the benchmark contract. No causal gameplay or score effect is inferred.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line
