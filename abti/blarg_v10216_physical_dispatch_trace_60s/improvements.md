# Improvements

**Counts by category**

DEFECT (1), INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

high (3), low (2), medium (1)

**Counts by target version**

Unresolved (5), V10.2.16 (1)

## Current-version corrections

### V887-01 — Objective indicator extraction produces no usable measurements

**Consolidated issue IDs**

V887-01

**Related functional findings**

blarglike:late_objective_initialization, blarglike:player_identity_unresolved, blarglike:no_valid_objective_measurements, blarglike:objective_learning_not_adapting

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike; previously observed across all games

**Evidence**

The enabled objective reward pipeline attempted 355 measurements; 328 records were emitted, but zero were valid. All 328 stopped with “extraction unavailable or outside expected range”; no rewards were attributed and no learning updates occurred. This confirms failure in the current measurement path, though it does not establish downstream attribution behavior independently.

**Source**

data/experiments/V10.2.16/blarg_v10216_physical_dispatch_trace_60s/episodes/blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike/trace.jsonl events 679bae715d60437598aa2f3ebf0de6c5, 358a657c0d424f9584fb0f9f7ba87388, 0ebca21e23564cbaa331700a2d21b334, and 4317248e276a4185babe131f292656e0; inspected screenshots frame-000000160.jpg and frame-000000540.jpg; harnesses/rewards.py::_ocr_value and ProgressIndicator.from_mapping.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.9

**Target version**

V10.2.16

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V10.2.16, the objective-understanding response proposed four numeric_ocr indicators from observation gga-1:blarglike:160. Event 679bae715d60437598aa2f3ebf0de6c5 shows the battery indicator was rejected because reward_direction was target_range but target_range was omitted. The nutrients, floor, and score indicators were accepted. Their measurements at observation gga-1:blarglike:540 (events 358a657c0d424f9584fb0f9f7ba87388, 0ebca21e23564cbaa331700a2d21b334, 4317248e276a4185babe131f292656e0) all had null values and were invalid. I inspected screenshots frame-000000160.jpg and frame-000000540.jpg; both visibly contain the HUD values. A read-only replay of the retained frame 160 through extract_indicator returned invalid measurements for all four indicators, including when I widened the tested OCR regions. No gameplay was run.

**Cause assessment**

The primary measurement failure is in harnesses/rewards.py::_ocr_value: Tesseract TSV columns are indexed incorrectly. TSV column 9 is confidence and column 10 is recognized text, but the code tries to parse fields[10] as confidence and reads recognized text from fields[11]. The float conversion therefore fails for normal TSV rows and no numeric tokens are collected. The separate battery-definition rejection is caused by the response omitting the required target_range; it is not the cause of the three accepted indicators' OCR failures.

**Confidence**

High. The retained replay reproduced failure in the current extractor, the screenshots visibly contain numeric HUD values, and the TSV column mismatch is directly present in the implementation. The battery schema rejection is independently demonstrated by its validation event.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F8", "F9"], "justification": "The accepted objective indicators cannot yield numeric measurements because the OCR parser indexes TSV fields incorrectly, blocking reward measurement and any dependent attribution or learning. The separate missing-target-range schema error is also directly evidenced. V8.2 is the authoritative objective-reward milestone; V10.2.16 is the current corrective patch target.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V10.2.16"}

**Remaining uncertainties**

Previously established: The inspected replay used retained frame 160, not the original in-memory observation 540 that generated the representative measurement events. It reproduces the extractor failure on a retained HUD observation, but the exact original in-memory pixels for observation 540 are unavailable as a standalone artifact. I did not modify files or verify a correction.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

**Proposed change**

Correct _ocr_value to read TSV confidence from fields[9] and text from fields[10], with bounds checks for the TSV row shape. Separately, have objective-definition validation or adaptation reject or repair target_range indicators that lack target_range, or use a supported direction when no range is known. Preserve unknown ranges as unknown rather than inventing a target.

