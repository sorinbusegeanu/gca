# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (3), low (1), medium (1)

**Counts by target version**

Unresolved (4), V10.2.97-lumine2-cpu-busy-reset-recovery (1)

## Current-version corrections

### V889-04 — Action execution accounting reports completions beyond selected decisions

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist; also a single unmatched completion in Off Line

**Trace evidence**

ABTI R-12 identifies 1,394 Asteroid completed actions versus 1,312 selected action decisions, including 82 completion IDs without a matching selected decision; Off Line has one unmatched completion ID. Effective action totals equal traced completed totals, while per-game physical dispatch counts are lower. The summarized evidence supplies representative unmatched IDs 007c914051e842fd89e7289c0fe79c29, 1123287aa6734a8085b7446270c42080, 131df69cb7ed4838ae5869f3b05f8a10, 1627d0fbd0e5401dabc57f2b45be0f4f, and Off Line 1602083e362349209ed799c511f5c35c; it does not supply the event IDs for the underlying records. The same check reports selected/completed accounting mismatches, so the finding concerns reconciliation and is not evidence that gameplay actions were physically duplicated.

**Source functions**

`tools/abti/runtime_evidence.py`: `episode_runtime` (decision and feedback event collection; selected ID aggregation and unmatched-ID comparison). `tools/abti/checks.py`: R-12 comparison of completion/effective counts against selected non-skip decisions. `agents/gga_adapter.py`: `_trace_observation` emits `action.execution_feedback`; `_emit_agent_decision_event` emits `agent.decision`.

**Root cause**

Confirmed reconciliation gap: the selector recognizes `agent.decision`/`legacy.decisions` as selection records, but does not account for Lumine adapter records such as `lumine_cpu.assessment`. The evidence establishes this omission and shows at least one counted completion with `actual_input: false`. It does not establish which event type or source observation produced each of the 82 Asteroid IDs, or whether every unmatched ID has a corresponding Lumine assessment/selection record. Therefore the precise origin of those IDs remains unresolved; duplicated physical gameplay actions are not demonstrated.

**Roadmap milestone**

V8.8.9

**Recommended target version**

V10.2.97-lumine2-cpu-busy-reset-recovery

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace-backed selector omission is an ABTI accounting defect. The supplied evidence does not support associating it with a specific authoritative roadmap milestone, so that field remains Unresolved.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.97-lumine2-cpu-busy-reset-recovery"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Reconcile by execution identity across all authoritative selection records emitted by the Lumine adapter, including assessment/selection events where they represent selected executions. Keep `actual_input: false` completions distinguishable from physical dispatches, and avoid treating lifecycle waits or other non-action completions as completed gameplay actions. If an execution has no decision or adapter selection record, retain it as an explicit unexplained completion rather than silently matching it by time or observation proximity.

**Regression test**

Add focused synthetic tests for `episode_runtime`: (1) an `action.execution_feedback` completion matched to a Lumine selection/assessment record is not reported unmatched; (2) an unrelated completion remains unmatched; (3) `actual_input: false` remains separate from physical dispatch and does not inflate completed gameplay-action totals; (4) existing `agent.decision` matching remains valid. Do not use gameplay for these regression tests.

**Measurable acceptance criteria**

On the retained V10.2.97 artifact, each of the 82 Asteroid and one Off Line unmatched IDs is classified through an explicit execution-ID relationship to a recognized selection record or remains explicitly unexplained. R-12 no longer reports a mismatch solely because a Lumine selection record was omitted. Completions marked `actual_input: false` do not inflate the completed gameplay-action total. Synthetic tests cover matched adapter selection, unmatched completion, and no-input completion paths.

**Remaining uncertainties**

The compact index provides only three representative Asteroid unmatched IDs and no event IDs for the unmatched records. Exact event types and selection relationships for the 82 Asteroid IDs cannot be confirmed without retrieving their referenced trace records. The provided source references identify `tools/abti/checks.py` but not selector implementation; `tools/abti/runtime_evidence.py` was inspected because R-12 calls its episode accounting. No screenshot directly supports a semantic gameplay-decision assessment, so none is made.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10.2.97-BLARGLIKE-ZERO — Blarglike made no normalized-score progress

**Consolidated issue IDs**

V10.2.97-BLARGLIKE-ZERO

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Trace evidence**

The episode completed with raw score 1 and normalized score 0.0. Its trace summary reports 1,236 physical inputs, 1,447 completed actions, and 21 lifecycle interruptions; Lumine produced 306 calls, with 483 valid empty actions across all games. However, the supplied evidence contains no exact sampled decision windows or screenshots for judging whether selected actions fit the game state. The V10.2.96 comparison is explicitly incomplete for Blarglike, so it cannot establish a matched score regression.

**Source functions**

