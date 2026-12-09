# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### R-09 — Action starvation from 40.0 s through episode end

**Consolidated issue IDs**

R-09

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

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

R-09 and R-10 report one 19.8-second gap with valid action proposals, from 40.0 s to 59.8 s. The reported preceding execution is c18940192a2041108e7744d4052ff457. The run still records 182 effective actions and 181 confirmed physical inputs overall; this does not explain the gap.

**Source functions**

Previously established: Trace: `episodes/20261209_0758_r01_01_blarglike_blarglike/trace.jsonl`, lines 4463–4465 (preceding execution and paired observation), 4520 (event `106c32c01fde4d5aae746cf064daddcf`), and 6117 (observation `gga-1:blarglike:1196`). Screenshot: `episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000800.jpg`. Source functions: `LifecycleManager` state-specific transition/action handling in `harnesses/lifecycle.py` around lines 2110–2138; lifecycle arbitration and action suppression in the hybrid decision path in `harnesses/hybrid.py` around lines 5704–5758, with trace fields assembled around lines 6029–6031.

Latest investigation: Trace `episodes/20261209_0758_r01_01_blarglike_blarglike/trace.jsonl`: lines 4463–4465 show the preceding dispatch and paired observation; line 4520 contains event `106c32c01fde4d5aae746cf064daddcf`; line 6117 contains observation `gga-1:blarglike:1196`. Screenshot: `episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000800.jpg`. Source functions: `tools/abti/runtime_evidence.py:episode_runtime` constructs starvation intervals; `tools/abti/checks.py` R-09/R-10 evaluation filters and reports them; `harnesses/hybrid.py` lifecycle arbitration sets `execution_lifecycle_owner` and `cpu_suppressed_by_lifecycle`.

**Root cause**

Previously established: The reported gap is a terminal-state interval mislabeled as action starvation. The lifecycle manager identified success, and lifecycle ownership suppressed ordinary CPU proposals. The displayed terminal screen confirms that success detection was appropriate for this episode. The evidence does not establish why the success transition first occurred, and that is not needed to answer why dispatch did not resume.

Latest investigation: Dispatch did not resume because the lifecycle manager continued to own execution after recognizing terminal success. The reported action-starvation failure is a checker false positive: `episode_runtime` in `tools/abti/runtime_evidence.py` counts valid, undispatched proposals during lifecycle-owned intervals without excluding terminal success/failure states; `tools/abti/checks.py` then reports those intervals in R-09 and R-10.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The trace and screenshot explain the reported non-dispatch as terminal success, while source inspection confirms the R-09/R-10 analysis path counts terminal-state suppression as starvation. This is a reporting defect in lifecycle/starvation classification; the corrective patch has not been made, and the proposal does not update the persistent register.", "roadmap_milestone": "V10", "severity": "low", "target_version": "V10.2.54"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Previously established: Correct the R-09/R-10 investigation logic so an interval beginning with an authoritative `success` or `failure` lifecycle state is not counted as unexplained action starvation. Preserve the lifecycle stop behavior; if terminal classification is later challenged, investigate that separately with the transition’s source screenshot and evidence.

Latest investigation: Update starvation interval classification so intervals beginning in authoritative terminal lifecycle states (`success` or `failure`) are not reported as unexplained action starvation or unresolved lifecycle ownership. Preserve reporting for prolonged no-dispatch intervals while the lifecycle is active or otherwise unresolved.

**Regression test**

Previously established: Add a focused regression test using a trace fixture with a CPU proposal, lifecycle `success`, lifecycle ownership, and `skip`, followed by further success-state observations without dispatch. Assert that R-09/R-10 do not report unexplained starvation for that interval. Include a contrasting active-state fixture with valid proposals suppressed and no dispatch, which must still trigger the check.

Latest investigation: Add a focused regression fixture with a valid CPU proposal, lifecycle state `success`, lifecycle ownership, and `skip`, followed by further success-state decisions without dispatch; assert R-09/R-10 report no unexplained starvation and identify terminal ownership. Add an active-state fixture with valid proposals suppressed and no dispatch; assert the prolonged interval still triggers the checks.

**Measurable acceptance criteria**

Previously established: For the terminal-success fixture, R-09/R-10 report zero unexplained starvation seconds after the success transition and identify the terminal lifecycle state as the interval owner. For the active-state control fixture, the same checks continue to flag a prolonged no-dispatch interval. No runtime gameplay behavior is changed by this correction.

Latest investigation: For the terminal-state fixture, R-09/R-10 report zero unexplained starvation after the terminal transition. For the active-state control, prolonged no-dispatch remains flagged. No gameplay behavior changes. This is a proposed correction and was not implemented or tested because this investigation was read-only.

**Remaining uncertainties**

