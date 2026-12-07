# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (6), INVESTIGATION (3)

**Counts by severity**

critical (3), high (8), medium (2)

**Counts by target version**

Unresolved (10), V8.1 (1), V8.8.7 (1), V8.8.9 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Off Line

**Evidence**

Current E-01 and per-game lifecycle metrics show 79.8% uncertain and 0% active gameplay time, while E-02 records no recovery exhaustion. The run again fails to confirm active play, but does not show exhausted recovery. This is a recurring aspect of the lifecycle uncertainty tracked by V889-02.

**Source**

Current artifact: `data/experiments/V10.2/20261207_0741/episodes/20261207_0741_r01_01_off_line_off_line/screenshots/frame-000000008.jpg` and `frame-000000108.jpg`; episode `trace.jsonl` and supplied lifecycle evidence chain/counters. Relevant implementation: `harnesses/lifecycle.py` post-dispatch activity confirmation and recovery-exhaustion handling; `harnesses/hybrid.py` lifecycle recovery request scheduling. Register and roadmap: `docs/abti-issues.md` V889-02/V81-05 and `docs/roadmap.md` V8.8.9 acceptance.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The retained startup screenshot (frame 8) shows Off Line’s “press space to start” screen. The trace records a dispatched Space input and then repeated title/uncertain lifecycle decisions, with zero confirmed active seconds. A later retained screenshot (frame 108) shows the active playfield and score HUD, while the lifecycle chain still reports uncertainty; this independently supports a post-input lifecycle-confirmation gap. Counters show 0 recovery failures, 0 recovery exhaustions, and 0 recovery-program attempts. Two generated recovery macros were rejected with `recovery_intent_not_applicable`, but the trace does not show recovery exhaustion or establish that arbitration caused the persistent uncertainty. One essential trace event was dropped.

**Cause assessment**

The observed failure is consistent with V889-02: interactive play is visible, but lifecycle confirmation does not promote the state to active. The available evidence does not establish a distinct recovery-arbitration failure. Why confirmation failed in this run remains unresolved; trace records mark the lifecycle source timestamps uncertain, and an essential event was dropped.

**Confidence**

High that this is the same lifecycle-confirmation gap, not demonstrated recovery exhaustion or a distinct arbitration failure. Medium on the precise mechanism preventing confirmation in this run.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "Evidence supports the lifecycle-confirmation gap already tracked by V889-02. It does not substantiate a separate recovery-arbitration failure. V8.8.9 explicitly covers fresh post-input visual confirmation, but this artifact does not establish a target-version change or close the existing progression blocker.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "Unresolved"}

**Remaining uncertainties**

Investigation is incomplete on the precise runtime reason confirmation did not occur: source timestamps are uncertain and one essential trace event was dropped. The current evidence is sufficient to associate the failure with V889-02, but insufficient to attribute the missed confirmation to a specific internal branch or to prove an independent arbitration defect.

**Proposed change**

Treat this occurrence as the existing V889-02 lifecycle-confirmation gap. For diagnosis, preserve and correlate certain post-dispatch frame identity/timestamps and the activity-confirmation result through lifecycle arbitration, then ensure two changing agent-visible frames after dispatched input can confirm active play unless stronger current title/terminal evidence applies. Do not infer recovery exhaustion from the rejected recovery macros; retain their rejection reason separately.

**Regression test**

No tests or gameplay were run, as requested. The relevant implementation already specifies post-input activity confirmation; this artifact does not show successful confirmation. Existing V889-02 remains pending live validation.

**Acceptance criteria**

On a retained Off Line trace with visible interactive play after a dispatched start input, lifecycle state reaches active from fresh agent-visible evidence and active gameplay time is positive; the trace identifies the confirming frames and their source timestamps. Recovery exhaustion remains zero unless bounded recovery actually exhausts. Under genuinely uncertain evidence, ordinary CPU decisions remain available. Validate this through a successful benchmark run; do not use evaluator-only score changes as agent-visible lifecycle evidence.

### V889-01 — Stagnation-driven CPU trial endings and repeated execution cancellation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

Off Line

**Evidence**

