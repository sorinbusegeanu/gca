# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (3)

**Counts by severity**

high (3), medium (2)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### R09-R10-20261208 — Nineteen-second action starvation while lifecycle owns control

**Consolidated issue IDs**

R09-R10-20261208, V10-PLAYER-IDENTITY

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F2, F7, F3, F4

**Functional groups**

G2, G4, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

R-09 and R-10 report the same 19.4s gap, from 40.4s to 59.8s, with lifecycle_owned=true; event fa6faf05c7384d5cb46da1e9fc1279cb cites first observation gga-1:blarglike:808, last observation gga-1:blarglike:1196, and preceding execution cd5fe97412dd4558899c1b6557ce6588. Elsewhere action accounting reports 117 CPU suppressions by lifecycle and 182 dispatched actions. The evidence identifies the control owner but not why ownership persisted or whether valid proposals were available throughout the gap.

G2 reports 296 spatial snapshots but no player track, position, or identity confidence; identity provenance is insufficient_input_motion_evidence. The related entity positions are not grounded relative to a player. Finding blarglike:player_identity_unresolved cites events 492eef6d4d2648e9b4502293186b07e6, b36eb53e6f204faea5cb321b739aa4ea, bd687c623d0a4fc385f3f2d15131d8f0, and 1a2582a5ad1744ef9c1633f5be929812.

**Source functions**

`harnesses/lifecycle.py`: `VisualLifecycleManager.observe` constructs `cue_key` and resets ownership state (around lines 2089–2099), then enforces `OWNERSHIP_LIMIT_S` (lines 2237–2249). `harnesses/hybrid.py`: lifecycle arbitration selects the lifecycle owner and records whether a nonempty CPU plan was suppressed (around lines 5339–5348 and 5664–5666).

harnesses/cpu/spatial.py: SpatialWorldModel.update_frame (input history, prior-track, displacement and correlation gates; lines 600–604, 666–674, 795–855) and _reassociate_tracks (lines 551–599). harnesses/hybrid.py: input-history staging and spatial-worker submission (around lines 8290–8315), and _spatial_semantic_player_claims (lines 9227–9255). The authoritative milestone is V10, Spatial understanding and world modelling, docs/roadmap.md lines 460–466.

**Root cause**

`VisualLifecycleManager.observe` builds `cue_key` using the first 160 characters of recognized OCR text and resets `_ownership_since` whenever that key changes. OCR excerpts alternate despite the same success state, so the 5-second `OWNERSHIP_LIMIT_S` watchdog keeps restarting and does not release control during the observed 19.4-second interval. The `active->success` classification itself is supported by the screenshot; the defect is the watchdog reset on OCR-text variation.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The ownership watchdog is bypassed by repeated resets during a confirmed terminal lifecycle state. The roadmap identifies V8.1 lifecycle progression as a blocker; correcting the timeout behavior is needed to satisfy its bounded-ownership intent.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V10.2.27"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep the ownership watchdog deadline stable across OCR excerpt changes that classify to the same lifecycle state and represent the same recovery cue. Reset it only on a meaningful lifecycle/cue transition or when lifecycle control ends; preserve the existing timeout fallback.

Keep the investigation open until bounded trace evidence distinguishes its stages. At the spatial identity boundary, emit counts and concise rejection reasons for eligible tracked rows, prior-position matches, recent directional dispatches, displacement-qualified samples, correlation scores/ties, semantic claims accepted/rejected, and the resulting player position freshness. Then correct only the stage shown to fail; retain safeguards against promoting known non-player tracks or stale/cross-scene claims.

**Regression test**

Add a focused `VisualLifecycleManager.observe` regression fixture with continuous success evidence and alternating OCR excerpts that all classify as success. Assert ownership releases no later than `OWNERSHIP_LIMIT_S` after first acquiring control, that OCR excerpt changes do not restart the deadline, and that a genuine transition to active resets the watchdog. No test was run during this read-only investigation.

Proposed regression: deterministic SpatialWorldModel fixtures with repeated same-track positions and a confirmed directional dispatch should produce a fresh player identity and position; paired controls should reject absent/stale dispatches, sub-threshold displacement, ambiguous correlations, known non-player roles, stale semantic claims, and scene changes. Verify the emitted bounded diagnostics identify the failing gate for each control. No tests were run, per the read-only request.

**Measurable acceptance criteria**

