# Improvements

**Counts by category**

DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (2), V10.2.17 (1)

## Current-version corrections

### V886-01 — Objective measurements do not produce attributed rewards or learning updates

**Consolidated issue IDs**

V886-01

**Related functional findings**

blarglike:late_objective_initialization, blarglike:objective_learning_not_adapting

**Category**

DEFECT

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

The objective pipeline was enabled. It registered 2 indicator definitions and emitted 14 valid measurements, yet created 0 objective rewards, 0 attributed rewards, and 0 objective-learning updates. The reported stop stage was `objective_change_confirmation`; check V82-05 through V82-07 had no reward or learning-update evidence. This is a failure in the enabled implementation, not an unimplemented roadmap capability. Source: `harnesses/hybrid.py`, reward extraction path around `objective_change_confirmation` (line 4165) and measurement emission (line 3987); `harnesses/cpu/adaptive_explorer.py`, `apply_objective_reward` (line 1054).

**Source**

harnesses/hybrid.py — objective reward extraction near lines 3987, 4165; harnesses/cpu/adaptive_explorer.py — apply_objective_reward, line 1054; `docs/abti-issues.md` — V886-01, V889-03

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

V10.2.17

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace shows reward extraction stopping at objective-change confirmation despite valid measurements. The specific reason confirmation failed is not established by the supplied evidence.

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

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10-01 — Spatial model does not confirm player identity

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

Spatial updates ran 297 times, but no player identity or position was confirmed; the S-02 warning reports identity confidence 0 and provenance `insufficient_input_motion_evidence`. The same run reports 274 physical input events. This establishes lack of identity evidence, not whether perception violated its contract or the visual/motion evidence was insufficient. Source: `docs/roadmap.md` — V10 current evidence and remaining gate; S-02 and G2 evidence in the supplied run.

**Source**

Read-only inspection of `data/experiments/V10.2.17/blarg_opt_i3_unionfix60/episodes/blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike/trace.jsonl`, selected `spatial.world_state` intervals and retained screenshots; `harnesses/cpu/spatial.py`; `harnesses/hybrid.py`; `tests/test_spatial_world_model.py`; and the V10 scope and acceptance gate in `docs/roadmap.md`. No gameplay was run and no files were changed.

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

In the retained V10.2.17 trace, spatial updates at observations `gga-1:blarglike:20`–`:32` report tentative identity `cpu-provisional:gga-1:blarglike:4` at confidence 0.2226, then switch IDs at `:36` and `:40`; `:52` reports another ID at 0.3560, rising to 0.5397 at `:60`–`:64`, still below the runtime’s 0.6 acceptance threshold. At `:160` (`event_id` `0099d390cf294b00b734ca31c8ca8dce`), confidence is 0. The retained image `frame-000000160.jpg` visibly contains the yellow player marker. The paired `frame-000000160.jpg` / `frame-000000164.jpg` images show no clear player displacement; the HUD battery drops from 20 to 19, consistent with the visible wall-bump message, but does not establish why identity failed. Spatial updates repeatedly contain motion profiles and kinematic tracks, so the episode did include motion evidence. The evidence does not establish that repeated, track-consistent player motion was available to the model.

**Cause assessment**

The identity path depends on visual tracker IDs persisting across frames and repeated input-correlated motion reaching confidence >=0.6. In the inspected early interval, IDs changed across updates and confidence remained below threshold; at the issue’s `:160` interval, visual identity was apparent to a human but the action produced no visually evident player movement. This supports an integration limitation in turning visible player evidence plus sporadic input-motion evidence into a stable confirmed identity. It does not prove the underlying tracker violated its contract; detector outputs, ID continuity, and the exact correlation history needed to isolate that failure are unavailable in the inspected decision window.

**Confidence**

Medium for the integration-level explanation; low for attributing the failure specifically to visual detection, track continuity, or the correlation threshold.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F3"], "justification": "The visible player and repeated physical input/motion activity were present in the episode, but spatial identity did not become a usable confirmed output. This is associated with the V10 spatial identity path; available evidence does not isolate a specific lower-level tracker defect. The proposed patch targets identity-evidence continuity and diagnostics without changing the V10 roadmap scope.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.17"}

**Remaining uncertainties**

Previously established: The complete detector/entity rows and per-track correlation histories are not retained in the supplied relevant evidence, preventing confirmation that the visible player had a stable visual track or that repeated suitable input-motion pairs were available. The sampled action windows also do not establish causality between identity failure and gameplay score. No decision assessment is included because the supplied windows do not support a semantic judgment of the spatial identity decision itself, and the strategic/tactical decision windows concern other components.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

Preserve visual track identity across adjacent observations where appearance and location support a match, then correlate only confirmed physical input with subsequent motion on that stable track. Trace per-track identity scores, correlation count/alignment, prior-to-current track association, and threshold rejection reason so an apparent player track cannot silently disappear behind changing provisional IDs. Keep identity provisional when the evidence is ambiguous; do not lower the confirmation threshold without annotated accuracy evidence.

**Regression test**

