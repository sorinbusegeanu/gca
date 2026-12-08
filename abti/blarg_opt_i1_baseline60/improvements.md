# Improvements

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

high (3)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10-01 — Enabled spatial model does not establish player identity

**Consolidated issue IDs**

V10-01

**Related functional findings**

blarglike:player_identity_unresolved, blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F4

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

The enabled spatial/world-model capability emitted 296 updates, but none reached the confirmed identity threshold; the player track and position remained null, and only one resource entity update was recorded. Checks S-01 and S-02 and finding blarglike:player_identity_unresolved describe the evidence. Example spatial update event IDs include 27c9c252805b457fbc068e5a23961e02, a39a5a2636d54bf09d61ba5786ec2c4b, and 719b0d58eed1425b868b593bc2321f14. The assessment says accuracy requires annotated fixtures, which are not included here.

**Source**

Read-only inspection of data/experiments/V10.2.16/blarg_opt_i1_baseline60/episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/trace.jsonl; screenshots frame-000000036.jpg and frame-000000040.jpg; harnesses/cpu/spatial.py (identity scoring and threshold); harnesses/hybrid.py (downstream identity gate). The roadmap labels spatial understanding and world modelling as V10 in docs/roadmap.md.

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.16 trace, 296 spatial.world_state updates were present. A read-only count found 102 with a non-null player_track_id, but none with player_identity_confidence >= 0.6. The cited updates show the same pattern: 27c9c252805b457fbc068e5a23961e02 has no track and confidence 0; 719b0d58eed1425b868b593bc2321f14 has no track and confidence 0; later updates can hold provisional tracks at low confidence. The CPU candidate path requires confidence >= 0.6 before using the identity. I inspected frames 36 and 40: frame 36 shows the title prompt, while frame 40 shows several small objects without an annotation identifying the player. No annotated Blarglike fixtures were supplied or found in the inspected material, so visual detection accuracy cannot be confirmed.

**Cause assessment**

Unresolved. The trace supports that the model abstained from confirming an identity and that downstream CPU use is gated by the confidence threshold. This is consistent with insufficient or ambiguous visual/motion evidence, but without annotated observations it cannot establish whether detection/correlation failed when it should have succeeded. A low-confidence provisional track is not evidence of a confirmed player identity.

**Confidence**

High that the run produced no threshold-confirmed identity; low on why. The implementation inspection supports fail-closed downstream gating, not a demonstrated implementation defect.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F4"], "justification": "The evidence confirms unresolved identity in this episode but does not establish incorrect behavior against annotated observations. The implementation abstains below threshold and gates downstream use. Keep this as an investigation until annotated fixtures confirm a missed-detection or correlation defect; this proposal does not change the persistent register.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

Annotated observations were unavailable, so it remains unknown whether the visually present game objects include an identifiable player in the inspected frames, whether any low-confidence track corresponds to the player, and whether correct identity evidence was available to the model. No supplied component decision window was sufficiently tied to this spatial-identity question to support a decision assessment; decision_assessments is empty.

**Proposed change**

Keep the >=0.6 downstream confirmation gate. To resolve the investigation, assemble annotated Blarglike observations with player boxes/identity across frames, then compare the spatial model’s track identity and confidence against those labels. If annotations show missed or incorrect player tracks, correct the corresponding detection-to-track or input-motion correlation stage and add the examples as regression fixtures. Do not treat the trace’s low-confidence provisional tracks as validated identities.

**Regression test**

No tests or gameplay were run. Read-only trace counting and implementation inspection were performed. Confirmation requires an offline annotated-fixture evaluation that measures player-track precision, recall, identity continuity, confidence calibration, and whether downstream candidates receive only fresh confirmed identities.

**Acceptance criteria**

On a retained annotated Blarglike fixture set, report identity precision and recall, track continuity across annotated frames, and the fraction of downstream spatial candidate evaluations supplied with a fresh confirmed player identity. Proposed gate: >=0.90 identity precision and recall, with zero downstream uses of identities below 0.6 confidence or stale beyond the configured identity gap. Record fixture count and per-frame results; this is a proposed measurable criterion, not a result established by this run.

### V887-01 — Objective and reward pipeline produces no usable learning signal

**Consolidated issue IDs**

V887-01

**Related functional findings**

blarglike:visual_quality_not_assessed, blarglike:objective_learning_not_adapting

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5, F8, F9

