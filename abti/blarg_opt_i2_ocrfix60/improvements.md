# Improvements

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (3), medium (1)

**Counts by target version**

Unresolved (3), V10.2.17 (1)

## Current-version corrections

### V10217-01 — Strategic inference requests fail with an unhashable-list TypeError

**Consolidated issue IDs**

V10217-01, V10217-04, V10217-06

**Related functional findings**

blarglike:visual_quality_not_assessed

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F1

**Functional groups**

G3, G4, G1

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Evidence**

The run submitted five strategic requests, completed one, and recorded four inference failures with the exact error `TypeError: cannot use 'list' as a dict key (unhashable type: 'list')`. The failures were reported at events 536138b9f71f4172a7d3576942c78312, c28bba5f6ec04031ad6f17c9f827bb0b, 21273e852a2f4c398d01a945a1e37fc6, and 045558baf6714f5b9fd0ab7388984662. This is a confirmed failure in the enabled strategic inference path. The supplied evidence does not locate the offending source expression.

F1-01 failed at event 8b70eba715ba4c7eb8672bbf58ddf983. G1 reports the initial objective as provisional and shows the instruction text repeated. E-05 reports the first objective request at 10.0478 seconds and no validated objective delay. The evidence establishes an initialization problem but does not establish whether duplication or failure to commit the objective caused ineffective decisions.

E-05 records a provisional objective before the first decision, then an objective request delay of 10.0478 seconds. This shows the enabled strategic initialization path operated but did not meet the 2-second request target. The supplied evidence does not show a validated objective or actionable guidance delay.

**Source**

Read-only inspection of the cited trace intervals in data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/trace.jsonl; the run config; harnesses/hybrid.py strategic request/propose flow; harnesses/vlm/harness.py; agents/client.py; agents/codex_cli.py; and agents/codecs.py. Inspected frame-000000008.jpg and frame-000000012.jpg, and frame-000000160.jpg and frame-000000164.jpg. No traceback or source excerpt locating the exception was present in the supplied evidence.

Trace: data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/trace.jsonl, events 549713f5bf114ebaa4692bbf58ddf983, a45b8675e73c4db3b965909b8cbe3bba, c28bba5f6ec04031ad6f17c9f827bb0b, c9f92825e2bf40ada344a7bdcd723762. Implementation: harnesses/hybrid.py, objective-understanding response validation and merge path around lines 10835–10908; provisional initialization around lines 3562 onward. Exact TypeError origin is unavailable in the trace.

Exact implementation source location was not included in the supplied evidence.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

V10.2.17

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2.17 trace, strategic requests failed with the same unhashable-list TypeError: lifecycle_recovery at event 536138b9f71f4172a7d3576942c78312 (observation gga-1:blarglike:8), objective_understanding at c28bba5f6ec04031ad6f17c9f827bb0b (observation gga-1:blarglike:160), and lifecycle_recovery at 21273e852a2f4c398d01a945a1e37fc6 (observation gga-1:blarglike:572). Event 045558baf6714f5b9fd0ab7388984662 is a cancellation at episode exit, not a fourth confirmed TypeError. I inspected the linked pre/post screenshots for observations 8 and 160. The first pair shows the title screen with “Press Any Key to Begin”; the second shows active gameplay and a battery decrease between frames. The trace’s strategic response handler records and re-raises exceptions, but it records no traceback or failing expression.

**Cause assessment**

The failure is confirmed in the enabled strategic inference path, but the source expression that uses a list as a dictionary key is not established. The inspected path includes strategic request scheduling and harnesses/hybrid.py’s propose() exception handling, VLMHarness.step(), the Codex CLI backend, and its structured-schema preparation. These locations do not identify which expression raised the exception. Because the three confirmed failures span more than one request type, they suggest a shared request path, but that association does not locate the defect.

**Confidence**

High that the three cited events are failed strategic requests; low on source-level root cause because the trace omits a traceback and the relevant source has no confirmed offending expression.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F5", "F7"], "justification": "Repeated confirmed strategic inference failures warrant retaining the defect classification and progression block. The supplied evidence does not support a roadmap milestone association or an exact source-level correction.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "V10.2.17"}

