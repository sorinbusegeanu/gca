# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (3), INVESTIGATION (3)

**Counts by severity**

critical (2), high (6), medium (1)

**Counts by target version**

Unresolved (1), V8.1 (1), V8.8.6 (2), V8.8.9 (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-01 — CPU action executions are repeatedly cancelled

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

The current run records 378 cancelled and 304 completed terminal executions (55.4% cancelled). It also reports 304 effective actions over 186.022 seconds. This continues the previously observed stagnation-driven cancellations; the current evidence does not attribute each cancellation to stagnation.

**Source**

Read-only review of the four E08 episode trace.jsonl files, focused CPU trial-ending records, `harnesses/cpu/adaptive_explorer.py` trial arbitration, and `gca/gga_benchmark.py` execution replacement and release handling. The V8.8.9 scope in `docs/roadmap.md` and `docs/experiments/V8.8.9.md` explicitly targets repeated cancellation and preserving useful action trials. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the four E08 episode traces, the 378 cancelled executions break down as follows: Asteroid Capitalist 78 (68 controller_handoff, 9 replaced_by_new_execution, 1 episode_end); Blarglike 185 (184, 0, 1); Cavebots 115 (84, 30, 1); Off Line 0. Thus 336 cancellations are controller_handoff, 39 are replacement, and 3 are episode end. CPU trial records show exactly 336 maximum_duration endings across the first three games; the remaining recorded trial endings are 9 sustained_stagnation, 6 strategic_guidance_changed, and 5 Off Line unknown_effectiveness_rerank. The trace sample for Asteroid Capitalist shows a click_hold dispatched through mouseup and then marked cancelled, with the next observation arriving at the same time. This supports that cancellation telemetry includes interrupted/revoked executor tasks even when physical input events were already dispatched.

**Cause assessment**

The dominant cancellation path is CPU trial expiry, not stagnation. When a trial ends, AdaptiveExplorer requests input release; the benchmark runner handles release_inputs by cancelling the running action program with the generic reason controller_handoff. In E08, each of the 336 maximum_duration trial endings corresponds to a controller_handoff cancellation. This is consistent with the implemented arbitration path but defeats V8.8.9’s intended reduction in repeated CPU action cancellation: short trial expiry repeatedly revokes execution, and the generic reason obscures the actual trigger. The 39 replacement cancellations are separately caused by _replace_program replacing a still-running task. The 3 episode_end cancellations are expected episode cleanup.

**Confidence**

High for the cancellation reason counts and the maximum_duration-to-controller_handoff relationship: the counts match exactly and the relevant code path is explicit. Moderate for whether each cancellation prevented physical completion: the sample trace records dispatch through mouseup before its cancelled terminal event, and the lean trace does not establish executor completion semantics for every execution.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The cancellation burden is confirmed and the dominant cause is the CPU trial-expiry/release path. This directly contradicts V8.8.9’s stated corrective objective for CPU action persistence. V8.8.9 is explicitly the roadmap milestone for this work; no scope change is proposed.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace evidence does not prove that all cancelled tasks failed to complete their physical action: at least one sample records input dispatch through mouseup before the cancelled terminal event. The proposed acceptance target is a benchmark threshold for follow-up validation, not a result demonstrated by this investigation.

**Proposed change**

Keep the intended trial horizon and executor lifetime aligned: do not cancel a still-running action solely because its CPU trial reached maximum_duration when the same action remains selected and no input release or ownership transfer is required. Reserve cancellation for an actual replacement, lifecycle intervention, safety interruption, or episode end. Emit the specific trial-end/interruption cause in the execution terminal record instead of collapsing ordinary trial expiry into controller_handoff.

**Regression test**

In a deterministic runner regression, exercise the 200 ms decision cadence with an action whose execution spans a trial boundary. When the same candidate remains selected, verify the task is not cancelled and receives one completed terminal record. Verify actual replacement, lifecycle handoff, and episode end each produce one cancellation with their distinct reason. Then use the matched four-game benchmark and report per-game cancellation counts and reason totals.

**Acceptance criteria**

On the matched four-game benchmark, cancellation reasons reconcile exactly with terminal execution records; every cancellation is attributed to an actual replacement, lifecycle/safety handoff, or episode end. No same-candidate maximum_duration boundary alone cancels an execution. As a measurable run target, reduce cancelled executions from 378/682 (55.4%) to at most 68/682 (10%), while retaining completed action accounting and reporting any change in the terminal execution denominator.

### V889-02 — Lifecycle remains uncertain or recovery-exhausted during play

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games, especially Off Line

**Evidence**

Lifecycle uncertainty is 100% in Asteroid Capitalist and Cavebots, and 97.9% in Blarglike. Off Line is recovery-exhausted for 91.4% of its recorded lifecycle duration. No game records active gameplay time or recognized signatures.

**Source**

Read-only review of the Off Line trace in `data/experiments/V8.8.9-E08/V889E08-20261204T234159Z/episodes/V889E08-20261204T234159Z_r01_off_line/trace.jsonl`, its retained `frame_00000005.jpg`, relevant logic in `harnesses/lifecycle.py`, and roadmap/issue evidence in `docs/roadmap.md` and `docs/abti-issues.md`.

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

In E08 Off Line, the public instructions say “Press Space to start.” The trace records a physical Space keydown and keyup at about 0.40–0.46 s. The retained frame from about 1.57 s still shows the title screen and “press space to start.” The lifecycle trace reaches `recovery_exhausted` by 4.40 s, and that state persists for 44.8 s; it records three confirmed lifecycle dispatches, no successful transitions, and no recognized signatures. Its lifecycle evidence reports `capture=None`, although the corresponding observation records a certain CDP capture timestamp. The lifecycle recovery request was created at 0.20 s and submitted immediately, but the model request event appears at 5.14 s—after exhaustion began. The response parsing failure occurs much later, at about 49.58 s. The cited source code allows three attempts and exhausts unresolved lifecycle state at that threshold. The retained Off Line screenshot confirms the unchanged title, but does not establish why the game ignored the dispatched key.

**Cause assessment**

Confirmed mechanism: the retry cap exhausts lifecycle recovery after three physically dispatched attempts without a verified transition, then preserves `recovery_exhausted`; the asynchronous recovery response arrives too late to prevent this. The generic active confirmation also requires fresh, certain post-input visual activity, while E08’s lifecycle evidence says `capture=None`, preventing that evidence path from confirming play. The reason the correctly instructed Space input did not change the screen—such as focus, input targeting, or game response—is not established by the retained trace and screenshot.

**Confidence**

High for the retry/exhaustion sequence and late recovery response; moderate that missing capture metadata prevents generic confirmation; low for the underlying reason Space failed to start Off Line.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "E08 confirms that positive lifecycle state remains unverified and Off Line spends most of its recorded lifecycle time recovery-exhausted. The V8.8.9 roadmap explicitly covers post-input active confirmation and retains live gameplay validation as pending; V8.1 lifecycle acceptance also remains a progression blocker. No persistent register or roadmap status was changed.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The cause of Off Line’s ineffective Space dispatch cannot be confirmed from the supplied retained frame and trace; focus/targeting, game-side handling, and other causes remain possible. E08 also lacks retained startup frames for all the other games in the cited screenshot set, so their individual causes were not resolved. Classification is a proposal only.

**Proposed change**

Preserve capture provenance through lifecycle evaluation so valid captured frames do not become `capture=None`. Make recovery exhaustion conditional on completed, evidence-checked recovery opportunities; give the pending asynchronous recovery result a bounded opportunity to influence a retry or alternative action before latching exhaustion. For Off Line, validate that dispatched Space input reaches the focused game surface, and record the next-frame visible result so input delivery and game response can be distinguished. Keep active confirmation tied to fresh post-input evidence.

**Regression test**

On read-only E08 evidence, the initial Space dispatch is confirmed but the following retained frame remains at the title. No live gameplay was run. A future validation should use a controlled Off Line episode and verify: capture timestamps survive lifecycle evaluation; start input is physically dispatched; the next certain frame is inspected; the game enters active state or recovery records an explicit failed transition and tries an evidence-supported alternative; and exhaustion is never reported before the bounded recovery opportunity completes.

**Acceptance criteria**

In a controlled Off Line episode, a confirmed start dispatch is followed by fresh, certain post-dispatch evidence that either confirms active gameplay or records a specific failed transition. Recovery does not exhaust before its bounded recovery response/alternative-action opportunity. Lifecycle telemetry has non-null capture provenance for captured observations, and reports dispatch, transition outcome, attempt count, and exhaustion cause consistently. Repeat across the four benchmark games before closing the blocker.

### V886-03 — Action-effect learning lacks confirmed causal evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games

**Evidence**

The current run has no objective reward events, attributed rewards, or learning updates, so it does not establish objective-linked action effects. The issue register records that earlier live traces had no confirmed action/entity relationships.

**Source**

V8.8.9-E08 V82-03 through V82-07; prior issue-register evidence for V886-03

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.3, V9, V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Supplied runtime evidence does not establish reliable action-to-observed-effect attribution. The current run is insufficient to assess whether the implemented learner improves causal evidence.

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

### V889-03 — Objective indicators still produce no measurements or attributed rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Indicator discovery passed for 4/4, but V82-02 through V82-07 report zero measurements, reward events, attributed rewards, or learning updates. V82-10 has zero reward events and zero evaluable pairs. This continues the previously observed indicator measurement and reward-learning gap.

**Source**

Read-only review of the four E08 episode traces at capability.indicator_discovery and reward.indicators_discovered, the supplied screenshot frame_00000003.jpg, measurement/registration code in harnesses/rewards.py and harnesses/hybrid.py, and V8.2 acceptance criteria in docs/roadmap.md. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In all four E08 traces, indicator discovery responses were processed near or after the episode’s recorded end: asteroid_capitalist accepted 2 indicators at 16.80s but registered them at 31.69s; blarglike accepted 5 at 31.00s and registered them at 65.93s; Cavebots accepted 3 at 17.00s and registered them at 41.98s; Off-line accepted 2 at 34.80s and registered them at 49.57s. No indicator measurement, reward, attribution, or objective-learning events follow registration. The inspected asteroid_capitalist screenshot shows a loading screen, not a measurable game HUD. The implementation registers indicators when a validated asynchronous response is committed, then measurements are scheduled from subsequent observations. The traces therefore establish that the pipeline stops at registration in these runs, before measurement; they do not establish why discovery responses were delayed or whether extraction would work on a valid post-registration HUD.

**Cause assessment**

Confirmed stopping stage: discovery response validation and indicator registration occur too late to be followed by measurement in the saved episode traces. The likely immediate cause is delayed strategic discovery/response processing while gameplay continues; whether that delay alone explains the timing, or registration is additionally deferred by the proposal-commit path, is not confirmed. Since no measurement records exist, reward extraction, attribution, and learning cannot be evaluated from this run.

**Confidence**

High that the recorded pipeline stops before measurement in these artifacts; medium that late response/registration timing is the cause. Downstream extraction behavior remains unverified.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "The traces directly show the objective-reward pipeline receiving accepted definitions but producing no measurements or downstream records. V8.2 is the authoritative roadmap milestone for indicator extraction, attribution, and learning; V8.8.9 remains the current-version correction target. This proposal does not update the persistent issue register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied artifact does not distinguish strategic inference latency from delayed proposal commit as the reason registration happened near or after episode end. The inspected screenshot is an initial loading frame, and the artifact provides no post-registration measurements with which to confirm extraction correctness. Thus downstream extraction, reward semantics, attribution, and learning behavior remain unconfirmed.

**Proposed change**

Ensure validated indicator definitions become available to measurement while the episode is still active, and record request, response, proposal commit, registration, and first scheduled measurement timestamps against the same observation/episode timeline. Preserve fresh visual-anchor and applicability checks. Diagnose strategic response latency and proposal-commit delay separately before choosing an implementation fix.

**Regression test**

On a saved-trace or deterministic fixture, verify that every accepted discovery has a registration event before episode end and a subsequent measurement attempt tied to a fresh observation. Then validate a live four-game run: inspect the measurement, reward-change, dispatch-attribution, and learning-update chain separately. Do not use evaluator scores as gameplay inputs.

**Acceptance criteria**

For each of the four games, register at least one accepted indicator before episode end; emit at least one valid measurement with finite value, confidence, timestamp, observation ID, and source region; for a visible indicator change, emit a correctly classified reward event; attribute action-dependent rewards only to eligible physical dispatches; and show at least one eligible objective-learning update applied once. Report per-stage counts and event timestamps. Offline progress alignment remains evaluator-only.

### V889-04 — Action execution errors and request/proposal lifecycle records remain unreconciled

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

The run reports four execution errors. R-07 finds 7 unmatched request/proposal lifecycle records, including seven missing terminal states; R-11 also reports one fewer lifecycle sample than decision in each game. R-06 records one in-episode response parse failure in Off Line. Trace persistence itself reports no drops or write errors.

**Source**

Read-only inspection of the four episode traces and trace_metrics.json under data/experiments/V8.8.9-E08/V889E08-20261204T234159Z; tools/abti/runtime_evidence.py (decision lifecycle sample counting); tools/abti/checks.py (R-05, R-07, R-11 logic); docs/roadmap.md V8.8.9 scope and acceptance. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

All four traces have exactly one terminal agent.decision with no hybrid.lifecycle.state: Asteroid Capitalist sequence 1119 (step 154), Blarglike 2377 (326), Cavebots 1409 (201), Off Line 1418 (245). This exactly explains R-11's one-sample shortfall per game. The R--05 counters show one execution error per game in results.json, but focused scans found no action.error, execution.error, runtime.execution_error, runtime.decision_timeout, or action.execution with failed/error/timeout state in those traces. One independent in-episode parsing failure is recorded for Off Line. R-07 lists seven missing proposal terminal records; the sampled Blarglike shutdown batch shows completed inference, produced proposals, and a terminal accepted/expired or guidance-expired state for some proposals, while other produced proposals have no terminal before the batch ends. This supports possible end-of-episode truncation, but does not establish all seven IDs' causes. Trace writer reports no persistence loss.

**Cause assessment**

The four R-11 gaps are a telemetry accounting defect: each episode's final decision is emitted without lifecycle state, consistent with episode-end construction bypassing lifecycle enrichment. For R-05, the authoritative result counters lack trace-level corroboration, so the four errors' causes cannot be confirmed. For R-07, available records indicate lifecycle work can still be pending at shutdown and the shown terminal batch is incomplete for some proposals, but whether all seven missing states reflect shutdown truncation, omitted emission paths, or reconciliation logic is unresolved. These findings do not establish a shared cause across execution errors and lifecycle records.

**Confidence**

High for the one-per-episode R-11 cause; low for the four execution error causes and the full seven-proposal cause.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "V8.8.9 explicitly includes full-trace decision/action accounting and cancellation reasons; the confirmed missing final-decision lifecycle samples and unresolved error/lifecycle reconciliation fall within its evidence-accounting scope. Historical execution-error causes remain unverified, so the defect remains a progression blocker.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V8.8.9"}

