# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (2), INVESTIGATION (4)

**Counts by severity**

critical (1), high (6), medium (2)

**Counts by target version**

Unresolved (4), V8.2 (1), V8.8.7 (1), V8.8.8 (1), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-01 — Stagnation-driven trial cancellation remains a previously observed issue

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games in prior evidence; this run: Off Line

**Evidence**

F9-05 reports 257 trial events and no malformed records, but does not report action cancellation causes. R-13 shows zero cancellation among 35 terminal executions; only 35 of 39 started executions are terminal. The supplied run does not establish recurrence or resolution of the previously observed stagnation-driven cancellations.

**Source**

data/experiments/V10.2/20261207_0634/episodes/20261207_0634_r01_01_off_line_off_line/trace.jsonl: learning.action_trial start/end events; ABTI R-07 in the supplied evidence; harnesses/cpu/adaptive_explorer.py::_select_from_assessment; docs/roadmap.md V8.8.9 scope and validation status.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2 Off Line trace, 257 action-trial events comprise 129 starts, 89 maximum-duration completions, and 33 ended trials. Twelve ended explicitly with interruption_reason=termination_reason=sustained_stagnation; these are repeated stagnation cancellations in this fresh run. Representative records show the trigger after about 0.81 seconds, despite the configured 0.8-second evidence window. Separately, R-07 reports one unmatched inference request (ID 70d04428c1854b3bb9d015ad84f79e06); the supplied evidence does not establish its terminal outcome. The referenced four nonterminal execution records cannot be reconciled from the available focused evidence.

**Cause assessment**

Stagnation recovery still becomes a trial interruption after the minimum evidence interval: _select_from_assessment sets recovering when stagnation persists without recent positive progress and assigns sustained_stagnation as the interrupt reason. This means the implementation allows a short observation window, then still cancels the trial; the observed repeated cancellations confirm the reported behavior has not stopped. The four unclosed execution outcomes remain unexplained from this artifact.

**Confidence**

High that stagnation cancellation recurred in Off Line (12 explicit trace endings); low on the four outstanding execution outcomes because their relevant terminal evidence is unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "Fresh trace evidence confirms repeated stagnation cancellations in Off Line, so the behavior is not resolved. The authoritative roadmap describes related V8.8.9 work but does not establish a supported association for this issue's V10.2 investigation; no candidate roadmap associations were supplied, so the milestone and target remain Unresolved. Severity is reduced from critical to high because the present trace confirms recurrence in one game, not all four or a quantified cross-game progression blocker.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The investigation question is only partly answered. Trial cancellations are directly confirmed, but the four started executions without terminal records were not individually identified or shown to resolve normally. No gameplay was run, as requested; evidence is from the retained fresh Off Line artifact only. The persistent issue register remains unchanged.

**Proposed change**

For the observed repeated-cancellation behavior, change trial arbitration so reaching sustained stagnation after the evidence window does not itself terminate the active CPU trial; reserve interruption for independently evidenced conditions such as rejection, objective regression, target loss, threat, objective change, or maximum duration. Preserve stagnation as a selection/recovery signal without treating it as standalone cancellation. Separately, emit or retain a terminal outcome for every started execution/request so the four unmatched records can be classified. These are proposals only; no files or persistent register were changed.

**Regression test**

Focused trace check: count every learning.action_trial start and match it by trial_id to a terminal event; group endings by interruption_reason and verify zero sustained_stagnation endings across a fresh gameplay run. Reconcile all started executions and inference requests against completion/cancellation/rejection terminals, including the four previously unmatched IDs.

**Acceptance criteria**

In a fresh Off Line run with enough sustained-stagnation opportunities, no trial is ended solely for sustained_stagnation; other justified cancellation reasons remain recorded. Every started execution and request receives a terminal record, with zero unmatched starts. For a claim covering all four games, repeat the same check on each game; current evidence covers Off Line only.

### V81-05 — Lifecycle state lacks confirmed identity and complete telemetry

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line in this run; prior register: all four games, especially Off Line

**Evidence**

S-02 reports zero confirmed input-grounded player identity observations across 297 spatial updates and 267 physical input events. R-11 has zero lifecycle samples across 298 decisions, so lifecycle behavior cannot be assessed. The supplied evidence does not show recovery exhaustion or prove an active-state failure in this episode.

**Source**

