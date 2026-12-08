# Improvements

**Counts by category**

INVESTIGATION (5), OPTIMIZATION (1)

**Counts by severity**

high (3), medium (3)

**Counts by target version**

Unresolved (6)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Strategic objective initialization is late

**Consolidated issue IDs**

V887-04

**Related functional findings**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5, F7

**Functional groups**

G1, G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

Finding blarglike:late_objective_initialization reports a validated objective after 18.955 s and actionable guidance after 18.960 s, against 15 s and 20 s targets. Event 23a28c29731941e1ac2d8bd06361c3d3 records the initialization. One inference took 18.787 s; the run scored 0 normalized. A single episode does not establish score causality.

**Source**

Trace evidence: V10.2.20 `capability.request_routed` event `dc570d0602344ab9b4b200110f08d101`, observation `gga-1:blarglike:8`; `objective.initialized` event `23a28c29731941e1ac2d8bd06361c3d3`. V10.2.19 `capability.request_routed` event `4f2cb5f9c9034e4cabafea817757783e`, same observation ID; initialization is sequence 1235 in its episode trace. Scheduler selection source: `harnesses/hybrid.py`, `_select_v81c_request_type` (lines 2752 onward), which returns the initial objective request before optional reasoning when due. No gameplay or files were modified.

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In V10.2.20, observation `gga-1:blarglike:8` routed the initial `objective_understanding` request at 0.4 s (event `dc570d0602344ab9b4b200110f08d101`). Eligibility wait was 0.00154 s and request preparation 0.00028 s. The validated objective arrived at 19.2125 s (event `23a28c29731941e1ac2d8bd06361c3d3`); the supplied timing breakdown attributes 18.7872 s to inference. In the matched-seed V10.2.19 Blarglike run, the same first observation routed the request at 0.4 s (event `4f2cb5f9c9034e4cabafea817757783e`); inference took 17.9586 s and the objective initialized at 18.3629 s (event `objective.initialized`, sequence 1235). Both runs used gpt-6-luna with the same response mode and 60-second episode duration. I inspected the initial screenshots `episodes/20261208_1221_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg` and `episodes/20261208_1209_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg`; both show the start prompt. No matched run with a changed request-priority policy or an observed score improvement was supplied.

**Cause assessment**

The evidence does not support late request prioritization as the cause: both runs routed the mandatory objective request immediately on the first informative observation. Nearly all observed objective latency occurred during model inference. Request-priority changes therefore have no demonstrated headroom to materially reduce these delays in the supplied runs.

**Confidence**

High that request scheduling was not the material bottleneck in these two episodes; insufficient evidence to conclude whether prioritization improves latency or normalized score across runs.

**Updated classification proposal**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F1", "F5", "F7"], "justification": "The reported delay is confirmed, but the proposed prioritization cause is unsupported: both runs routed the initial objective immediately and inference dominated latency. No priority intervention or score improvement was observed, so no roadmap association or corrective version is supported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The two runs are not a priority-policy comparison, and their single-episode scores cannot establish score causality. Although they share game, seed, model, mode, and duration, no evidence shows that request priority changed between them. A same-priority comparison cannot answer whether prioritizing the request reduces latency or improves score.

**Proposed change**

Do not change request priority based on this evidence: the objective request already wins the initial routing opportunity. Investigate the inference stage separately, with a controlled comparison of inference configurations or a faster bounded objective-inference path. Preserve asynchronous gameplay and validate the returned objective before committing it.

**Regression test**

For a priority-specific experiment, compare runs with identical game, seed, model/backend, episode budget, and runtime configuration while changing only the objective request’s scheduling priority. Record first-informative-observation-to-request, inference, validation, and validated-objective latency, plus normalized score. The current runs cannot serve as an intervention comparison because both schedule the objective request immediately.

**Acceptance criteria**

Priority is supported only if matched runs show a repeatable reduction in validated-objective latency and a positive paired normalized-score difference, with uncertainty reported. The existing 15 s validated-objective and 20 s actionable-guidance targets remain measurable latency thresholds. This evidence does not establish that a priority change can meet them or improve score.

## Required investigations

### V10-01 — Player identity remains ungrounded in spatial updates

**Consolidated issue IDs**

V10-01

