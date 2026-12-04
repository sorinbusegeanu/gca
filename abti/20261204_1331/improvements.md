# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (7), INVESTIGATION (5)

**Counts by severity**

high (10), medium (5)

**Counts by target version**

Unresolved (1), V8.1 (3), V8.2 (2), V8.8.3 (1), V8.8.6 (2), V8.8.7 (3), V8.8.8 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### TACTIC-01 — Tactical model warmup failed, disabling operational tactical inference

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

The tactical server warmup failed with `ValueError: tactical structured warmup must safely abstain`; the run identifies the endpoint as preexisting while enabled capabilities label it managed-local. Only 1,009 of 2,031 submitted tactical requests succeeded, and recommendations changed zero CPU decisions, with five dispatches and no outcomes.

**Source**

Run artifacts: `data/experiments/V8.8.8-C/20261204_1331/config.json`, `results.json`, episode traces (early tactical request/response intervals), and staged T-04/T-05 evidence. Implementation: `harnesses/tactical.py` `TacticalServerManager.ensure_ready` and `TacticalWorker.warmup`/`parse_tactical_response`; regression fixture `tests/test_tactical.py::test_structured_warmup_accepts_valid_discarded_proposal_without_executing_it`. Roadmap: `docs/roadmap.md` V8.8.8.

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.8

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Run 20261204_1331 records `response_mode: structured`, warmup status `failed`, error `ValueError: tactical structured warmup must safely abstain`, `server_ownership: preexisting_endpoint`, and empty `server_command`. In [harnesses/tactical.py](/home/zodrak/gca/harnesses/tactical.py:592), structured warmup asks for “No useful action is needed,” parses the response, and reports its kind; it does not itself require `abstain`. The existing warmup unit test explicitly accepts a valid `move` response. The run’s T-04 data records 1,009 successful responses out of 2,031 submitted. T-05 records zero changed CPU decisions and zero outcomes. The staged evidence does not establish how many decisions were eligible for arbitration or link a dispatched tactical action to an attributable outcome.

**Cause assessment**

The warmup failure is consistent with a mismatch between the structured warmup contract and its validation: the caller evidently expects a safe abstention, while the worker accepts any syntactically valid structured proposal, and the prompt only suggests abstaining. However, the exact `must safely abstain` raising site and raw warmup response are not present in the inspected source or run artifacts, so that mechanism is not fully confirmed. Separately, the `preexisting_endpoint` ownership is consistent with the recorded empty spawn command; the `managed-local` capability flag describes configuration and does not prove this run launched the server. Neither ownership metadata nor warmup failure alone explains the successful-request fraction or zero decision changes.

**Confidence**

Medium for a warmup prompt/validation contract mismatch; low for the exact raising path and for explaining request success rate or arbitration outcomes.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F5", "F7", "F8", "F9"], "justification": "The evidenced warmup failure and absence of demonstrated tactical decision influence concern the V8.8.8 structured tactical proposal/arbitration experiment and its stated operational acceptance. The roadmap supports V8.8.8; no separate V8.8.7 association is established. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.8.8", "severity": "high", "target_version": "V8.8.8"}

**Remaining uncertainties**

The run’s tactical server log is referenced by an absolute path but was not present at the recorded artifact location; the config records an empty command and `preexisting_endpoint`. The raw structured warmup response and the code that raised the exact safe-abstention error are unavailable in inspected materials. Current T-05 totals do not show the number of eligible CPU decisions or outcome attribution per dispatch. Therefore the question’s post-start arbitration and outcome portion remains unconfirmed.

**Proposed change**

Make the structured warmup contract explicit and deterministic: request a structured `abstain` with an allowed reason, and have the warmup validator reject every non-abstain result while discarding it before arbitration. Preserve the actual warmup response and precise validation stage/error in run metadata. Record endpoint ownership from the server manager’s observed result separately from configured capability flags. Then evaluate arbitration with an instrumented run that counts eligible CPU decisions and correlates each changed selection through dispatch to its outcome.

**Regression test**

Add unit cases proving that a valid structured abstention passes, each valid non-abstain proposal fails warmup, malformed responses fail with the correct stage, and no warmup response enters the recommendation pool or executor. For operational validation, run the matched tactical-enabled and disabled comparison and report eligible CPU decisions, changed selections, dispatches, and attributed outcomes as separate counts.