**Functional groups**

G1, G3, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

In this run, the enabled objective reward pipeline made 6 discovery eligibility checks, all blocked by objective_model_unavailable; it proposed and registered no indicators and produced no measurements, rewards, or objective learning updates. E-06 also found 0/25 applicable guidance events followed by attributed progress within 20 seconds. Trace references include 5298a3c12d8f4705b8f3a61f1f3cb883, 00d667cde05145a3b74f10b9dcc737c3, e8e70b9cbf524118a59352a1c5297834, 296bee787ac84114a584f581148b4dc7, and 221a29f36b3c479b91033a5b9b4fd7cd. The evidence does not isolate whether the blocker is upstream model availability, discovery output, or a later pipeline stage.

**Source**

Supplied evidence: functional_diagnostics.blarglike.G5 and checks E-06/V82-01–V82-10. Repository source function or line references were not supplied.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The recorded blocker is objective_model_unavailable; no indicator discovery was reached, so downstream attribution and learning behavior cannot be diagnosed from this run.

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

### V887-04 — Actionable strategic guidance arrives too late to support this episode

**Consolidated issue IDs**

V887-04, V10-02

**Related functional findings**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5, F7

**Functional groups**

G1, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Evidence**

E-05 reports provisional objective state before the first decision, an objective request delay of 10.04 seconds, and actionable guidance delay of 72.98 seconds, against recorded 2-second request, 15-second objective, and 20-second guidance targets. The first observation is gga-1:blarglike:8; evidence event f661c4a005f04dea8d1e52f688792fc1. The episode lasted 60 seconds, so the reported actionable guidance delay exceeds its gameplay duration. The run also records four failed inference requests, but does not establish that these caused the delay.

R-06 reports 4 failed requests out of 6 submitted and 2 completed. Trace event IDs are 688dcf14cf70489e8e427ac9e72a1759, 4f6e76a60dbf477a88e196c144ead6e1, 6830a1f378404b05a7e9ffb916c62375, and a7921c156b2547aeb3dada643835865a. The trace summary also records three inference errors of TypeError: cannot use 'list' as a dict key (unhashable type: 'list'); the supplied evidence does not correlate those messages to the four failed requests or establish their source.

**Source**

Read-only inspection of harnesses/hybrid.py, especially _select_v81c_request_type around lines 2870–2965 and request-route telemetry around lines 10288–10301; trace events db3057d964b847f6b507752b05fe08ed, 4f6e76a60dbf477a88e196c144ead6e1, 4fafbb194ac141fabc5f1bf0619ac2cb, aeb2d58e3215468682178e29635607eb, 07d3cf5899e7453fb60c38f0c54618c0, 5ee33e33f1204f88a5feee17eab758da, and 2940060bf1aa4895945cb92a37a83df8. Roadmap label checked in docs/roadmap.md: V8.8.7 — Strategic objective initialization and guidance management.

Read-only inspection of `data/experiments/V10.2.16/blarg_opt_i1_baseline60/episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/trace.jsonl` around lines 15, 497, 501, 631, 2368, 2373, 4038, 4504, 4509, 5624, 5753–5754; relevant handler in `harnesses/hybrid.py` (`AsyncStrategicReasoner.propose`, around lines 10354–10600) and inference wrapper in `agents/client.py`. Confirmed screenshot files for frames 8, 12, 160, and 164 exist, but visual inspection was not needed to answer the request outcome/source question. No gameplay or file modifications were performed.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run data/experiments/V10.2.16/blarg_opt_i1_baseline60, the first informative observation is gga-1:blarglike:8 at gameplay time 0.4s (objective.provisional event f661c4a005f04dea8d1e52f688792fc1). The first objective_understanding request was routed at 8.0s with eligible_wait_s=10.02 (event db3057d964b847f6b507752b05fe08ed), then failed at 35.03s after 24.72s of inference with an unhashable-list TypeError (model.response 4f6e76a60dbf477a88e196c144ead6e1; capability.request_outcome 4fafbb194ac141fabc5f1bf0619ac2cb). Coaching was routed with reason reserved_routine_coaching_slot_after_diagnostics and eligible_wait_s=67.85 (event aeb2d58e3215468682178e29635607eb). Its model request returned in 4.91s (model.request 07d3cf5899e7453fb60c38f0c54618c0; model.response 5ee33e33f1204f88a5feee17eab758da), producing a validated proposal at 73.25s (capability.request_outcome 2940060bf1aa4895945cb92a37a83df8). Thus the reported 72.98s delay is predominantly request eligibility/scheduling wait; inference for the eventual coaching request accounts for about 4.91s. The failed objective request is on the attempted objective-initialization path, but the trace does not establish that it directly delayed the later coaching response. No decision assessments are included because the supplied screenshot pairs do not establish strategic-request timing or causal effects, and those images were not inspected.