**Related functional findings**

blarglike:player_identity_unresolved

**Category**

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

blarglike

**Evidence**

Across 297 spatial updates, confirmed player identity observations were 0; identity confidence remained 0 with provenance insufficient_input_motion_evidence. Check S-02 cites events 70d7b9f006f24e8ba2a20bd19ad537ce, 1ba5f22bc5cd49d2a119996fc8af9457, b26c443d1d674fb9afe0ad1f6b8a44ac, and additional listed events. This is consistent with the V10 open validation gate, but the supplied evidence does not show that supported identity evidence was present and lost.

**Source**

Read-only inspection of data/experiments/V10.2.20/20261208_1221/episodes/20261208_1221_r01_01_blarglike_blarglike/trace.jsonl and its retained screenshots; harnesses/cpu/spatial.py (input-motion correlation, confidence calculation, 0.6 player gate); tools/abti/checks.py (S-02 threshold); tools/abti/capability_health.py (identity assessment); docs/roadmap.md (V10 acceptance remains open).

**Roadmap milestone**

V10

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.20 trace, 297 spatial updates included 272 physical input events. The spatial tracker sometimes assigned a provisional player track, but no update reached the 0.6 confirmation threshold: the maximum confidence was 0.581049 at event 7959b889f273401c9d66ff0fc7494a69 for observation gga-1:blarglike:64. The track was cpu-provisional:gga-1:blarglike:171. I inspected screenshots frame-000000064.jpg, frame-000000068.jpg and frame-000000072.jpg: the yellow avatar is visually distinguishable and moves upward across these frames. Input dispatches e23ebad2d02f4de3b398c01cf3a0a8e1 and 5dc0c53125e0407fa01a48c2695030db are linked to observations 64 and 72 and carry ArrowUp. Later confidence for the same track fell to 0.404. Thus visual and action-linked evidence exists, but the runtime did not promote the candidate to confirmed identity. This does not establish identity accuracy across the full episode.

**Cause assessment**

The evidence is retained as a provisional input-motion candidate, then remains below the shared 0.6 confirmation gate. That gate is used by SpatialSnapshot.player_claim_valid and navigation_suggestion; ABTI S-02 also counts confirmation only at confidence >= 0.6 with the expected provenance. The trace does not expose per-track correlation samples, scores or competing-track margins, so it cannot establish why confidence peaked at 0.581 and then dropped. The supported finding is a confidence/confirmation shortfall, not that input events or all visual evidence were lost.

**Confidence**

Moderate. The peak confidence, threshold checks, linked ArrowUp dispatches and inspected frames directly support the shortfall. Missing per-candidate scoring telemetry and annotated identity fixtures prevent identifying the precise scoring weakness or verifying identity accuracy.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F3"], "justification": "V10 spatial identity remains unconfirmed despite retained visual and action-linked evidence. The investigation supports a confidence-gate shortfall but does not isolate a code defect or authorize a roadmap/register change.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The trace omits per-track correlation samples and competitor margins, and the retained images inspected cover only a short interval. Identity accuracy across the episode and the reason confidence decays remain unverified. No persistent register was changed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

Instrument the spatial identity decision with bounded per-track evidence: matched dispatches, motion-alignment samples, observation count, confidence components and runner-up margin. Then calibrate the existing confirmation rule against annotated retained observations, preserving the 0.6 gate unless fixture evidence supports a change. Keep low-confidence tracks explicitly provisional so downstream navigation cannot mistake them for confirmed player identity.

**Regression test**

Use deterministic annotated image/action fixtures covering the retained Blarglike sequence and competing moving entities. Verify that the same avatar track is maintained through the ArrowUp-linked frames, that confidence and its component evidence are traceable, and that non-player tracks do not become confirmed. No gameplay was run for this investigation.

**Acceptance criteria**

On an annotated fixture with at least two consistent input-motion observations, identify the avatar with confidence >= 0.6 and confirmed_input_motion_correlation provenance on the corresponding spatial update; maintain the correct track on at least 90% of annotated frames and produce zero confirmed identities for annotated non-player tracks. Confirm S-02 reports the fixture-backed outcome. Gameplay score impact remains unvalidated until a separately authorized matched benchmark.