**Remaining uncertainties**

The fourth cited event is cancellation at episode exit, not a confirmed TypeError. The two inspected image pairs support their visible screen-state descriptions but cannot establish a causal gameplay effect of the failed requests. Other supplied strategic decision windows lacked inspected image pairs, so no visual judgment is reported for them. Whether fixing the unidentified expression restores responses is unconfirmed.

**Proposed change**

Capture the full exception traceback at the strategic inference boundary, tied to request ID and request type, then correct the specific expression shown by that traceback so list-valued data is normalized to an immutable key or kept as a value. Do not convert lists speculatively: the offending expression is not yet identified. The read-only evidence cannot establish whether a correction restores the failed requests.

Trace the objective-understanding failure with a bounded traceback or stage-specific error record, then fix the list-as-dictionary-key operation at its source. Normalize the public instruction brief before storing or prompting with it so repeated paragraphs are removed. Preserve the provisional objective as fallback, but retry or commit a valid primary objective once the request succeeds.

**Regression test**

Acceptance should include a focused regression that reproduces the identified expression’s failure and passes after correction, plus offline tests exercising lifecycle_recovery and objective_understanding through the shared strategic path. Require valid, accepted strategic responses for each request type, zero unhashable-list exceptions, and terminal outcomes recorded against their request IDs. A separate authorized run would be needed to confirm restoration for the affected gameplay requests; no gameplay was run for this investigation.

Add a regression fixture using the recorded blarglike instruction text and a representative objective-understanding response. Verify duplicate paragraphs are removed, the request completes without an unhashable-key error, and a validated primary objective is committed. Confirm the failure path records its precise processing stage and exception source.

**Acceptance criteria**

Investigation remains incomplete until a traceback or equivalent direct evidence identifies the source expression, and a correction is validated. Measurable acceptance: zero such TypeErrors and valid terminal responses for both lifecycle_recovery and objective_understanding in focused tests; then confirm those criteria on the affected requests in a separately authorized run.

In a replay-free unit/integration fixture, objective-understanding processing succeeds and emits objective.initialized with a nonempty primary objective within 15 seconds of the first informative observation; duplicate instruction paragraphs occur once in the request input. For a subsequent authorized benchmark, require the same trace evidence and no matching TypeError. No gameplay was run for this investigation.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10217-02 — Spatial updates do not establish player identity or position

**Consolidated issue IDs**

V10217-02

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

The enabled spatial model produced 297 updates, but S-02 found zero confirmed identity observations and no input-grounded player position. The retained finding blarglike:player_identity_unresolved reports frequency 297 and recommends checking whether spatial candidates consume a fresh identity. V10 is implemented, so this evidence does not establish a genuinely unimplemented future capability or a specific contract violation.

**Source**

Read-only inspection of the supplied V10.2.17 trace interval, the exact frame 40/44 and 48/52 screenshot pairs, `harnesses/cpu/spatial.py`, `harnesses/hybrid.py`, and the V10 roadmap entry. No gameplay or files were changed.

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

The early trace shows spatial identity confidence below the CPU’s 0.6 use threshold: observation `gga-1:blarglike:36` names provisional track `cpu-provisional:gga-1:blarglike:121` at 0.126 (`71441fe4b0f947afb9b87eeba476fb71`); observation `gga-1:blarglike:44` remains at 0.125 (`25a8ea4ef03a4bb0bb4efbbb06a04e96`); later observations `gga-1:blarglike:52` and `:60` rise to 0.356 and 0.540 (`8b4b0a01772c44dc9b4c37193b129726` and `spatial.world_state` for `:60`). CPU evaluation at `gga-1:blarglike:48` still reports no player position, only unknown roles and zero candidates (`03af080fc9554bf78b24fe53acb27dde`). I inspected the supplied frame 40/44 and 48/52 images: they show a busy game field with several visually similar sprites, so they suggest candidate objects but do not independently establish which is the player. The tactical response for `gga-1:blarglike:36` reports a player finding with bbox `[0,0,1,1]` (`612d4183461147d5a7a0103a19dab87d`); at `gga-1:blarglike:40` that finding is still pending CPU confirmation because no track matched (`094d6873846b4738a2e19841f6ee90ce`).

