# Improvements

**Counts by category**

INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

high (3), low (1), medium (1)

**Counts by target version**

Unresolved (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Strategic objective initialization exceeds its timing target

**Consolidated issue IDs**

V887-04

**Related functional findings**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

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

**Evidence**

Run 20261208_1202 reports a validated objective after 18.5766s against the 15s target; actionable guidance arrived after 18.5781s against the 20s target. The objective request was scheduled after 0.0149s. Evidence: event 55a44a21ff0d43789940de3cce64cc0d; observation gga-1:blarglike:8.

**Source**

Trace: `episodes/20261208_1202_r01_01_blarglike_blarglike/trace.jsonl`, events 13b63ed581b04ffd9c6c6908152f7beb (routing), d60034ad4bdb43ada725218c55a63e26 (model response), 55a44a21ff0d43789940de3cce64cc0d (objective initialized), and e48cde58a7c143ceacd7840713f87665 (lifecycle recovery routed). Screenshot: `episodes/20261208_1202_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg`. Configuration: `data/experiments/V10.2.18/20261208_1202/config.json` (GPT-6-Luna, codex_cli, medium reasoning, 4096 max tokens). Implementation: `harnesses/hybrid.py`, request selection around lines 2890–2955 and single-task scheduling around lines 5680–5700.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run 20261208_1202, objective request 096e17fdbc6e40c7ac68eb3644c9eb34 was routed for observation gga-1:blarglike:8 at 0.4s, with routing delay 0.0149s. Its GPT-6-Luna `codex_cli` response took 18.53389s; initialization event 55a44a21ff0d43789940de3cce64cc0d recorded validation at 18.5766s and guidance at 18.5781s. I inspected screenshot `episodes/20261208_1202_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg`; it shows the title screen and “Press Any Key to Begin.” A lifecycle recovery request was routed at 14.2s while the strategic task was still busy, and subsequent scheduler events report `task_busy: true`. The observed path therefore missed the objective target and occupied the strategic task slot while lifecycle work waited. CPU decisions continued; tactical inference used a separate local backend. No alternative inference settings or scheduling behavior were run to confirm that the objective can meet its target.

**Cause assessment**

The delay is in model inference, not objective scheduling or validation: the request was created promptly, but this medium-reasoning GPT-6-Luna call consumed 18.53389s. The single in-flight strategic task also delayed a lifecycle recovery request routed during that call. This establishes a latency and strategic-slot contention problem for this run, but does not establish that an alternative profile will meet the target.

**Confidence**

High for the measured inference delay and occupied strategic slot; low for whether a change can meet both timing and priority requirements, pending a controlled validation.

**Updated classification proposal**

{"blocks_progression": true, "category": "OPTIMIZATION", "functions": ["F1", "F5"], "justification": "The measured objective latency misses its target and strategic-slot contention delayed lifecycle work, supporting the existing optimization concern and V12 association. No evidence confirms a correctable defect or that a proposed profile meets the timing and priority requirements; the persistent register is unchanged.", "roadmap_milestone": "V12 — Performance and policy optimization", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The run does not establish whether a lower-cost objective profile can complete within 15s, nor whether urgent lifecycle work can preempt or bypass the configured strategic inference path. The component decision windows supplied do not support judgments about CPU/tactical action appropriateness for this objective-latency issue, so no decision assessments are included.

**Proposed change**

Evaluate an objective-specific, bounded inference profile that reduces reasoning/output work while retaining the required validated objective fields. Add priority-aware strategic dispatch so urgent lifecycle recovery can run or preempt a slow objective call; preserve the asynchronous CPU action path. The current evidence supports this as an optimization proposal, not a confirmed implementation defect or a proven solution.

**Regression test**

No gameplay or tests were run, as requested. Confirm with a controlled, non-gameplay inference/replay evaluation using the recorded request input and configured backend: objective validation within 15s of the first informative observation, actionable guidance within 20s, and an urgent lifecycle request becoming runnable within a declared bound while the objective request is pending. Then verify those latency and priority bounds in a benchmark before claiming gameplay impact.

**Acceptance criteria**

Across a controlled set of representative objective requests, validated-objective latency is at most 15s and actionable-guidance latency at most 20s from the first informative observation. When urgent lifecycle work becomes eligible during objective inference, it is not held behind that inference beyond a documented bound. Confirm with trace timestamps; benchmark gameplay score impact separately.

## Required investigations

### V10-01 — Player identity remains unresolved in the enabled spatial model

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

The enabled spatial capabilities produced 297 snapshots, but no confirmed input-grounded player identity or position. Check S-02 reports zero confirmed identity observations; G2 reports track_id null, identity_confidence 0.0, and insufficient_input_motion_evidence. Sample event IDs include a37ce640015d46d38ceb1922c65ee7d0, 9627342f43fb446cb052742d655a3161, and 1fec06c8e1bb492fbce31922f57e9e19.

**Source**

Inspected the supplied trace at `data/experiments/V10.2.18/20261208_1202/episodes/20261208_1202_r01_01_blarglike_blarglike/trace.jsonl`, including spatial events `63d33f5fa8284c8984c16be9243f8e57`, `79c10bc5fc5a41c7b3a9988db11f2be0`, detector event `83639cfdaa1e4b5ba5c8045520115147`, and supplied input events `a37ce640015d46d38ceb1922c65ee7d0`, `9627342f43fb446cb052742d655a3161`, and `1fec06c8e1bb492fbce31922f57e9e19`. Inspected screenshot `episodes/20261208_1202_r01_01_blarglike_blarglike/screenshots/frame-000000920.jpg` and implementation in `harnesses/cpu/tracking.py`, `harnesses/cpu/spatial.py`, and `harnesses/hybrid.py` (spatial trace emission around lines 8279–8295).

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V11

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the supplied trace, `spatial.world_state` event `63d33f5fa8284c8984c16be9243f8e57` for observation `gga-1:blarglike:36` reports a provisional track at confidence 0.13; early provisional identity confidence also remained below the 0.6 consumer threshold. By observation `gga-1:blarglike:1072`, event `79c10bc5fc5a41c7b3a9988db11f2be0` reports no player track and confidence 0. The yellow-player detector repeatedly remained pending with zero completed searches and rising expirations; for example, event `83639cfdaa1e4b5ba5c8045520115147` at frame 768 shows 2 searches started, 0 completed, 1 expired, and 0 fresh tracks. The same pattern continues through later frames. I inspected screenshot `episodes/20261208_1202_r01_01_blarglike_blarglike/screenshots/frame-000000920.jpg`: the active HUD and a yellow face-like sprite are visible, alongside other visually distinct objects. This supports visual observability in that frame, but does not establish identity from motion.

**Cause assessment**

The strongest supported explanation is a detector-work starvation/expiry problem: the yellow-player search did not complete across repeated frames, leaving the spatial model without fresh visual player detections to correlate with inputs. Early motion-derived provisional tracks never reached the identity threshold, and later snapshots lost the player track. This points to the visual-search path as the immediate failure mechanism; the trace does not prove why the detector work expired or whether a detector could reliably recognize this sprite. In `harnesses/cpu/tracking.py`, `VisualTracker.update` resumes pending work (lines 438–462); trace telemetry shows that resumption did not result in completed yellow-player searches. `harnesses/cpu/spatial.py` accumulates input-motion correlations and requires repeated evidence for confidence (lines 842–888), then exports zero confidence when no player track remains (lines 899–910).

**Confidence**

High that unresolved identity was associated with repeated incomplete/expired yellow-player searches and sub-threshold provisional motion evidence. Medium that scheduler starvation is the underlying defect; the trace records pending/expiry counts but not the detector’s internal expiry cause or a completed search result.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F3"], "justification": "Direct trace evidence shows sustained player-detector non-completion/expiry alongside zero or sub-threshold player identity, while the inspected frame visually contains a plausible player sprite. The exact expiry mechanism remains uncertain, so this is a supported defect hypothesis for V10 visual search and input-grounded identity, not a claim that sprite observability or the correction has been validated.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.18"}

**Remaining uncertainties**

Previously established: The supplied component decision windows lack linked pre_action/post_action screenshot pairs, so visual appropriateness for those CPU decisions is unclear. The inspected frame establishes that a candidate sprite was visible, not that the yellow-player detector’s template or matching criteria should have recognized it. Trace evidence does not expose detector expiry causes, and no new validation was run. The classification is only a proposal; no persistent register was changed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

For a current V10.2.18 corrective patch, ensure an outstanding player detector search can make bounded progress across observations without being repeatedly expired or superseded; emit a specific completion/expiry reason and retain fresh candidate tracks for motion correlation. Preserve the existing confidence gate so a visually plausible sprite is not declared the player without repeated input-grounded evidence.

**Regression test**

No tests or gameplay were run, as requested. The inspected trace itself confirms the runtime symptom; it does not confirm the proposed correction.

**Acceptance criteria**

On retained blarglike observations with the visible yellow sprite, the player detector completes a search within a documented bounded number of updates, emits a fresh track, and repeated directional input-to-motion evidence yields the same player track at confidence ≥0.6 on at least three observations. Searches must not repeatedly expire without a specific reason, known non-player tracks must remain unpromoted, and a retained benchmark artifact must show the evidence. Gameplay score impact remains unvalidated until an authorized benchmark runs.

### V887-01 — Objective indicator discovery did not reach measurement or reward learning

**Consolidated issue IDs**

V887-01

**Related functional findings**

blarglike:late_objective_initialization, blarglike:objective_learning_not_adapting

**Category**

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

**Evidence**

The enabled objective reward pipeline recorded zero discovery attempts, definitions, measurements, attributed rewards, and learning updates. Discovery eligibility checks recorded blockers objective_model_unavailable once and another_strategic_request_selected twice; stop stage was indicator_discovery_or_registration. Checks V82-01 through V82-10 provide no valid measurement or reward evidence. Evidence references: 848cd4379b244886bbb5dc9e8a393aad, 28dfe21fb27e4101aa7517daf1a2ee17, e1880ca922664fd78f38fa92b1527c6a, 641ae0dbab264a2bafcdaafdddf86f95, 361763b7f6414b378cef42864d0e72bc.

**Source**

`data/experiments/V10.2.18/20261208_1202/episodes/20261208_1202_r01_01_blarglike_blarglike/trace.jsonl` (events cited above); inspected HUD screenshot `.../screenshots/frame-000000752.jpg`; `harnesses/hybrid.py` request selection and routing; `agents/client.py` serialized request lock.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.18 trace, eligibility initially stopped at `objective_model_unavailable` (event `848cd4379b244886bbb5dc9e8a393aad`, observation `gga-1:blarglike:8`). Later, indicator discovery was selected after 31.1 seconds of eligible wait and routed from observation `gga-1:blarglike:752` (events `361763b7f6414b378cef42864d0e72bc` and `5018ef5c43c54acb897ea56f96c7ae69`). Its request was created, but no provider request or discovery result appears before cancellation at episode end (events `9a7c49c1b066402b8d36be95da97863a`, `369eb2626e7e4ec68749a35d0ba9ddfe`, and `247601caac58431795ca006e1e7017f7`). Earlier objective, lifecycle and entity requests each took 18.53, 8.76 and 20.91 seconds respectively. I inspected screenshot `episodes/20261208_1202_r01_01_blarglike_blarglike/screenshots/frame-000000752.jpg`; its HUD visibly includes Battery, Nutrients, Floor and Score indicators, so discovery had a plausible visible target. The supplied component decision windows have no linked pre/post screenshot pair and do not support a decision judgment.

**Cause assessment**

The discovery path was eligible and eventually selected, so the evidence does not support persistent scheduler starvation or an unavailable objective model. It did not reach proposal or registration because the request had no completed model result before the episode ended. The implementation serializes calls through `CUAClient._request_lock` in `agents/client.py`; preceding slow requests occupied the inference path. The trace does not record the indicator request's provider-start time, so the exact queue wait versus provider-call latency cannot be separated.

**Confidence**

High that the request missed the episode due to inference-path contention and late completion; medium on the precise queue-wait contribution because provider-start timing is absent.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The trace establishes that discovery was selected but did not complete before episode termination, with serialized slow inference as the likely bottleneck. Provider-start timing is missing, so a specific implementation defect is not yet confirmed; keep the finding investigative and the V8.2 acceptance gate unresolved.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The indicator request has no model.request start/response result before cancellation, and the trace does not expose time spent waiting for the serialized client lock. The single episode cannot establish how often this occurs or prove that the HUD indicators would have passed model validation. No persistent register was changed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

Keep indicator discovery eligible, but give it an inference slot ahead of optional entity refinement when an objective model exists and no indicators are registered. Bound or cancel stale optional work before enqueueing discovery, and trace provider-start/queue-wait timestamps so contention is distinguishable from model latency.

**Regression test**

Read-only investigation only; no tests or gameplay were run. A focused future acceptance check should use a controlled delayed-client fixture to verify that eligible indicator discovery is submitted within 2 seconds of selection when unregistered indicators exist, despite queued optional work; then verify proposal/registration, at least one valid measurement, and attributable learning evidence in a retained trace.

**Acceptance criteria**

For an episode with an accepted objective model and no registered indicators, record a routed discovery request and provider-start event within 2 seconds of selection, complete discovery before episode end, and demonstrate at least one registered indicator, valid measurement, attributed reward and learning update. Report queue wait separately from provider latency.

### V10-02 — Tactical recommendations were not available during the run

**Consolidated issue IDs**

V10-02, V10-03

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

Tactical VLM was enabled, but T-04 reports 29 submitted requests and zero successful requests; T-05 has zero recommendations, selections, dispatches, or outcomes. R-06 records one failed inference request, event 369eb2626e7e4ec68749a35d0ba9ddfe. This supports an availability problem but does not identify its cause or establish the quality of any tactical decision.

E-06 found 44 applicable guidance events and zero followed by attributed objective progress within its 20s horizon. The report explicitly characterizes associations as temporal and makes no causal claim. Example guidance event: 5476388245a4490c89e65324ae8eb3b1.

**Source**

episodes/20261208_1202_r01_01_blarglike_blarglike/trace.jsonl; ABTI T-04, T-05, and R-06.

episodes/20261208_1202_r01_01_blarglike_blarglike/trace.jsonl; ABTI E-06.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

No tactical recommendation reached the decision path. The supplied evidence does not distinguish backend failure, request timing/expiry, or another cause.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**



**Regression test**



**Acceptance criteria**



### V10-04 — Blarglike score is below the compatible short-run reference

**Consolidated issue IDs**

V10-04

**Related functional findings**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F8

**Functional groups**

G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Evidence**

The current normalized score was 0.0 versus 0.0011098779 in compatible run blarg_opt_i3_unionfix60, a single-episode delta of -0.0011098779. The 0.1120976693 historical V10.2 comparison is marked incompatible. The run also reports a raw score of 1; no evidence attributes the normalized-score difference to a specific decision or component.

**Source**

Run 20261208_1202 benchmark results and references; supplied evidence contains no trace-linked cause for the score difference.

**Roadmap milestone**

Unresolved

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

Cause is unresolved; the single compatible comparison does not demonstrate a regression mechanism or repeatable effect.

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