Previously established: The evidence identifies why actions were suppressed and confirms the visible terminal state at 40.0 s. It does not prove what caused the success transition itself. No semantic action-quality classification was made; the evidence is about lifecycle arbitration and terminal status, not whether earlier gameplay choices caused the outcome.

Latest investigation: The evidence confirms why dispatch remained suppressed, but not why the lifecycle success transition first occurred. No semantic action-quality assessment was made. No files were modified and no gameplay was run.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### GCA-ABTI-LOW-SCORE-01 — Very low Blarglike score with no established cause

**Consolidated issue IDs**

GCA-ABTI-LOW-SCORE-01

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The 60-second run scored raw 2 and normalized 0.0011098779. The compatible V10.2.53 comparison scored 0.0; the incompatible historical V10.2 result was 0.1120976693. One episode does not establish a cause or reliable score improvement. The run also records 4 model calls, 131034 tokens, 182 effective actions, and no execution errors or decision timeouts.

**Source functions**

`harnesses/hybrid.py` emits CPU selections and selected behavior lifecycle records in the selection block around lines 4702–4743. `harnesses/cpu/adaptive_explorer.py` constructs reusable behavior actions around lines 810–843, and `harnesses/cpu/behaviors.py::follow_target` delegates to `_movement_toward`. These functions identify the relevant decision path but do not establish a source defect from this run.

**Root cause**

Unresolved. The trace shows repeated movement selections alongside battery declines and no attributable objective progress, but it does not reliably link those outcomes to the selected actions. Score measurement gaps and the lack of matched, comparable episodes prevent identifying a gameplay defect or establishing recurrence.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The trace supports an unresolved investigation into behavior effectiveness and reward attribution. It does not demonstrate a defect or justify assigning a corrective patch version.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

failed

**Recommended correction**

For a follow-up investigation, make the reusable-behavior evidence chain resolve each selection to its dispatched action, subsequent observation pair, and any objective reward. Preserve inconclusive status when score indicators are unreadable or attribution is absent. Then compare at least three matched Blarglike episodes before proposing a behavior-selection change.

**Regression test**

Add a synthetic ABTI regression fixture with a selected reusable behavior, correlated dispatch, pre/post observations, and objective reward. Verify that a supported reward is attributed to the correct trial, while missing or ambiguous correlation remains inconclusive. Exercise the fixture with valid and unavailable score measurements.

**Measurable acceptance criteria**

Across at least three matched Blarglike episodes, report the selected behavior, dispatch, pre/post observation IDs, and attributable objective reward for each assessed action. Require zero false attributions in synthetic ambiguous cases, and report recurrence only when the same trace-linked failure appears in at least two episodes. Do not claim a score improvement without a comparable gameplay benchmark.

**Remaining uncertainties**

The supplied 60-second result is one episode. Screenshots and trace events are not sufficiently aligned to determine the visible movement’s cause. Score extraction is unavailable for the reviewed observations, and the comparison traces do not provide matched behavior evidence.

### blarglike:reusable_behavior_effect_unverified — Reusable behavior outcomes remain unverified

**Consolidated issue IDs**

blarglike:reusable_behavior_effect_unverified

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3, F6, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run reports 46 reusable-behavior candidate records, 10 CPU-selected behaviors, 10 final arbitrations, 10 physical dispatches, and zero behavior progress/completion events. The selected behaviors at observations gga-1:blarglike:612, :616, :636, :672, :740, and :788 have linked pre/post screenshots, but the supplied evidence does not establish target identity accuracy or objective progress for those dispatches. At :640, the behavior candidates were rejected by CPU ranking while a spatial-plan action was selected.

**Source functions**

Previously established: Trace: episodes/20261209_0758_r01_01_blarglike_blarglike/trace.jsonl, including the cited CPU selection events and dispatches at lines 2876–2894 (:612), 2908–2929 (:616), 3090–3110 (:636), 3405–3424 (:672), 3989–4011 (:740), and 4416–4433 (:788). Screenshot paths: episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000612.jpg, frame-000000616.jpg, frame-000000620.jpg, and frame-000000636.jpg. Relevant source functions: harnesses/cpu/adaptive_explorer.py:add_behavior and reusable behavior candidate generation (around lines 700–735, 832–855); harnesses/cpu/behaviors.py:follow_target and reusable_behavior_step (around lines 124–130, 378–392); tools/abti/analysis.py behavior dispatch/outcome correlation (around lines 2592–2628).