**Cause assessment**

The implemented path requires repeated input-motion correlation to reach confidence 0.6 before it assigns a player role or position to CPU candidates (`harnesses/cpu/spatial.py`; `harnesses/hybrid.py`). The retained trace shows confidence improving but never crossing that gate. A second path for tactical visual findings also fails to supply identity: the full-frame bbox does not localize a player track, and the current-track overlap check leaves the finding pending. The evidence does not distinguish whether the low spatial confidence is mainly caused by ambiguous visual tracking, track fragmentation, or weak motion correlation.

**Confidence**

Medium for the two observed gates and their failure to establish/consume identity; low for why spatial confidence remains below threshold and whether the screenshots alone suffice to identify the player. ABTI notes annotated fixtures are required for accuracy confirmation.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F3"], "justification": "The implemented V10 identity path is present but fails to establish or consume a player identity in the retained episode. The trace and source localize the failure to identity confidence/track association gates, while the underlying visual-versus-motion cause remains unconfirmed; the requested correction stays within V10 scope.", "roadmap_milestone": "V10 — Spatial understanding and world modelling (F2/F3/F6/F7)", "severity": "high", "target_version": "V10.2.17"}

**Remaining uncertainties**

Incomplete pending annotated-fixture confirmation: the screenshots show plausible candidates but do not uniquely establish player identity, and the retained spatial confidence never reaches the implementation threshold. This investigation does not establish a gameplay score effect. 

**Proposed change**

Keep the repeated input-motion requirement, but improve persistent track association across adjacent frames so correlations accrue to the same visible candidate. Require tactical findings to localize a specific object; do not treat a full-frame box as player confirmation. Emit the candidate track, source frame, correlation evidence and rejection reason at the identity gate so a later trace can separate insufficient input evidence from a failed association.

**Regression test**

On annotated retained-observation fixtures, measure player identity precision and recall and verify that confirmed tracks cross the existing 0.6 threshold only after repeated input-motion evidence. Add a fixture with a full-frame tactical bbox and assert it remains unconfirmed, plus a localized matching bbox fixture and assert it associates only with the overlapping current track. Confirm no gameplay run is needed for these replay/fixture checks.

**Acceptance criteria**

At least 0.90 player identity precision and recall on annotated fixtures; every confirmed identity must cite repeated input-motion correlations and reach confidence ≥0.6; localized tactical findings must associate only to a same-scene current track with IoU ≥0.2; unlocalized full-frame findings must remain pending or be rejected. Then confirm a retained gameplay trace emits a confirmed player position and corresponding CPU candidate evidence. Performance impact remains unvalidated until benchmarked.

### V10217-03 — Objective reward learning stops before indicator discovery

**Consolidated issue IDs**

V10217-03

**Related functional findings**

blarglike:objective_learning_not_adapting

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

The objective reward pipeline was enabled, but the run recorded four discovery eligibility checks blocked by `objective_model_unavailable`, zero discovery attempts, zero registered indicators, zero measurements, zero objective rewards, and zero objective-learning updates. Events 1734b6b3fd3b43e7891479df84a637be, 1d9a0dc340664a36979863301f9bb270, 0f0e8edd9e134494b0c170c8034803a9, and 0c8d3c083c4f4e1f9036556bf16ce876 are the cited pipeline evidence. The strategic inference failures may be related, but causation is not established.

**Source**