**Regression test**

Read-only replay against retained frame 160 using the current extractor failed for battery, nutrients, floor, and score; widening the OCR regions did not yield values. No correction or post-correction validation was performed.

**Acceptance criteria**

For the retained frame 160 replay, numeric_ocr must return valid finite measurements for the visible HUD values: battery ratio 20/50, nutrients 1, floor 1, and score 1, using correctly bounded regions. Add a regression fixture that verifies TSV confidence/text column parsing and retain a replay assertion that at least one supported indicator measures successfully. The battery target_range definition must be rejected with a specific validation reason or adapted without fabricating a range.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Validated objective and actionable guidance arrive late

**Consolidated issue IDs**

V887-04

**Related functional findings**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F1, F5, F7

**Functional groups**

G1, G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike; previously observed across all games

**Evidence**

E-05 reports a validated objective at 35.419 seconds and actionable guidance at 35.421 seconds, exceeding the recorded 15-second and 20-second targets. The first committed objective is recorded at 35.68 seconds. E-05 references event c43e9c8d9a7247fa91ffdc7738d15e97 and first observation gga-1:blarglike:8.

**Source**

Read-only inspection of the V10.2.16 episode trace and frame-000000160.jpg, plus harnesses/hybrid.py strategic scheduler, request routing and response commit paths, and tools/abti/checks.py E-05 measurement logic. No gameplay or files were modified.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.16 trace, the first informative observation was gga-1:blarglike:8 at 0.4 s (event 3). A lifecycle_recovery request was routed immediately at 0.4 s (event 14), occupying the single strategic task slot while later scheduler events repeatedly recorded task_busy=true. The objective_understanding request was routed at 8.0 s with eligible_wait_s=10.172 (event b4ccca97a4b4800b10377), then created at monotonic 603866.300929 (event 1d746fb6247749cca640fb1c19bdfbdc). Its model response arrived at 603891.362308: 25.061 s latency (event 74404d5d60864a26b9c51b6a6a88f342). Adaptation followed at 603891.363019, and the objective and guidance were committed at 35.682 s (events 5ec6d0d5e9b84a559ae1128a4e61048b, c43e9c8d9a7247fa91ffdc7738d15e97). At least one indicator was rejected during validation (event 679bae715d60437598aa2f3ebf0de6c5); the objective model itself was present and the indicator-discovery event accepted three of four proposed indicators (event eb8ae499ea7342bd9ee42c133c4e2748). I inspected the cited frame-160 screenshot: it shows the HUD and dungeon state used in the response. No material validation delay is evident in the supplied interval.

**Cause assessment**

The delay has two measured contributors. First, single-slot strategic scheduling let the startup lifecycle_recovery request occupy the slot, delaying routing of objective_understanding until 8.0 s despite its accumulated eligibility wait. Second, the strategic backend took about 25.06 s for objective understanding, dominating the time after request creation. Adaptation and commit occurred within roughly 0.32 s of the response arrival; validation rejected an indicator but did not prevent the primary objective or initial guidance from being committed. Thus inference latency is the largest stage, with slot contention the other substantial contributor; validation is not a significant measured cause in this episode.

**Confidence**

high for the measured stage durations and single-slot contention; moderate that the lifecycle request explains all routing delay because the supplied interval does not include its terminal lifecycle event details.

**Updated classification proposal**