In the regression fixture, continuous same-state OCR variation must not extend lifecycle ownership past 5.0 seconds from acquisition; `control_required` must become false by the first observation at or after that deadline, with no lifecycle-owned CPU suppression afterward. A genuine transition to active must clear the timeout state. Validate with the focused test and a later bounded benchmark trace; report gameplay-score impact separately.

For the deterministic fixtures, supported input-motion evidence yields identity confidence >=0.6 and a fresh position; every negative control remains unidentified and reports its specific rejection stage. On a retained blarglike run, at least one fresh identity must be emitted and consumed by a spatial candidate with matching episode, scene, track, and source observation; diagnostics must show why other opportunities were rejected. This establishes capability behavior, not score improvement.

**Remaining uncertainties**

Previously established: The 98 CPU proposals were nonempty and structurally executable, but after mission success they were not semantically appropriate gameplay actions; the screenshot indicates `R` restarts the game. No conclusion about score impact or causal gameplay outcome is supported. The source and trace support the watchdog-reset mechanism, but only a regression test can verify the proposed correction.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-04 — Strategic objective and guidance initialization is too slow

**Consolidated issue IDs**

V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization

**Category (proposed; persistent register update still requires approval)**

DEFECT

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

Run 20261208_1703: validated objective at 19.195s and actionable guidance at 19.197s, both beyond the 15s objective target; the first decision observation was gga-1:blarglike:8. E-05 cites event f658ae50bec648df8b3edd397b379f13. Three inference calls had mean latency 13.913s and p95 18.936s. The single-game 60s result scored 0.001110, but this does not establish that initialization delay caused the score.

**Source functions**

Trace: capability.request_routed event d38eafb7c41746f996e7eb0fa2e606a5, model.response event b04d22fe691b40a08bd156645d85416b, and objective.initialized event f658ae50bec648df8b3edd397b379f13, all associated with request 1a99c7b1780f4736b69d9a1f2551f5ee and observation gga-1:blarglike:8. Source functions: HybridHarness._select_v81c_request_type (objective request eligibility), HybridHarness._schedule (request routing), HybridHarness._minimal_context (initial request payload), and HybridHarness._commit_strategic_update (validation and commit timing), in harnesses/hybrid.py. The applicable roadmap label is V8.8.7, Strategic objective initialization, fair scheduling and guidance management.

**Root cause**

The confirmed proximate cause is strategic inference latency: it accounts for 18.936s of 19.195s total initialization. Scheduling delay was negligible, and the trace shows the mandatory objective request was routed promptly. Prioritizing this request further is therefore not supported as a way to meet the target. Reducing inference by roughly 4.2s or more could meet it, provided other stages remain similar; the evidence does not identify which inference setting or backend change would achieve that reduction.

**Roadmap milestone**

V8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F1", "F5"], "justification": "The trace confirms a missed objective-initialization timing target caused primarily by inference latency, so the defect classification is supported. Scheduling is already prompt. A current-version correction target is appropriate, but the evidence does not establish score causality or a demonstrated fix; therefore this issue alone is not marked as blocking progression.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "V10.2.27"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep the already prompt mandatory objective scheduling. Investigate reducing first-request strategic inference latency through the configured model/runtime budget and a bounded initialization payload, preserving required objective and actionable-guidance validation. Use the recorded stage timings to ensure any change reduces inference time rather than merely moving time into another stage.

**Regression test**

Add a deterministic timing regression around objective initialization with a mocked strategic backend and trace-stage timestamps. Verify that the mandatory objective request is selected immediately when due, and that objective initialization is marked late when the injected inference delay causes total first-observation-to-commit time to reach 15s. Then validate any inference-time correction with retained per-request trace evidence; no tests or gameplay were run during this read-only investigation.

**Measurable acceptance criteria**

For every episode in a suitably repeated, same-profile startup validation, emit a validated objective within 15.0s of the first observation and actionable guidance within 20.0s. Keep request scheduling within 2.0s. Report inference, validation, and commit stage timings separately. Treat gameplay-score impact as unvalidated unless a controlled benchmark establishes it.

**Remaining uncertainties**

Previously established: The trace establishes one slow inference call but not why it took 18.936s or whether a particular model, reasoning, token-budget, or runtime adjustment will reliably reduce it below the required bound. The 0.001110 single-game score does not demonstrate that initialization delay caused the score. No semantic action-quality assessment is supported by the supplied screenshot evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-01 — Objective indicators do not produce measurements or reward learning

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:player_identity_unresolved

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