**Acceptance criteria**

Warmup succeeds only on a parsed structured abstention and never creates an actionable recommendation; a rejected warmup reports its response and validation stage. In the matched enabled run, report a nonzero eligible-decision denominator and demonstrate at least one changed CPU selection, physically dispatched action, and temporally attributable outcome before claiming operational tactical influence. Also report successful/submitted requests and ownership based on observed server-manager state. This investigation cannot verify those run-level criteria without a post-correction gameplay run.

### V81-05 — Lifecycle confirmation and recovery exhaustion persist

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

In this run, lifecycle state was uncertain for 100% of Asteroid Capitalist and Cavebots and 99.5% of Blarglike; no game recorded active gameplay time. Off Line was recovery-exhausted for 98.6% of the episode. The register also records this issue as unresolved across prior runs.

**Source**

Read-only inspection of `data/experiments/V8.8.8-C/20261204_1331/episodes/20261204_1331_r01_off_line/trace.jsonl` (startup through retry exhaustion, approximately 0.2–4.4s), retained startup screenshot `episodes/20261204_1331_r01_off_line/evidence/frame_00000005.jpg`, `harnesses/lifecycle.py` (`_capture_metadata`, `_confirm_pending_dispatch`, and `evaluate`), and `docs/roadmap.md` V8.8.3/V8.8.5. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.5

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In Off Line, the retained frame at startup (frame_00000005.jpg) visibly shows the title screen and “press space to start.” At 0.2s, the lifecycle manager selects Space; the trace records its physical keydown/keyup and completion. It then keeps reporting `title`, with “waiting for physical lifecycle dispatch confirmation” or “bounded transition verification,” and exhausts retries around 4.4s. Lifecycle evidence repeatedly says `capture=None`. The episode’s observation records contain capture timing fields, but lifecycle code reads `visual_frame.captured_at_monotonic_s` or `observation.captured_at_monotonic_s`. The trace alone does not establish that the game visibly entered active play after Space; evaluator score changes are not agent-visible evidence.

**Cause assessment**

Strongly supported: capture timestamp provenance is not reaching the lifecycle manager in the form it expects. Without a capture timestamp it cannot confirm the dispatched Space input against a later frame or accept timestamp-dependent fresh visual/OCR evidence. The title state therefore persists through bounded verification and reaches `recovery_exhausted`. This explains Off Line’s failure mechanism, but the exact boundary where observation capture metadata is dropped is not established from the inspected trace and implementation excerpt.

**Confidence**

Medium-high for missing capture provenance as the Off Line lifecycle blocker; incomplete for whether the first Space actually entered play and for the precise metadata handoff defect.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The observed failure is lifecycle evidence freshness and recovery behavior, matching V8.8.5’s stated lifecycle evidence scope. This is a proposed association only; the issue register and roadmap were not changed.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The startup screenshot confirms the initial title state, but the inspected saved evidence does not confirm whether Space visibly started play. The trace’s evaluator-only score progression cannot answer that question. Exact capture-metadata loss location and the corresponding intervals/screenshots in the other three episodes were not confirmed, so investigation remains incomplete.

**Proposed change**

Trace the observation/frame construction path and preserve the authoritative capture-completion monotonic timestamp and uncertainty flag on the object passed to `VisualLifecycleManager`. Ensure the post-dispatch observation carries that timestamp and the matching physical dispatch event. Then allow fresh current-frame visual/OCR evidence to confirm active state; retain bounded retries and return to ordinary CPU decisions if state remains uncertain or recovery exhausts. Apply the same provenance check to Asteroid Capitalist, Blarglike, and Cavebots before claiming this shared issue is resolved.

**Regression test**

Offline regression using saved startup/restart observations: after a physically dispatched Space input, a fresh post-dispatch active finding with matching source frame and valid timestamp transitions to active and records successful confirmation; pre-dispatch or timestamp-uncertain findings do not confirm. A persistent title with applicable instructions produces bounded recovery, and exhaustion yields ordinary CPU decisions. Inspect the four relevant episode intervals/screenshots for the same `capture=None` pattern; do not use evaluator-only score as lifecycle evidence.

**Acceptance criteria**

