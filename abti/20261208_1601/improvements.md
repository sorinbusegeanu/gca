# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (5)

**Counts by severity**

high (5)

**Counts by target version**

Unresolved (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V883-01 — Objective indicator discovery and reward learning remain unverified

**Consolidated issue IDs**

V883-01, V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F8, F9, F5

**Functional groups**

G1, G2, G5, G6, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike; prior register scope: all four games

**Trace evidence**

This run recorded one indicator-discovery attempt, cancelled; zero definitions proposed or accepted, zero measurements, zero objective rewards, and zero learning updates. The listed blockers were objective_model_unavailable (one) and another_strategic_request_selected (two). V82-01 reports 0/0 discoveries, so it does not establish an invalid discovery result.

ABTI E-05 cites initialization event d0b30d12bbe54c0684fb8cbac64cf8d9: objective validation took 19.267s against the 15s target, and actionable guidance took 19.269s against the 20s target. The run reports three inference calls averaging 16.07s. This shows slow initialization, but does not establish that request prioritization caused the delay.

**Source functions**

Trace: episodes/20261208_1601_r01_01_blarglike_blarglike/trace.jsonl, lines 13, 1266, 1290, 2711, 3438–3441, and 5535–5536. Screenshots: episodes/20261208_1601_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg and frame-000000764.jpg. Source functions: harnesses/hybrid.py::_select_v81c_request_type, _emit_indicator_discovery_eligibility, _schedule, _commit_strategic_update, and the strategic response handler around line 10900. The production proposal registration path emits reward.indicators_discovered from _commit_strategic_update; this run never exercised it for indicator_discovery. Roadmap and issue register describe V8.2 as the objective-reward milestone and retain V883-01 pending end-to-end gameplay evidence.

Trace: `episodes/20261208_1601_r01_01_blarglike_blarglike/trace.jsonl`, event `d0b30d12bbe54c0684fb8cbac64cf8d9`, line 1270; request-correlated validation event at line 1267. Reference: `data/experiments/V10.2.22/20261208_1257/abti/staged-investigation/evidence-package.json`, retained objective-stage timings. Relevant source functions: `HybridAgent._select_strategic_request` in `harnesses/hybrid.py` (objective-priority selection and eligibility scoring); request preparation and initialization accounting in the strategic request construction and objective initialization paths in the same module. Roadmap label checked: V8.8.7, “Strategic objective initialization and guidance management.”

**Root cause**

Unresolved whether a completed indicator-discovery response is proposed, accepted, registered, and followed by reward learning: this run contains no completed indicator_discovery response to evaluate. It does show late scheduling and cancellation. The selected request used observation gga-1:blarglike:764; its screenshot, frame-000000764.jpg, visibly shows Battery 0 and MISSION SUCCESS, so this trace does not establish a valid opportunity to complete discovery during active gameplay.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The issue remains open because the only indicator_discovery request in this run was cancelled before a response. Scheduling delay is observed, but end-to-end discovery and reward-learning behavior after completion remains untested; a defect classification or corrective patch target is unsupported.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

For a subsequent authorized validation, ensure indicator discovery is selected early enough in active gameplay to finish before episode termination, and preserve request-to-response-to-registration correlation. If it is repeatedly delayed behind optional strategic work, adjust scheduling priority or reserve an active-gameplay opportunity. Do not infer a registration or reward-pipeline defect from this cancelled request.

Measure and reduce the objective request’s inference latency at the inference/backend boundary. Preserve the existing mandatory objective priority; add a bounded initialization deadline with a clearly marked provisional fallback only if that behavior is valid for the existing interface. Compare the same request and inference configuration with and without any proposed scheduling change before attributing latency gains to scheduling.

**Regression test**

Add or use a focused regression covering the completed indicator_discovery path: a valid proposal is accepted and registered with its source observation and request ID; fresh measurements reference the registered indicator; an objective reward references a physical-dispatch record; and the learning update is emitted. Add a scheduler/replay case showing a due discovery is selected during active play and its cancellation is recorded distinctly when the episode ends first.

Add a deterministic trace replay test using request-stage timings that asserts objective validation delay is computed from the scheduled request and that inference time is identified as the dominant stage when it exceeds all other stages. Add a controlled scheduling comparison with identical model, prompt, episode conditions, and inference backend; report per-stage latency and avoid claiming a scheduling effect without a measured reduction.

**Measurable acceptance criteria**

A retained active-play trace must contain a completed indicator_discovery request with proposed_count > 0 and registered_count > 0, followed by at least two fresh valid measurements for a registered indicator, at least one attributed objective reward linked to a physical-dispatch trace record, and at least one corresponding learning update. Report any stage that remains unobserved as unresolved; this investigation run does not meet these criteria.

Across a predeclared repeated Blarglike sample using the same inference configuration, at least 95% of mandatory objective requests validate within 15 seconds; report median and p95 inference, eligible-wait, preparation, validation, and commit latency separately. Any scheduling change is accepted as a latency improvement only if its controlled comparison reduces objective-validation p95 and does not increase missed or failed initialization.

**Remaining uncertainties**

The compact and retrieved evidence does not include a completed indicator_discovery response or a corresponding registration event. Thus it cannot determine whether a completed response would contain valid definitions, whether fresh measurements would be extracted, or whether reward attribution would trigger learning. Screenshot evidence for the final request shows a terminal screen, limiting conclusions about discovery quality.

### V886-03 — Action-effect learning lacks confirmed entity/action relationships

**Consolidated issue IDs**

V886-03

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike; prior register scope: all games

**Trace evidence**

The supplied trace samples show action trials without confirmed relationships: event 0b7b8a71b8944c6aa1211e26cfef69fc records candidate_unavailable for a tracked flower approach; events 1a65e27ac95545c3a2718362d61e8236 and b0d0c9fdba2442318c3fbb96c144a3d4 record expected effects without corresponding confirmed outcomes. The run reports 119 rejection penalties, but no objective-learning updates.

**Source functions**

Trace: data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/trace.jsonl, lines 4246–4308. Relevant functions: harnesses/cpu/adaptive_explorer.py:update_visual_candidates (candidate validation), trial interruption logic near line 1195, and _end_active_trial; harnesses/hybrid.py spatial-world-state emission near line 8340.

**Root cause**

Confirmed for these samples: the trials ran after the episode context had reached lifecycle=success, and both terminated because their candidates became unavailable. This leaves no repeated, attributable target-state evidence. The traces do not establish whether the general action-effect attribution mechanism fails during active gameplay.

**Roadmap milestone**

V8.8.6

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F3", "F4", "F8", "F9"], "justification": "The supplied samples answer the investigation question negatively, but contain no active-game repeated trials with target-state and idle-motion evidence to justify a defect classification or roadmap association. This proposal does not change the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep the investigation open. For a follow-up corrective proposal, gate action-effect trials and relationship updates on an active episode, and require repeated target-linked pre/post observations plus matched idle-motion evidence before confirming a relationship. Do not treat candidate_unavailable or sprite animation as confirmation.

**Regression test**

Add a focused regression test with an episode already in terminal success: dispatched actions must not create confirmed action-effect relationships. Add a separate active-episode fixture with repeated uniquely dispatched actions and matched idle observations; assert that confirmation occurs only when the tracked target’s state changes consistently beyond idle motion. No tests were run during this read-only investigation.

**Measurable acceptance criteria**

On retained active-episode traces, evaluate at least two fresh, uniquely dispatched repetitions for the same action and tracked target, each with exact pre/post observations and an idle comparison. Confirm a relationship only when both repetitions show the same target-state change exceeding the idle baseline; otherwise record inconclusive. Terminal-success traces must produce zero confirmed relationships.

**Remaining uncertainties**

Previously established: The retained sample does not show whether action-effect attribution succeeds during active gameplay. Spatial summaries omit per-target state, and no idle-motion control was retained for these actions.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-03 — Strategic guidance has no attributed progress evidence

**Consolidated issue IDs**

V887-03

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

E-06 reports 40 applicable guidance events and zero followed by attributed objective progress. Its samples include guidance event 0723c8576d274a278e6ae1a161848d61 and subsequent events, but the check explicitly describes temporal association only. The objective reward pipeline recorded no rewards or measurements; the discovery attempt was cancelled, with blockers objective_model_unavailable and another_strategic_request_selected.

**Source functions**

Trace: data/experiments/V10.2.25/20261208_1601/episodes/20261208_1601_r01_01_blarglike_blarglike/trace.jsonl, lines 1288, 1308, 1327, 13, 1290, 2711, 3438. Source functions: harnesses/hybrid.py::_emit_indicator_discovery_eligibility (around line 2981) and its call site around line 10080; tools/abti/checks.py::_strategic_checks (around line 537; E-06 association logic), which only counts beneficial rewards carrying attributed execution IDs. No screenshot is needed to answer this instrumentation and attribution question; no semantic decision assessment is supported.

**Root cause**

Unresolved for guidance effectiveness. The attributable outcome evidence is absent because no valid objective reward was produced. The trace confirms reward-discovery gates were blocked at sampled opportunities, but does not establish why an indicator discovery attempt was cancelled or whether the pipeline would complete in a run with sufficient opportunity.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The question requires a run with completed objective-reward measurement and physical-dispatch attribution. This artifact lacks both, so the investigation remains unresolved. V8.2 is the authoritative objective-aligned reward extraction milestone; the evidence does not support reclassifying this as a defect or setting a corrective patch target.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

On a future run, ensure indicator discovery receives an opportunity when objective-model support is available, record whether the attempt completes or is cancelled and its reason, and retain valid indicator measurements linked to physical-dispatch IDs. Evaluate guidance only after those attributed outcomes exist; keep temporal association separate from causal claims.

**Regression test**

Add or extend focused regression coverage for E-06: accepted/applicable guidance without a completed reward pipeline must remain insufficient for effectiveness conclusions; a valid beneficial reward linked to a physical dispatch inside the configured horizon must be counted; an unlinked reward or one outside the horizon must not be counted. Test the reward-discovery scheduling gate for the observed blocker reasons. Do not run gameplay as part of this investigation.

**Measurable acceptance criteria**

In a retained Blarglike run where the reward pipeline completes, record at least one valid indicator measurement and an objective reward attributable to a physical dispatch. E-06 must report the exact guidance and reward event IDs and the configured time window, classify only valid attributed beneficial outcomes as associations, and state that association is not causation. Report the number of eligible guidance events, attributed outcome events, and exclusions by reason; do not infer success from configuration or score.

**Remaining uncertainties**

The evidence package describes a cancelled discovery attempt with blockers objective_model_unavailable and another_strategic_request_selected, while the sampled raw trace lines expose eligibility blockers but do not establish the cancelled attempt's terminal event or root cause. No screenshot-based semantic assessment or causal assessment is warranted.

### V889-02 — Lifecycle state remains uncertain for much of the episode

**Consolidated issue IDs**

V889-02

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike; prior register scope: all four games

**Trace evidence**

The run reports 28.8s (48.48%) in uncertain lifecycle state, 9.6s active, and 19.8s success. Lifecycle uncertainty check E-01 passes its 50% threshold, and the supplied evidence does not identify a missed active transition. Screenshots at observations gga-1:blarglike:648 and :940 show a mission-success overlay.

**Source functions**

data/experiments/V10.2.25/20261208_1601/abti/staged-investigation/evidence-package.json (E-01, per_game lifecycle state; source function reference was not supplied). Existing register entry: docs/abti-issues.md, V889-02.

**Root cause**

Unresolved. The duration breakdown alone does not establish incorrect lifecycle classification; retained evidence shows success was recognized in at least some frames.

**Roadmap milestone**

V8.8.9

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

### V889-05 — Tactical recommendation outcomes remain unobserved

**Consolidated issue IDs**

V889-05

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike; prior register scope: all four games

**Trace evidence**

T-05 reports 293 recommendations, one selected, one changed CPU decision, two dispatched, and zero outcomes. The supplied tactical windows for observations gga-1:blarglike:76, :648, and :940 are classified inconclusive because the recommendation was rejected without an execution outcome. Each has retained pre/post screenshots, but they do not establish that a tactical recommendation caused the displayed state.

**Source functions**

data/experiments/V10.2.25/20261208_1601/abti/staged-investigation/evidence-package.json (T-05 and component_decision_windows; source function reference was not supplied). Existing register entry: docs/abti-issues.md, V889-05.

**Root cause**

Unresolved. The provided windows lack an executed tactical action with an attributable outcome.

**Roadmap milestone**

V8.8.9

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
