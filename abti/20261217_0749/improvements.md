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

### V81-05 — Lifecycle state remains unknown throughout the Blarglike episode

**Consolidated issue IDs**

V81-05, S-01, S-02

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7, F3

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

In run 20261217_0749, lifecycle_state_percent.unknown is 100%, lifecycle_transitions is 0, and ABTI reports E-01 WARNING for 29.6/29.6 seconds uncertain or unknown. G2 reports 149 events but no lifecycle state counts or runtime gate diagnostics. The supplied evidence does not include the underlying trace event IDs or source references needed to establish a cause.

Spatial_world_model is enabled, but ABTI check S-01 reports no spatial.world_state trace events. Functional diagnostics report zero spatial snapshots. No exact trace event or observation IDs were supplied.

Spatial_world_model and autonomous_object_discovery are enabled, but ABTI check S-02 reports no input-grounded spatial identity events. Functional diagnostics show no player track ID, confidence, provenance, or position event. No exact trace event or observation IDs were supplied.

**Source functions**

Trace: `episodes/20261217_0749_r01_01_blarglike_blarglike/trace.jsonl`, referenced lines 6, 7, 11, 13, 17, and 1515. Screenshots: `episodes/20261217_0749_r01_01_blarglike_blarglike/screenshots/frame-000000004.jpg` and `.../frame-000000596.jpg`. Source functions: `VisualLifecycleManager.observe` in `harnesses/lifecycle.py`; lifecycle evaluation and `lifecycle.evidence` emission in the hybrid gameplay decision path in `harnesses/hybrid.py`.

Source functions: `agents/gga_adapter.py::_default_harness_factory` (GameScaling route); `agents/gga_adapter.py::GGAAgentAdapter._is_lumine2_cpu_controller` (controller identification); `agents/lumine2_cpu.py::Lumine2CPUAdapter._monitor` (active-lifecycle gate); `agents/lumine2_cpu.py::Lumine2CPUAdapter._update_spatial_state` (worker submission and `spatial.world_state` emission). Relevant trace IDs: `6e65a5ac6b1e4dd39bf7c7adf1e94e87` (decision, line 6), `2050b4d9672f47518dc3ca9dc2efd74f` (input dispatch, line 12), and `9a98b8a040594c4bb45fccb7c5276d32` (decision, line 1515).

No source references were supplied in the compact evidence index. The trace event list identifies no source function, so the source functions responsible for tracker invocation and trace emission cannot be established within the evidence restriction.

**Root cause**

The episode confirms an active gameplay recognition failure or failure to propagate confirmed state: state remains unknown even at a visually active late observation. It also lacks the lifecycle evidence events that would expose confirmation gate outcomes. In the current source, `VisualLifecycleManager.observe` is invoked in `harnesses/hybrid.py` within lifecycle evaluation, and `lifecycle.evidence` is emitted when there is a transition, positive gameplay evidence, a visual match, or a non-active state (`harnesses/hybrid.py`, lifecycle evaluation and trace emission around lines 4750–4855). Since the decision trace reports unknown but none of those evidence events appear, the artifact cannot establish which gate rejected confirmation or whether this benchmark process followed the inspected source revision. Episode metadata identifies harness commit `5069720c6bd5b522081fedc2257be4952b14ae92`; the checked-out source revision was not verified against that commit. Therefore the precise defect versus runtime/source mismatch remains unresolved.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The artifact demonstrates unknown-state persistence despite visible active gameplay and has no lifecycle gate diagnostics. The precise cause cannot be assigned to the executed runtime implementation until its source revision is matched and the missing gate evidence is recovered.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Compare the artifact’s recorded harness commit with the source used for the run. In the matching revision, ensure every lifecycle evaluation on the enabled GameScaling path records bounded `lifecycle.evidence` including state, observation ID, confirmation gates, and rejection gates. Then correct the gate shown to block confirmation: fresh positive gameplay evidence should yield active state; stale, uncertain, or title evidence should remain non-active without hiding the reason. Preserve CPU decision fallback while state is unknown.

Make capability activation evidence reflect the selected runtime path: either mark `spatial_world_model` inactive for GameScaling episodes unless that path actually invokes the spatial model, or add an explicit runtime integration that submits observations to the spatial worker and emits provenance when a result is accepted. Keep the output event tied to its source observation and episode, as `_update_spatial_state` currently does.

Add bounded trace evidence at the spatial update boundary that distinguishes update attempted, update completed with identity, update completed without identity, and update skipped with a reason. Ensure an enabled spatial updater is invoked for eligible observations and that completed results, including null player identity with diagnostics, are emitted. This would distinguish missing inference from missing or skipped recording.

**Regression test**

Add a regression using the retained Blarglike startup and active-play screenshots: evaluate the title observation and a later active observation through the lifecycle manager, assert title does not confirm active, active evidence produces active state when its freshness requirements are met, and each evaluation emits an evidence record with its observation ID and gate outcomes. Add a trace-writer integration assertion that the enabled GameScaling path’s unknown evaluations are visible as evidence events. No such test was run during this read-only investigation.