For the four affected games, demonstrate in an authorized benchmark that fresh agent-visible active evidence yields active state after the relevant lifecycle action; applicable visible recovery instructions produce a bounded action sequence; and unresolved uncertainty/exhaustion returns to CPU decisions. Record capture provenance and source-frame identity in the trace. No active-state claim may rely solely on evaluator score.

### V81-06 — Recognized rejection cues do not yet demonstrate target-specific penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

No new rejection cue onset was observed: E-03 reports zero cues, and F9-04 has zero eligible opportunities. Prior register evidence states that cues and penalty influence have not been demonstrated live.

**Source**

Run 20261204_1331: E-03 and F9-04; issue register V81-06 and V883-05.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The historical no-penalty cause remains under investigation; this run offers no qualifying onset to test attribution or selection influence.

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

### V883-01 — Objective indicator discovery does not produce validated measurements or reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 found 2 invalid discoveries among 16. V82-02 through V82-07 and V82-09 through V82-10 had no measurements, reward events, learning updates, or alignment pairs to assess. The V8.8.7 record describes the same unresolved pipeline issue; current run does not establish whether registration, extraction, attribution, or learning is the failing stage.

**Source**

Read-only review of the four episode traces and trace metrics under data/experiments/V8.8.8-C/20261204_1331, plus harnesses/hybrid.py around objective_reward_engine.observe and indicator registration, harnesses/rewards.py around observe/_applicable, and docs/roadmap.md V8.2 and V8.8.7. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.3, V8.8.6, V8.8.7

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run 20261204_1331, discovery did register indicators: Asteroid Capitalist registered two at 97.46s; Blarglike registered four at 62.11s; Off Line registered one at 40.57s; Cavebots registered a title-screen play_button indicator. Later Cavebots registrations were rejected as duplicates/capacity reached. No reward.indicator_measurement, objective reward, or reward-learning events appear in the supplied evidence. The three episodes with lifecycle metrics remained uncertain for 99.5–100% of the run; Off Line spent 98.6% in recovery_exhausted. Registered gameplay indicators are gated to lifecycle_state=active, while Off Line's score indicator allows only title/active. Cavebots' registered indicator requires title plus a PLAY anchor. The code returns before scheduling extraction when these applicability checks fail.

**Cause assessment**

The strongest supported failure point is the applicability gate between registration and extraction. Indicators are registered, but the recorded lifecycle states generally do not satisfy their declared lifecycle conditions, so measurements are not scheduled; without measurements, there can be no change events, physical-execution attribution, or reward-learning updates. Cavebots' later duplicate/capacity rejections also limit registry coverage. The artifact does not record per-observation applicability decisions, so it cannot establish whether lifecycle state, missing required anchors, or both prevented each indicator from being scheduled.

**Confidence**

High that applicability gating is a primary pipeline break; medium on its exact per-indicator trigger because decision-level applicability and anchor outcomes are not persisted. Confidence that duplicate/capacity rejection reduces Cavebots coverage: high.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "V8.2 explicitly covers objective reward extraction, dispatch attribution, and learning; V8.8.7 covers the integration and correlated evidence path. The immediate defect is a live pipeline failure in existing capability, so retain the V8.2 capability association and target the current correction version. This is a proposed classification only and does not alter the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.8"}

**Remaining uncertainties**

The saved traces do not expose per-observation applicability/skip decisions or anchor matches, so the exact gate responsible for each indicator is not confirmed. The investigation establishes the earliest strongly supported failing stage, not the full root cause for every game.

**Proposed change**

Persist a compact per-indicator applicability decision for each observation, including lifecycle state, objective match, required-anchor matches, screenshot availability, and skip reason. Then correct the failing upstream lifecycle or anchor evidence so applicable indicators are scheduled; retain lifecycle/anchor safeguards rather than bypassing them. Resolve Cavebots duplicate/capacity conflicts so at least one valid gameplay progress indicator remains registered. Verify the existing extraction, attribution, and learning stages after applicability is confirmed.

**Regression test**

On a future authorized live episode, trace at least one registered indicator through applicable=true, scheduled extraction, finite timestamped measurement, a changed value, reward event linked to an eligible physical dispatch, and a single CPU learning update. Also verify inapplicable observations emit a specific skip reason and do not create measurements or learning updates. Repeat across all four games; record per-stage counts and ensure no duplicate update per reward ID.

