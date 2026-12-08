# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (2), V10.2.30 (1)

## Current-version corrections

### V102-01 — Player identity is lost despite enabled spatial reacquisition

**Consolidated issue IDs**

V102-01

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved, blarglike:visually_inappropriate_behaviour

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F2, F3, F6

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Player identity remained unresolved across 297 spatial updates although the capability was enabled; the trace includes four identity-confirmation events (32332b546a87461faffe94242df8bf7c, 2d56ef776822400986597a77faf47131, 9899009db902404c806e424c6d5c6d7a, 14740221eb8641e0b3e87be87785a3e6) and later unresolved identity. The run also records missing tracked resource positions and only one reacquisition. No normalized-score effect is isolated: V10.2.29 scored identically in this matched single-game comparison.

**Source functions**

harnesses/cpu/spatial.py: SpatialModel.update_frame identity evidence accumulation and confidence selection (around lines 820–1039); SpatialSnapshot.player_claim_valid and capability_evidence (around lines 226–265); harnesses/cpu/tracking.py: ObjectTracker._associate (around lines 1480–1647). The spatial identity code accepts semantic claims separately; the tracking association’s template threshold does not itself establish that a claim reached the spatial model.

**Root cause**

The evidence does not show a player-template match failing. It shows the spatial identity gates received neither a valid semantic player claim nor causal input-motion evidence at these observations. The input-motion path only accumulates identity evidence when there is a prior position, a causal dispatch or held-input transition, and observed displacement; it needs repeated evidence (default minimum_identity_observations=2). The cited observations therefore could not pass the identity confidence gate. The alleged four prior confirmations are not present in these four referenced events, so what happened before them is unresolved. Spatial candidates were provisional inputs to identity scoring; no stale or provisional candidate was emitted as the player identity.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.30

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F3", "F6"], "justification": "The runtime emits no player identity or position at the cited updates despite repeated spatial processing. The observed gates explain why those candidates were not promoted, but the evidence does not establish why valid semantic or causal motion evidence was unavailable. V10 is the authoritative milestone supplied for this issue; this is a proposed classification only.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.30"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Trace and correct the handoff that should supply fresh, source-grounded player identity: either pass a validated player-template match as a semantic claim tied to the current track, or preserve the causal dispatch-to-track motion evidence across reassociation. Keep stale claims and provisional entity counts ineligible for confirmed identity.

**Regression test**

Add focused tests for (1) a fresh template reacquisition producing a current-track semantic claim that yields a confirmed player ID and fresh position, and (2) a provisional or stale claim plus stationary candidates and no causal dispatch remaining unresolved. Verify the tested claim’s track ID survives any reassociation mapping.

**Measurable acceptance criteria**

On the positive fixture, the current snapshot emits the reacquired track ID with identity confidence >=0.6 and player_position_available=true with freshness <=0.6 seconds. On the negative fixture, player_track_id remains unconfirmed and player_position_available=false. In a retained blarglike trace, every emitted player ID must map to a fresh current entity or a still-valid identity gap; no provisional candidate may be promoted without validated semantic or repeated causal motion evidence.

**Remaining uncertainties**

Previously established: The cited event IDs do not substantiate the description that four confirmations occurred; all four are unresolved snapshots. The retained evidence cited here does not determine whether earlier identity was confirmed and later lost, whether player-template detection failed, or whether an upstream semantic-claim or dispatch-correlation handoff failed. The supplied screenshots are from observations 8, 12, 32 and 40, so they do not visually establish the scene at observations 1180–1192. No decision-quality or causal gameplay outcome assessment is supported.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-01 — Objective rewards remain unattributed to actions

**Consolidated issue IDs**

V887-01, V102-02

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The enabled coach-mode pipeline produced 51 objective rewards and 110 measurements, including 70 valid measurements, but zero rewards were attributed and zero objective-learning updates occurred. The supplied evidence names reward events 23ac257e63e24a22b59b2cf25a2f5295, 55b877a2a2e144c0a6b1d9f84c07331f, 26fff2d7eaf34ac0aa7c38e7a6fdb474, d2ded22ecf0b4abfa69ffe9e319ca2d9, and 42d5cb2603144b9e886fdbd1c0932376. The only recorded stop-reason sample for this path is reward_has_no_action_execution_or_trial_link; evidence does not establish whether missing links are a producer defect or correctly conservative attribution.

