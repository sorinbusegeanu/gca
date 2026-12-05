# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (3), INVESTIGATION (3)

**Counts by severity**

critical (1), high (3), low (1), medium (3)

**Counts by target version**

Unresolved (3), V8.2 (1), V8.8.9 (4)

## Current-version corrections

### V81-05 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Blarglike; also lifecycle uncertainty in Asteroid Capitalist, Cavebots, and Off Line

**Evidence**

Current run: Blarglike was uncertain for 298.200/299.601 seconds (99.5%) with zero active gameplay time. Cavebots was uncertain for 22.5% and active for 72.76%; Asteroid Capitalist was active for 91.99%. Off Line spent 45.93% in recovery_exhausted and only 9.35% active. E-01 and E-02 warn. Earlier register evidence records missing positive lifecycle confirmation and exhausted recovery.

**Source**

Read-only inspection of `data/experiments/V8.8.9/20261205_1452/episodes/20261205_1452_r01_blarglike/trace.jsonl`, Blarglike retained screenshots `frame_00000004.jpg` and `frame_00005669.jpg`, `harnesses/lifecycle.py` (OCR freshness, startup fallback, active-HUD and activity-confirmation gates), and `docs/roadmap.md` (V8.1 and V8.8.9 status). No gameplay was run and no files were modified.

**Roadmap milestone**

V8.1 lifecycle confirmation and recovery; current validation remains open under V8.8.9.

**Candidate future roadmap associations**

V9 spatial understanding and world modelling (candidate association; no established dependency)

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Blarglike’s retained startup frame 4 visibly says “Loading.” The first lifecycle decision nevertheless labels it title via “unchanged startup frame while lifecycle transition remains unconfirmed” and sends `r`. OCR later recognizes that same frame as loading, but records it as stale and does not apply it to the current state. Only 7 of 1,499 decisions are title; the other 1,492 are uncertain, with no active time, no recognized signatures, one start attempt, and no recovery exhaustion. At the end, retained frame 5669 visibly shows gameplay HUD fields Battery, Floor, and Score, while the final lifecycle decision remains uncertain with “no positive gameplay or lifecycle evidence.” Off Line separately records 98 recovery starts, 28 failures/exhaustions, 137.605 seconds exhausted, and 97 CPU opportunities suppressed by lifecycle ownership.

**Cause assessment**

The Blarglike startup fallback treats an unchanged initial image as a title even though the image is a loading screen. When the loading OCR arrives, its source frame predates the dispatched `r`, so freshness rules correctly prevent it from confirming the newer state. After that, active confirmation requires fresh HUD OCR or post-input visual activity above the idle baseline; the available trace does not show which of those gates failed. Thus the specific reason active HUD evidence failed to reach the lifecycle decision remains unconfirmed. Off Line’s evidence establishes repeated recovery exhaustion and substantial lifecycle suppression, but not the precise loop trigger.

**Confidence**

Medium for the startup misclassification and stale-OCR sequence; low for the specific cause of continued Blarglike uncertainty and Off Line retry churn because matching OCR/feature decision inputs are unavailable in the trace.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The evidence concerns implemented lifecycle confirmation and recovery behavior, whose authoritative roadmap scope is V8.1; V8.8.9 adds corrective lifecycle work but benchmark validation remains pending. There is no evidence establishing a dependency on V9 world modelling, so that candidate association is unsupported.", "roadmap_milestone": "V8.1 lifecycle confirmation and recovery", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

Incomplete: the trace does not retain the lifecycle manager’s active-HUD OCR text or the per-frame feature values and provenance needed to determine whether Blarglike’s active confirmation failed at OCR scheduling/freshness, scene identity, or the activity-baseline test. Off Line’s repeated exhaustion is confirmed, but the changing evidence or retry event responsible for its churn is not. The classification is a proposal only and does not update the persistent issue register.

**Proposed change**

Prioritize fresh loading evidence over the unchanged-startup title fallback, and defer a start/restart input until a current frame supports a startable state. Preserve exact observation/frame/capture provenance for active-HUD OCR; when a fresh, post-dispatch frame contains numeric gameplay HUD evidence such as Battery/Floor/Score and no terminal or overlay cue, record the evidence and transition to active. For unresolved/recovery states, bound retries per unchanged evidence key, release lifecycle ownership after the bound, and permit ordinary CPU decisions while uncertain; reopen recovery only on materially changed fresh evidence. The current trace cannot establish whether OCR scheduling/provenance or the activity-baseline gate blocked Blarglike confirmation, so identify that gate from saved decision inputs before selecting a narrower code change.