Use annotated multi-frame fixtures with multiple moving entities, including this Blarglike visual pattern, to verify stable player track association through input-correlated movement and occlusion, rejection of autonomous/non-player tracks, and correct provisional status when motion is absent or ambiguous. Validate the existing 0.6 confirmation boundary and prove no unsupported player claim is promoted. Then inspect a retained benchmark trace for track continuity and confidence evidence; gameplay effectiveness remains a separate benchmark gate.

**Acceptance criteria**

On annotated multi-game fixtures, report player-identification precision and recall, identity ID stability, and confidence calibration; meet a predeclared precision target of at least 0.95 while detecting the player in at least 0.80 of episodes with sufficient repeated input-motion evidence. In retained gameplay traces, provide per-track correlation and continuity evidence sufficient to explain confirmation or rejection. Maintain zero false confirmations in fixtures without sufficient evidence. V10 gameplay effectiveness and held-out transfer remain unvalidated until their roadmap gates are met.

### V887-04 — Validated objective and actionable guidance arrive late

**Consolidated issue IDs**

V887-04

**Related functional findings**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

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

**Evidence**

The validated objective arrived 35.3128 s after the first observation and actionable guidance after 35.3153 s; the first decision was at observation gga-1:blarglike:8. The current 60-second run scored 0.0011099, but it does not establish why initialization took that long. Source: `docs/roadmap.md` V8.8.7 strategic initialization scope; `docs/abti-issues.md` V887-04. Trace event 3724d1b09e6241a4b05ed4f479714b9d.; E-05 records 10.026 s to objective request, 35.313 s to validated objective, and 35.315 s to actionable guidance. The same registered issue V887-04 covers slow strategic initialization; this run updates its observed evidence. Trace event 3724d1b09e6241a4b05ed4f479714b9d.

**Source**

Run trace and E-05 evidence under `data/experiments/V10.2.17/blarg_opt_i3_unionfix60`; relevant implementation in `harnesses/hybrid.py` (mandatory capability request selection, response adaptation/validation, and guidance commit); authoritative milestone context: `docs/roadmap.md` V8.8.7.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In episode `blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike`, E-05 reports 10.0263 s from first informative observation `gga-1:blarglike:8` to the objective request, then 35.3128 s to validated objective and 35.3153 s to actionable guidance. The request `689e5b61cb3b44c089b9a0bb2532ea31` started at monotonic 608808.7431 and its `model.response` event `8c77937ba5b14bd28bcc5c242d2aa614` records 25.2105 s latency, completing at 608833.9537. Adaptation followed at 608833.9548 (`a571518f2ec54030bab632145177c815`); objective initialization and guidance were recorded at about 608834.031 (`3724d1b09e6241a4b05ed4f479714b9d`, observation `gga-1:blarglike:160`). Thus nearly all post-request delay was inference; adapter/commit added roughly 0.08 s. Separately, two proposed indicators were rejected (`d8c8f2cd9c444e27badcc0adcfc847f8`, `2416`), while the discovery event `dfb07f5dd13c428d9038ff96509ffd42` records 2 of 4 accepted. Those validation failures do not explain the 35.3 s objective/guidance delay.

**Cause assessment**

The observed delay splits into about 10.03 s before the objective request was submitted and 25.21 s for the GPT-6-Luna Codex CLI inference. Response adaptation, objective validation, and initialization commit were fast by comparison. The supplied evidence does not identify what occupied the pre-request interval, so lifecycle contention or request scheduling cannot be confirmed as its cause.

**Confidence**

High for the measured stage split; medium for the overall explanation because the pre-request wait cause remains unknown.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F5"], "justification": "The trace resolves which measured stages consume the delay, but does not identify the cause of the 10.03 s pre-request wait or establish a correction through gameplay validation. Keep the issue investigative and retain the authoritative V8.8.7 association.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The evidence does not show objective eligibility/selection and queue-admission timestamps or the completion times of requests that may have occupied the inference slot. Therefore the pre-request wait cannot be attributed to scheduler policy, lifecycle work, or another cause. No screenshots were inspected; none were needed to judge this timing issue.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

**Proposed change**

Instrument the startup path with timestamps for first informative observation, objective eligibility, request selection, queue admission, inference start/end, validation, and guidance commit. Then address the measured pre-request wait separately from model latency. For the inference segment, evaluate a lower-latency objective initialization path or tighter response budget while retaining the existing strict validation and provisional objective. Do not relax indicator validation to reduce latency.

**Regression test**

On a future authorized standard benchmark, report these stage durations for each episode and verify that objective request begins within 2 s, validated objective within 15 s, and actionable guidance within 20 s of the first informative observation, matching E-05. Use repeated episodes to establish whether any reduction is reliable; this investigation did not run gameplay.

**Acceptance criteria**

E-05 thresholds met per episode: request ≤2 s, validated objective ≤15 s, actionable guidance ≤20 s from first informative observation. Trace must expose the stage timestamps needed to distinguish scheduling/queue delay from inference and validation; rejected components remain explicitly reported.
