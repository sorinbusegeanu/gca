# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

high (2), medium (3)

**Counts by target version**

Unresolved (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Validated objective initialization exceeds its latency target

**Consolidated issue IDs**

V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The objective was validated 19.15 seconds after the first observation, exceeding the 15-second objective target; actionable guidance arrived at 19.15 seconds against a 20-second target. Event 6437147b513f40c18476580df7dff261 records initialization. Inference took 18.97 seconds. The objective was eventually committed, so this is an effectiveness opportunity rather than evidence of a contract failure.

**Source functions**

harnesses/hybrid.py: _select_mandatory_capability_request routes the initial objective before optional reasoning; _schedule_capability_request records its route and creates the asynchronous task; AsyncStrategicReasoner.propose submits and processes the request. The authoritative roadmap labels are V8.8.7 (objective initialization and fair inference scheduling) and V12 (performance and policy optimization).

**Root cause**

The measured delay is dominated by strategic inference for the mandatory objective request, not scheduler waiting or objective validation. The source routes this request before optional reasoning and runs it asynchronously, but this single episode does not establish whether inference settings can be reduced or whether competing inference requests delayed completion. It therefore supports an optimization opportunity, not a demonstrated scheduling defect or a proven change that will meet the 15-second target.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F1", "F5"], "justification": "The trace confirms one late objective initialization, but shows prompt routing and negligible scheduler/preparation/validation/commit time; it does not demonstrate a corrective scheduling defect or prove a safe faster configuration. V8.8.7 is the objective initialization and fair scheduling milestone. V12 is a possible later optimization association, not a basis to change the current classification.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

For a follow-up optimization, measure objective-request inference latency separately from concurrent request occupancy, then apply a bounded initialization reasoning/token budget or inference scheduling reservation only if it preserves asynchronous CPU control and does not delay higher-urgency runtime work. Keep the mandatory objective request first in routing priority; do not infer that priority alone can reduce backend inference time.

**Regression test**

Add a deterministic trace-replay test with a delayed strategic backend and concurrent routine work. Verify that the initial objective request is selected before optional reasoning, concurrent runtime actions continue while it is pending, and objective completion latency is attributed to inference versus queue wait. Include a faster-backend case and an overloaded case to detect starvation or priority inversion.

**Measurable acceptance criteria**

Across representative repeated episodes, p95 validated-objective latency is at most 15 seconds, with p95 actionable guidance at most 20 seconds. Report inference and queue-wait latency separately. Concurrent runtime action cadence must not regress by more than 5% against the same baseline, and no higher-urgency lifecycle request may be starved. Treat gameplay score impact as unvalidated until benchmarked.

**Remaining uncertainties**

Previously established: The evidence does not identify backend-specific latency causes, whether other strategic requests competed for the inference slot during this request, or whether a shorter inference budget would retain objective quality. No score or causal gameplay effect is established. No proposal here changes the persistent issue register.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Required investigations

### V10-01 — Player identity remains unresolved in spatial updates

**Consolidated issue IDs**

V10-01

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved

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

blarglike

**Trace evidence**

G2 reports 296 spatial snapshots but no player track, position, or relevant entities; S-02 only establishes input-to-motion evidence and states accuracy requires annotated fixtures. Finding blarglike:player_identity_unresolved reports 296 occurrences. The evidence does not establish whether this reflects a tracking defect, scene-specific visual ambiguity, or inadequate evidence.

**Source functions**

Trace: `data/experiments/V10.2.28/20261208_1740/episodes/20261208_1740_r01_01_blarglike_blarglike/trace.jsonl`, lines 5711, 5724, 5734, 5747, 5753, 5768, and 5774. Screenshots: `episodes/20261208_1740_r01_01_blarglike_blarglike/screenshots/frame-000001188.jpg`, `frame-000001192.jpg`, `frame-000001196.jpg`. No source-file references were supplied in the evidence package; implementation source functions could not be grounded under the requested artifact-only retrieval scope.

**Root cause**

Unresolved. The screenshots support plausible player candidates, but do not establish which sprite is controlled. The short input samples and retained before/after images do not prove a reliable motion-to-track association. The evidence therefore cannot distinguish an implementation defect from insufficient or ambiguous visual/motion evidence.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F3"], "justification": "This foundational identity question remains unresolved: retained visuals show candidates, but the indexed input-motion evidence does not uniquely establish the controlled sprite or demonstrate a correctable defect. Further annotated evidence is needed before proposing a defect classification or patch.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

No code correction is justified by this evidence. For a follow-up investigation, use annotated visual fixtures that identify the controlled sprite and pair them with dispatched input and exact subsequent observations. Then verify whether the spatial model associates that sprite with a track and position, while preserving an explicit unresolved state when evidence is ambiguous.

**Regression test**

Add a deterministic regression fixture with an annotated controlled sprite, competing similar sprites, and known input-to-motion pairs. Assert that the spatial model confirms the correct track and fresh position only when the annotated motion evidence supports that association, and leaves identity unresolved when candidates remain ambiguous.

**Measurable acceptance criteria**

On the annotated positive fixture, the output identifies the labeled player track and a fresh position at the expected observation, with no false player assignments to competing sprites. On ambiguous and negative fixtures, identity remains unresolved. Report per-fixture correct identification, false identification, and unresolved counts; require zero false assignments and correct identification on every positive fixture.

**Remaining uncertainties**

Previously established: The evidence package does not provide source references, annotated sprite identity, or an unambiguous motion association. No causal gameplay outcome or semantic decision assessment is supported. No decision assessments included.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-01 — Objective reward evidence does not reach CPU learning updates

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:objective_learning_not_adapting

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

In run 20261208_1740, 66 valid measurements and 13 attributed objective rewards were recorded, but objective_learning_updates=0. V82-06 and V82-07 have insufficient evidence; one measurement stop reason says “attributed_reward_not_applied_to_learning.” This establishes a gap in the observed learning chain, not its cause. References: G5/G6 diagnostics and V82-06/V82-07.

**Source functions**

`harnesses/hybrid.py` objective event application and trace emission around lines 4100–4120; `harnesses/cpu/adaptive_explorer.py` `apply_objective_reward` around lines 1056–1080. Trace: `data/experiments/V10.2.28/20261208_1740/episodes/20261208_1740_r01_01_blarglike_blarglike/trace.jsonl`, line 4648.

**Root cause**

For the inspected attributed, learning-eligible event, the reward was zero and neutral. `apply_objective_reward` intentionally declines zero-valued rewards, so the update counter remains zero. The evidence supports this immediate cause; it does not establish why the other attributed rewards were not applied or whether any carried nonzero reward.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The inspected event’s immediate no-update mechanism is established, but the evidence package does not justify a corrective code change or resolve all attributed events. Keep this as an investigation until nonzero eligible rewards or the remaining attributed events show a failure in application. V8.2 is the supplied candidate milestone; no roadmap scope change is implied.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

No code correction is justified by this evidence: applying a neutral zero reward would add no directional learning signal. To make future diagnosis conclusive, record an explicit non-application reason on every objective event (for example, `zero_reward`, `missing_trial_or_dispatch`, `below_confidence_threshold`, or `duplicate_event`) and aggregate reasons by attributed reward event. If a defect is later shown to suppress nonzero eligible rewards, fix that specific gate or linkage.

**Regression test**

Add focused unit tests for `AdaptiveExplorer.apply_objective_reward`: a linked, eligible zero reward returns false and changes no statistics; a linked, eligible nonzero reward applies once; duplicate event IDs do not apply twice; missing trial or physical dispatch and below-threshold confidence each reject. Add a trace-level test that validates every attributed eligible nonzero reward ends in either one applied event or an explicit rejection reason.

**Measurable acceptance criteria**

On synthetic trace fixtures, every objective reward event with attributed executions has exactly one terminal accounting outcome: applied once, or an explicit rejection reason. Zero-valued neutral events produce zero updates and a `zero_reward` reason; eligible nonzero events produce one update and a `learning.objective_reward` trace event. Existing retained V10.2.28 evidence should classify the inspected event as rejected for zero reward without asserting score causality.

**Remaining uncertainties**

Previously established: The compact index does not enumerate payloads for all 13 attributed rewards. The inspected event was neutral with reward 0.0, and therefore correctly rejected by the current application method. No exact pre/post screenshot pair was supplied for this learning decision; no semantic action-quality or causal outcome judgment is made.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-03 — Strategic guidance has no observed association with attributed objective progress

**Consolidated issue IDs**

V887-03

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, blarglike:objective_learning_not_adapting

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

E-06 records 41 applicable guidance events and zero followed by attributed beneficial objective reward within the 20-second window. The report explicitly describes temporal association only and makes no causal claim. This does not establish that guidance was inappropriate or that progress could not occur outside the attribution window.

**Source functions**

Supplied evidence package: data/experiments/V10.2.28/20261208_1740/abti/staged-investigation/evidence-package.json; source file and function references were not supplied.

**Root cause**

Unresolved; the evidence does not distinguish ineffective guidance from missing or delayed attributable progress.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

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

### V10-02 — Strategic response failed parsing or validation

**Consolidated issue IDs**

V10-02

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-06 records one failed request, event 7e98266eb55c43269c089fb871837834. The request occurred at elapsed_gameplay_s 79.99, beyond the configured 60-second episode duration, so the supplied evidence does not show an in-episode decision was lost. No parse failures were counted; the evidence does not identify whether the response was invalid or validation failed.

**Source functions**

`agents/gga_adapter.py`, `AgentAdapter.terminalize_pending_inference`; `tools/abti/checks.py`, R-06 lifecycle classification. Trace: `episodes/20261208_1740_r01_01_blarglike_blarglike/trace.jsonl`, events `833f7670a8404598808e47bcf0f2d19c` (sequence 4572), `7e3cfb1e1f8c4dbd85c0f35835357f29` (4573), `1d78d9e6c9b4409e83068a958b774596` (4575), `7e98266eb55c43269c089fb871837834` (5787), and `635805159abf44d4acf93f03dde3296c` (5765). Observation `gga-1:blarglike:1028`; screenshot `episodes/20261208_1740_r01_01_blarglike_blarglike/screenshots/frame-000001028.jpg`.

**Root cause**

The request was still pending at episode shutdown and was terminalized by the expected cleanup path. `AgentAdapter.terminalize_pending_inference` in `agents/gga_adapter.py` marks submitted requests cancelled with reason `expected episode end: official GGA agent process exit`. The evidence does not identify why the inference remained pending or establish an effect on any specific in-episode decision.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "Evidence resolves this event as expected process-exit cancellation but does not establish why the inference remained pending or a concrete gameplay effect. The supported follow-up is limited to R-06 classification and reporting; it does not establish a runtime defect.", "roadmap_milestone": "V8.1", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Correct R-06 classification so `expected_episode_end_cancellation` is reported as an expected terminal outcome, not an inference or parsing failure. Preserve the cancellation event for diagnostics and separately report requests still pending at the gameplay deadline. No runtime correction is justified by this evidence alone.

**Regression test**

Add a focused R-06 regression test with a submitted request cancelled at shutdown using `expected episode end: official GGA agent process exit`: it must not increment failed-request or parse-failure counts or produce a failure warning. Include a paired in-episode `failed` or `parsing_failed` event that must still trigger the warning and correct count.

**Measurable acceptance criteria**

On synthetic evidence, expected shutdown cancellation contributes zero to R-06 failure and parse counts and is described as expected cancellation; an in-episode failure remains reported. On this retained trace, R-06 no longer labels event `7e98266eb55c43269c089fb871837834` as a parse/validation failure. Any claim that strategic latency affected play requires a trace-linked missed or changed decision, not merely the pending request.

**Remaining uncertainties**

Previously established: The request was routed during gameplay and did not return before the 60 s boundary, but evidence does not show that it changed or suppressed a particular CPU action. The reason inference remained pending cannot be determined from the indexed lifecycle evidence. The cited screenshot was not needed to classify the cancellation or assess a visually grounded decision.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line