`agents/lumine2_cpu.py`: `_build_lifecycle_decision` supplies lifecycle observations, instructions, and allowed keys; `decide` prioritizes the CPU lifecycle proposal before candidate arbitration. These functions identify relevant decision paths but do not, by themselves, explain the later zero score. Exact cause remains unsupported by supplied paired evidence.

**Root cause**

Unresolved. The startup evidence establishes that the lifecycle path waited on an unchanged start screen before dispatching ArrowRight, and that the screen remained visually unchanged immediately afterward. It does not establish whether that short startup delay caused the zero score. Later dispatched keys lack paired screenshots here, so their appropriateness and progress cannot be assessed. Aggregate interruption/action counts and the fragmented frame do not demonstrate causality.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The indexed evidence confirms selected and physically dispatched startup actions but lacks screenshot/trace pairs for later actions and cannot identify the cause of the zero score. Reclassification as a defect or association with a roadmap milestone is unsupported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

For investigation follow-up, inspect a small set of later lifecycle interruptions with exact decision, dispatch, subsequent observation, and screenshot associations. If paired evidence confirms repeated waits or resets while active play is visible, correct the lifecycle decision path to distinguish a start prompt from an in-progress scene and permit a grounded start action. Do not change behavior based on the unpaired later dispatches.

**Regression test**

Add a focused regression for lifecycle decisions on visually unchanged title frames: verify the policy can choose a supported start key after bounded title-frame verification, dispatches it once, and does not repeat wait indefinitely. Add a paired active-play case to verify the title-start action is not emitted after the scene changes. This is a proposed test; no tests were run.

**Measurable acceptance criteria**

On deterministic title-frame fixtures, emit a supported start action within the configured bounded verification window and confirm its physical dispatch is associated with the source observation; once active-play evidence is present, emit no title-start action. For a score claim, require a matched benchmark rerun and report Blarglike normalized score; this investigation provides no score-based causal claim.

**Remaining uncertainties**

Later interrupted decision windows and their post-action screenshots were not retrieved because the compact index supplied no exact references for them. The 0.0 normalized score does not establish decision quality or action causality. Memory lookup provided only prior Blarglike investigation context, not evidence for this episode.


### V81-05 — Player identity and position remain unresolved in three games

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved, cavebots:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Trace evidence**

The enabled spatial model ran 4,258, 4,192, and 4,288 events respectively, but diagnostics report no player track, confidence 0, or position. The corresponding findings cite trace events 8b9d29607e6841aa8c9bd812682fea3e, bfd8e027bc234cada69b49523786b880, a6fdc49aa6bc437a8171a68219b7da26, f00f026cbc2642358ee271c7adda5371 (Asteroid); 28197f947b3f4f4b9e60c450c5284562, 2459fb5dd5474dccba3e686e30776702, d17a997f412c4d28b515dbecb486d5a0, 9cfc1391f8fe43c687b58dd5d42fb436 (Blarglike); 23f1848bad0540dc915a68d1239aea50, 4e97a98e599e478aa3e4768433703b0c, 288ccb258f02479cb868a93771cc856f, cc064afd4b4c41228072722116f79a54 (Cavebots). Off Line did confirm input-motion correlation, but has no position event. The supplied evidence says accuracy requires annotated fixtures, so it does not establish whether tracking violates its contract or whether these scenes lack sufficient identity evidence.

**Source functions**

harnesses/cpu/tracking.py: AutonomousObjectTracker (visual object detection/tracking, not semantic player confirmation); harnesses/cpu/spatial.py: SpatialWorldModel.update_frame (identity confirmation and position publication), spatial_capability_evidence; agents/lumine2_cpu.py: _refresh_exploration_candidates; harnesses/cpu/adaptive_explorer.py: AdaptiveExplorer.update_visual_candidates (player-based spatial candidate gate). Relevant source behavior: identity accepts validated semantic claims or repeated input-motion evidence; spatial-control candidates require a player position.

**Root cause**

Partly confirmed, with the three-game root cause unresolved. The tracker maintains visual object tracks, but these events show no semantic player claims and no input-motion correlations sufficient to validate a player identity. Candidate refresh passes the available snapshot entities to AdaptiveExplorer.update_visual_candidates, but only derives player_position from a confirmed player track. Player-based spatial-control generation is gated on both spatial_control and a non-null player position, so it cannot run for these observations. The Blarglike frame is visually suggestive of identifiable player evidence, but one screenshot cannot establish whether the identity mechanism's input-motion evidence was available and correctly evaluated. The Cavebots screenshot shows no active player, and Asteroid Capitalist has no indexed screenshot evidence here. Thus the evidence confirms an identity/position output gap and its effect on player-dependent candidate generation, but not a contract violation across all three games.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F3"], "justification": "The cited traces establish missing identity and position and a downstream gate, while the available visuals support only a partial judgment: Blarglike appears identifiable, Cavebots is a defeat screen, and no Asteroid Capitalist screenshot is indexed. The evidence does not prove a tracker contract violation across the affected games. This is an investigation proposal only and does not change the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Add a reproducible, screenshot-backed regression fixture for the active Blarglike scene and representative active scenes from Asteroid Capitalist and Cavebots. Establish player identity only from permitted visual evidence or repeated, temporally matched input-motion evidence; preserve the existing confidence and freshness requirements. Verify that the confirmed track and source observation propagate into player_position and that fresh player position enables spatial-control candidate generation. Keep scenes without sufficient evidence explicitly unresolved and ensure they do not receive an invented player position.