`harnesses/hybrid.py`: `_emit_indicator_discovery_eligibility` checks for an available objective model and emits `objective_model_unavailable` (around lines 2976–3029); `_schedule` invokes that check before scheduling minimal-mode strategic work (around lines 9919 onward); `_run` records the exception as a failed `model.response` (around lines 10463–10482). The objective-understanding adapter and minimal context are also in `harnesses/hybrid.py` (around lines 879–916 and 3057–3120). The retained trace is `data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/trace.jsonl`. No deeper stack trace or provider request record was available in the inspected artifacts.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The four eligibility events confirm that discovery was blocked because no objective model had been committed: `1734b6b3fd3b43e7891479df84a637be` at observation `gga-1:blarglike:8`, `1d9a0dc340664a36979863301f9bb270` at `gga-1:blarglike:160`, `0f0e8edd9e134494b0c170c8034803a9` at `gga-1:blarglike:572`, and `0c8d3c083c4f4e1f9036556bf16ce876` at `gga-1:blarglike:728`. At observation 160, the scheduler selected `objective_understanding` (`a45b8675e73c4db3b965909b8cbe3bba`), but that request failed with `TypeError: cannot use 'list' as a dict key (unhashable type: 'list')` (`c28bba5f6ec04031ad6f17c9f827bb0b`, request `20474ded942546eba690f0952ea45bd5`). Earlier lifecycle recovery and a later lifecycle recovery failed with the same error (`536138b9f71f4172a7d3576942c78312`, `21273e852a2f4c398d01a945a1e37fc6`). I inspected screenshot `episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg`: gameplay and visible HUD indicators are present. The trace contains no traceback or lower-level provider error identifying which list became a key.

**Cause assessment**

The immediate condition was failure of strategic inference before objective validation and commit. That left `strategic_state.objective_model` empty, which the eligibility check treats as a hard blocker. The same TypeError on different request types associates the failure with a shared inference/request path rather than indicator discovery alone, but available evidence cannot identify the precise failing operation or prove the broader subsystem cause.

**Confidence**

High for the immediate blocker and failed objective request; low for the underlying TypeError source.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The observed objective initialization failure prevents the V8.2 reward pipeline from reaching indicator discovery. The shared TypeError’s exact source and whether fixing it restores downstream learning are not confirmed, so a specific defect patch or target version is not yet supported.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

No component decision assessment is included: the supplied decision windows concern other decisions, and they do not establish the cause of the failed objective-understanding request or subsequent reward-learning behavior. The inspected screenshot confirms visible HUD indicators at observation `gga-1:blarglike:160`, but no discovery request was attempted in this run. Confirmation that correcting the shared inference failure enables discovery and reward learning requires a reproducible request-path validation and, for runtime confirmation, a later authorized run.

**Proposed change**

Investigate and correct the shared inference/request failure that raises the unhashable-list TypeError, retaining the exception traceback and request-stage context so the faulty conversion or mapping can be identified. Then verify objective initialization commits a validated model before indicator discovery eligibility is evaluated. The current evidence does not support naming a more specific code change safely.

**Regression test**

Use a saved request or synthetic fixture that reproduces the failing strategic request path, including the configured Qwen structured response schema, and assert no list is used as a mapping key and the objective-understanding response is parsed, validated, and committed. Then verify the next eligible scheduler turn can route `indicator_discovery`, register an indicator, record a measurement, emit an objective reward, and apply a learning update. Confirm the failed request types no longer emit this TypeError. Do not infer runtime recovery from this investigation; a gameplay rerun remains unperformed.

**Acceptance criteria**

On a reproducible validation of the corrected inference path, objective-understanding completes and commits a nonempty objective model; discovery eligibility no longer reports `objective_model_unavailable`; at least one indicator-discovery request completes and registers an indicator; and at least one valid measurement, objective reward, and learning update is recorded with trace-linked evidence. Report gameplay performance as unvalidated until an authorized benchmark runs.

### V10217-05 — No attributable objective reward or progress evidence

**Consolidated issue IDs**

V10217-05

**Related functional findings**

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

**Evidence**

The run reports zero objective rewards and zero attributed rewards. E-06 found no applicable strategic guidance events followed by attributable progress. The offline alignment check found zero reward pairs, so the trace cannot establish whether selected actions made objective progress or whether guidance was effective.

**Source**

Exact implementation source location was not included in the supplied evidence.

**Roadmap milestone**

V8.2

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

Unresolved: no usable indicator measurements or attributed rewards were produced, leaving strategic effectiveness unassessable.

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