Latest investigation: Trace: data/experiments/V10.2.54/20261209_0758/episodes/20261209_0758_r01_01_blarglike_blarglike/trace.jsonl, cited event IDs above; paired post-action observation :792 for the :788 dispatch. Screenshots: data/experiments/V10.2.54/20261209_0758/episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000612.jpg, frame-000000616.jpg, frame-000000620.jpg, frame-000000636.jpg. Source functions: harnesses/cpu/adaptive_explorer.py:add_behavior (candidate construction around line 702); harnesses/cpu/behaviors.py:follow_target and reusable_behavior_step (around lines 124 and 351); tools/abti/analysis.py behavior dispatch/outcome correlation (around lines 2652–2674). Roadmap reference: docs/roadmap.md, V10 — Spatial understanding and world modelling.

**Root cause**

Previously established: Unresolved for target identity accuracy and aggregate behavior effectiveness. The candidate records carry target track IDs, but the inspected evidence does not link those IDs to verified target positions across pre/post observations. A specific follow-target dispatch at :612 was followed by a wall-collision message and no visible objective increase; the available evidence cannot establish causality or generalize that outcome to the other dispatched behaviors.

Latest investigation: Unresolved for target identity accuracy and aggregate behavior effectiveness. The executor checks target entity type, track ID, confidence, missed observations, and freshness before generating follow/intercept steps, but the evidence does not establish that the selected tracks accurately identify the intended targets or that dispatched movement produces progress. A specific follow_target movement at :612 was blocked during the observed interval; causality remains unresolved.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F6", "F8", "F9"], "justification": "The evidence confirms selected and physically dispatched behaviors without attributed progress/completion and one blocked movement interval. It does not establish target identity accuracy or causal behavior failure, so a DEFECT classification and corrective patch version are unsupported.", "roadmap_milestone": "V10 — Spatial understanding and world modelling (F2/F3/F6/F7)", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Previously established: For follow_target and intercept_target, validate that the current target track is fresh and that the proposed movement has a traversable route before dispatch; otherwise select a reachable target or abstain. Emit bounded trace data linking the target track and position, player position, selected action, dispatch, subsequent track state, and any objective progress/failure outcome. Preserve uncertainty when no progress signal is available.

Latest investigation: For follow_target and intercept_target, validate that the target track is fresh and semantically supported, then check whether the proposed short movement is traversable before dispatch. Replan toward an observed reachable route or abstain when blocked. Record bounded candidate/trial-correlated evidence for target and player positions before and after dispatch, action execution, and any measurable objective progress, failure, or unresolved result. Do not infer progress from dispatch alone.

**Regression test**

Previously established: Add a deterministic regression test in tests/test_cpu_explorer.py that supplies a fresh target beyond a blocked route and verifies the candidate is rejected or replanned toward a reachable route, with a specific reason recorded. Add a trace-correlation test verifying a dispatched behavior links later progress or failure to its candidate and trial, while leaving the outcome unresolved when neither is observed. Not run; this was a read-only investigation.

Latest investigation: Add deterministic tests in tests/test_cpu_explorer.py for a fresh target behind a blocked route: the behavior must be rejected or replanned, with a reason. Add trace-correlation tests verifying that dispatch and subsequent progress/failure events retain candidate and trial IDs, and that absent outcome evidence remains unresolved. Tests were not run as this was a read-only investigation.

**Measurable acceptance criteria**

Previously established: In deterministic tests, blocked target routes must not produce an unqualified follow/intercept dispatch, and all dispatched behavior outcomes must correlate by candidate/trial without falsely labeling missing evidence as progress. In a matched Blarglike validation run, at least 90% of dispatched target behaviors must have auditable pre/post target and player positions plus a recorded progress, failure, or unresolved outcome; report the proportion showing reduced target distance or objective-indicator increase separately. Gameplay improvement remains unvalidated until measured.

Latest investigation: Deterministic tests must show that blocked routes do not yield unqualified follow/intercept dispatches and that missing outcome evidence remains unresolved. In a matched Blarglike validation run, at least 90% of dispatched target behaviors must have auditable pre/post target and player positions and a correlated progress, failure, or unresolved outcome. Report separately the fraction with reduced target distance and the fraction with an objective-indicator increase. Gameplay improvement remains unvalidated until measured.

**Remaining uncertainties**

Previously established: Previously established: The supplied screenshot references do not include post-action screenshots for all six selections. The event payloads establish selection and physical dispatch, but the inspected evidence does not give an independently verified mapping from the selected track IDs to target pixels across observations. The wall message at :620 is temporally near the :612 dispatch, but action causality is unresolved. No gameplay was run and no files were modified.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

Latest investigation: The supplied and retrieved evidence does not independently map the selected target track IDs to verified flower positions across pre/post observations. The :612 wall message is temporally near its dispatch but does not prove that dispatch caused the collision. Several cited selections lack retrieved paired screenshots in the compact evidence. No gameplay was run and no files were modified.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 46 | 10 | 10 | 36 | 0 | 8 / 66 | 20 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=11; assessment_returned_unclear=3; confirmed_execution_not_linked_to_decision=8; not_sampled_within_assessment_budget=44.