### V889-03 — Objective indicator discovery does not reach measurement or reward learning

**Consolidated issue IDs**

V889-03

**Related functional findings**

blarglike:late_objective_initialization, blarglike:player_identity_unresolved, blarglike:objective_learning_not_adapting

**Category**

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

**Evidence**

The objective reward pipeline was enabled, but G5 recorded zero discovery attempts, definitions, measurements, rewards, or learning updates. Four eligibility checks were observed; blockers included objective_model_unavailable once and another_strategic_request_selected twice. Events 1a751e8d2bcd40debf65f4181b99327b, c046589e6542477c9c69c78901fa1145, 6da35d4b0ed742e18ff2a485d2d29ab5, 86e398d8ea5540e285efb53782765ec6, and 29be0c7ba45346239305a23f97dae555 are cited by the finding. This repeats the unresolved V889-03 symptom but does not identify whether the cause is a current implementation defect, request scheduling, or model availability.

**Source**

Read-only evidence: `harnesses/hybrid.py` lines 2775–2796 (objective/discovery eligibility), 2978–3022 (eligibility blockers), 3961–4005 and 4140–4213 (measurement, learning and pipeline trace); `harnesses/rewards.py` lines 1377–1411 (lifecycle and anchor applicability); `docs/roadmap.md` lines 276–284 (authoritative V8.2 scope and acceptance). Exact trace intervals are the cited events in the V10.2.20 and V10.2.19 Blarglike episode traces.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V10.2.20, eligibility first recorded `objective_model_unavailable` at observation `gga-1:blarglike:8` (event `1a751e8d2bcd40debf65f4181b99327b`). Objective understanding completed later (event `23a28c29731941e1ac2d8bd06361c3d3`); discovery was then deferred to lifecycle recovery and entity discovery at observations `gga-1:blarglike:292` and `gga-1:blarglike:452` (events `6da35d4b0ed742e18ff2a485d2d29ab5`, `86e398d8ea5540e285efb53782765ec6`). It was selected at observation `gga-1:blarglike:736` (event `29be0c7ba45346239305a23f97dae555`), but its request was cancelled at agent-process exit (event `4f920b8dce134b04bb7986f79f8d95e1`). In V10.2.19, discovery selected at `gga-1:blarglike:712` and accepted four definitions (events `85634d533a094ac39ea021cdca6249b3`, `9ef7fcd1f1b64771a0cd1d821ec00666`, `5918ae2f2b1e47c1b44077fa041b6c1c`), but the response arrived after the 60-second episode. At observation `gga-1:blarglike:1192`, all four measurements were skipped with `lifecycle_state_not_applicable:uncertain`; `reward.pipeline` event `8aab5b17f0de47999b7d36409efd54e7` records zero measurements and stops at `measurement_applicability_or_extraction`. I inspected that observation’s screenshot, `episodes/20261208_1209_r01_01_blarglike_blarglike/screenshots/frame-000001192.jpg`: it shows the HUD and a `MISSION SUCCESS` overlay, while the trace lifecycle evidence still reports uncertain and no visible anchors. No attributable reward or later CPU update is confirmed.

**Cause assessment**

The first eligibility block is expected while objective understanding is outstanding, but discovery then waits behind other strategic requests in the single-request scheduler. In both runs it was selected only around 36 seconds into a 60-second episode. The V10.2.20 request did not return before process exit; V10.2.19’s slow response registered indicators after gameplay, and the retained subsequent measurement evidence was rejected by the lifecycle applicability gate. Thus discovery scheduling and inference timing explain the missing in-episode registration; the reference run separately confirms an applicability blocker. The traces do not establish whether a fresh post-registration observation would pass that gate or produce attribution and CPU learning.

**Confidence**

High that scheduling delay and late/cancelled inference prevent timely registration in these runs. Medium that the lifecycle gate independently blocks measurement, based on trace reasons and the inspected screenshot. No confirmation of a fresh measurement-to-attribution-to-CPU-update chain.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "Repeated traces show objective reward discovery fails to register during the episode because it is deferred behind other strategic requests and its long-running request completes too late or is cancelled. A prior run registered definitions only after gameplay and then showed lifecycle applicability skips. This is a proposed V8.2 corrective classification; the persistent register is unchanged.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V10.2.20"}