**Cause assessment**

The strategic scheduler's routine-coaching reservation routes minimal_coaching only after at least two other requests, except for specific exclusions, while objective initialization itself can wait behind other work. In this episode coaching accumulated 67.85 seconds of eligibility wait before routing; the coaching inference then took 4.91 seconds. Separately, the first routed objective request failed after 24.72 seconds with an unhashable-list TypeError, and a later retry was cancelled at episode end. These failures prevented objective validation, but the evidence does not show they caused the coaching scheduler wait. The code and trace establish scheduler prioritization as the main delay source; exact time spent in any uninstrumented inference-slot queue is not separately established.

**Confidence**

high for scheduler wait as the dominant contributor; medium for attribution of the objective failure to the missing validated objective; low that the failed request caused the guidance delay

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F5", "F7"], "justification": "The scheduler's explicit coaching reservation and observed 67.85 seconds of eligible wait directly explain most of the actionable-guidance delay and violate the recorded 20-second guidance target. The roadmap milestone V8.8.7 governs objective initialization and guidance management. The persistent register is not changed by this proposal.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V10.2.16"}

**Remaining uncertainties**

Previously established: Trace gameplay timestamps and monotonic request timestamps show the delayed request stages, but do not fully isolate time waiting between route and model.request for coaching. The episode-end-cancelled objective retry is not evidence of inference failure. No screenshots were inspected; no screenshot-based appropriateness judgments are supported by this investigation.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

Give initial objective understanding and first actionable coaching a bounded startup priority so routine diagnostics cannot defer them past their initialization targets. Keep CPU gameplay active while requests run. Instrument eligible, routed, inference-submitted, inference-completed, validation, and guidance-applicable timestamps separately. Diagnose and correct the unhashable-list TypeError at its originating boundary with request-correlated error evidence; do not count retries or episode-end cancellation as successful initialization.

Instrument the strategic request boundary so failures preserve stage attribution and a traceback (or exception type plus sanitized traceback) for screenshot materialization, request construction, backend inference, and response parsing/validation. Retain a bounded, redacted request audit for failed calls, keyed by request ID. First use that evidence to locate the list-as-dict-key operation; then correct the responsible type conversion or key construction and add a focused regression test. Do not infer a payload fix from the current trace.

**Regression test**

On retained or synthetic traces, assert stage accounting partitions first-observation-to-guidance latency into eligibility wait, route-to-inference-start wait, inference, validation, and applicability. Include delayed competing diagnostics, failed objective inference, and episode-end cancellation cases. For authorized gameplay validation, record startup objective and guidance timing separately; this investigation ran no tests or gameplay.

Add a regression test that injects an unhashable-list TypeError at each strategic pipeline stage and verifies the terminal trace identifies the request ID, stage, exception type, and traceback while redacting sensitive payload values. Add a successful-request case and an episode-end cancellation case to ensure distinct outcomes remain distinct. No tests were run during this read-only investigation.

**Acceptance criteria**

Across the standard four-game 300-second benchmark and a short Blarglike episode, first objective request routing is within 2 seconds of the first informative observation, a validated objective is available within 15 seconds, and applicable actionable guidance within 20 seconds. Each request's waiting and inference stages are trace-linked and explain the measured end-to-end delay; objective-understanding failures expose the originating exception and are not attributed to coaching delay without request-path evidence. Confirm with ABTI E-05 and retained trace artifacts; gameplay performance remains unvalidated until benchmark execution.

On a controlled fixture, each injected failure is attributed to its actual stage with request ID and exception details, and the failed request audit contains no secrets. After the source-specific fix, the regression fixture completes without the TypeError; successful, failed, and episode-end-cancelled outcomes remain correctly distinguished. Validate on a later authorized benchmark that failed inference request count is zero for the exercised strategic paths; gameplay performance remains unvalidated until benchmarked.