**Remaining uncertainties**

The provided aggregate identifies four errors but trace searches found no matching error records, preventing attribution to specific action calls. The seven missing proposal terminal IDs cannot all be followed to their originating and shutdown events from the supplied excerpts; full confirmation requires inspecting those exact intervals and the implementation paths that emit result counters and proposal shutdown outcomes. Proposal acceptance/rejection semantics also vary by proposal lifecycle; an implementation correction must define one terminal event per proposal identity.

**Proposed change**

Ensure every emitted agent.decision receives lifecycle telemetry, including final decisions, or explicitly encode an unavailable state with a reason. At episode shutdown, drain or cancel outstanding inference/proposal work and emit a terminal lifecycle outcome for each request/proposal; make reconciliation distinguish legitimately canceled/expired work from missing telemetry. To diagnose the four errors, expose the per-episode result counter's originating exception/event details or retain corresponding runtime error records with execution IDs and exception class/message.

**Regression test**

Add deterministic tests with decisions whose final row has no lifecycle state, plus shutdown cases containing pending and completed requests/proposals. Verify lifecycle completeness and terminal reconciliation after both graceful drain and cancellation. Then run the existing four-game fixed protocol and compare result counters against trace error records; gameplay validation is required to identify these historical error causes.

**Acceptance criteria**