**Remaining uncertainties**

The current run does not establish whether the request would have produced valid definitions if it had completed. The reference run does not establish a fresh post-registration measurement, reward attribution or CPU update; its available measurement evidence is lifecycle-inapplicable. Component decision assessments are omitted because the supplied CPU/tactical windows do not support judgments about this objective-discovery issue.

**Proposed change**

Proposed V10.2.20 corrective patch: prioritize initial indicator discovery immediately after objective validation ahead of optional entity refinement and non-urgent strategic requests; use the newest eligible screenshot and enforce a response budget that leaves time for registration and at least one fresh observation before episode end. Separately ensure lifecycle evidence can recognize a visibly supported terminal or active state when capture timestamps are uncertain, without weakening the indicator’s anchor and objective checks. Keep attribution and CPU updates gated on confirmed physical dispatch and valid reward evidence.

**Regression test**

Add deterministic scheduler coverage proving initial discovery is selected directly after objective validation despite optional entity/coaching candidates, plus a trace-backed reward fixture covering accepted definition → fresh valid measurement → dispatch-linked reward → exactly one CPU update. Include a lifecycle-uncertain screenshot fixture with visible HUD/terminal anchors and verify applicable measurements are handled according to the definition. No tests or gameplay were run during this read-only investigation.

**Acceptance criteria**

For deterministic fixtures, assert one complete, correctly correlated definition-to-measurement-to-attribution-to-CPU-update chain, no duplicate update, and explicit skips when applicability is genuinely unsupported. In a later Blarglike run, record discovery response and registration before episode end and at least one fresh post-registration measurement; report attribution and CPU update only if their trace events occur. Gameplay-score benefit remains unvalidated until benchmarked.

### V889-01 — Repeated CPU action stagnation remains observed; cancellation defect not confirmed

**Consolidated issue IDs**

V889-01

**Related functional findings**

blarglike:objective_learning_not_adapting

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F9

**Functional groups**

G4, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

CPU windows report repeated_stagnation. For example, observation gga-1:blarglike:464 has decision event 7a781db6b2d741c581636df4d9269bb8, dispatch ade14141ae934ecf9336b0473bdc6f04, and completed feedback de90e93f44fa4fbd85d5bb69bc44ef91. At observation gga-1:blarglike:620, decision 71d0cc71b03e4838ac2db80d0c4d4de1 was dispatched as 6d58675e5e2642e3b7fbc86217d424db and completed in 56d7b14b29314a78b67fe86483f8d4bf. These samples establish ineffective/stagnant outcomes, not repeated execution cancellation. V889-01 remains previously observed but its defining cancellation behavior is not established in this run.

**Source**

Evidence package: CPU component decision windows, cited event and observation IDs. Repository source function/line references were not supplied.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The cited actions completed; screenshots are absent, and the supplied events do not establish why the action sequences stagnated or whether a trial-state defect recurred.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V889-05 — Tactical recommendation outcome evidence remains absent

**Consolidated issue IDs**

V889-05

**Related functional findings**

blarglike:visual_quality_not_assessed, blarglike:objective_learning_not_adapting

**Category**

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

**Evidence**

T-05 reports one recommendation, zero CPU agreements, zero selected or changed decisions, zero dispatches, and zero outcomes. The only tactical decision window is inconclusive: the recommendation was rejected without an execution outcome at observation gga-1:blarglike:280. Existing V889-05 remains unresolved; this run adds no outcome evidence to assess effectiveness.

**Source**

Evidence package: check T-05 and tactical decision window at observation gga-1:blarglike:280; related events dd f9ba6ed767464a88d80f9ba3ddc777, 30a5b09672044e30a3db217309299c52, and e2cb4c6234874a2b86a53359b015810d. Repository source function/line references were not supplied.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No recommendation was physically dispatched, so its gameplay effect cannot be assessed. The reason for rejection is not fully established by the supplied events.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### T-04 — Tactical recommendations are rarely successful and arrive near expiry

**Consolidated issue IDs**

T-04

**Related functional findings**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Functional groups**

G3, G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Evidence**