In the historical evidence underlying this register issue, 5,984 trial endings were stagnation-driven and 5,955/5,971 executions were cancelled. The supplied run reports 0% cancellation among 34 terminal executions, 34 completed programs, and no action execution errors. That does not reproduce the prior cancellation failure in this game, but a single episode does not resolve the cross-game issue.

**Source**

harnesses/cpu/adaptive_explorer.py trial interruption/arbitration and trial termination paths; docs/roadmap.md V8.8.9 scope and acceptance; docs/abti-issues.md V889-01 corrective evidence; V9 traces for all four standard games; V10.2 Off Line trace and supplied episode metrics.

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

The implementation defers stagnation interruption to the arbitration path and grants directional set_keys trials a 0.8-second evidence window; unchanged input ownership is retained across trial boundaries. In the four-game V9 standard-set traces, 41 trials ended for sustained_stagnation (12 Blarglike, 12 Off Line, 8 Cavebots, 9 Asteroid Capitalist). The sampled dispatched trials had confirmed dispatch and lasted about 0.81–0.84 seconds. In the later V10.2 Off Line trace, 10 trials ended for sustained_stagnation, with sampled durations about 0.81 seconds; the supplied episode metrics report 0 cancelled actions and 210 completed actions. That trace also records a dropped essential event. V9 traces contain no action.execution_feedback events, so they do not independently establish whether a still-running physical action was canceled.

**Cause assessment**

The historical premature trial-ending path was corrected in code: stagnation now reaches arbitration, where the minimum directional-input evidence horizon applies. The available four-game trace data supports that the corrected trial horizon is active, but missing execution feedback prevents confirming the core no-cancellation outcome across all four games.

**Confidence**

High that the intended correction is present in the inspected implementation; medium that the four-game runs observed the 0.8-second horizon; low for the cross-game no-cancellation conclusion because V9 lacks execution feedback and V10.2 covers only Off Line with one dropped essential trace event.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The four-game no-cancellation outcome is not established: the only standard-set traces lack execution feedback, and the later feedback-bearing run covers only Off Line. V8.8.9 is the authoritative roadmap milestone for this corrective behavior and its four-game gameplay acceptance.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied and retained evidence does not show whether the V9 sustained-stagnation trial endings canceled active physical actions. V10.2's zero-cancellation result is limited to one Off Line episode, and one essential event was dropped. No screenshots were needed to distinguish the trace-accounting gap.

**Proposed change**

The recorded code correction is to defer stagnation-driven termination to unified arbitration, retain directional set_keys ownership for at least 0.8 seconds of evidence, and avoid releasing unchanged held input at a decision boundary. Further correction cannot be specified from these artifacts alone; first obtain complete per-action terminal feedback correlated to trial endings.

**Regression test**

Read-only inspection only; no files changed and no gameplay run. The V9 standard-set traces were checked for sustained-stagnation trial endings and their dispatch confirmation/duration. The V10.2 Off Line trace was checked for trial endings and execution feedback. Cross-game cancellation status could not be reconstructed from V9 because execution feedback events are absent.

**Acceptance criteria**

On the fixed standard four-game benchmark, preserve per-action execution feedback and trial correlation in every episode. For each stagnation-driven trial ending, show that ongoing directional input was not canceled or released before the 0.8-second evidence window, except when a separately recorded higher-priority interruption applies. Report cancellation counts and reasons per game; accept only with zero stagnation-driven premature cancellations across all four games and complete, undropped relevant trace evidence.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Off Line

**Evidence**

In the supplied V10.2-profile run, lifecycle was uncertain for 47.4 of 59.4 seconds (79.8%). The per-game lifecycle report shows title 20.2%, uncertain 79.8%, and zero active gameplay seconds. This repeats the register’s previously observed lifecycle uncertainty issue; the run does not establish the cause.

**Source**

ABTI E-01; per_game.off_line.lifecycle_state_percent; docs/abti-issues.md entry V889-02

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V10

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved from supplied evidence. Lifecycle uncertainty persists despite repeated input and spatial updates; the evidence does not identify which lifecycle signal or transition failed.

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

### V886-01 — Objective regression masked by visual novelty or controllability

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

Off Line

**Evidence**