**Regression test**

Read-only artifact inspection only; no tests or gameplay were run, as requested. The retained Blarglike screenshots were visually inspected and compared with the recorded lifecycle decisions. Full confirmation requires a later authorized validation run.

**Acceptance criteria**

On a successful standard validation run, Blarglike must receive an `active` transition from fresh agent-visible evidence within 5 seconds of startable gameplay, with the confirming observation/frame ID and certain post-dispatch capture time recorded; lifecycle uncertainty must remain below the existing E-01 50% limit. Off Line must remain below the existing E-02 25% recovery-exhausted limit, lifecycle suppression must not prevent ordinary CPU decisions during uncertainty, and each unchanged-evidence recovery episode must terminate at the configured retry bound. Confirm these outcomes from trace intervals and retained screenshots; do not use evaluator-only scores as gameplay evidence.

### V889-05 — Tactical recommendations lack attributable outcome evidence and have high processing latency

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

T-04 fails: 876 successful requests from 1,904 submitted; recommendation age/capture-to-arbitration p95 is 0.839 seconds, above the configured 2-second TTL in only some cases but with a reported tactical-age failure. T-05 reports 12 dispatches and zero outcomes among 82 recommendations. E-06 finds zero guidance-followed-by-attributed-progress among 2,984 applicable guidance events. Earlier V889-05 records no attributed tactical outcomes.

**Source**

`data/experiments/V8.8.9/20261205_1452/episodes/*/trace.jsonl` (`tactical.request`, `tactical.response`, `tactical.recommendation`, `tactical.recommendation_selection`, `tactical.action_dispatch`); `tools/abti/checks.py` T-04/T-05 logic; `harnesses/tactical.py` request validation and `take_valid`; `harnesses/hybrid.py` `_record_tactical_reward`; `gca/gga_benchmark.py` `_record_tactical_physical_dispatch`; `docs/roadmap.md` V8.8.9 scope and ABTI association guidance.

**Roadmap milestone**

V8.8.9 tactical outcome exploration and live effectiveness validation.

**Candidate future roadmap associations**

V11 performance and policy optimization (candidate association; no established dependency)

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run `20261205_1452`, 1,904 tactical requests were submitted: 876 completed validly and 1,028 failed response validation (mainly “tactical response must be a JSON object,” with some invalid visual findings). Requests are often superseded while a prior call runs. T-04 flags capture-to-arbitration p95 of 0.839 s against its 0.2 s freshness threshold; this is below the configured 2 s TTL, so the failure is budget freshness, not TTL expiry. Of 82 recommendations, 20 were selected, 13 changed the CPU choice, and 12 were physically dispatched; all 12 dispatches were in Off Line, with 10 marked unchanged and 2 changed. There are zero `tactical.outcome` events. The 12 dispatch records carry request and execution IDs, while V82-05 reports zero attributed rewards. The inspected screenshots show initial loading/title states and do not establish outcomes for the dispatched actions.

**Cause assessment**

The chain loses most requests at tactical response validation, then incurs arbitration delay above the freshness budget. Further loss occurs between valid inference and actionable recommendation, and between selection and physical dispatch. Outcome loss is downstream of dispatch: `_record_tactical_reward` requires a `RewardEvent` whose `attributed_execution_ids` match a recorded tactical dispatch, but the run provides no such attributed reward events. This establishes missing outcome evidence, not that the dispatched actions had no beneficial effect. The trace does not fully isolate why the reward producer failed to attribute executions.

**Confidence**

High for the request/selection/dispatch counts, the 0.2 s freshness threshold, and missing reward attribution; medium for the precise upstream cause of missing `RewardEvent` attribution. Whether dispatched recommendations produced beneficial progress remains unconfirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F5", "F7", "F8", "F9"], "justification": "V8.8.9 explicitly includes tactical outcome exploration and live effectiveness validation; this run shows poor valid-request yield, freshness-budget failure, limited dispatch, and no attributed outcomes. The evidence supports the current milestone association and progression blocker, while not establishing that dispatched actions were ineffective.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The run cannot confirm whether the 12 dispatched recommendations produced beneficial progress because there are no reward events attributed to their execution IDs. It also does not identify the precise defect upstream of the missing RewardEvent attribution. The screenshots retained for this investigation show initial states rather than the recommendation dispatch intervals.

