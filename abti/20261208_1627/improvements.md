# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

CAPABILITY_GAP (1), INVESTIGATION (3), OPTIMIZATION (1)

**Counts by severity**

high (3), medium (2)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### V10-PLAYER-IDENTITY — Spatial model did not retain a grounded player identity

**Consolidated issue IDs**

V10-PLAYER-IDENTITY

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved, blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

CAPABILITY_GAP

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

The functional diagnostics report no player track, position, or identity confidence, with identity provenance insufficient_input_motion_evidence. Entity position samples are present, but are not grounded relative to the player. The supplied diagnostics cite events 4f2eed0e45e64af28c58e901cf3df8f9, 18ee86471b3d4e45b095a53ad554dce1, a7c2484edf7943799b58c072d25bc185, and b2375d37ff7649909e8c768948c0d3c8. S-02 reports one confirmed identity observation, so the evidence does not show identity was absent throughout the episode.

**Source functions**

harnesses/cpu/spatial.py: SpatialWorldModel._reassociate_tracks, SpatialWorldModel.update_frame, SpatialSnapshot.player_claim_valid, SpatialWorldModel.navigation_suggestion. harnesses/hybrid.py: _merge_confirmed_spatial_player and the spatial-to-CPU candidate integration. Roadmap association: docs/roadmap.md, V10 — Spatial understanding and world modelling (F2/F3/F6/F7).

**Root cause**

The evidence confirms identity was established briefly and absent at the four late snapshots; it does not establish why it was lost between observations 64 and 1180. In spatial.py, identity evidence is keyed by track ID; _reassociate_tracks transfers it only for a unique appearance- and motion-compatible remap. update_frame can drop the player claim when its track is no longer present or the identity gap exceeds the configured 3 seconds. The raw events provided do not show whether tracker churn, missing input-motion correlations, role changes, or another condition triggered the loss. This supports a sustained-identity capability gap, not a confirmed implementation defect.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F3", "F6"], "justification": "Identity appears in one confirmed observation but is absent in the four cited late snapshots. The sustained-identity gap is in V10 scope and should be closed for spatial-model acceptance; the available evidence does not isolate a code defect or measure score impact.", "roadmap_milestone": "V10 — Spatial understanding and world modelling", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Trace the confirmed identity's track lineage through the transition from observation 64 to the later snapshots. If track IDs change, ensure confirmed identity history transfers only across a unique appearance- and motion-supported remap; if the entity remains but input-motion evidence stops, reacquire identity from fresh confirmed movement. Keep stale or ambiguous identity out of CPU candidates. navigation_suggestion should also reject an identity whose player entity is stale, rather than relying only on confidence and a non-null track ID.

**Regression test**

Add focused SpatialWorldModel regression coverage for a confirmed input-motion identity followed by a unique, supported track-ID change, plus ambiguous/no-match and stale-entity cases. Verify identity follows only the supported remap and that _merge_confirmed_spatial_player and navigation_suggestion reject missing, ambiguous, or stale identity. No tests were run during this read-only investigation.

**Measurable acceptance criteria**

In a deterministic fixture, a uniquely supported remap preserves the identified player with confidence >=0.6; ambiguous or unsupported remaps never produce a player claim. Candidate injection and navigation reject identity/entity evidence older than 0.6 seconds. On an annotated blarglike replay, report the count and fraction of trackable snapshots with a grounded identity, and retain evidence that every injected candidate identity meets the freshness gate. Gameplay score impact remains unvalidated until a matched benchmark runs.

**Remaining uncertainties**

Previously established: The referenced trace evidence does not establish the intervening track lineage or why input-motion confirmation ceased. The 296 spatial update count and one confirmed identity observation indicate sparse confirmation, but do not prove the player was visually trackable in every update. The deterministic S-02 check records one confirmed observation and notes that annotated fixtures are still required for identity accuracy. The issue classification is only a proposal; no persistent register was changed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Strategic objective initialization exceeds the latency target

**Consolidated issue IDs**

V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The validated objective arrived 22.684s after the first observation; the request's inference stage took 22.521s. Event aa076682c6fb4e35ad578c66d593166e records the initialization; first observation gga-1:blarglike:8. The 60s run scored 2 raw (0.0011099 normalized), but does not establish that initialization delay caused the score.

**Source functions**

harnesses/hybrid.py: _select_v81c_request_type (objective request eligibility and priority), _schedule_minimal (around line 10328; request construction and scheduling), propose (around line 10516; awaits self.vlm.step and records inference latency), and _commit_strategic_update (around line 9407; commits the validated proposal). Trace evidence: V10.2.26 trace line 14 records immediate routing; line 1511 records the objective model request with created/submitted timestamps; line 1512 records its response and 22.521s latency; line 1521 records objective initialization. Matched V10.2.25 initialization is trace line 1270. No implementation-level defect in scheduling or commit is demonstrated.

**Root cause**