The completed episode scored 0.0717 normalized. The only supplied reference comparisons are explicitly classified incompatible, so neither score delta establishes regression or improvement. Objective reward extraction checks V82-01–V82-10 lack events or measurements, leaving objective-aligned learning unverified as previously recorded.

**Source**

Run aggregate and per-game score; ABTI B-04, V82-01–V82-10; docs/abti-issues.md entry V886-01

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Objective reward evidence is absent, and the supplied score references are incompatible with this configuration.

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

### V886-02 — Candidate scoring and rejection eligibility remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

Off Line

**Evidence**

The run recorded zero action rejections. F9-04 is not applicable because there were no qualifying failure opportunities, and E-03 reports zero rejection cues. Thus this run does not validate the previously observed candidate-scoring/rejection-eligibility correction or establish a new failure.

**Source**

ABTI per_game.off_line.action_rejections; F9-04; E-03; docs/abti-issues.md entry V886-02

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection cue or action-rejection opportunity occurred in the supplied episode, so runtime behavior cannot be assessed.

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

### V886-03 — Visual difference does not establish action-effect relationships

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Off Line

**Evidence**

The run reports two confirmed player-identity observations amid 297 spatial updates and 245 physical input events, while the objective reward checks show no measurements or attributed rewards. Spatial checks establish public-observation provenance and input-grounded identity evidence, but explicitly do not establish visual accuracy or causal action effects. This leaves the register’s action/entity-effect validation issue unresolved.

**Source**

ABTI S-01, S-02, V82-02–V82-10; docs/abti-issues.md entry V886-03

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Supplied evidence does not establish reliable causal relationships between dispatched actions and observed entity or objective changes.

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

### V887-01 — Objective indicator discovery does not reach healthy measurement and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line

**Evidence**

V82-01 reports zero discovery events; V82-02–V82-10 have no measurement, reward, attribution, learning, or alignment samples. E-06 likewise finds no attributed objective progress. This is consistent with the unresolved indicator and reward-learning validation recorded in the issue register, but the present run does not identify a new cause.

**Source**

Read-only review of data/experiments/V10.2/20261207_0741/episodes/20261207_0741_r01_01_off_line_off_line/trace.jsonl, trace_metrics.json, screenshot frame-000000208.jpg, harnesses/hybrid.py (objective response adaptation, discovery scheduling and registration), harnesses/rewards.py (measurement/reward engine), and docs/roadmap.md (V8.2 and V12).

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2, V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The screenshot at observation gga-1:off_line:208 visibly contains a numeric score (14) and objective-relevant playfield elements. The objective_understanding response described these as narrative progress_indicators, but capability.response_adapted recorded indicator_definitions_proposed=0. The trace shows no indicator_discovery request, registration, measurements, reward events, or learning updates. The response committed at 28.63s; only lifecycle_recovery, entity_discovery, and minimal_coaching were subsequently routed. One essential trace event was dropped, so event absence alone is not conclusive.

**Cause assessment**

The earliest confirmed block is indicator-definition production and handoff: objective understanding recognized visible progress cues as text claims but supplied no machine-readable extraction definitions. The standalone indicator_discovery stage was never routed during the 60-second episode, leaving the reward engine with no registered indicators. Measurement, reward attribution, and reward-driven learning therefore had no inputs; this run does not establish a defect in those downstream stages. Repeated lifecycle uncertainty and competing diagnostic requests consumed the limited strategic request opportunities, but the trace does not prove which scheduler condition specifically prevented indicator discovery.

**Confidence**

High that no indicator definition reached registration and this blocked the downstream reward pipeline; medium on why the dedicated discovery request was not routed, because the trace lacks a route-level skip reason and records one dropped essential event.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap directly assigns objective-aligned indicator extraction, attribution, and learning to V8.2; V12 depends on validated V8.2–V11 reward and learning capabilities. This run confirms the V8.2 pipeline received no registered indicator definitions. No specific corrective target version is supported by the roadmap evidence.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace cannot identify the exact scheduler gate that prevented indicator_discovery routing, and one essential event was dropped. The proposed correction and acceptance criteria are recommendations only; the persistent issue register was not changed.