**Acceptance criteria**

For each of the four games, at least one valid objective-linked indicator is scheduled on an applicable observation and produces provenance-complete measurements. At least one supported change yields a reward attributed to a physical dispatch and exactly one corresponding learning update. Every unscheduled indicator has a recorded, auditable applicability reason; no invalid, stale, or duplicate reward is learned.

### V886-03 — Objective action-effect attribution lacks confirmed causal relationships

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

The supplied run has no objective reward or attributed action-effect events (V82-05 reports zero attributed records). The register’s prior V8.8.6 evidence recorded no confirmed causal action/entity relationships; current run does not establish whether the learning path works.

**Source**

Run 20261204_1331: V82-05 and V82-06; issue register V886-03.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.3, V9

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Insufficient live evidence to determine whether action/entity tracking and reward attribution can establish uniquely dispatched causal effects.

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

### V887-01 — Indicator registration and valid measurement pipeline remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The current run recorded 16 discovery events, including two invalid objective associations, but no indicator measurements or attributed rewards. The issue register separately records prior registration and measurement failures under V887-01 and V883-01; both point to the objective-indicator pipeline, with no supplied evidence establishing a distinct cause.

**Source**

Run 20261204_1331: V82-01–V82-07; issue register V887-01, V883-01 and V886-01.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. Evidence does not locate the failure stage or show whether prior code corrections work end to end.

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

### V887-02 — Routine coaching request fairness remains unresolved

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

The supplied run includes strategic inference latency data but no request-type counts or scheduling evidence to confirm or clear the prior issue. The register’s latest observation records low routine coaching relative to focused requests despite fairness slots.

**Source**

Issue register V887-02; current run provides no request fairness check.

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

Prior evidence points to focused requests dominating routine coaching, while the scheduling cause remains to be refined from fresh evidence.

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

### V887-04 — Strategic objective and actionable guidance initialize slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

In this run, actionable guidance arrived after 19.2s in Asteroid Capitalist, 34.2s in Blarglike, 20.0s in Cavebots and 24.0s in Off Line. Validated objective delays were 19.2s, 34.2s, 20.0s and 24.0s respectively. The issue register records the same initialization delay in the prior V8.8.7 run.

**Source**

Run 20261204_1331: E-05; issue register V887-04.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.8

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established by the timing evidence. Provisional objectives preceded first decisions, but validated objectives and guidance missed the recorded 15s and 20s targets in most episodes.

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

### TACTIC-02 — Tactical recommendations are stale by arbitration and rarely reach dispatch

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F2, F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

T-04 reports recommendation age/capture-to-arbitration p95 of 0.706s against the roadmap’s 200ms target, 1,009 successful requests from 2,031 submitted, and just two arbitration-to-dispatch timing samples. T-05 reports 192 recommendations, zero changed CPU decisions, five dispatches and zero outcomes.

**Source**

Run 20261204_1331: T-04 and T-05.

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

Stage metrics show substantial queue wait and inference time before arbitration, but the evidence does not distinguish which stage or authority rule prevents adoption.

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

### TACTIC-03 — Tactical request/proposal lifecycle records lack terminal outcomes

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

R-07 reports 106 requests and 106 responses, 96 proposals, and 33 proposals without a matching acceptance, rejection or expiry terminal state. Separately, six parsing failures occurred after episode duration and could not affect gameplay.

**Source**

Run 20261204_1331: R-07 and R-06.

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**

V8.8.5

**Target version**

V8.8.8

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace identifies missing proposal terminal states; the cause in request or lifecycle reconciliation is not established.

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

### V883-04 — Cavebots action execution failures and decision-boundary cost remain unexplained

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

Cavebots recorded 46 execution errors, one dispatched action, zero completed/effective actions, and no observation-to-action samples. The current checks report zero missed boundaries, so missed-boundary attribution is not demonstrated in this run. The register records prior Cavebots boundary attribution as unresolved.

**Source**