**Proposed change**

Keep request, recommendation, selection, dispatch, execution, and reward IDs linked end to end. Diagnose and correct the structured response/schema mismatch so failed outputs become valid recommendations or explicit abstentions; avoid letting superseded calls dominate the limited latest-frame queue. Reduce inference plus arbitration age enough to meet the 0.2 s freshness budget or revise that budget only through owner-reviewed roadmap/configuration work. Ensure eligible agent-visible reward/progress events retain the exact dispatched execution ID so tactical outcomes can be emitted. Preserve evaluator-only scores as offline validation, not agent-visible reward evidence.

**Regression test**

In an authorized follow-up benchmark, reconcile every submitted request to a terminal state; report validation-failure and supersession rates separately. Require capture-to-arbitration p95 below 0.2 s, and reconcile selected recommendations to physical dispatch and execution IDs. For every eligible attributed reward, require a matching `tactical.outcome`; separately report dispatches with no eligible attributed reward. Compare progress after changed tactical selections with the existing CPU-choice baseline without claiming causality from temporal association alone.

**Acceptance criteria**

On a four-game run, all 1,904-or-equivalent submissions have explicit terminal states; valid-response yield is reported and exceeds the current 46% baseline; capture-to-arbitration p95 is below 0.2 s; all selected and dispatched recommendation counts reconcile by ID; every eligible execution-attributed reward produces exactly one outcome record; and beneficial progress is measured for changed tactical decisions with an explicit denominator. If no eligible reward occurs, report that as insufficient evidence rather than a negative outcome.

### V889-04 — Proposal and request lifecycle records lack terminal reconciliation

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Asteroid Capitalist and Blarglike are evidenced; aggregate report covers the run

**Evidence**

R-07 warns that requests or proposals lack matching responses or terminal states: 101 requests and 101 responses, 85 proposals, and 41 unmatched/missing-terminal records. The samples occur near episode duration expiry. T-03 confirms trace persistence was clean, with no dropped events or write errors. F7-07 separately reports one dispatch reconciliation violation in Blarglike.

**Source**

Run 20261205_1452: R-07, F7-07, T-03; issue register V889-04.

**Roadmap milestone**

V8.8.9 full-trace action and lifecycle accounting corrections; runtime validation remains open.

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The traces retain events, but the supplied evidence does not establish whether missing terminal states reflect episode-end cancellation, genuine lifecycle gaps, or reconciliation logic.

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

### V887-04 — Strategic objective and actionable guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line; initialization timing also elevated in Asteroid Capitalist, Blarglike, and Cavebots

**Evidence**

First committed objective arrives at 21.65 seconds for Asteroid Capitalist, 30.88 for Blarglike, 19.26 for Cavebots, and 68.86 for Off Line. Validated objective delays are 20.80, 30.20, 17.40, and 68.20 seconds respectively; actionable guidance has the same delays. E-04 and E-05 warn against the 60-second objective and 20-second guidance targets. Provisional objectives preceded first decisions in all episodes.

**Source**

Read-only review of `data/experiments/V8.8.9/20261205_1452/episodes/20261205_1452_r01_{off_line,asteroid_capitalist,blarglike,cavebots}/trace.jsonl`, the retained Off Line startup screenshot, `harnesses/hybrid.py`, `harnesses/runtime.py`, and the V8.8.7/V8.8.9 sections of `docs/roadmap.md`. No gameplay or file changes.

**Roadmap milestone**

V8.8.7 strategic objective initialization and guidance management; correction target remains unresolved.

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In Off Line, the provisional objective was available before the first decision at 0.20 s, but objective_understanding was not routed until 29.01 s. Its response arrived at 68.20 s, about 39.19 s after routing; initialization committed at 68.86 s, about 0.66 s later. The gap therefore consists mainly of late request routing and then slow strategic inference, rather than slow validation or guidance commit. In Asteroid Capitalist and Cavebots, the request was routed at about 0.20 s and completed after 20.80 s and 17.40 s respectively. Blarglike routed at 10.01 s and completed after 30.20 s. In all four episodes, validated objective and actionable guidance were committed together. The retained Off Line startup screenshot and trace show the agent began with the public-instruction provisional objective and gameplay actions while the strategic request was pending. Trace-derived timing is consistent with E-05.

