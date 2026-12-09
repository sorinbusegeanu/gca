# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (3), medium (1)

**Counts by target version**

Unresolved (3), V10.2.46 (1)

## Current-version corrections

### V887-01 — Objective indicator reward remains unattributed

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run recorded 33 objective reward events and 0 attributed rewards or objective-learning updates. The temporal consistency check found one invalid event (99fc1cd01a5f4d71828e1f3e8a60e26a; observation not supplied). The objective was to gather nutrients and reach the stairs, but no causal link from physical dispatch to reward was established. The single episode scored raw 1, normalized 0.0; this does not establish that attribution failure caused the score.

**Source functions**

`harnesses/rewards.py`: `ObjectiveRewardEngine.observe` (first-event baseline and eligibility filtering, around lines 1138–1169 and 1284–1304) and `ObjectiveRewardEngine._action_matches_expected` (lines 1539–1574). `tools/abti/checks.py`: `_objective_reward_checks` V82-03 temporal validation (lines 351–360). Trace references: event `99fc1cd01a5f4d71828e1f3e8a60e26a`, reward ID `a6c7ecef7bfbbe5259b1cbde`, request `a802972e0414422c8c580d3c579ca8f6`, dispatch `ec4567ab980e4d3086402b567e87b853`, observation `gga-1:blarglike:1132`.

**Root cause**

Two code-level causes are confirmed. First, `ObjectiveRewardEngine.observe` treats a configured first event appearance as a transition from a synthetic absence measurement whose observation ID is empty; ABTI check V82-03 rejects the resulting null `previous_observation_id` as temporally invalid, without recognizing the explicit first-appearance case. Second, `_action_matches_expected` does not accept the discovered semantic kind `arrow-key grid movement`: its directional movement aliases omit `grid movement`, so the action-dependent filter rejects directional key dispatches. Even after adding the missing alias, this event’s 30-second window contains many differing candidates/actions, so the evidence does not justify linking this terminal reward to one dispatch. The specific causal dispatch for mission success remains unresolved; retaining this event as unattributed is correct absent stronger evidence.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The existing V8.2 objective reward path has a reproducible contract mismatch: explicitly configured first-event transitions are marked temporally invalid, and the discovered directional action semantic is not matched by attribution filtering. Fixing and validating these defects is needed before relying on objective reward attribution or learning evidence. The exact causal action for this terminal event remains unsupported.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V10.2.46"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Represent explicit first-event appearance provenance so V82-03 can validate the declared absence-to-event transition without requiring a nonexistent prior screenshot observation. Extend action-kind semantic normalization to recognize `arrow-key grid movement` as directional keyboard movement. Keep dispatch attribution conservative: attribute only when the eligible evidence resolves to a supported unique candidate/action sequence; leave this 30-second, multi-candidate event unattributed unless stronger evidence distinguishes its cause.

**Regression test**

Proposed regression coverage, not run: (1) a configured `false`→`true` first event appearance with no prior applicable observation is accepted by V82-03 only when explicitly marked as first appearance and source/first-changed observation provenance is valid; (2) `_action_matches_expected` matches `arrow-key grid movement` against directional `press_key` input, and rejects unrelated keys/actions; (3) a unique eligible candidate/action sequence links reward to its physical dispatch and learning update exactly once, while multiple candidate/action signatures remain unattributed. No tests or gameplay were run under the read-only request.

**Measurable acceptance criteria**

For synthetic fixtures, explicit first appearances produce zero V82-03 invalid events; directional movement matches the configured semantic kind; a uniquely supported dispatch yields exactly one reward-to-dispatch link and at most one learning update; ambiguous candidates/actions yield zero attribution rather than a guessed link. Confirm the matcher and first-appearance checks against a retained artifact. Gameplay improvement and score impact remain unvalidated until a permitted benchmark runs.

**Remaining uncertainties**

The event’s screenshot at observation 1132 was not among the supplied screenshot references and was not retrieved. Trace order places the dispatch record before the reward record, but both cite observation 1132; this does not prove the dispatch caused the already-observed terminal message. Multiple eligible-window candidates/actions prevent a unique causal attribution. No persistent issue register was changed.

### BLARG-REUSABLE-OBJECTIVE-MISMATCH — Reusable behaviors target an obsolete begin-run objective during active play

**Consolidated issue IDs**

BLARG-REUSABLE-OBJECTIVE-MISMATCH

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F1, F5, F6, F7, F9

**Functional groups**

