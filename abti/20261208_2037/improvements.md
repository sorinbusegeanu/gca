# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### R-09 — Prolonged action starvation during lifecycle-owned interval

**Consolidated issue IDs**

R-09

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

ABTI reports one 21.8 s gap from 38.0–59.8 s while valid action proposals existed; first/last observations gga-1:blarglike:760 and gga-1:blarglike:1196, following execution 84329c838221478c8116ac5259319ec0. R-09 and R-10 describe the same observed interval. The supplied evidence does not identify the runtime cause. Trace event 1e767ddac83d42ab9364aa7fb86ed47d; per-game accounting reports 129 CPU suppressions by lifecycle and 172 dispatched actions.

**Source functions**

Trace: data/experiments/V10.2.32/20261208_2037/episodes/20261208_2037_r01_01_blarglike_blarglike/trace.jsonl, sequences 3586 and 5327; event ID 1e767ddac83d42ab9364aa7fb86ed47d; observations gga-1:blarglike:760 and gga-1:blarglike:1196. Screenshot: data/experiments/V10.2.32/20261208_2037/episodes/20261208_2037_r01_01_blarglike_blarglike/screenshots/frame-000000760.jpg. Source functions: LifecycleManager lifecycle decision/action parsing in harnesses/lifecycle.py (success-state `_PRESS_KEY` parsing and `control_required` calculation); `HybridHarness` lifecycle arbitration around `lifecycle_control` in harnesses/hybrid.py; adapter dispatch and agent.decision tracing in `GGARuntimeAdapter` in agents/gga_adapter.py.

**Root cause**

Lifecycle arbitration owned the interval because OCR recognized the terminal success banner. In harnesses/hybrid.py, lifecycle_control suppresses CPU proposals and selects only lifecycle_decision.action; the trace shows that action was null, so the adapter returned skip rather than dispatching a proposed CPU move. The screenshot establishes the game was terminal with a displayed R-to-restart instruction. The evidence does not establish why the success-state key parser yielded no action (for example, whether R failed the allowed-key validation), so that lower-level cause remains unresolved. This is terminal-state action suppression, not evidence that a valid gameplay move was wrongly withheld.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace demonstrates lifecycle arbitration suppressing CPU proposals while the lifecycle action is null, but the screenshot shows terminal success, so this interval does not demonstrate withheld gameplay progress. A separate terminal restart-path robustness correction may be warranted; the exact parser/allow-list cause is not yet established. V10 is the authoritative milestone for spatial/world modelling and lifecycle-integrated control; the current version is a valid target for a corrective patch if a defect is confirmed.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.32"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Do not dispatch CPU gameplay proposals while a source-grounded terminal success state owns the lifecycle. Correct the restart path only if follow-up evidence confirms restart is intended: ensure the displayed restart key is admitted by lifecycle action validation, or report an explicit no-action reason and release ownership when no valid lifecycle action exists. For the present evidence, refine the starvation check to distinguish terminal lifecycle suppression from unexplained gameplay action starvation; do not treat this interval as proof of a gameplay-action dispatch defect.

**Regression test**

Add focused lifecycle regression tests using a success screenshot/text fixture with “Press 'R' to restart”: assert lifecycle parsing either returns a validated R action when R is allowed or records an explicit rejection reason; assert null lifecycle action does not dispatch a CPU gameplay proposal while terminal success ownership is active. Add a deterministic trace-analysis test proving terminal-owned suppression is not counted as unexplained action starvation, and that an active-state interval with valid proposals and no dispatch remains a failure.

**Measurable acceptance criteria**

For deterministic success-state fixtures with an allowed restart key, a validated lifecycle action is selected and dispatched within one decision cycle; when the key is not allowed, the trace records the rejection and the lifecycle ownership outcome explicitly. On active-state fixtures, every valid selected proposal must dispatch or produce a correlated rejection/error event; unexplained active-state gaps over 2.0 seconds fail the regression check. R-09 should not be marked resolved for this run solely from score or terminal-banner evidence; its detector must exclude confirmed terminal intervals and retain failures for unconfirmed or active-state intervals.

**Remaining uncertainties**

Previously established: The trace excerpt does not include allowed-key contents, the lifecycle action rejection reason, or a screenshot at observation gga-1:blarglike:1196. Therefore it cannot establish why the success-state “R” was not emitted as a lifecycle action or whether lifecycle ownership persisted continuously through the entire stated interval. The exact transition into success also predates the anchored observation and is not available in the supplied compact evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V889-03 — No valid objective indicator measurements or attributed rewards

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved, blarglike:no_valid_objective_measurements

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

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

Four measurement skips and zero valid measurements, objective rewards, attributed rewards, or learning updates. The supplied summary records stop reason lifecycle_state_not_applicable:success and 364 such skips; it does not establish whether those skips incorrectly excluded supported measurement opportunities. Discovery/registration completed for four definitions. Relevant trace IDs include f92614f6981741308f9098a9fce62c70, faeefb48b1cb49d58eb9da77cd3a05ee, 8b5bc0ee961a46429bd352ce87e0aa85, and 49a568eaefc143d99ace5beb165f366f.