Read-only inspection of the supplied V10.2 trace, the retained initial screenshot, `tools/abti/runtime_evidence.py`, the lifecycle decision path in `harnesses/hybrid.py`, and the V8.1 acceptance text in `docs/roadmap.md`. No gameplay or file changes.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The saved Off Line episode confirms a title screen at observation `gga-1:off_line:8`: the screenshot explicitly says “press space to start,” and `lifecycle.evidence` records state `title` with a Space action. Subsequent `agent.decision` events at 0.6–2.4 seconds are skips. Spatial updates from 0.6 seconds onward report `player_track_id=null`, identity confidence 0, and provenance `insufficient_input_motion_evidence`. The supplied episode evidence reports 267 physical inputs and 298 decisions but zero lifecycle samples. These facts confirm title recognition and unconfirmed player identity; they do not confirm active play from input-grounded evidence. The artifact analysis identifies the episode trace at `data/experiments/V10.2/20261207_0634/episodes/20261207_0634_r01_01_off_line_off_line/trace.jsonl`; the initial screenshot is `screenshots/frame-000000008.jpg`.

**Cause assessment**

The episode trace carries lifecycle observations as separate `lifecycle.evidence` events, while ABTI runtime evidence derives its lifecycle timeline from decision records. In this official-runtime trace, decisions do not carry a lifecycle state, so the analyzer counts zero samples despite lifecycle evidence being present. Separately, spatial identity remains unconfirmed because the trace's spatial updates report insufficient input-motion evidence; the available initial screenshot is a title screen and cannot establish active play or player identity.

**Confidence**

Medium-high for the telemetry mismatch: the trace has a title lifecycle event and decision events, while the supplied ABTI result reports zero lifecycle samples. Medium for the exact integration cause because the full official-runtime decision serialization path was not traced end to end. High that active play and player identity are not confirmed in this episode.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap retains V81-05 as a V8.1 progression blocker pending benchmark evidence; it does not support reassociating this finding with V10. The current episode does not establish active play from input-grounded evidence, and lifecycle coverage cannot be assessed due to the recorded-decision evidence gap.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The inspected retained screenshot confirms only the title state. No later screenshot was supplied in the issue evidence for visual confirmation of active play, and runtime identity never reached its confidence threshold. The read-only source inspection identifies the likely mismatch between lifecycle event recording and ABTI aggregation, but does not prove where the official-runtime trace adapter drops lifecycle state. Therefore the investigation is partial and the persistent register remains unchanged.

**Proposed change**

Make ABTI lifecycle reconstruction consume authoritative `lifecycle.evidence` events and join their timestamps/state to decisions by episode and observation ID; retain coverage for decisions without matching lifecycle evidence. Ensure the official-runtime trace adapter preserves the lifecycle state (or emits the lifecycle event) for every decision. Continue treating player identity as unconfirmed until repeated input-to-motion correlations cross the configured threshold; do not infer active state from evaluator score or input counts alone.

**Regression test**

Offline regression using this retained trace plus synthetic traces: lifecycle evidence for title and active states produces corresponding samples; joined decisions yield nonzero coverage; missing lifecycle evidence remains explicitly unassessed; identity remains unconfirmed absent threshold-reaching input-motion evidence. Then, in a separately authorized benchmark episode, demonstrate positive input-grounded active evidence and complete lifecycle coverage.

**Acceptance criteria**

On a fresh Off Line runtime episode, record a screenshot-grounded title-to-active transition and repeated input-to-motion evidence that confirms the controlled player; ABTI must report lifecycle samples for every decision with an explicit unmatched count of zero (or documented bounded exceptions), and positive active-play duration. On traces lacking this evidence, the assessment must remain insufficient rather than claiming active play. Existing V8.1 lifecycle acceptance also requires bounded recovery and CPU fallback under uncertainty.

### V883-01 — Objective indicator discovery and reward learning have no runtime evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line in this run; prior register: all four games

**Evidence**

V82-01 reports zero discovery events; V82-02–09 report no measurement, reward, attribution, learning, or runtime samples; V82-10 has zero objective events and reward events. Thus this run does not verify the previously implemented pipeline or its gameplay influence.

**Source**

`data/experiments/V10.2/20261207_0634/episodes/20261207_0634_r01_01_off_line_off_line/trace.jsonl` (objective response near sequence 1700; no indicator discovery or reward events); `trace_metrics.json` (objective reward arrays empty; mode coach); retained `screenshots/frame-000000208.jpg`; `harnesses/hybrid.py` (indicator registration around lines 8825–8867; observation, attribution and learning around lines 3514–3650); `harnesses/rewards.py` (registration and execution attribution); `docs/roadmap.md` V8.2 milestone.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Read-only inspection of the V10.2 Off Line episode confirms zero indicator registrations, zero objective reward measurements/events, and zero objective reward learning updates in both the retained trace (`reward.*` runtime events) and `trace_metrics.json`. Reward mode was `coach`, so the feature was configured on. A completed `objective_understanding` response at 27.0s proposed a visual score indicator based on observation `gga-1:off_line:208`; the retained screenshot shows the title screen with “Score: 43” and “Highscore: 43.” The next completed strategic request was `entity_discovery`; no `indicator_discovery` request occurred. Physical inputs and completed action feedback do exist, so attribution could have been exercised if a valid indicator measurement had been produced.