Run `20261204_1331`: `results.json` Cavebots game record; `episodes/20261204_1331_r01_cavebots/trace.jsonl` action and observation events. Relevant implementation inspected: `env/action_executor.py`. The referenced run and implementation evidence do not include a trace-linked error payload that identifies the failing operation.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.5

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In Cavebots episode `20261204_1331_r01_cavebots`, the result record reports 46 action failures/execution errors, while the trace has no execution-error event: its 1,453 `action.execution` events are all marked `cancelled`. Early records show each action is superseded as the next decision arrives; the trace does not explain the 46 result-level errors. Decision timing evidence shows no current missed-boundary signal: the first boundaries were about 67–100 ms early, and sampled decision phases took about 7–12 ms. This run therefore does not establish boundary misses, and it does not provide the requested successful-execution condition for testing decision costs under success.

**Cause assessment**

Unresolved. The benchmark result and trace disagree about execution failures. The available trace supports frequent action cancellation at the 200 ms decision cadence, but does not establish that cancellation caused the 46 reported failures. Boundary lateness and decision-phase timings do not support decision-phase cost as a cause of missed boundaries in this run.

**Confidence**

High that the supplied trace does not substantiate the 46 result-level failures or a current boundary regression; low on the underlying action-failure cause.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The authoritative roadmap associates V8.8.5 with lifecycle correctness and ABTI evidence reliability (F2/F7), which supports the trace/result reconciliation correction. The underlying cause remains unresolved, so the issue stays an investigation.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The trace’s cancelled statuses may represent normal supersession, executor cancellation, or a separate condition; the result record does not retain exception details. A confirmed cause and the decision-cost question under successful execution require a future traceable successful-action run. This proposal does not update the persistent issue register.

**Proposed change**

Make result-level action failures traceable to their cause: emit a terminal action event for every attempted command with execution ID, terminal state, exception type/message or explicit cancellation reason, and reconcile those events against result counters. Keep cancellation separate from execution errors. Reassess decision-phase costs only on a run with confirmed successful action execution and boundary timing records.

**Regression test**

Read-only inspection only; no gameplay or tests run. For future validation, reconcile the result failure count exactly to trace-linked terminal outcomes, and compare boundary lateness and phase durations in a successful-execution run against the current trace’s approximately 7–12 ms decision phases and early boundaries.

**Acceptance criteria**

Every reported action failure maps to a trace record with an explicit cause; cancellations are counted separately; no unexplained counter/trace discrepancy remains. In a run with successful action execution, report boundary lateness and decision-phase timing and demonstrate zero missed boundaries attributable to those phases.

### V886-02 — Live rejection eligibility and penalty influence remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All four games; no qualifying cue opportunity was established in this run

**Evidence**

F9-04 found zero eligible rejection-penalty attribution opportunities; E-03 found zero cues and insufficient attribution evidence. The issue register records that prior live runs likewise lacked a qualifying rejection onset or had an unattributed cue.

**Source**

Run 20261204_1331: F9-04 and E-03; issue register V886-02, with prior rejection-cue history in V81-06 and V883-05.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved due to absent qualifying runtime evidence; this run does not show a defect in rejection filtering or penalty application.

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

### V887-03 — Strategic guidance has no observed attributable progress association

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E-06 reports 4,303 applicable guidance events and zero followed by attributed objective progress. The check explicitly limits its interpretation to temporal association and makes no causal claim. The issue register also records unresolved guidance effectiveness and candidate-score/selection changes in the prior run.

**Source**

Run 20261204_1331: E-06; issue register V887-03.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.2, V8.8.6, V8.8.8

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unknown. This run provides no attributed reward outcomes with which to evaluate guidance effectiveness.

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

### V81-02 — Decision-boundary overrun cause remains unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

This run recorded zero missed decision boundaries (R-04). The issue register records prior boundary overruns, including 64 misses in Cavebots and one in Asteroid Capitalist, with a prior alias V81-04.

**Source**

Run 20261204_1331: R-04; issue register V81-02.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.5

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Prior missed-boundary cause was not established; current run has no misses to attribute.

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

### V81-03 — Previously observed score regressions remain unexplained

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots, Asteroid Capitalist, Off Line

**Evidence**

The current aggregate was 0.034339. The supplied references are explicitly historical and incompatible, so their score differences cannot establish a regression against this run. The register retains prior unresolved score regressions; the current run again scored Cavebots at 0.081667 and Asteroid Capitalist at 0.022569.

**Source**

Run 20261204_1331: historical-context references and per-game scores; issue register V81-03.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.8

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. Current reference comparisons are incompatible, and the evidence does not connect scores to behavioral causes.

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