{"blocks_progression": true, "category": "OPTIMIZATION", "functions": ["F1", "F5", "F7"], "justification": "The evidence demonstrates a measurable strategic-startup latency optimization spanning F1/F5 and request scheduling in F7. The evidence does not establish a defect or select an approved corrective scope/version; V8.1 is the issue's associated authoritative roadmap milestone, not a scope-change approval.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The supplied artifact does not fully expose when the lifecycle_recovery request finished or which exact internal wait segments accumulated before objective_understanding routing. The screenshot evidence is from the objective-understanding observation, not the initial informative observation. No CPU or tactical decision assessments are included because those windows are unrelated to this strategic initialization question.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

**Proposed change**

Keep the startup objective-understanding request eligible for priority over nonessential lifecycle inspection, or allow it to use an independent strategic request slot while preserving lifecycle safeguards. Add request-stage telemetry that separates eligibility wait, slot wait, queue wait, inference, adaptation, validation and commit. Profile objective-understanding latency independently and reduce backend time while keeping the same response contract. Treat rejected optional indicators independently so they cannot delay or invalidate an otherwise valid primary objective and guidance.

**Regression test**

In a future authorized validation, use the standard run protocol and trace a first informative observation through commit. Confirm the objective request is routed within 2 s, the validated objective is committed within 15 s, actionable guidance within 20 s, and stage timestamps sum consistently to end-to-end latency. Record validation results by component, including accepted objective/guidance when an optional indicator is rejected. Compare the per-stage latency distribution against the current single-episode reference; do not infer gameplay-score improvement from timing alone.

**Acceptance criteria**

For each evaluated episode, objective-understanding routing occurs within 2 s of the first informative observation, validated objective commit within 15 s, and actionable guidance within 20 s. Trace timestamps expose each scheduling, inference and validation stage, with no unexplained latency gap greater than 100 ms. A rejected optional indicator does not prevent valid objective/guidance commit. Report medians and p95 across at least 10 episodes; do not claim score gains without a matched benchmark.

## Required investigations

### V10-01 — Spatial model does not confirm player identity

**Consolidated issue IDs**

V10-01

**Related functional findings**

blarglike:player_identity_unresolved, blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F6, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike; previously observed in V10 benchmark evidence

**Evidence**

S-02 reports zero confirmed player-identity observations across 297 spatial updates and 272 physical input events. It also states that accuracy requires annotated fixtures. S-01 establishes update timing and public-observation provenance, not visual accuracy. No supplied evidence confirms whether the identity failure is a model defect or insufficiently discriminative visual/input evidence.

**Source**

Read-only inspection of `harnesses/cpu/spatial.py` identity correlation and confidence logic (lines 652–753), `tools/abti/checks.py` S-02 threshold (lines 622–634), the retained trace `data/experiments/V10.2.16/blarg_v10216_physical_dispatch_trace_60s/episodes/blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike/trace.jsonl`, and screenshots `frame-000000036.jpg`, `frame-000000040.jpg`, `frame-000000044.jpg`, `frame-000000048.jpg`, `frame-000000052.jpg`, `frame-000000056.jpg`, `frame-000000072.jpg`, `frame-000000076.jpg`.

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

I inspected the retained frames 036, 040, 044, 048, 052, 056, 072 and 076, plus the corresponding early trace interval. From frame 044 onward, a distinctive yellow player sprite is visually identifiable among the dungeon tiles, pickups and pink sprites. The trace records dispatched directional inputs (for example, event `b25a025522f5482088223960c64092ed`, observation `gga-1:blarglike:36`, ArrowDown; and `c1cc472c1d5a47d19cb858a2a1b64daf`, observation `gga-1:blarglike:48`, ArrowRight). Spatial events report low identity confidence: `d5d955fba15c4174b809a97c14e14875` at observation `gga-1:blarglike:36` reports 0.126 on track `cpu-provisional:gga-1:blarglike:121`; `b5d20932ebbc49dc9c85b58a62eff570` at `gga-1:blarglike:44` reports 0.125 on that track; `e6d22cf891074663b274343b318601d2` at `gga-1:blarglike:52` reports 0.356 on a different track, `cpu-provisional:gga-1:blarglike:171`; and `817207bc91e444e6946752708a2a6f85` at `gga-1:blarglike:56` reports 0.356. These traces establish weak runtime identity evidence and a track-ID change. They do not include annotated sprite coordinates or per-track detections needed to verify which track followed which input. The retained frames are not annotated fixtures, and the early title/transition frames further limit motion attribution.

**Cause assessment**

Unresolved. The frames show an identifiable player, but the available trace does not demonstrate that the spatial model had a correctly linked player detection and then failed to recognize it. The implementation correlates observed displacement with recent directional inputs, accumulates evidence keyed by track ID, and computes confidence from the leading track’s score and observation count. That makes track discontinuity a plausible contributor, but the trace does not establish it as the cause; insufficiently discriminative detections or motion evidence remain possible.

**Confidence**

High that runtime identity did not reach the configured confidence threshold in the cited interval; low that track-ID discontinuity caused the failure. Annotation-based confirmation is unavailable, so the investigation remains incomplete.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F3", "F6", "F7"], "justification": "The supplied evidence confirms zero threshold-qualified identities in this run, while the inspected screenshots show a visually identifiable player. Without annotated detections and coordinates, it cannot establish whether the model failed to recognize a linked player track or lacked sufficiently discriminative visual/input evidence. Retain the investigation classification; this proposal does not change the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The screenshots were visually inspected but are not annotated fixtures. The trace summarizes entity counts and identity confidence without retaining the candidate tracks’ positions, labels or per-input correlation values. Exact input-to-sprite displacement and whether a track reset caused the low confidence therefore remain unconfirmed.

**Proposed change**

Add an annotated retained-frame fixture for several consecutive active gameplay frames, marking the player bounding box/centroid and pairing each frame with the exact dispatched input and capture interval. Replay the existing spatial update against those labels. If the player detection is present but its track ID changes, correct track association/evidence aggregation so input-motion evidence survives ID churn; if the player is absent from detections, correct the visual entity extraction instead. Keep this as a proposed diagnostic correction until the fixture identifies which failure mode applies.

**Regression test**

No tests or gameplay were run, as requested. Offline confirmation should replay a labeled fixture covering at least three directional inputs and their subsequent frames, report per-frame player detection and track IDs, and compare detected displacement direction with the dispatched key while respecting the recorded response interval.

**Acceptance criteria**

On the annotated fixture, the player is detected and linked across at least three consecutive active frames; at least three of three valid directional input intervals associate the player track with the expected displacement direction; confidence reaches the configured 0.6 threshold on repeated observations; annotated identity precision and recall are reported. Then validate against a second retained scene or game before calling the capability confirmed. Gameplay-score impact remains unvalidated.

### V889-05 — Tactical recommendations have no attributed outcome evidence

**Consolidated issue IDs**

V889-05

**Related functional findings**

blarglike:visual_quality_not_assessed, blarglike:no_valid_objective_measurements, blarglike:objective_learning_not_adapting

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike; previously observed across all four games

**Evidence**

T-05 reports 170 recommendations, 132 selected, 167 dispatched, and zero outcomes. E-06 reports 19 applicable strategic-guidance events with no attributed objective progress in the 20-second window. The objective pipeline also yielded zero valid measurements and zero attributed rewards, so effectiveness cannot be judged from this run.

**Source**

data/experiments/V10.2.16/blarg_v10216_physical_dispatch_trace_60s/episodes/blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike/trace.jsonl; tools/abti/effectiveness.py tactical recommendation and linked_outcome aggregation; tools/abti/checks.py T-05; supplied action screenshot pairs under that episode's screenshots directory.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.16 Blarglike trace, 170 tactical recommendations have corresponding selection records; 132 are selected and 167 recommendation-dispatch events are recorded. The trace contains 272 physical input-dispatch and 272 completed execution-feedback events. Recommendation age averages 0.747 s and peaks at 1.550 s. The inspected trace has zero objective progress, reward, or indicator-measurement events, and T-05 reports zero attributed outcomes. Therefore, fresh recommendations can be linked to dispatches, but subsequent outcome coverage is absent. I inspected the supplied paired screenshots for frames 40/44, 48/52, and 76/80; they show changing game scenes, but do not establish that a particular dispatched recommendation caused progress.

**Cause assessment**

The dispatch side of the evidence chain is present, but the trace does not contain measured visual/objective outcomes that can be joined to those executions. In tools/abti/effectiveness.py, recommendation outcome classification relies on linked execution/trial outcomes; without such outcome events, recommendations remain inconclusive. The zero-outcome result is an evidence-coverage limitation, not evidence that tactical choices were ineffective.

**Confidence**

High for dispatch linkage and missing outcome coverage in this artifact; low for any claim about recommendation effectiveness.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F7", "F8", "F9"], "justification": "The V10.2.16 trace confirms dispatch linkage but has no attributed tactical outcomes, so the investigation question is answered only in part: coverage is inadequate to judge effectiveness. V8.8.8 is the authoritative tactical proposal/outcome-calibrated arbitration milestone; no supported defect in the dispatch linkage itself is demonstrated.", "roadmap_milestone": "V8.8.8", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The supplied decision windows and inspected screenshots cover only selected intervals. Visual changes in those frames cannot be tied causally to a specific tactical recommendation, and no retained objective measurements or attributed outcomes establish such a link. No gameplay was run.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

**Proposed change**

Preserve the tactical request ID, candidate ID, trial ID, execution ID, and physical dispatch ID through outcome assessment. For each eligible dispatch, capture a later agent-visible observation and emit a bounded outcome record with source observation IDs, measured visual/objective change, confidence, and explicit unknown/measurement-failed reasons. Ensure the aggregator joins outcomes to the physical execution and classifies missing or ambiguous observations as inconclusive. Do not use evaluator-only score deltas as causal evidence.

**Regression test**

On retained traces and synthetic fixtures, verify request→recommendation→selection→physical dispatch→outcome joins, including delayed recommendations, stale recommendations, rejected selections, absent observations, and ambiguous visual changes. Re-run ABTI analysis on a gameplay artifact only after authorized gameplay capture; confirm that per-stage counts reconcile and that unmeasured outcomes remain inconclusive.

**Acceptance criteria**

In a future gameplay artifact, report recommendation freshness and request/candidate/trial/execution/physical-dispatch linkage separately. For at least 90% of selected-and-dispatched fresh recommendations, retain a valid subsequent agent-visible outcome observation or an explicit reason it could not be measured; emit a trace-backed outcome classification for each measured case. T-05 must show outcome coverage and classes separately from dispatch counts. Effectiveness remains unclaimed unless evidence supports it.

### V10-02 — Blarglike score difference versus V10.2.15 has unresolved cause

**Consolidated issue IDs**

V10-02

**Related functional findings**

blarglike:visual_quality_not_assessed, blarglike:no_valid_objective_measurements

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F8

**Functional groups**

G3, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Evidence**

The current episode scored normalized 0.0 versus 0.0011098779134295228 in the compatible V10.2.15 reference. This is a single-episode difference and does not identify a cause. The broader V10.2 comparison is marked incompatible.

**Source**

V10.2.16 ABTI references and regressions; tools/abti/analysis.py benchmark comparison

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The compatible comparison establishes an outcome difference only; supplied evidence does not attribute it to a gameplay decision or component.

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

### V10-03 — Strategic response failure is not linked to an in-episode decision

**Consolidated issue IDs**

V10-03

**Related functional findings**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Evidence**

The supplied strategic window is labeled erroneous at observation gga-1:blarglike:160, but its listed decision and dispatch events cite observation gga-1:blarglike:536. R-06 separately reports failed request event 8ed48a6f813d420e89822260a40675b4 at 80.548 seconds, after the configured 60-second episode. The evidence does not establish an in-episode strategic decision failure.

**Source**

V10.2.16 ABTI component_decision_windows and R-06; tools/abti/staged.py::_classification_decision_windows

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied window references conflict, and the separately recorded failed request occurred after the episode duration, leaving in-episode impact unestablished.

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