**Cause assessment**

For this episode, objective indicator discovery was not scheduled after objective understanding, despite the response containing a proposed progress indicator. The opportunity gap is confirmed; the exact scheduling cause is not isolated from the available read-only evidence. Because there was no registered indicator, there could be no fresh-anchor measurement, reward attribution, or reward-driven learning update. This supports a run-specific activation gap, not a confirmed general defect in the registration, measurement, attribution, or learning implementation.

**Confidence**

High that the pipeline stages were absent in this episode; medium that missing discovery scheduling was the immediate cause. The implementation contains registration, measurement, dispatch attribution, and guarded learning paths, but their end-to-end behavior is not established by this artifact.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The only supported roadmap association is the V8.2 objective-aligned reward foundation; the current V10.2 run demonstrates no activation or end-to-end evidence, but does not isolate an implementation defect or authorize a new corrective target version. Preserve the blocking status pending compatible trace evidence.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied artifact covers only Off Line, and its benchmark configuration is explicitly nonstandard. It cannot confirm behavior across the four games from the prior register. The complete discovery scheduling decision path and a fresh gameplay measurement were not available as evidence here. This is an investigation proposal only and does not modify the persistent issue register.

**Proposed change**

Ensure the runtime schedules indicator discovery after a validated objective model provides indicator proposals, or issues discovery against a fresh, informative gameplay observation when the proposed indicator is stale or title-screen-specific. Preserve objective ID validation. Then verify valid measurements are grounded in fresh observation IDs and regions, emitted reward events reference eligible physical dispatch records, and learning updates apply only to sufficiently attributed events without duplicates.

**Regression test**

No tests or gameplay were run. A measurable follow-up acceptance should use a compatible benchmark artifact and demonstrate: at least one valid objective-linked indicator registration; at least two valid measurements from fresh, ordered visual observations; at least one reward event with a valid attributed physical execution; and exactly one learning update for an eligible event, with no update for unmatched/ambiguous events. Confirm trace selectors and synthetic cases as required by AGENTS.md.

**Acceptance criteria**

Not met in this run: zero discovery, measurement, reward, and learning records. Confirmation requires a compatible retained benchmark trace satisfying the stage counts and reference-integrity criteria above; gameplay influence remains unverified until such evidence exists.

### V889-05 — Tactical recommendations lack dispatch and attributable outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line in this run; prior register: all four games

**Evidence**

T-04 records 140 successful tactical requests. T-05 reports 139 recommendations and 45 changed CPU decisions, but zero physical dispatches and zero outcomes. This establishes decision influence without establishing execution or benefit.

**Source**

ABTI T-04 and T-05; issue register V889-05

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**



**Target version**

V8.8.8

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendation-to-dispatch and dispatch-to-outcome evidence is absent for this run; tactical benefit cannot be evaluated.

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

### V889-04 — Inference lifecycle reconciliation has an unmatched request

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Off Line

**Evidence**

R-07 reports five requests and four responses, with one request lacking a response or terminal state after the episode-end grace period; one trace event is cited at gameplay time 55.2 seconds. R-06 lacks lifecycle evidence and cannot further classify the request.

**Source**

ABTI R-07 and R-06; issue register V889-04

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

One inference request has no recorded response or terminal event; the evidence does not establish whether the request was cancelled, lost, or left pending.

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

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-06 — Rejection cues do not establish target-specific learning influence

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Off Line in this run; prior register: Cavebots

**Evidence**

The run records rejection reasons, but no qualifying F9-04 opportunities; it therefore does not establish whether a newly observed rejection onset produces a target-specific penalty or changes a later CPU selection. The issue register says live confirmation remains open.

**Source**

ABTI F9-04; issue register V81-06

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.3

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying cue-onset opportunity in this run; the required runtime chain from cue to penalty to changed selection is unobserved.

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

### V887-02 — Strategic guidance has no associated objective progress

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Off Line in this run; prior register: all four games

**Evidence**

