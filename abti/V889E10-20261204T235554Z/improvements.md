# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (4), INVESTIGATION (7)

**Counts by severity**

critical (1), high (12), medium (1)

**Counts by target version**

Unresolved (1), V8.2 (2), V8.3 (1), V8.8.3 (1), V8.8.6 (1), V8.8.7 (3), V8.8.9 (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains uncertain and recovery can exhaust

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games; especially Off Line

**Evidence**

E10 reports lifecycle uncertainty for 100% of observed time in Asteroid Capitalist and Cavebots and 97.9% in Blarglike. Off Line spent 92.7% of lifecycle time recovery-exhausted. No game had recognized signatures; active gameplay time was zero in all episodes. E10 was partial.

**Source**

Read-only inspection of E10 trace records and retained Off Line screenshot; `harnesses/lifecycle.py` feature provenance, activity confirmation and recovery logic; `docs/roadmap.md` V8.8.9 scope. No gameplay was run and no files were modified.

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

In E10, Off Line’s retained initial screenshot shows the title screen and “press space to start.” The first lifecycle decision classified it as title and dispatched Space. Subsequent lifecycle evidence records `capture=None` despite observation records containing certain capture timestamps. The episode later reports 53.0 seconds in recovery_exhausted, three start attempts, zero successful transitions, and zero active gameplay seconds. Asteroid Capitalist, Blarglike, and Cavebots also remained uncertain for nearly all observed lifecycle time. The run’s own ABTI package is partial, and the supplied trace excerpts do not establish whether fresh visual evidence was successfully evaluated after each physical recovery action in all four games.

**Cause assessment**

The strongest supported cause is a broken evidence handoff: observations have valid capture timestamps, but lifecycle evidence is logged with `capture=None`. The generic activity-confirmation path requires valid, uniquely ordered feature-frame provenance, a confirmed recent physical input interval, and activity above an input-free baseline. Without valid feature capture provenance, those checks cannot establish active play. In Off Line, the title-start attempt did not produce a verified transition; bounded retries then ended in exhaustion. Available evidence does not prove whether the start action itself failed or whether the post-dispatch evidence was lost before lifecycle assessment.

**Confidence**

Medium for the provenance/evidence-path diagnosis; low for the specific reason Off Line did not transition. The run does not confirm the requested cross-game behavior.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "E10 continues to show zero confirmed active gameplay across affected games and recovery exhaustion in Off Line. V8.8.9 explicitly scopes fresh post-input visual confirmation and lifecycle execution; the evidence does not support clearing the blocker.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

Incomplete because the staged investigation is partial and the supplied trace evidence does not establish the complete post-dispatch visual-evidence chain across all four games, nor isolate why Off Line’s start transition failed. Classification is a proposal only; the persistent issue register was not changed.

**Proposed change**

Preserve and pass each observation’s certain capture timestamp, frame identity, episode and scene into the lifecycle feature evidence consumed by `VisualLifecycleManager`; reject stale or mismatched evidence explicitly rather than silently reducing capture to None. Ensure a dispatched startup/recovery action is correlated with subsequent fresh frames and recovery remains bounded while returning control to ordinary CPU decisions after exhaustion or unresolved uncertainty.

**Regression test**

Measure on saved and new four-game episodes: every lifecycle assessment with a valid captured observation must carry matching non-null capture/frame/episode/scene provenance; fresh positive gameplay evidence after dispatched input must yield active state; applicable visible recovery instructions must yield a bounded action and post-action verification; exhausted or uncertain states must permit ordinary CPU actions. Add a successful four-game benchmark to confirm these behaviors end to end.

**Acceptance criteria**

In all four affected games, demonstrate at least one fresh, agent-visible active-play confirmation after actual dispatched input where gameplay starts; report no lifecycle confirmation based on stale or missing provenance. For any episode requiring recovery, verify the applicable recovery instruction, bounded attempt count, and post-dispatch state verification. When evidence remains uncertain or recovery exhausts, demonstrate ordinary CPU actions continue. Report per-game lifecycle time, recovery attempts/transitions, CPU-action opportunities and selected actions from a complete run.

### V883-01 — Objective indicators lack validated measurements and downstream reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

E10 found four objective-linked indicator discoveries, but zero measurement records, reward events, attributed rewards, or learning updates. Evaluator isolation passed, while objective extraction runtime and offline reward alignment had no evidence.

**Source**

Read-only review of E10 episode traces and the four listed retained screenshots; registration code at harnesses/hybrid.py:6833-6862; per-observation measurement and reward path at harnesses/hybrid.py:3053-3095; extraction queue handling at harnesses/rewards.py:931-950; V8.2 scope and acceptance at docs/roadmap.md:269-277. No files were modified and no gameplay was run.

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

In the E10 traces, accepted indicator registrations occur after each episode’s final observation: asteroid_capitalist 36.131s vs 35.401s; blarglike 67.111s vs 66.600s; cavebots 74.782s vs 73.201s; off_line 57.759s vs 57.401s. There are zero observations after registration and no measurement, reward, attribution, or learning events. Discovery was accepted in three games; Cavebots also had an earlier empty/rejected discovery. The listed retained screenshots are early episode frames, not the late discovery frames, so they cannot confirm visual extraction quality.

**Cause assessment**

The first observed break is between accepted indicator registration and fresh measurement: registration arrives only after the observation loop has ended. The runtime calls ObjectiveRewardEngine.observe during observation processing, while accepted indicators are registered separately; no post-registration measurement is scheduled. Without a fresh measurement, later reward attribution and learning have no input. This explains the E10 evidence, though screenshot extraction accuracy and behavior on a run with observations after registration remain unconfirmed.

**Confidence**

High that the E10 run’s immediate blocker is late registration with no subsequent observation; medium that this is the general runtime root cause, pending a run or focused fixture that processes a fresh observation after registration.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F8", "F9"], "justification": "The observed failure is in V8.2’s indicator-to-reward and reward-to-learning path, which the roadmap assigns to F8/F9. It blocks validation of the reward foundation and its downstream dependencies. The evidence supports a current correction target at the version where the defect was observed; this proposal does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The late discovery screenshots referenced by temporary /dev/shm provenance were not available in the run artifact, and retained screenshots cover only early frames. Thus visual measurement validity, post-registration extraction behavior, reward attribution under a fresh observation, and downstream learning in a qualifying case are not confirmed. The investigation is incomplete on those points.

**Proposed change**

When an indicator is accepted, schedule extraction from the next fresh agent-visible observation and retain its timestamp, source region, confidence, and observation ID. If registration arrives after the episode’s final observation, explicitly record it as deferred/unmeasured instead of treating registration as operational evidence. Continue to emit a reward only for a valid confirmed change, attribute only when eligible physical dispatch evidence exists, and apply learning only when all configured confidence and provenance gates pass.

**Regression test**

Add deterministic tests for both timing cases: registration before another observation produces a fresh measurement; registration after the final observation produces an explicit deferred/unmeasured outcome. Then validate a controlled trace containing a visible indicator change and eligible physical dispatch, confirming one attributed reward and one learning update; replay the same reward ID and require zero duplicate updates. Keep evaluator data out of the agent path.

**Acceptance criteria**

For every accepted indicator followed by an applicable fresh observation, emit a measurement tied to that observation with finite value, confidence, timestamp, and source region; extraction latency p95 must be at most 0.020s. For each confirmed eligible change, emit one semantically valid reward and attribute it only to a recorded physical execution. Every eligible attributed nonzero reward must produce exactly one learning update, and replay must not duplicate it. If no post-registration observation exists, record the indicator as deferred and do not count it as measured. Offline progress alignment must use evaluator values only after gameplay and meet the V8.2 minimum of three pairs with directional agreement at least 0.5.

### V886-03 — Visual differences do not establish causal action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

E10 does not report confirmed entity/action relationships. Its objective and reward checks found no reward events, so objective-aligned action-effect evidence is unavailable.

**Source**

E10 checks V82-03 through V82-07 and per-game results; prior issue register V886-03

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**



**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence does not establish repeated, uniquely dispatched trials linked to tracked entity changes or objective reward; generic visual change cannot establish a causal effect.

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

### V887-01 — Objective indicator discovery does not yield healthy measurement and reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

E10 discovered four objective-linked indicators but recorded zero measurements, reward events, attribution records, or CPU learning updates.

**Source**

Read-only review of docs/roadmap.md V8.2 and E10 trace/ABTI evidence supplied in the request; implementation at harnesses/hybrid.py around the objective_reward_engine.observe() call and harnesses/rewards.py ObjectiveRewardEngine.record_executions(), observe(), and applicability/scheduling path. No files changed and no gameplay run.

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

In E10 all four episodes recorded accepted indicator discovery, while the supplied ABTI checks show zero measurements, reward events, attributed outcomes, and objective-reward learning updates. At decision processing, hybrid.py calls record_executions() and then ObjectiveRewardEngine.observe() for each observation; observe() schedules image extraction only when an indicator is applicable. In trace excerpts, lifecycle evidence remains uncertain throughout asteroid_capitalist and cavebots, blarglike remains at title/uncertain, and off_line enters recovery_exhausted. The benchmark reports zero active gameplay in all four. The excerpts show regular agent decisions, so the call site itself is reached. However, the question asks where the pipeline stops in each game, and the available trace excerpt does not expose the indicators' applicability rejection reasons or extraction task outcomes per episode. I did not inspect the discovery proposal payloads, selected discovery screenshots, or complete relevant measurement intervals, so I cannot confirm whether applicability filtering prevented scheduling or extraction ran and failed.

**Cause assessment**

Best-supported diagnosis is that the pipeline stops before usable measurement, at indicator applicability or asynchronous extraction. The implementation gates scheduling via _applicable(), and only produces measurements when a pending extraction task completes on a later observe() call. Lifecycle instability is a plausible shared contributor, but the reviewed code does not categorically exclude uncertain state from extraction, and no per-indicator skip/failure evidence was established. Therefore the exact per-game stop point is unresolved.

**Confidence**

Low to moderate: strong evidence that measurement is the first absent stage, but insufficient evidence to distinguish applicability rejection from missing/failed extraction in each game.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "E10 confirms zero measured indicators and zero downstream reward/learning records after discovery; this is an observed defect in the V8.2 capability exercised by the current V8.8.9 runtime. The V8.2 roadmap explicitly owns indicator extraction, reward attribution, and optional CPU learning. The exact per-game implementation branch remains unconfirmed, so this is a correction proposal rather than a persistent register update.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The relevant skipped-measurement and extraction telemetry was not established from the reviewed evidence, and the provided issue package omits source_excerpt. Without the full indicator definitions and their immediately subsequent observation intervals/screenshots, applicability rejection versus extraction failure cannot be resolved per game. Roadmap association is supported as V8.2.

**Proposed change**

Retain per-indicator, per-observation telemetry for applicability decision and reason; record scheduling, completion, extraction validity/confidence, and task exception for every discovered indicator. Then correct the specific observed branch: ensure discovered indicators’ objective/lifecycle/anchor conditions match their intended visible use, or repair extraction method/region parameters when scheduled tasks fail. Preserve timestamp/scene provenance and existing physical-dispatch attribution gates; do not infer evaluator score as a gameplay signal.

**Regression test**

Read-only evidence is insufficient to nominate a confirmed failing branch. After correction, replay the captured screenshot/action fixtures through extraction and attribution tests, asserting for each applicable indicator: scheduled task completes, finite measurement with confidence and source region is emitted, confirmed change yields one bounded reward event, attribution references eligible physical dispatch IDs, and exactly one CPU update occurs only when learning eligibility passes. Then evaluate per-game traces for explicit skip/schedule/complete/fail counts and no silent gaps.

**Acceptance criteria**

For each of the four games, every discovered indicator has an explicit applicability outcome per observation; applicable observations schedule extraction and resolve to a valid measurement or a recorded failure reason. At least one controlled fixture per intended indicator demonstrates a stable measurement transition, bounded reward classification, dispatch-backed attribution where action-dependent, and exactly one eligible learning update. No duplicate updates; evaluator-only values remain excluded from gameplay.

### V887-04 — Validated objective and actionable guidance initialize too slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

E10 validated objective delays were 20.2, 30.6, 22.6, and 33.2 seconds; actionable guidance delays were 20.2, 30.6, 22.6, and 33.2 seconds. Each exceeds the corresponding 15-second objective or 20-second guidance target.

**Source**

E10 check E-05; prior issue register V887-04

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

Validated objective and actionable guidance initialization exceed the recorded timing targets in every game.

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

### V889-04 — Action errors and request/proposal terminal states remain unreconciled

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

E10 recorded four action execution errors. R-07 found eight unmatched requests or proposals lacking acceptance, rejection, or expiry terminal states; R-11 also found one fewer lifecycle sample than decision per game. Trace persistence itself had no drops or write errors.

**Source**

E10 checks R-05, R-07 and R-11; prior issue register V889-04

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

The trace contains execution errors and incomplete lifecycle reconciliation despite clean trace persistence. Evidence does not identify the specific runtime cause of each error or missing terminal.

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

### V889-05 — Strategic initialization and recommendation outcomes remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

E10 found strategic initialization delays above target in all games and zero guidance-followed-by-attributed-progress associations across 313 applicable guidance events. This is temporal association evidence only, with no causal claim.

**Source**

E10 checks E-05 and E-06; prior issue register V889-05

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

The run provides no attributable outcome evidence for strategic guidance and shows late initialization. It does not distinguish a recommendation-quality gap from lack of opportunities, action execution, or attribution evidence.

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

### V81-02 — Decision boundary overruns and CPU/visual-recognition latency

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; prior evidence also includes Asteroid Capitalist

**Evidence**

E10 recorded no missed decision boundaries, but Cavebots recognition/CPU timing attribution remains unresolved in prior evidence. The current benchmark ended early across all games, so absence of missed boundaries does not establish resolution.

**Source**

Read-only evidence from E10 and E09 Cavebots trace.jsonl and trace_metrics.json, the retained E10 startup screenshot frame_00000004.jpg, `gga/gga_benchmark.py` boundary-event emission, `harnesses/hybrid.py` phase timing instrumentation, `tools/abti/scheduling.py` attribution, and the V8.1b issue evidence in `data/experiments/V8.1b/20261202_1214/abti/improvements.md`.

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

E10 Cavebots has 366 observations and decisions over 73.2 seconds, with zero `runtime.missed_decision_boundaries` events. E09 Cavebots likewise has zero missed boundaries across 186 decisions over 37.2 seconds. These runs ended well before the configured 300 seconds, so they do not establish whether misses recur in a complete benchmark. In E10, recorded Cavebots decision-phase times across 365 timed decisions were: CPU assessment/selection mean 7.976 ms, p95 15.401 ms, max 18.994 ms; visual-signature recognition mean 1.045 ms, p95 1.916 ms, max 3.091 ms; total hybrid decision mean 9.792 ms, p95 17.533 ms, max 23.735 ms. No phase approaches the 200 ms decision interval in these samples. The retained screenshot shows the Cavebots title screen with PLAY visible, consistent with startup lifecycle uncertainty; it does not reveal a boundary overrun.

**Cause assessment**

No recurring boundary miss or phase-level overrun is evidenced in the available E09/E10 Cavebots intervals. E10 CPU assessment/selection is the largest measured decision phase, but its maximum was 18.994 ms; recognition was substantially smaller. Attribution of historical missed boundaries remains unresolved because the current complete-benchmark condition was not met and the prior skipped-boundary attribution cannot be inferred from these partial runs.

**Confidence**

High for the reported E09/E10 interval counts and timings; insufficient for recurrence in a complete benchmark or for assigning historical skipped boundaries to a specific phase.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The authoritative roadmap explicitly retains V81-02 as an investigation associated with V8.1. Available newer traces provide useful partial non-recurrence and phase timing evidence, but neither is a complete benchmark, so the stated investigation question and acceptance remain open. This is a proposed classification only; it does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

Complete-benchmark recurrence and the phase attribution for earlier missed boundaries remain unconfirmed. The retained screenshot is a startup frame and cannot establish whether the initial visual state or later CPU assessment contributed to missed boundaries.

**Proposed change**

No code correction is justified by these partial intervals. For a conclusive investigation, use the next complete 300-second benchmark trace to reconcile every `runtime.missed_decision_boundaries` event with its adjacent observation-timing spans and `previous_decision_processing_phases_s`; report any missed deadline lacking a phase overlap as unresolved. The existing instrumentation already records the phase timing needed for this comparison.

**Regression test**

No gameplay or tests were run. Read-only trace analysis found E09: 186 Cavebots decisions over 37.2 s, zero missed boundaries; E10: 366 decisions over 73.2 s, zero missed boundaries. E10 decision-phase metrics: CPU assessment/selection 7.976 ms mean / 15.401 ms p95 / 18.994 ms max; visual recognition 1.045 / 1.916 / 3.091 ms; total hybrid 9.792 / 17.533 / 23.735 ms.

**Acceptance criteria**

Complete a full 300-second benchmark and account for every skipped boundary from trace evidence. For each missed deadline, identify overlapping recorded decision or runtime phases, or explicitly label its attribution unresolved. Do not claim resolution from a partial run; for any speedup claim, demonstrate a measurable reduction in missed-boundary count against a comparable baseline.

### V81-06 — Rejection cues do not yet demonstrate target-specific penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

E10 reported zero action rejections in every game, and E-03 had zero rejection cues, so there was no opportunity to verify cue attribution or penalty effects. Prior register evidence says the implementation remains open pending a fresh runtime onset.

**Source**

E10 per-game action rejection results and check E-03; prior issue register V81-06

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**



**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No rejection onset occurred in E10; whether target-specific penalty attribution works remains untested.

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

### V883-02 — Lifecycle confirmation must remain fresh across episodes

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line and cross-game runtime

**Evidence**

E10 shows lifecycle uncertainty or recovery exhaustion across all games and no recognized signatures; it does not identify whether stale cross-episode OCR evidence contributed.

**Source**

E10 lifecycle results; prior issue register V883-02

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Freshness across episodes was a previously observed risk. E10 provides no specific stale OCR event or evidence confirming the correction.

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

### V887-02 — Strategic guidance initialization is slow and shows no attributable progress association

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5, F7, F9

**Affected games**

All four games

**Evidence**

E10's validated objective delay was 20.2–33.2 seconds and actionable guidance delay was 20.2–33.2 seconds across all games, exceeding the 15-second objective and 20-second guidance targets. Among 313 applicable guidance events, none was followed by attributable progress within the 20-second window; the check explicitly makes no causal claim.

**Source**

E10 checks E-05 and E-06; prior issue register V887-02, V887-03 and V887-04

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

Slow validated objective and guidance initialization is evidenced. The lack of temporal progress association does not establish whether request scheduling, guidance quality, or execution explains absent progress.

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

### V887-03 — Persistent strategic guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E10 recorded 313 applicable guidance events and no attributable objective progress association; F9-05 passed contextual retention and reuse integrity. No causal effectiveness conclusion is supported.

**Source**

E10 checks E-06 and F9-05; prior issue register V887-03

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

Contextual retention and reuse events are present, but evidence does not show that guidance drives objective progress or identify whether guidance replacement, expiry, or execution limits effectiveness.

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

### V889-01 — CPU action trials are repeatedly cancelled

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

E10 recorded 495 cancelled and 393 completed terminal action executions, a 55.7% cancellation fraction. The current register says the earlier stagnation-driven cancellation defect was corrected in code, but live confirmation was pending; E10 does not link cancellations to stagnation.

**Source**

E10 check R-13 and action-execution results; prior issue register V889-01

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

Action executions are frequently cancelled, but the supplied evidence does not establish that the historical stagnation cause persists or that these cancellations impair gameplay.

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

### V81-03 — Score regressions against the V8.1b reference

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots, Off Line

**Evidence**

E10's partial aggregate is 0.027287, compared with 0.168956 for V8.1b; per-game drops are 0.069444 for Asteroid Capitalist, 0.438333 for Cavebots, and 0.058899 for Off Line. The runs are marked incompatible because E10 is incomplete and capability-incompatible.

**Source**

E10 reference comparison and regression list; prior issue register V81-03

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

The evidence establishes lower scores in this partial run but cannot attribute the differences to a cause or support a matched comparison.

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