**Proposed change**

Ensure that committing an objective model reliably schedules a dedicated indicator_discovery request when no valid definitions are registered, with fair bounded priority over routine coaching and non-urgent discovery. Preserve the objective response’s text claims as context, but require a current-observation-backed definition with objective ID, visible region, extraction method and reward semantics before registration. Emit a route or skip reason so scheduler starvation can be distinguished from an empty or rejected model response.

**Regression test**

Read-only investigation only; no code or gameplay tests were run. The trace confirms the response adaptation reported zero proposed definitions and that no dedicated discovery request was routed in this episode. The precise scheduler suppression condition remains unconfirmed.

**Acceptance criteria**

In a controlled Off Line validation, route indicator discovery after objective commitment when the registered-indicator count is zero; record the request outcome and route/skip reason. For the visible score indicator, require a valid definition grounded in the current screenshot, at least two finite source-linked measurements, and an ordered reward event. Require attribution only to eligible physical dispatches and exactly one learning update for an eligible attributed reward. Confirm zero evaluator-only score fields enter agent-side events. Report uncovered stages explicitly if any gate is missed.

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line

**Evidence**

The first recorded objective was committed at 28.63 seconds. E-05 reports request delay 10.05 s, validated-objective delay 28.43 s, and actionable-guidance delay 28.43 s, against targets of 2/15/20 s. This reproduces the register’s prior slow-initialization finding.

**Source**

ABTI E-04 and E-05; docs/abti-issues.md entry V887-04

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Slow strategic initialization is confirmed, but the supplied evidence does not isolate whether request scheduling, inference, validation, or another stage is responsible.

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

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line

**Evidence**

V82-01 reports no indicator discoveries, and V82-02–V82-10 report no indicator measurement or reward-pipeline events. The run therefore neither demonstrates indicator measurement nor contradicts the register’s unresolved end-to-end reward-attribution issue.

**Source**

ABTI V82-01–V82-10; docs/abti-issues.md entry V889-03

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No indicators were discovered in this episode, so measurement, attribution, and learning stages were not exercised.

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

### V889-04 — Trace persistence dropped an essential event

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

T-03 reports one dropped event, including one dropped essential event, among 3,902 events; no write errors occurred and finalization/flush completed. This is an observed trace-integrity failure, although the evidence does not identify which essential event was lost.

**Source**

ABTI T-03 trace metrics for episode 20261207_0741_r01_01_off_line_off_line

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace writer dropped one essential event despite no saturation or write errors; the supplied evidence does not identify the event or the reason for its loss.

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

### V887-03 — Strategic guidance has no observed attributable progress

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Off Line

**Evidence**

E-06 recorded 58 applicable guidance events and zero guidance-followed-by-attributed-progress associations (0%). The check explicitly cautions that this is temporal association, not causality. Earlier register evidence also left guidance effectiveness unverified.

**Source**

ABTI E-06; docs/abti-issues.md entry V887-03

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2, V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run provides no attributable objective-progress evidence after guidance; it does not show whether guidance was ineffective, progress extraction failed, or the observation window was insufficient.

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

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Off Line

**Evidence**

The supplied trace reports five model calls, four completed inference requests, no inference failures, and zero strategic-intervention progress associations. It does not provide request-category counts or evidence of routine-coaching starvation, so it neither reproduces nor resolves this previously observed concern.

**Source**

ABTI run metrics, R-06, E-06; docs/abti-issues.md entry V887-02

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established in this run; request-category allocation and routine-coaching opportunity counts are absent.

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

### NEW-01 — Configured macro compilation failures and rejection records are poorly reconciled

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7, F8

**Affected games**

Off Line

**Evidence**

Two macros were generated and validated; macro validation and typed compilation each succeeded twice, but both non-typed compilation attempts failed, both macros were rejected, and none was accepted. Rejection reasons include invalid scene/episode, failed applicability, and expiry; F6-04 reports zero rejection records inspected despite these metrics.

**Source**

ABTI T-03 agent_metrics macro lifecycle and F6-04

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10, V11

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence reports inconsistent compilation/validation counters and insufficiently reconciled rejection records; the cause cannot be established from this run.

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