G1, G3, G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Reusable behavior candidates and CPU selections repeatedly carry the title-screen begin_run objective during active play. At observation gga-1:blarglike:640, CPU event 12989cea30d04a32856549b0bba89f83 selected follow_path, dispatched as execution 2a1e7cabbb594e05932f17385809d9cf; the paired frame is observation :644. At :748 and :892, events 55a2270cdd3d4383a36da54dc53dc815 and 099005da5b174193b6d96281fbfe8732 again selected follow_path under the same stale objective. The screenshots show active play, not a title screen. At :1004 the stale objective persisted after the success banner. This establishes an objective/behavior contract mismatch; it does not establish how much score it cost.

**Source functions**

Trace evidence from `data/experiments/V10.2.46/20261209_0706/episodes/20261209_0706_r01_01_blarglike/trace.jsonl`, cited event IDs and observation IDs above; screenshots at the listed paths. Source functions: `harnesses.hybrid.HybridHarness._advance_lifecycle_entry_objective()` (also invoked after late objective initialization), `harnesses.hybrid.HybridHarness._update_visual_entity_candidates()`, `harnesses.objectives.advance_lifecycle_entry_objective()`, and `harnesses.cpu.adaptive_explorer.AdaptiveExplorer.update_visual_candidates()`. Existing regression context: `tests/test_cpu_explorer.py::test_strategic_behavior_is_rejected_when_objective_is_stale_but_cpu_behavior_is_current` checks stale strategic proposal rejection but expects CPU behaviors to use the supplied current objective.

**Root cause**

The stale ID originated in the validated title-screen objective initialized at observation `:8`. `HybridHarness._advance_lifecycle_entry_objective()` advances lifecycle-only entry goals only on a verified transition into active and only when that model is present. In this run, its active transition did not successfully refresh the current objective before candidate generation; the initial model instead remained `begin_run`. `HybridHarness._update_visual_entity_candidates()` passes that current ID into `AdaptiveExplorer.update_visual_candidates()`, where locally generated behavior definitions—including `follow_path` and fresh target candidates—are assigned `objective_key = self._current_objective_id or "primary"` and `objective_text = gameplay_context.objective`. The key and metadata therefore inherit the stale objective. The existing stale-objective rejection only applies to incoming strategic proposals, not locally generated CPU behaviors. Candidate-pool staleness is not the explanation for the `:1004` examples because they are emitted as current-observation candidates.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.46

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F1", "F5", "F6"], "justification": "Implemented V10 objective/lifecycle integration and reusable controller candidate eligibility attach and propagate objective identity. The current patch version can host a lifecycle-aware candidate-eligibility correction. This is an investigation proposal only and does not alter the persistent issue register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.46"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

In V10.2.46 corrective scope, prevent locally generated behaviors from becoming eligible under a lifecycle-only objective after the lifecycle is verified active or terminal. Refresh/retire the entry objective from lifecycle evidence before the candidate refresh when possible; independently guard candidate construction so a stale title objective cannot be attached to CPU-generated or strategic candidates after a conflicting current lifecycle state. Keep candidates unavailable when lifecycle/objective evidence is uncertain rather than silently relabeling a behavior. Emit a bounded rejection reason such as `objective_lifecycle_mismatch` and preserve the genuine current primary/intermediate objective when available.

**Regression test**

Add deterministic regression coverage in `tests/test_cpu_explorer.py` and objective/lifecycle tests: (1) a `begin_run` objective plus active lifecycle and current target/path observations must never produce an eligible candidate keyed or annotated as `begin_run`; (2) terminal/success lifecycle must reject gameplay behavior candidates; (3) title lifecycle must still permit the begin-run behavior; (4) uncertain lifecycle must not relabel stale metadata and must follow the explicitly defined conservative eligibility rule; (5) stale strategic proposals and locally generated behaviors both report a specific rejection reason. Add a harness-level test proving lifecycle advancement occurs before `_update_visual_entity_candidates()` when a verified active transition is available.

**Measurable acceptance criteria**

Deterministic criteria: in the active and terminal fixtures, zero eligible/selected behavior candidates have `objective_id=begin_run`, the title fixture retains valid begin-run behavior, and stale-candidate rejection is traceable with `objective_lifecycle_mismatch`; current non-entry objectives remain eligible. For a later matched Blarglike validation, verify the same trace invariant across all candidate-generation events and report score separately; do not claim score improvement or causality from this finding alone.

**Remaining uncertainties**