Across all attempted decisions, lifecycle sample count equals decision count, with explicit unavailable-state reasons where classification cannot be made. Every created request and produced proposal has exactly one matching response and terminal state, or a recorded cancellation/expiry at shutdown. In a four-game run, each result execution-error count equals trace-level correlated runtime errors; the current run's four unexplained errors are not accepted as resolved until individually attributable.

### V889-05 — Strategic recommendations have no associated progress evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

E-06 reports 231 applicable guidance events and zero guidance events followed by attributed objective progress; the report explicitly treats associations as temporal, not causal. Objective initialization is slow: validated objectives take 16.6–30.8 seconds and actionable guidance 16.6–30.8 seconds, exceeding the 15-second objective target in three games and the 20-second guidance target in all four.

**Source**

V8.8.9-E08 E-05 and E-06; prior issue-register evidence for V889-05 and V887-04

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The run shows absent associated progress and slow initialization but does not establish whether recommendation quality, execution, attribution, or another factor explains the outcome.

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

### V81-06 — Rejection-cue penalty and selection effect remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots; current run has no rejection-cue opportunities

**Evidence**

E-03 reports zero cues, so this run cannot verify rejection attribution. V8.8.9-E08 F9-04 likewise has zero eligible opportunities. The issue register records the earlier rejection attribution and penalty gap as unresolved.