E-06 records 102 applicable guidance events and zero followed by attributable objective progress within the 20-second window (association rate 0.0). The check explicitly describes temporal association, not causation; V82-10 also has no objective events for offline alignment analysis.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0634/episodes/20261207_0634_r01_01_off_line_off_line/trace.jsonl`, retained screenshots at frames 1012 and 1112 (50.6 s and 55.6 s), E-06 association logic in `tools/abti/checks.py`, coaching selection and request routing in `harnesses/hybrid.py`, and the authoritative milestone definitions in `docs/roadmap.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, objective understanding completed at 27.02 s and applicable guidance began at 27.4 s. Routine `minimal_coaching` was routed at 45.0 s after an `entity_discovery` request occupied the inference slot from 27.4 to 44.73 s; coaching completed at 52.37 s. Its guidance modified candidate scores and sometimes changed selected actions. The trace contains 61 evaluator score samples, but no `learning.objective_reward` or `reward.objective_event` records. Retained screenshots show the game’s visible score changing from 2 at 50.6 s to 32 at 55.6 s, within five seconds of coaching completion. This is compatible with progress, but one episode cannot establish that routine coaching is fairly scheduled in general or that coaching caused the score increase.

**Cause assessment**

E-06 only counts beneficial objective reward events with attributed physical executions. In this episode, score progress was measurable in evaluator telemetry and visible in screenshots, but the agent-side reward pipeline emitted no qualifying objective progress event. Separately, routine coaching waited behind diagnostic requests and the single inference slot; it was eventually routed after entity discovery completed. The available trace does not establish a persistent scheduling defect, but does show substantial queue delay in this episode.

**Confidence**

High that E-06’s zero reflects missing qualifying reward-event evidence rather than absence of all measurable progress; medium that routine coaching experienced material queue delay; low on general fairness and causal effectiveness because the evidence is one episode and score change is temporal association only.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F7", "F9"], "justification": "The trace confirms measurable visible score change and eventual routine coaching, while exposing a long diagnostic/inference-slot wait. A single episode does not resolve general scheduling fairness or causal effectiveness. Although V8.2 covers objective reward extraction and V12 covers policy optimization, the evidence does not support assigning this finding to either milestone under the roadmap’s narrow-association rule.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The visible score change follows coaching in time but cannot be attributed to it; other actions and game dynamics may explain it. The retained frames do not provide dense enough evidence to reconstruct progress throughout the episode. Repeated compatible episodes and source-linked agent-side reward events are needed to resolve the investigation. This is a proposed classification only; the persistent register was not changed.

**Proposed change**

Instrument agent-visible objective indicators for games whose score is visible, and emit bounded progress events when a source observation confirms a score delta and its objective association. Keep evaluator-only scores out of gameplay-agent evidence. Report coaching eligibility wait, inference-slot wait, and response latency separately so queue delay can be distinguished from request execution time. Preserve E-06’s temporal-association wording; do not claim causality.

**Regression test**

On retained traces and synthetic fixtures, verify that a visible, source-linked score increase creates one beneficial objective-progress event and associates with applicable guidance inside the configured 20-second window; evaluator-only score changes must create none. For subsequent compatible gameplay evidence, report routine-coaching eligibility-to-route and route-to-response latency, plus score deltas in the 20-second post-guidance window.

**Acceptance criteria**

For a retained or new compatible episode, demonstrate valid agent-visible objective progress events with source observation and attribution, and report the E-06 association count/rate without causal wording. Assess fairness across repeated episodes by publishing routine-coaching eligibility-to-route latency (including p50/p95) and confirming the configured coaching reservation bound is met while inference requests are busy. Do not mark effectiveness or fairness PASS from this single episode.

### V887-04 — Objective and actionable guidance initialization exceed timing targets

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line in this run; prior register: all four games

**Evidence**

E-05 records a 10.03-second objective-request delay, 27.01-second validated-objective delay, and 27.01-second actionable-guidance delay, versus targets of 2, 15, and 20 seconds. E-04 reports first committed objective at 27.21 seconds.

**Source**

ABTI E-04 and E-05; issue register V887-04

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Initialization was delayed in this episode; the evidence does not determine whether inference scheduling, response time, validation, or another stage dominated.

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

### V81-03 — Score regression and gameplay effectiveness remain unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Off Line; prior register also records Asteroid Capitalist and Cavebots regressions

**Evidence**

This one-game 60-second run scored Off Line 0.060179. ABTI reference comparisons are explicitly invalid under the current configuration; the reported aggregate deltas cannot establish a compatible regression. The run does not resolve previously recorded score-regression investigations.

**Source**

ABTI B-04 and references; run score; issue register V81-03

**Roadmap milestone**

Unresolved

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

No supported cause: the current run is configuration-incompatible with both listed references, and the evidence is a single short episode.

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