V82-03 failed on one of 51 reward events; event b824c462a55d4611bdf4115d6a012787 is the reported failure. The check reports one invalid event and no duplicate IDs. This is a contract violation in the enabled reward pipeline; the supplied evidence does not identify whether the source observation is absent or identical to the prior observation.

**Source functions**

harnesses/rewards.py:ObjectiveRewardEngine.record_executions (around 903), ObjectiveRewardEngine.observe (around 961 and attribution eligibility logic around 1269–1360), ObjectiveRewardEngine._action_matches_expected (1503); harnesses/hybrid.py caller around 3981; tools/abti/analysis.py finding construction around 2703–2709. Trace: episodes/20261208_1938_r01_01_blarglike_blarglike/trace.jsonl, including reward events 66da10907a2b459c81987d0367c76e1 and c79d6579dd4c4a5c811f2fb8bdf41371, measurements 4776–4807, dispatches 4743, 4772, and 4800, and trials 4787–4788.

harnesses/rewards.py: ObjectiveRewardEngine.observe, first-event baseline handling around lines 1147–1168 and RewardEvent construction around lines 1341–1346. tools/abti/checks.py: temporal consistency predicate around lines 351–360. Trace evidence: sequence 5465–5466, event_id b824c462a55d4611bdf4115d6a012787. Observation ID: gga-1:blarglike:1084. Relevant screenshot reference: episodes/20261208_1938_r01_01_blarglike_blarglike/screenshots/frame-000001084.jpg (not inspected).

**Root cause**

Unresolved at the internal eligibility boundary. For confirmed battery changes, measurement and physical dispatch/trial records are present in the trace, but ObjectiveRewardEngine emits no candidate, trial, execution, or dispatch link. The 40 uncertain extraction rewards lack usable objective values, and the mission_success record lacks a prior observation reference. The trace does not establish whether action outcome history was missing at record_executions, or a timing, scene, action-semantic, or ambiguity filter excluded candidate dispatches.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "Trace evidence confirms missing attribution output despite physical dispatch and trial evidence for sampled confirmed battery changes, but does not identify which internal producer or eligibility filter broke the link. The issue remains an investigation under the authoritative V8.2 objective-aligned reward extraction milestone; no defect disposition or patch target is supported yet.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

At the attribution boundary, record a bounded per-reward diagnostic that lists measurement observation IDs, candidate eligible physical dispatch IDs, trial/execution IDs, and the first rejection reason (timestamp availability/window, scene/episode mismatch, action semantics, or multiple trials). Then correct the failing link at its producer or filter, retaining conservative no-attribution when evidence is genuinely ambiguous.

For a first-event appearance without a real compatible prior observation, preserve the event as uncertain or explicitly distinguish an unknown baseline from a measured transition; do not emit it as a beneficial/detrimental temporal change with null previous_observation_id. Keep the actual source observation ID. Do not invent a prior observation ID. If the contract instead intends to allow first-event records without prior IDs, revise the contract and check together to recognize an explicit baseline-unknown marker, while retaining safeguards against treating such an event as a confirmed transition.

**Regression test**

Add focused ObjectiveRewardEngine tests using synthetic observations and action_outcome histories: a confirmed transition with one matching certain dispatch must retain candidate, trial, execution, and physical-dispatch references; missing action_outcome, uncertain timing, wrong scene, mismatched action semantics, and multiple candidate trials must each report their specific rejection reason and remain unattributed. Include an instrumentation assertion that each emitted reward has a diagnostic record.

Add a focused ObjectiveRewardEngine.observe regression case for a configured event_occurrence indicator whose first eligible measurement equals target_value and has no compatible baseline. Assert the emitted record does not claim a confirmed directional change with missing previous_observation_id; preserve source_observation_id and verify serialized trace evidence passes the corresponding ABTI temporal check only when contractually valid. Also retain coverage for ordinary measured transitions with distinct nonempty source and previous IDs.

**Measurable acceptance criteria**