T-04 reports 6 successful requests out of 31 submitted and one capture-to-arbitration sample of 1.628 s. The run config sets a 2.0 s recommendation TTL and 2.5 s request timeout. T-05 records one recommendation but zero selected, dispatched, or outcome-linked decisions. This shows limited operational influence, but does not establish whether the cause is inference availability, queueing, expiry, or arbitration.

**Source**

Trace: data/experiments/V10.2.20/20261208_1221/episodes/20261208_1221_r01_01_blarglike_blarglike/trace.jsonl. Relevant events: 37b0c63e85aa42669e714beb018b8376 (valid response), 96e50016ec2044069b9bf07a49458a27 (recommendation), d1405298c58f47118a10594e12d0e759 (not selected). Implementation: harnesses/tactical.py (`TacticalWorker` response handling and `take_valid`); harnesses/hybrid.py (tactical arbitration and authority selection). Config evidence is in abti/deterministic-evidence.json: timeout 2.5 s, recommendation TTL 2.0 s. Roadmap association checked against docs/roadmap.md, V8.7.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.20 blarglike trace, 31 tactical requests were submitted: 6 returned valid responses; 25 failed (20 response-truncation errors, 4 read timeouts, and 1 inference-deadline timeout). Queue wait averaged 0.063 s (p95 0.242 s), so the recorded queue delay is small compared with the repeated inference failures. Only one tactical recommendation event is present: event 96e50016ec2044069b9bf07a49458a27, request ada3953c720c4891ab56b48f315a91ab, observation gga-1:blarglike:280. It arrived 1.628 s after source capture, inside the configured 2.0 s TTL, and matched the CPU-preferred candidate. Arbitration marked it advisory with reason `continues_active_action`; event d1405298c58f47118a10594e12d0e759 records it as not selected. No recommendation dispatch or outcome is recorded. The supplied action screenshot pair is absent. I inspected the request handling in harnesses/tactical.py and recommendation arbitration in harnesses/hybrid.py, plus the V8.7 roadmap entry.

**Cause assessment**

The strongest supported cause of unsuccessful requests is inference failure: truncation and transport/deadline errors account for 25 of 31 submissions. For the one valid recommendation that reached arbitration, expiry was not the cause; it was fresh and agreed with the active CPU choice, so it had no demonstrated decision influence. The trace does not explain what happened to the other five valid responses between completion and arbitration, and therefore cannot establish whether they expired, were replaced, or were otherwise rejected.

**Confidence**

High for the observed inference-failure breakdown and the single fresh recommendation's advisory arbitration; low for the fate of the other five valid responses. Overall investigation remains incomplete.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7", "F8"], "justification": "The evidence identifies inference failures and explains the single observed recommendation's non-selection, but does not account for five other valid responses. This is insufficient to confirm a specific implementation defect or corrective patch.", "roadmap_milestone": "V8.7", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The five valid responses without corresponding recommendation events are not explained by the supplied trace evidence. The screenshot pair is absent, so visual appropriateness cannot be assessed. No claim is made that tactical advice was gameplay-effective or that it caused any score outcome.

**Proposed change**

For the inference failures, inspect and correct the local endpoint's response truncation and read-timeout behavior; preserve CPU fallback. Add trace evidence for every valid response's arbitration disposition, including expiry, replacement/supersession, invalidation, or successful delivery, with request ID, source observation, age, and reason. Do not increase TTL based only on the one 1.628 s sample: that recommendation was within TTL and was advisory because it matched the ongoing CPU action.

**Regression test**

No tests or gameplay were run, as requested. For a future authorized correction, use deterministic worker/arbitration tests covering truncated responses, read timeout, a valid fresh response that agrees with CPU, expiry at the TTL boundary, and multiple valid responses completing before arbitration. Then use a later authorized run to verify per-request terminal disposition accounting.

**Acceptance criteria**

In deterministic tests, every submitted request has exactly one traceable terminal stage; every valid response has exactly one arbitration disposition, with no unexplained missing responses. In a future matched gameplay run, reconcile all 31 submissions to success/failure and all 6 valid responses to arbitration outcomes; report inference failure classes, queue/preprocessing/inference timing, recommendation age, expiry/replacement reasons, selection and dispatch counts. A recommendation within TTL must either be selected/dispatched or have an explicit recorded arbitration reason. Gameplay improvement remains unvalidated until benchmarked.