Add a regression test using a GameScaling agent configuration with `spatial_world_model` enabled. Verify that the capability-health result does not treat configuration alone as exercise; when no spatial integration runs, it reports `NOT_EXERCISED` (or equivalent explicit inactive status). If spatial processing is integrated into this route, assert that an accepted result emits `spatial.world_state` with source observation and episode correlations. Do not run gameplay for this regression.

Add regression coverage for an enabled spatial capability where an eligible observation produces no identity: assert a `spatial.world_state` event is emitted with source observation ID, null player identity, and diagnostics. Add a separate skipped-update case asserting a bounded skip reason is recorded. Retain the existing ABTI expectation that no spatial events yields `INSUFFICIENT_EVIDENCE`.

**Measurable acceptance criteria**

On a matching harness revision, replay or benchmark Blarglike with trace capture. The title observation remains non-active; a fresh active-play observation transitions to active and that transition is persisted with source observation and confirmation gate details. No lifecycle interval is silently unaccounted for, and uncertainty still permits ordinary CPU actions. Confirm with retained trace and exact pre/post screenshots; do not use score change alone as causal evidence.

For a GameScaling episode with no spatial runtime integration, ABTI must report spatial processing as not exercised and must not imply that state was computed or provenance was lost. If the capability is integrated, every accepted spatial result must have one trace event with matching `source_observation_id`, `episode_id`, finite processing latency, and non-evaluator visual provenance; ABTI must identify the event and source observation. Validate using a synthetic trace and the retained artifact, without gameplay.

On a run with spatial tracking enabled and eligible observations, every completed spatial update produces one trace event tied to its source observation, whether identity is present or absent. Skips have an explicit reason. ABTI can distinguish no update, no detected identity, and a confirmed identity; confirmed identity requires confidence at least 0.6 and accepted provenance. Validate with synthetic traces and a retained benchmark artifact; do not claim score impact without a benchmark comparison.

**Remaining uncertainties**

The exact runtime source used by the benchmark is not verified against the current checkout. Missing lifecycle evidence events prevent identifying the failed confirmation gate; the late screenshot is direct visual evidence of active play, but does not establish what lifecycle signals the runtime processed. No causal action-quality or score claim is made.

### blarglike:visual_quality_not_assessed — Reusable-behavior visual quality was not assessed

**Consolidated issue IDs**

blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

The supplied finding reports 94 behavior transitions and recommends assessing exact pre/post screenshots. However, reusable_behaviors is disabled, G3 reports zero candidate opportunities and zero CPU-selected behaviors, and component_decision_windows and attached_visual_evidence are empty. The supplied event-reference values are not exact event or observation IDs, so no behavior outcome can be judged.

**Source functions**

agents/gamescaling.py:842-843 (continuous_cpu_ranked_candidate proposal); harnesses/hybrid.py:2750, 2808, 8455-8457, 9482, 9523, 9537, 9669 (reusable-behavior capability gating and handling). The trace does not identify a reusable-behavior source function for this action.

**Root cause**

The requested reusable-behavior assessment cannot be made for this run because the capability was disabled and no reusable-behavior candidates or decision windows were recorded. Trace evidence does retain a CPU-arbitration action window with exact IDs and paired screenshots, but that is not evidence of reusable-behavior selection or execution.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7"], "justification": "The evidence resolves the availability of a complete generic CPU action window, but provides no retained reusable-behavior window because the capability was disabled and no candidates were reported. It does not establish a defect in behavior selection or dispatch, nor a roadmap milestone association.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

For runs where reusable behaviors are enabled, persist a bounded, authoritative behavior-window record that links the selected behavior/candidate, decision and source observation IDs, arbitration result, execution ID and physical dispatch, execution feedback, and exact pre-action and post-action screenshot references. Preserve explicit capability-disabled and zero-opportunity cases as not assessable rather than treating generic CPU actions as behaviors.

**Regression test**

Add a synthetic trace regression test covering (1) a behavior decision linked through arbitration, dispatch and feedback to paired retained screenshots, (2) a generic CPU action that must not be classified as a reusable behavior, and (3) a disabled capability with no candidates that remains not assessable. Assert exact IDs and screenshot references are preserved and missing links prevent semantic scoring.

**Measurable acceptance criteria**

On a synthetic complete behavior trace, the assessment identifies the behavior window and resolves both screenshots from the artifact root; it records decision, observation, arbitration, dispatch and feedback IDs. On this run and on disabled/zero-opportunity traces, it reports no reusable-behavior quality judgment. Do not claim a gameplay-score effect or causal outcome without separate supporting evidence.

**Remaining uncertainties**

The screenshots show a battery decrement between paired observations, but the evidence does not demonstrate that the ArrowDown action caused it or establish semantic appropriateness. No reusable-behavior candidate, arbitration decision, or behavior-specific source function is evidenced for this run.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 94 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=94.