For deterministic fixtures, all unique eligible dispatches and their trial/execution IDs are visible in the emitted diagnostic, and single-trial eligible transitions are attributed exactly once. Ambiguous or ineligible transitions remain unattributed with an explicit reason. On a retained benchmark artifact, every confirmed reward has a traceable measurement chain and attribution decision; extraction-uncertain rewards remain explicitly unlearned. Gameplay score impact remains unvalidated until a benchmark runs.

In the focused producer regression, no beneficial/detrimental objective event is emitted with a null, missing, or source-equal previous_observation_id. For a real transition, both IDs are present and distinct. The ABTI V82-03 check flags malformed provenance and accepts valid provenance; tests cover both cases. No gameplay benchmark is required to establish this provenance correction.

**Remaining uncertainties**

Previously established: Only sampled trace rows and the supplied index screenshots were inspected. The trace does not serialize ObjectiveRewardEngine.execution_history or candidate rejection diagnostics, so the exact failing attribution step remains unknown. Screenshot evidence does not cover the sampled reward transitions.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V889-05 — Tactical recommendations have little demonstrated decision influence or outcome evidence

**Consolidated issue IDs**

V889-05

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour, blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The tactical model completed 296/296 recommendations with 293 arbitration-age samples, but T-05 reports only one selected recommendation, zero changed CPU decisions, two dispatches, and zero outcomes. This run does not establish whether the recommendations were inappropriate, whether arbitration limited influence, or whether outcome linkage was unavailable.

**Source functions**

`harnesses/hybrid.py:_tactical_selection_event` computes `changed_cpu_decision` by comparing the CPU preferred candidate with the tactical candidate. `harnesses/hybrid.py:record_tactical_dispatch` emits recommendation dispatches keyed by execution ID. `harnesses/hybrid.py:_record_tactical_reward` emits `tactical.outcome` only when a reward links to an attributed execution. `tools/abti/checks.py` T-05 separately counts selected recommendations, changed decisions, dispatches and outcomes. Trace: `episodes/20261208_1938_r01_01_blarglike_blarglike/trace.jsonl`, especially the cited event IDs and trial completion.

**Root cause**

The apparent selection did not change the CPU decision: the tactical candidate and CPU preferred candidate were identical. The dispatch records are linked to that request and trial, but they represent two distinct physical executions from two source observations, not two changed CPU decisions. The trial has a terminal observation link at 976, but no explicit tactical outcome/reward attribution, so tactical benefit remains unestablished. No policy defect is confirmed by this evidence.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7", "F8", "F9"], "justification": "The event chain resolves which recommendation was selected and how its candidate reached two physical inputs, while confirming no changed CPU decision and no attributable tactical outcome. This is an evidence/attribution follow-up to the authoritative V8.8.9 tactical outcome exploration milestone; the trace does not establish a corrective defect or a policy-quality failure.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

For clearer attribution, preserve the source observation ID on each `tactical.recommendation_dispatch` record and report candidate agreement separately from tactical influence in T-05. Keep the two dispatches distinct by execution ID. Link the trial’s terminal observation to its outcome record when an assessed effect or attributed reward exists; do not infer an outcome from trial completion or visual change alone.

**Regression test**

Extend `tests/test_hybrid.py::test_tactical_selection_event_reflects_final_lifecycle_arbitration` with an equal-candidate case asserting `selected=true` and `changed_cpu_decision=false`. Add a focused ABTI fixture with one request, two distinct execution IDs and source observations, one shared trial ending at an observation, and no attributed reward; assert one selected recommendation, zero changed decisions, two physical dispatches, preserved source/terminal observation links, and zero tactical outcomes.

**Measurable acceptance criteria**

On the regression fixture, selection, influence, physical dispatch and outcome counts must remain distinct and match the events exactly; each execution must retain its own source observation, and the trial terminal observation must be traceable. A tactical outcome count may increase only when an explicitly linked assessed effect or reward is present. No gameplay-score claim is supported by this investigation.

**Remaining uncertainties**

Previously established: The response prompt describes a title-screen start objective, while the retained selected-action screenshot shows an active dungeon HUD. This suggests stale objective context, but the recommendation matched the CPU candidate and therefore did not change the decision. The screenshots and trial record do not establish that the tactical recommendation caused the player movement or that the movement was beneficial. No tactical outcome event or linked objective reward supports a causal effectiveness assessment.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line