**Cause assessment**

Off Line has two distinct contributors: objective-understanding request routing was delayed by about 29 seconds, and the request then spent about 39 seconds in strategic inference. The request was routed with reason `confirmed_lifecycle_intervention_or_verification`, indicating it entered through the lifecycle capability route. Other lifecycle recovery requests appear in this episode, but the available evidence does not establish whether they blocked the objective request in a queue or otherwise caused the routing delay. Once the objective response arrived, validation and commit took less than a second. The strategic inference delay is confirmed; its internal cause is not isolated by the available trace.

**Confidence**

High that late routing and strategic inference dominate the Off Line delay; low on the mechanism causing late routing or the internal source of inference latency.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F5"], "justification": "Evidence confirms an initialization defect within the V8.8.7 strategic objective and guidance scope, but does not support assigning a corrective version. This is a proposed classification only; the persistent register was not changed.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace identifies late lifecycle-route request timing and long strategic inference, but does not expose enough scheduler/provider internals to prove why routing waited 29 seconds or why Off Line inference took about 39 seconds. The retained screenshot is startup evidence; no later screenshots were needed to establish the request/response timing. The proposal does not update the persistent issue register.

**Proposed change**

Prioritize objective_understanding routing from episode initialization, ahead of routine lifecycle recovery/diagnostic requests when public instructions already provide a usable provisional objective; retain lifecycle work as concurrent or lower-priority where safe. Instrument scheduler enqueue, dequeue, queue wait, provider submission, inference completion, validation, and commit as separate timings. Investigate the approximately 39-second strategic inference interval in Off Line separately; do not attribute it to parsing or commit without evidence.

**Regression test**

In a read-only follow-up analysis of a newly authorized benchmark trace, verify request routing within 2 s, validated objective within 15 s, and actionable guidance within 20 s from the first informative observation for every episode. Record per-request queue wait, inference, validation, and commit durations; specifically establish whether lifecycle requests delay objective routing and whether provider execution accounts for Off Line's inference interval.

**Acceptance criteria**

For each evaluated episode, the objective-understanding request is routed within 2 s, the validated objective is committed within 15 s, and actionable guidance is committed within 20 s of the first informative observation. Trace stages account for the full elapsed time with no unmeasured gap; Off Line's request wait and inference intervals are separately reported.

### V889-03 — Objective indicator measurements do not yield attributed rewards or learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

V82 checks report 1,732 measurements and 1,732 reward events with valid integrity and semantics, but zero attributed rewards and zero learning updates; attribution and learning checks have insufficient evidence. No offline reward/progress pairs were available. Earlier V883-01, V886-01, V887-01, and V889-03 records describe the same unresolved objective measurement, attribution, and learning path.

**Source**

Read-only inspection of the supplied V8.8.9 run evidence, Cavebots trace reward and dispatch records, `harnesses/rewards.py` attribution logic, `harnesses/hybrid.py` learning gate, `harnesses/cpu/adaptive_explorer.py` learner guards, and V8.2 in `docs/roadmap.md`. No files modified; no gameplay run.

**Roadmap milestone**

V8.2 objective-aligned reward extraction; gameplay acceptance remains unresolved.

**Candidate future roadmap associations**

V9 spatial understanding and world modelling (candidate association; no established dependency)

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The trace confirms that the reward-to-learning gate requires an event to have attributed execution IDs and `learning_eligible=true` before `apply_objective_reward` is called. The learner independently rejects events without a candidate, context, trial IDs, or physical dispatch IDs. In the inspected Cavebots interval, reward events are classified `uncertain`, have reward 0, no attributed execution or dispatch IDs, no candidate or context, and `learning_eligible=false`. Thus the learning function is never reached for those events. The supplied checks also report zero attributed rewards, zero learning updates, and no offline reward/progress pairs. I did not establish from representative events across all four games which upstream attribution condition fails for every measured reward.

**Cause assessment**

The confirmed break is at reward-event attribution and eligibility: objective changes are recorded, but the inspected events lack the execution, candidate, context, and physical-dispatch provenance required by the learning gate. The implementation also deliberately declines attribution when indicator semantics do not match candidate/action identity, when multiple trials overlap, or when transition timing is uncertain. The available evidence does not isolate which of those conditions dominates the 1,732 events.