**Source**

V8.8.9-E08 E-03 and F9-04; prior issue-register evidence for V81-06

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current run provides no rejection onset with which to establish whether a cue is uniquely attributed, penalized once, and reflected in the next eligible selection.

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

### V886-02 — Rejection eligibility effect lacks live evidence

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games; no qualifying rejection opportunities in this run

**Evidence**

The run has no rejection cues, and F9-04 reports zero eligible samples. Thus it provides no live evidence that rejection eligibility affects candidate scoring or selection. The issue register records this effect as unverified from prior runs.

**Source**

V8.8.9-E08 E-03 and F9-04; prior issue-register evidence for V886-02

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.1

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection opportunity occurred in the supplied evidence, so the eligibility and selection effect cannot be assessed.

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

### V81-03 — Per-game score regressions are not attributable from this run

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots, Off Line

**Evidence**

The current aggregate is 0.019530. Against incomplete V8.8.9-E07, Off Line decreases by 0.012804 and Cavebots increases by 0.001667; Asteroid Capitalist remains 0. Against V8.1b, scores decrease for Asteroid Capitalist, Cavebots, and Off Line, but the current run is partial and the reference comparison is marked incompatible. The run's 4/4 score coverage does not mean the configured episodes completed: all episodes are partial and recorded gameplay duration totals 186.022 seconds.

**Source**

V8.8.9-E08 run status, B-02, B-04, references and per-game scores; prior issue-register evidence for V81-03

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

No compatible completed benchmark comparison is supplied. The listed score differences cannot establish a behavioral regression or its cause.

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
