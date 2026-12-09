# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### R-09 — Action starvation from 40.0 s through episode end

**Consolidated issue IDs**

R-09

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

R-09 and R-10 report one 19.8-second gap with valid action proposals, from 40.0 s to 59.8 s. The reported preceding execution is c18940192a2041108e7744d4052ff457. The run still records 182 effective actions and 181 confirmed physical inputs overall; this does not explain the gap.

**Source functions**

Trace: `episodes/20261209_0758_r01_01_blarglike_blarglike/trace.jsonl`, lines 4463–4465 (preceding execution and paired observation), 4520 (event `106c32c01fde4d5aae746cf064daddcf`), and 6117 (observation `gga-1:blarglike:1196`). Screenshot: `episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000800.jpg`. Source functions: `LifecycleManager` state-specific transition/action handling in `harnesses/lifecycle.py` around lines 2110–2138; lifecycle arbitration and action suppression in the hybrid decision path in `harnesses/hybrid.py` around lines 5704–5758, with trace fields assembled around lines 6029–6031.

**Root cause**

The reported gap is a terminal-state interval mislabeled as action starvation. The lifecycle manager identified success, and lifecycle ownership suppressed ordinary CPU proposals. The displayed terminal screen confirms that success detection was appropriate for this episode. The evidence does not establish why the success transition first occurred, and that is not needed to answer why dispatch did not resume.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "The specific reported non-dispatch interval is explained by visually confirmed terminal success and lifecycle ownership, so it does not support a runtime defect or progression block. The remaining actionable item is to correct the starvation check’s terminal-state handling; no authoritative finer roadmap milestone is evidenced here.", "roadmap_milestone": "V10", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Correct the R-09/R-10 investigation logic so an interval beginning with an authoritative `success` or `failure` lifecycle state is not counted as unexplained action starvation. Preserve the lifecycle stop behavior; if terminal classification is later challenged, investigate that separately with the transition’s source screenshot and evidence.

**Regression test**

Add a focused regression test using a trace fixture with a CPU proposal, lifecycle `success`, lifecycle ownership, and `skip`, followed by further success-state observations without dispatch. Assert that R-09/R-10 do not report unexplained starvation for that interval. Include a contrasting active-state fixture with valid proposals suppressed and no dispatch, which must still trigger the check.

**Measurable acceptance criteria**

For the terminal-success fixture, R-09/R-10 report zero unexplained starvation seconds after the success transition and identify the terminal lifecycle state as the interval owner. For the active-state control fixture, the same checks continue to flag a prolonged no-dispatch interval. No runtime gameplay behavior is changed by this correction.

**Remaining uncertainties**

The evidence identifies why actions were suppressed and confirms the visible terminal state at 40.0 s. It does not prove what caused the success transition itself. No semantic action-quality classification was made; the evidence is about lifecycle arbitration and terminal status, not whether earlier gameplay choices caused the outcome.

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

complete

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

Trace: episodes/20261209_0758_r01_01_blarglike_blarglike/trace.jsonl, including the cited CPU selection events and dispatches at lines 2876–2894 (:612), 2908–2929 (:616), 3090–3110 (:636), 3405–3424 (:672), 3989–4011 (:740), and 4416–4433 (:788). Screenshot paths: episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000612.jpg, frame-000000616.jpg, frame-000000620.jpg, and frame-000000636.jpg. Relevant source functions: harnesses/cpu/adaptive_explorer.py:add_behavior and reusable behavior candidate generation (around lines 700–735, 832–855); harnesses/cpu/behaviors.py:follow_target and reusable_behavior_step (around lines 124–130, 378–392); tools/abti/analysis.py behavior dispatch/outcome correlation (around lines 2592–2628).

**Root cause**

Unresolved for target identity accuracy and aggregate behavior effectiveness. The candidate records carry target track IDs, but the inspected evidence does not link those IDs to verified target positions across pre/post observations. A specific follow-target dispatch at :612 was followed by a wall-collision message and no visible objective increase; the available evidence cannot establish causality or generalize that outcome to the other dispatched behaviors.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F6", "F8", "F9"], "justification": "Evidence confirms dispatches without attributed progress/completion and one apparent blocked movement episode, but does not establish target identity accuracy or causal behavior failure. A defect classification and corrective patch version are therefore unsupported.", "roadmap_milestone": "V10 — Spatial understanding and world modelling (F2/F3/F6/F7)", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For follow_target and intercept_target, validate that the current target track is fresh and that the proposed movement has a traversable route before dispatch; otherwise select a reachable target or abstain. Emit bounded trace data linking the target track and position, player position, selected action, dispatch, subsequent track state, and any objective progress/failure outcome. Preserve uncertainty when no progress signal is available.

**Regression test**

Add a deterministic regression test in tests/test_cpu_explorer.py that supplies a fresh target beyond a blocked route and verifies the candidate is rejected or replanned toward a reachable route, with a specific reason recorded. Add a trace-correlation test verifying a dispatched behavior links later progress or failure to its candidate and trial, while leaving the outcome unresolved when neither is observed. Not run; this was a read-only investigation.

**Measurable acceptance criteria**

In deterministic tests, blocked target routes must not produce an unqualified follow/intercept dispatch, and all dispatched behavior outcomes must correlate by candidate/trial without falsely labeling missing evidence as progress. In a matched Blarglike validation run, at least 90% of dispatched target behaviors must have auditable pre/post target and player positions plus a recorded progress, failure, or unresolved outcome; report the proportion showing reduced target distance or objective-indicator increase separately. Gameplay improvement remains unvalidated until measured.

**Remaining uncertainties**

Previously established: The supplied screenshot references do not include post-action screenshots for all six selections. The event payloads establish selection and physical dispatch, but the inspected evidence does not give an independently verified mapping from the selected track IDs to target pixels across observations. The wall message at :620 is temporally near the :612 dispatch, but action causality is unresolved. No gameplay was run and no files were modified.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 46 | 10 | 10 | 36 | 0 | 8 / 66 | 20 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=11; assessment_returned_unclear=3; confirmed_execution_not_linked_to_decision=8; not_sampled_within_assessment_budget=44.