**Source functions**

Trace: episodes/20261208_2037_r01_01_blarglike_blarglike/trace.jsonl, especially lines 3874 and 3879–3882; lifecycle evidence event at sequence 1153 and lifecycle evaluation at sequence 1154. Source functions: harnesses/rewards.py::ObjectiveRewardEngine._applicability_reason (lifecycle applicability gate) and ObjectiveRewardEngine.observe (measurement scheduling); harnesses/hybrid.py::HybridAgent observation/reward processing around lines 4025–4108 (lifecycle state selection, observe call, and skip-event emission).

**Root cause**

The immediate skip cause is confirmed: ObjectiveRewardEngine._applicability_reason rejected every indicator because their applicability allows only active, while the observation was classified success. This investigation cannot establish whether success was a correct terminal state: lifecycle evidence earlier reports OCR text “MISSION SUCCESS” from observation gga-1:blarglike:264, while the supplied screenshot for observation 408 shows active gameplay. No screenshot for observation 840 was among the referenced screenshots, so whether a fresh active visual measurement opportunity existed at 840 remains unresolved. Screenshot 408 supports the indicator definitions but is not evidence of a fresh post-registration measurement opportunity.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The measurement pipeline’s immediate lifecycle gate is identified, but available screenshot evidence cannot determine whether the success state at the skipped observation was correct. The issue therefore remains an investigation rather than a confirmed defect; V8.2 is the supplied authoritative roadmap association.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

First verify lifecycle classification against the exact screenshot for observation 840 and its source evidence. If it shows active gameplay, correct the lifecycle recognition/state persistence path so active-only indicators are not suppressed by stale or false success evidence. If it shows a terminal success screen, the lifecycle gate is behaving as configured; then retain the skip and ensure a fresh measurement is attempted during the last active observation after registration, if that observation is available to the engine. Do not relax active-only applicability without that evidence.

**Regression test**

Add a focused replay/unit test that registers these four active-only indicators, then feeds a fresh active screenshot containing the four HUD values and confirms measurement extraction runs for all four. Add a terminal-success case confirming the lifecycle gate skips all four. Add a stale/uncertain success-evidence case with a fresh active screenshot to verify lifecycle recovery permits measurement when the current visual evidence supports active gameplay.

**Measurable acceptance criteria**

For a replay where the current screenshot visibly indicates active gameplay after registration, all four indicators produce measurements tied to that fresh observation, with valid extracted values for battery, nutrients, floor, and score. For a confirmed success screen, all four remain skipped with an explicit terminal-state reason. Regression tests must distinguish those cases and assert the observation IDs and skip reasons.

**Remaining uncertainties**

The screenshot for observation gga-1:blarglike:840 was not among the supplied screenshot references. The referenced screenshot for observation 408 confirms the HUD and indicator definitions, but cannot establish the scene at 840. The OCR “MISSION SUCCESS” evidence from observation 264 may be valid terminal evidence or may have become stale; this evidence set does not resolve that distinction. No decision-quality or causal outcome assessment is supported here.

### G2-player-identity — Player identity and position unresolved in spatial findings

**Consolidated issue IDs**

G2-player-identity

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved, blarglike:visually_inappropriate_behaviour, blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3, F6

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The G2 functional finding reports 297 spatial snapshots but no player identity, position, or track; finding blarglike:player_identity_unresolved cites trace events 4c74f3d6c16548bdaee31bd364f7e93e, d807804242384c9bb53e29ee73930a3b, 92d7b73785d24fa29e89f24249aa0bdc, and 0dd528a70633410eb33e87edfee0d762. The same run’s S-02 summary reports 13 motion-confirmed identity observations, so the evidence conflicts on whether identity resolution failed throughout or spatial candidates failed to consume confirmed identity.

**Source functions**

Read-only evidence: data/experiments/V10.2.32/20261208_2037/episodes/20261208_2037_r01_01_blarglike_blarglike/trace.jsonl; data/experiments/V10.2.32/20261208_2037/abti/deterministic-evidence.json (S-02 and spatial_player_identity evidence); harnesses/cpu/spatial.py: SpatialWorldModel.update_frame identity confidence/confirmation logic and capability_evidence fresh-position gating; harnesses/hybrid.py: spatial snapshot handoff, player entity selection, and update_visual_candidates call; harnesses/cpu/adaptive_explorer.py: AdaptiveExplorer.update_visual_candidates. No screenshot was needed to resolve this telemetry-stage question; no semantic decision appropriateness was assessed.

**Root cause**

The apparent conflict is a stage/time aggregation mismatch, not evidence that S-02 confirmations were all consumed or that G2 was incorrect. S-02 counts qualifying identity snapshots anywhere in the episode; G2 samples later snapshots where identity was absent. When a confirmed, fresh player entity is available, the runtime passes its centroid as player_position into adaptive explorer candidate updates. Evidence does not establish why identity was unavailable at the later cited observations, nor whether each candidate update changed the candidate set.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F6"], "justification": "The question is resolved as a measurement-scope mismatch: episode-level S-02 confirmations coexist with later snapshots lacking identity. The cause of intermittent confirmation and actual candidate-set effect remain unproven, so a defect or corrective version is unsupported. This proposal does not alter the persistent register.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Keep S-02 explicitly scoped to episode-level occurrences and report the count and freshness of confirmed positions at candidate-generation time. Add bounded trace evidence at the explorer handoff recording observation ID, confirmed track ID, position source observation ID, freshness, and whether candidate generation consumed that position. This will distinguish intermittent tracker confirmation from downstream non-consumption without weakening identity thresholds.