Confirmed: request scheduling and commit time do not explain the late initialization in either matched trace; inference dominates both delays. The evidence does not identify why the inference call is slow below the model/backend boundary. It does not establish that reducing initialization latency improves normalized score; the supplied V10.2.26 score alone cannot establish that causal link.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F1", "F5"], "justification": "Repeated runs confirm a high inference-latency optimization opportunity, while scheduling and commit are fast. No implementation defect or causal normalized-score benefit is established, so a corrective patch version and progression block are unsupported. V8.1 is the authoritative roadmap label associated with the initialization check.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep the existing immediate objective scheduling. Profile the startup inference path and, if supported by the configurable backend, route only mandatory initial objective requests through a lower-latency profile with a bounded startup context and response budget. Add stage timing for backend queue/start separately from inference execution before selecting a more specific optimization; current traces do not separate those lower-level contributors.

**Regression test**

Proposed read-only-safe regression: a deterministic harness test with a controlled fake backend should verify that the initial objective request is routed from the first informative observation without optional-request starvation, and that request, inference, validation, and commit timings are recorded separately. This investigation did not run tests or gameplay.

**Measurable acceptance criteria**

For the objective initialization latency target, require request scheduling within 2s, validated objective within 15s, and actionable guidance within 20s of the first informative observation; verify on repeated matched blarglike runs with the same model, seed, duration, and runtime. Claim normalized-score improvement only if repeated matched runs show a supported positive normalized-score change; latency reduction alone is not score evidence.

**Remaining uncertainties**

Previously established: The traces do not distinguish backend queue delay from actual model generation or other provider/runtime overhead. The matched V10.2.25 and V10.2.26 latencies show recurrence, but do not isolate a latency intervention or its score effect. The first screenshot confirms the startup prompt; no pre/post action screenshot pair supports a semantic action assessment.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Required investigations

### V883-01 — Objective indicator discovery did not register usable indicators

**Consolidated issue IDs**

V883-01

**Related findings / functional areas / groups**

blarglike:late_objective_initialization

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

G5 records one discovery attempt, zero proposed or accepted definitions, and a cancelled terminal state. Its blockers include objective_model_unavailable once and another_strategic_request_selected twice. Events ac91d7c670d7459898971821b32695ee, 8b5f6a47923545a889d0a5929cc6bf0b, 617161eedff84f449049412f9dcfb2e7, ecea80446b31474389ded233c0a16a4d, and c7533cfb22a242379c834710c686b2c5 are listed as evidence; no measurement or reward events were observed.

**Source functions**

Trace: episodes/20261208_1627_r01_01_blarglike_blarglike/trace.jsonl, events ac91d7c670d7459898971821b32695ee (observation gga-1:blarglike:8), 8b5f6a47923545a889d0a5929cc6bf0b and aa076682c6fb4e35ad578c66d593166e (request c810b1b2daca4832bd36e4defb937e81), 617161eedff84f449049412f9dcfb2e7, ecea80446b31474389ded233c0a16a4d, c7533cfb22a242379c834710c686b2c5 (observations 352, 592, 744), and terminal events 6286–6287 (request 8cfc62ed8bf34b57a7ee3b2de0c065fc). Screenshot: episodes/20261208_1627_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg. Source boundaries: StrategicHarness._select_v81c_request_type and _emit_indicator_discovery_eligibility in harnesses/hybrid.py; StrategicHarness._commit_strategic_update; ObjectiveRewardEngine.register and ObjectiveRewardEngine.observe in harnesses/rewards.py. Existing focused test: tests/test_v81_simplified_coaching.py::test_indicator_discovery_reaches_reward_registry_through_production_proposal.

**Root cause**

For this run, the initial objective response supplied no indicator definitions. A later dedicated discovery request was selected, but remained unresolved until the official agent process exited and was cancelled. Thus the cancellation occurred at the request-lifecycle terminal stage, not during indicator validation or registration. The trace does not establish why the dedicated inference did not return before episode end. Source code has a registration path in StrategicHarness._commit_strategic_update and measurement paths in ObjectiveRewardEngine.register and ObjectiveRewardEngine.observe, but this artifact does not demonstrate successful runtime registration or measurement when the model is available.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The trace identifies an empty initial definition list and a dedicated discovery request cancelled at expected episode end, but does not show whether that request would have returned usable definitions or establish a registration/measurement runtime defect. Runtime acceptance remains unproven; retain the investigation pending a completed trace through measurement.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep the investigation open until a retained run shows the dedicated indicator_discovery request completing after objective initialization. If inference latency prevents completion during the episode, prioritize discovery immediately after objective initialization and preserve an explicit timeout/episode-end terminal reason. Verify the completed response through validation, registry commit, and a subsequent valid measurement before classifying the pipeline as operational.

**Regression test**

Add or extend a deterministic trace-replay/fixture test covering: an objective_understanding response with no indicators; objective model availability; dedicated discovery selection and episode-end cancellation; then a completed discovery response containing a valid definition. Assert the cancellation is not counted as a completed attempt, the completed definition reaches ObjectiveRewardEngine.register, and a compatible subsequent observation produces a valid measurement. Existing registry-path test covers part of this chain but not the cancellation-to-retry lifecycle.

**Measurable acceptance criteria**