Previously established: The exact cause of the earlier lifecycle-entry refresh not advancing the model cannot be isolated from the supplied indexed evidence; inspect the narrowly relevant lifecycle-evidence events around the attempted transition if root cause of that missed transition is required. The screenshots establish active play and a success overlay, but not behavioral counterfactuals or score impact. No gameplay was run, no files were changed, and no tests were executed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-05 — Lifecycle reports success while CPU continues selecting gameplay actions

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F5, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Lifecycle spent 32.66% of observed gameplay time uncertain, while the episode ended with a mission-success banner. At observation gga-1:blarglike:1004, the retained screenshot already shows mission success, yet CPU event 7a366dc6b33b4c66a5c2bb2e280ca23c selected a follow_target behavior whose objective says the game is at its title screen. The action was physically executed (execution 910d5aa3e5274363bd0adb8b58896a49); the paired post-action frame is observation gga-1:blarglike:1008. Lifecycle evidence does not establish whether success was recognized or whether further input was prevented.

**Source functions**

episodes/gga-1:blarglike/trace.jsonl (events 7a366dc6b33b4c66a5c2bb2e280ca23c and 7a366dc6b33b4c66a5c2bb2e280ca23c; observations gga-1:blarglike:1004 and :1008); screenshot paths episodes/gga-1:blarglike/screenshots/frame-000001004.jpg and frame-000001008.jpg. Implementation source/function references were not supplied.

**Root cause**

Unresolved. Trace and image show a stale title-screen objective at a success state, but do not identify whether lifecycle recognition, objective refresh, or action arbitration caused continued selection.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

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

### V10.2.46-R05 — One decision deadline timeout occurred

**Consolidated issue IDs**

V10.2.46-R05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

ABTI check R-05 records one decision timeout at event c879e61cc52a426ba505f1bb436fc5a5 (30.2 gameplay seconds); the run summary reports 1 timeout and 0 execution errors. The trace records three completed model requests with inference latency median 29.20 seconds and p95 33.73 seconds, but does not link the timeout to a specific request or establish its cause.

**Source functions**

Artifact: data/experiments/V10.2.46/20261209_0706/episodes/20261209_0706_r01_01_blarglike_blarglike/trace.jsonl, events c879e61cc52a426ba505f1bb436fc5a5, f6cb799befb24d6dbf38db057c214ed7, 626d9f4a62ea45de8d90d2e259e7695b. Source: agents/gga_adapter.py:GgaAdapter.__call__ timeout handling, GgaAdapter._skip, GgaAdapter._emit_decision_timing; harnesses/hybrid.py decision phase timing. No exact pre-action screenshot for observation 604 was available, so no semantic decision assessment is supported.

**Root cause**

The overall GCA decision exceeded the adapter's 0.15-second wait budget. Trace timing leaves 0.5181 seconds unexplained by recorded decision phases, so the specific blocking stage—model/request handling, scheduling, or another stage—remains unresolved. The timeout suppresses the action for observation 604 by returning skip; the trace does not show a corresponding physical dispatch.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "The timeout and its skip behavior are demonstrated, but the source stage is not. The evidence does not establish a defect mapping to an authoritative roadmap milestone or justify a current corrective patch classification.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument the decision boundary to preserve stage-level timings and request IDs for every operation awaited by _decide, including timeout/cancellation state. Ensure the 150 ms deadline path remains an explicit skip or validated same-interval CPU fallback, and record whether a later decision or action supersedes the skipped observation. Do not increase the deadline based only on this trace; first identify the source of the 0.518-second unattributed interval.

**Regression test**

Add a deterministic adapter regression test with a decision future that completes after the configured 0.15-second deadline. Assert that the adapter emits one timeout linked to the source observation, returns skip (or the documented valid same-interval CPU fallback), emits stage/request timing sufficient to identify the delayed await, and does not dispatch the late proposal for the expired observation. Also test an in-budget future to ensure normal dispatch is unchanged. Tests were not run, consistent with the read-only request.

**Measurable acceptance criteria**

In deterministic tests, a delayed decision must produce exactly one timeout and no physical dispatch for the expired observation; any fallback must be explicitly traced and dispatched within that same call. All awaited decision stages must have attributable timing whose sum plus explicitly measured queue/scheduling time reconciles with total decision latency within 10 ms. In a future retained benchmark, report timeout count separately and demonstrate no late action is attributed to the expired observation. No gameplay acceptance claim is made from this single event.

**Remaining uncertainties**

Previously established: The trace does not name the awaited operation responsible for the excess latency; most measured decision phases total only a small fraction of reported latency. Screenshot frame 604 was not retained in the supplied compact index, preventing visual review. The next linked decision is at observation 612, but the evidence does not isolate how much of the intervening gameplay interval was caused by this timeout.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 116 | 22 | 22 | 96 | 0 | 8 / 102 | 24 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=2; not_sampled_within_assessment_budget=80.