**Confidence**

High that learning is gated off when required provenance/eligibility is absent; medium on this being the shared cause across all games. Directional alignment with evaluator progress remains unconfirmed because there are zero offline pairs.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "V8.2 explicitly covers objective reward extraction, physical attribution, CPU learning influence, and offline alignment. Evidence confirms that the attribution/eligibility gate prevents the inspected events from reaching learning, but does not establish a common failing condition for all events or all games. The candidate V9 association has no supported dependency here.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The trace sample inspected does not resolve all reward events across all four games. The current artifacts provide no offline pairs, so whether the signal aligns directionally with evaluator progress cannot be determined. This investigation proposes a classification update only; the persistent issue register was not changed.

**Proposed change**

Preserve per-event skip diagnostics identifying the exact failed gate: extraction validity/value and reason, indicator applicability and expected action semantics, transition timing certainty, eligible dispatches and matched trial IDs, candidate/context identity, and the learner rejection reason. Ensure eligible physical dispatch provenance survives through reward attribution into the learner. Keep evaluator-only scores out of runtime inputs; use them only for offline directional alignment.

**Regression test**

Using saved traces and deterministic fixtures, cover a valid indicator change with exactly one matching physical trial, plus passive progress, ambiguous overlapping trials, uncertain timestamps, missing candidate/context, missing dispatch, duplicate event, and invalid extraction. Assert each event either produces exactly one eligible learner update or a specific recorded skip reason. Then, in offline analysis, pair agent-visible reward direction with subsequent evaluator score changes and report the pair count and directional agreement.

**Acceptance criteria**

On deterministic fixtures, a qualifying attributed reward produces exactly one update with matching reward-event, trial, candidate, context, and physical-dispatch IDs; every nonqualifying event records its failed gate. For offline alignment, collect at least 3 eligible reward/progress pairs and reach directional agreement of at least 0.5. Do not claim gameplay acceptance until these criteria are measured on an authorized run.

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-03 — Strategic guidance has no attributable progress evidence

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Affected games**

All four games

**Evidence**

E-06 reports 2,984 applicable guidance events and zero followed by attributed beneficial objective reward within the 20-second window. It explicitly characterizes associations as temporal and makes no causal claim. V82-05 through V82-10 also lack attributed reward or offline reward/progress pairs. Earlier V887-03 records guidance effectiveness as unverified.

**Source**

Run 20261205_1452: E-06 and V82-05–V82-10; issue register V887-03.

**Roadmap milestone**

V8.8.7 strategic guidance management; effectiveness validation remains open.

**Candidate future roadmap associations**

V11 performance and policy optimization (candidate association; no established dependency)

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributable objective reward evidence is available to assess guidance effectiveness; the evidence does not establish that guidance itself is ineffective.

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

### V883-04 — Decision-boundary miss cause requires phase attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

R-04 warns of one missed decision boundary in Cavebots, overlapping the CPU phase. Earlier V883-04 and V81-02 record missed boundaries and require timing attribution; the present run has one phase-attributed miss but does not establish its detailed cause or a recurring rate.

**Source**

Run 20261205_1452: R-04; issue register V883-04 and V81-02.

**Roadmap milestone**

V8.8.9 runtime validation; exact corrective version is unsupported by the evidence.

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

The current evidence associates the miss with CPU work but does not identify the dominant operation or establish whether it is the same cause as earlier misses.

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

### V889-01 — Stagnation-driven action cancellation remains a historical concern, not reproduced at prior severity

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F7, F9

**Affected games**

Historically all four games; current cancellations are evidenced in Blarglike, Cavebots, and Off Line

**Evidence**

The current run records 16 cancelled executions among 2,128 terminal executions (0.75%); R-13 passes its excessive-cancellation check, and action starvation passes. This does not reproduce the historical near-total cancellation recorded under V889-01, though the issue's live correction still lacks a matched comparison.

**Source**

Run 20261205_1452: R-13, R-09, per-game action accounting; issue register V889-01 and roadmap V8.8.9 status.

**Roadmap milestone**

V8.8.9 restore gameplay execution; live correction validation.

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The prior stagnation-driven cancellation pattern is not present at its historical severity in this run; the evidence does not establish whether the correction caused the change.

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