In the regression fixture, cancellation must remain distinct from response failure and successful discovery; a valid completed definition must produce registered_count=1 and at least one valid measurement on the next compatible observation. For runtime acceptance, retain trace evidence of objective-model availability, completed indicator_discovery, accepted registration, and a later valid measurement in the same episode. Record discovery completion latency and require completion within the 60-second episode window; do not infer gameplay-score impact without a matched benchmark.

**Remaining uncertainties**

Previously established: No indicator_discovery model response was retained for request 8cfc62ed8bf34b57a7ee3b2de0c065fc, so its potential output and any downstream validation result are unknown. The artifact contains no registered indicator or measurement events. No semantic gameplay decision was assessed because the cited screenshot is the pre-game screen and does not provide exact post-action visual evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V10-VISUAL-QUALITY — Visual entity and player-grounding accuracy was not assessed

**Consolidated issue IDs**

V10-VISUAL-QUALITY

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

G3 classifies visual quality as not assessed. The diagnostics report many obstacle updates and resource/threat updates, but no annotated visual-accuracy evaluation; finding blarglike:visual_quality_not_assessed cites events 0e997ea2553b4b0a87793c415452d71e, 08f83c320f7241f8aefbcb08bb24d832, 373c7e153c194213967c9c284655bedd, and a8892b37252f414f8de3cedcbae9f5e9.

**Source functions**

docs/roadmap.md (V10); the supplied evidence does not identify a repository function or line for visual entity estimation.

**Root cause**

The run has no annotated visual fixtures establishing whether its tracked entities and positions are accurate.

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

### V887-03 — Strategic guidance has no attributed progress evidence

**Consolidated issue IDs**

V887-03, V889-05

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9, F7

**Functional groups**

G3, G5, G6, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 reports 27 applicable guidance events and zero followed by attributed objective progress within 20 seconds. Its interpretation explicitly limits this to temporal association, not causality; examples include events 5b5a68f51bb645348a6b730c1f912f96, d8f36eb82584495d8e9d0b63dfec93c0, f685af1df3ae4052a84f67cd4c5775cf, and 230aea1794424bc088a77e8b7ca24c09.

T-05 reports 290 recommendations, six selected and dispatched, zero changed CPU decisions, and zero outcomes. The supplied decision windows label recommendations inconclusive because they were rejected without an execution outcome. Their screenshots depict CPU actions, but the recommendation content is not included, so tactical appropriateness cannot be judged from this evidence.

**Source functions**

`tools/abti/checks.py` (E-06 filtering and temporal association); `harnesses/rewards.py` (`ObjectiveRewardEngine.record_executions`); `harnesses/hybrid.py` (objective reward event emission).

docs/abti-issues.md (V889-05); T-05 in the supplied benchmark evidence.

**Root cause**

Unresolved at the gameplay-measurement level. The E-06 association check in `tools/abti/checks.py` only counts beneficial `learning.objective_reward` or `reward.objective_event` records that include `attributed_execution_ids`, then checks whether one appears within 20 seconds of guidance. The run supplies no such progress records, so the check cannot distinguish absent progress from unavailable or unproduced progress measurement/attribution. `ObjectiveRewardEngine.record_executions` in `harnesses/rewards.py` records physical dispatch identity, and `harnesses/hybrid.py` emits objective reward events with attribution when the reward engine produces them; this trace does not show whether reward extraction lacked a measurable indicator or attribution failed upstream.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The trace confirms no qualifying progress records, but cannot show whether guidance was followed by measurable objective progress or identify a defect in reward measurement or attribution. Evidence supports retaining the investigation; it does not support reclassifying the issue or selecting a roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Keep this as an investigation until a trace can distinguish objective measurement failure from missing dispatch attribution. In a follow-up read-only investigation, trace one accepted guidance request through its physical dispatch records and subsequent objective measurements/reward events, including indicator ID, classification, attributed execution or physical-dispatch IDs, and source observation IDs. If a qualifying reward exists but is omitted or unmatched by E-06, correct the event schema or association logic. If no valid objective measurement exists, record that gap explicitly instead of treating zero associations as evidence of ineffective guidance.

**Regression test**

Add focused synthetic cases for E-06: a beneficial objective reward with a valid attributed execution within 20 seconds associates; one without attribution does not; one outside the horizon does not; and no reward events yields zero associations without claiming guidance ineffectiveness. For a retained trace, verify dispatch-to-reward IDs and observation references resolve before counting it.

**Measurable acceptance criteria**

On a retained artifact with at least one applicable guidance event and measurable objective progress, every counted progress event has a valid attributed execution that resolves to an `input.dispatched` physical action, and a valid objective reward within the 20-second horizon is associated with the guidance event. Synthetic cases pass all four conditions above. When those prerequisites are absent, report insufficient attribution evidence rather than interpreting the zero association rate as an effectiveness result.

**Remaining uncertainties**

Previously established: No exact pre/post screenshot pair for the cited guidance observations was examined, and the trace does not link those guidance observations to a specific physical action sequence and subsequent objective measurement. The supplied screenshot references are `episodes/20261208_1627_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg` and `frame-000000012.jpg`; they are not exact pre/post evidence for the four cited guidance events. Semantic decision quality and causal outcome are therefore unassessed. No decision assessments are reported.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line