**Regression test**

Add synthetic regression coverage with two snapshots: one confirmed fresh identity and one unresolved snapshot. Assert S-02 counts only the confirmed snapshot, candidate generation receives its position only when the confirmed entity is fresh and valid, and telemetry distinguishes missing identity from a confirmed position that was not consumed. Include a retained trace fixture mirroring observations 320/328 followed by 1180–1192.

**Measurable acceptance criteria**

For a retained episode trace, every candidate-generation handoff must report either a consumed player position tied to a confirmed track and source observation with freshness <= 0.6 seconds, or a specific unavailable/rejected reason. The S-02 occurrence count must equal qualifying spatial snapshots (here 13); cited unresolved snapshots must remain explicitly unresolved. Regression tests must verify both paths and that no provisional entity count is treated as player identity.

**Remaining uncertainties**

Previously established: No exact pre/post screenshots were inspected because the decision under investigation is telemetry-stage consumption, not visual appropriateness. Trace evidence confirms fresh positions existed and source code routes them to candidate generation, but does not show whether those inputs changed the candidate set or explain later identity loss. No gameplay or file modifications were performed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-02 — Strategic guidance had no attributable objective progress

**Consolidated issue IDs**

V887-02

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour, blarglike:visual_quality_not_assessed, blarglike:no_valid_objective_measurements

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Functional groups**

G3, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Among 89 applicable guidance events, none was followed by attributed objective progress within the 20 s analysis horizon; the report explicitly describes temporal association only and records no objective progress events in sampled associations. Examples: guidance events 423d52271ab34935974b636fe364fda2 and 9f53855457c449c9a6fa3067847a9da8. No causal conclusion follows from this association result.

**Source functions**

Read-only evidence: data/experiments/V10.2.32/20261208_2037/episodes/20261208_2037_r01_01_blarglike_blarglike/trace.jsonl, lines 433, 454, 470, and 3879–3882. Guidance record construction: harnesses/hybrid.py, function at the guidance_record block around line 5642. Measurement applicability and skip emission: harnesses/rewards.py, ObjectiveRewardEngine.observe and _applicability_reason around lines 1368–1400 and 1538–1577; trace emission: harnesses/hybrid.py around lines 4069–4109. No relevant paired screenshots were among the supplied paths; listed screenshots frame-000000008.jpg, frame-000000012.jpg and frame-000000032.jpg do not correspond to observations 108 or 112.

**Root cause**

The recorded guidance did not alter candidate scores, selected action, or trial duration. No valid objective measurement was recorded, so the trace cannot establish attributable objective progress during either cited window. Indicator initialization returned zero accepted indicators, and later attempts were skipped because lifecycle applicability failed with missing visual anchors. Whether the lifecycle state or anchor extraction was itself wrong is unresolved.

**Roadmap milestone**

V8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "Evidence establishes that the recorded guidance did not change selected actions and that no valid objective measurement was recorded, but does not establish why discovery/applicability failed or whether progress occurred without measurement. V8.2 is the authoritative objective-aligned reward extraction milestone; no defect correction target is supported yet.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Keep the issue under investigation. Trace the zero-indicator response and the lifecycle/anchor inputs for attempted measures; correct the indicator discovery or applicability stage only if replay evidence shows a valid visible indicator was wrongly rejected. Preserve the trace distinction between guidance accepted and guidance changing action selection. Do not treat missing measurements as evidence that guidance caused no progress.

**Regression test**

Add focused trace-backed regressions covering: (1) accepted guidance that leaves scores, action selection and duration unchanged; (2) accepted guidance that demonstrably changes at least one of those fields; (3) an empty indicator-discovery response producing no valid-measurement claim; and (4) a replayed supported indicator producing a valid measurement when its lifecycle and visual anchors satisfy applicability, while an inapplicable lifecycle emits the specific skip reason. Use exact observation and event correlations.

**Measurable acceptance criteria**

On the cited replay, report zero guidance-induced selection changes for the two events and zero valid objective measurements within their respective 20 s windows, without causal claims. For any proposed measurement-stage fix, replay a supported visible indicator and record at least one valid measurement with source observation, indicator ID, finite value and applicable lifecycle/anchor evidence; retain a negative case confirming genuinely inapplicable indicators remain skipped. Do not claim gameplay-score impact without a benchmark.

**Remaining uncertainties**

Previously established: No relevant pre/post screenshots were retained for observations 108 and 112, so visual appropriateness and semantic action quality remain unassessed. The later skipped measurements are outside the cited attribution windows. The trace cannot determine whether an objective change occurred but went unmeasured.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line