G5 reports one discovery attempt, cancelled because objective_model_unavailable, zero accepted definitions, measurements, rewards, or learning updates. V82-01 through V82-10 mostly report insufficient evidence; the run cannot establish a functional defect in measurement or attribution because the pipeline did not reach those stages.

**Source functions**

`harnesses/hybrid.py`: `_emit_indicator_discovery_eligibility` (around line 2981) blocks when `strategic_state.objective_model` is absent; request submission increments the discovery attempt count around line 10415; `_apply_strategic_update` validates and registers returned indicators around lines 9729–9776. The response handler emits `capability.indicator_discovery` around lines 10908–10967. V8.2 is the authoritative roadmap milestone for objective-aligned reward extraction (`docs/roadmap.md`, around line 279).

**Root cause**

The initial cancellation is explained by request ordering: at observation 8 the objective model did not yet exist, so the discovery eligibility gate correctly blocked discovery. Once the model was validated, the objective-understanding response contained zero indicator definitions. A later opportunity was selected at observation 712, but the available evidence does not establish whether that request ran or why it did not yield a definition. Therefore the investigation cannot confirm a defect in measurement, attribution, or learning; those stages were not reached.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The observed cancellation is consistent with the intended objective-model prerequisite, and no successful definition reaches downstream stages in this evidence. A later eligible discovery opportunity lacks a confirmed request outcome, so a defect and corrective target version are not yet supported.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep the objective-model availability gate, but ensure a selected discovery request is submitted after the objective model becomes available and preserve its request ID through response, validation, registration, measurement, attribution, and learning events. If the attempt is cancelled or omitted, emit a terminal reason tied to that request rather than reusing the initial `objective_model_unavailable` blocker. This is a proposed correction direction, not a confirmed code defect.

**Regression test**

Add a deterministic trace-replay regression covering: discovery blocked before objective initialization; objective initialization with zero indicators; discovery selected afterward; a successful discovery response registering a valid indicator; valid measurement; attributed reward tied to a physical dispatch; and exactly one learning update. Also test a cancelled post-initialization request and assert its terminal reason and request correlation are explicit.

**Measurable acceptance criteria**

In synthetic replay, pre-initialization eligibility must report `objective_model_unavailable`; after initialization, a selected request must either reach a terminal outcome with the same request ID or report a specific cancellation reason. A successful definition must produce at least one valid measurement, one reward attributed to a recorded dispatch, and exactly one applied learning update; duplicate replay must not add another update. In a retained benchmark artifact, report each stage count and request linkage. Gameplay-score improvement remains unvalidated.

**Remaining uncertainties**

Previously established: The indexed evidence identifies one cancellation and no downstream pipeline records, but does not establish whether the later selected opportunity submitted a request. No exact pre/post gameplay decision screenshot pair supports semantic decision assessment, so none is classified. Memory note used for prior GCA objective-reward context:

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-03 — Strategic guidance has no observed association with attributable progress

**Consolidated issue IDs**

V887-03

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 reports 42 applicable guidance events and zero followed by attributed objective progress. G5 reports zero objective rewards and zero attributed rewards, so this run cannot judge guidance effectiveness from reward outcomes. The E-06 report explicitly describes temporal association, not causation.

**Source functions**

Supplied E-06 and G5 diagnostics; no source function or line was supplied.

**Root cause**

No attributable objective progress evidence was available to assess guidance effectiveness; this does not establish that guidance was ineffective.

**Roadmap milestone**

V8.7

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

### R05-20261208 — One decision timeout and one inference request failure

**Consolidated issue IDs**

R05-20261208

**Related findings / functional areas / groups**



**Category**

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

R-05 cites timeout event 76c38dfd5cc1451eb079d6e11f231e47 at 35.6s; run metrics report one decision timeout. R-06 cites failed request event ce42d34649104f74a31f993bd9944422 after episode time at 80.057s and distinguishes it from in-episode parsing failures. The supplied evidence does not establish that the post-episode request failure affected gameplay.

**Source functions**

Supplied R-05/R-06 evidence; no source function or line was supplied.

**Root cause**

The cause of the in-episode decision timeout is not given. The separate inference failure occurred after the 60-second episode boundary.

**Roadmap milestone**

Unresolved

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