**Regression test**

Add offline tests using annotated screenshot fixtures and corresponding input/observation sequences. Assert that identifiable supported player evidence produces a fresh player_track_id and position with matching source_observation_id; that the resulting snapshot reaches AdaptiveExplorer.update_visual_candidates and enables player-dependent spatial candidates when spatial controls are supported; and that ambiguous, defeat, stale, or identity-conflicting scenes publish no player position and produce no player-dependent spatial candidates. No tests were run for this read-only investigation.

**Measurable acceptance criteria**

For each of the three games, on at least one annotated active-scene fixture with unambiguous player evidence, the tracker identifies the annotated player with confidence >=0.6, publishes a position no older than 0.6 seconds tied to the fixture observation, and the candidate refresh receives that position and can generate a spatial-control candidate when a target or threat and supported controls are present. On ambiguous or defeat-screen fixtures, player identity and position remain unavailable and no player-dependent spatial-control candidate is generated. Report per-game fixture results and retain the existing no-false-identity behavior.

**Remaining uncertainties**

Previously established: No exact pre/post decision window is supplied, so no semantic decision-quality assessment is supported. The four Asteroid Capitalist observations have no screenshot references in the compact index. The Blarglike evidence is one referenced frame and does not establish which player-identification evidence was available over time. The Cavebots screenshot is a defeat screen and cannot determine whether player identity should have been available during the earlier active observations. No causal outcome or score claim is made.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V883-04 — Decision-timeout cause and interrupted gameplay remain unlocalized

**Consolidated issue IDs**

V883-04

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist

**Trace evidence**

The benchmark recorded 22 decision timeouts, all 15 Asteroid timeouts plus 7 Blarglike timeouts across the run; the R-05 evidence includes timeout/error events c59b8cce78c844d083cf05f17c23fa11, 0bc9702be7894cf4acde75e27a54a63a, 0ab8d012ad00415993221181e963544f, 95e84f9e086c42438320e4473a57ac85, 8133684ae1e74e43b4f624e2975ebe01, 7ad980189899495f899bac6b64a363c4, 533dfcd10d3a40cd8b4945d54e1b4045, eddc9669f26148c38161b43c7fcc7b6c, 8897f8254ba649f9997ba09d3fca0268, 35b12a8a1f214a5fa5e23754ebbb8f52, 9b83a58b8950479aa661f71dded54c86, and 76f3513ed5884200b0b048dde7493a0e. R-06 reports seven failed requests and one actual timeout, while the other six are late failed requests after the episode interval; it reports no parse failures. Asteroid diagnostics record four gameplay interruptions and a maximum inter-dispatch gap of 128.6 seconds. This evidence does not connect each gap to an unheld wait versus an outstanding physical action or identify the request-side cause.

**Source functions**

agents/lumine2_cpu.py and agents/lumine2.py (request/timeout paths; exact function reference unavailable in supplied evidence); ABTI checks R-05/R-06

**Root cause**

Unresolved: timeout totals combine one actual timeout with failed requests, and the trace evidence supplied does not tie the long dispatch gap to a specific decision or held action.

**Roadmap milestone**

V8.8.9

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

### V10.2.97-BEHAVIOR-VISUAL-EVIDENCE — Reusable-behavior effectiveness cannot be assessed from this run

**Consolidated issue IDs**

V10.2.97-BEHAVIOR-VISUAL-EVIDENCE

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

The run reports no reusable-behavior candidate records or CPU-selected behavior candidates in any game; behavior-window sample counts are 638, 125, 31, and 675, respectively, but zero were sampled for visual assessment. The supplied component_decision_windows and attached_visual_evidence arrays are empty. Selection/execution/progress and the required paired screenshots therefore cannot be independently distinguished or judged from supplied evidence.

**Source functions**

harnesses/cpu/adaptive_explorer.py: decide, select_from_assessment (behavior selection path; exact event-level references unavailable in supplied evidence); ABTI G3 diagnostics

**Root cause**

The evidence package contains no sampled behavior windows or screenshots. This establishes an evidence gap for this assessment, not an ineffective behavior or a failed enabled reusable-behavior implementation; reusable_behaviors is disabled in the run configuration.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 638 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 125 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 31 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 675 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=638.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=125.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=31.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=675.
