# Improvements

**Counts by category**

CAPABILITY_GAP (2), INVESTIGATION (3)

**Counts by severity**

high (4), medium (1)

**Counts by target version**

Unresolved (2), V8.2 (1), V8.8.5 (2)

## Current-version corrections

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line; prior evidence also includes Asteroid Capitalist

**Evidence**

Current run reported lifecycle uncertainty for 99.5% of Blarglike and 100% of Cavebots, and recovery exhaustion for 98.6% of Off Line. Off Line had three confirmed lifecycle dispatches but no successful transition. Its final retained frame shows active play and score 39, but does not establish when the transition occurred. Prior evidence includes stale lifecycle OCR across episodes (V883-02).

**Source**

Read-only review of V8.8.5 episode traces and the three referenced retained screenshots; lifecycle implementation in harnesses/lifecycle.py (freshness and source identity checks, retry cap, ownership timeout, and exhaustion handling) and arbitration in harnesses/hybrid.py; authoritative V8.8.5 scope in docs/roadmap.md. No gameplay or tests were run.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**



**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.5 run, Blarglike’s initial retained frame shows a loading screen; its lifecycle event records capture=None and uncertain timestamp metadata, and the trace never records confirmed active play. Cavebots’ retained initial frame shows its PLAY menu; the lifecycle event classifies state as uncertain with no positive gameplay evidence, while the agent continues ordinary CPU decisions. Off Line’s initial frame visibly says “press space to start.” The trace dispatches Space three times, reaches recovery_exhausted at 4.4 s, then returns to ordinary CPU actions; its final active-play appearance and score do not identify when the transition occurred.

**Cause assessment**

Fresh-evidence confirmation is implemented but not demonstrated by this run: the lifecycle trace repeatedly lacks capture timestamps, and Blarglike/Cavebots do not produce an applicable positive active signature or fresh gameplay HUD evidence. Bounded retries and CPU fallback are implemented and observable: Off Line exhausts its lifecycle retries after three dispatches, then gameplay decisions continue; uncertain Cavebots decisions also continue without lifecycle ownership. Whether fresh evidence would confirm active play in a live run remains unresolved.

**Confidence**

High that recovery is bounded and CPU decisions continue after uncertainty/exhaustion; low that active confirmation works in current runtime, because the required fresh, applicable evidence is absent from these trace intervals.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The issue remains open because the benchmark does not confirm active play from fresh evidence. The trace does show bounded lifecycle retries and ordinary CPU fallback, but these partial results do not satisfy the active-confirmation requirement. V8.8.5 explicitly covers lifecycle evidence correctness for F2/F7; this is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The recorded capture metadata is absent or uncertain in key trace evidence, and available screenshots cover only selected frames. The trace and screenshots cannot determine whether other observations had valid fresh active evidence or when Off Line transitioned. No live confirmation was available; this investigation is incomplete.

**Proposed change**

Propagate reliable capture timestamps, episode/scene/frame identity, and screenshot evidence into each lifecycle observation and recognition result so current active signatures or HUD evidence can pass the freshness checks. Retain the three-attempt recovery bound and verify that uncertainty or exhaustion yields to ordinary CPU decisions. Do not treat score progression or a late frame alone as transition confirmation.

**Regression test**

Acceptance requires a gameplay run with per-decision fresh source metadata: positive active evidence must transition the manager to active only when its capture is from the current episode and is at or after the latest lifecycle dispatch; delayed/stale evidence must not confirm. With visible applicable recovery instructions, recovery must dispatch no more than three attempts and then yield to ordinary CPU decisions if unresolved. In uncertain state, ordinary CPU decisions must continue and lifecycle ownership must not persist beyond the configured 5-second limit. Record these outcomes in trace evidence.

**Acceptance criteria**

The supplied run confirms bounded recovery and CPU fallback, but fails to establish fresh-evidence active confirmation. Reopen confirmation only after a run records source capture identity/timestamps and a verified active transition under the freshness rule. Do not infer Off Line’s transition time from the final frame or score.

## Future roadmap capabilities

### V883-01 — Objective indicator discovery and reward pipeline not demonstrated

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

The run recorded zero indicator discovery events and no reward events or learning updates, so registration, measurement, attribution, and learning were not demonstrated. Prior source inspection found that the response adapter omitted progress_indicators, preventing proposals from reaching registration; offline replay accepted 33 of 52 proposals, but did not prove production-path reward effects.

**Source**

Read-only inspection of the V8.8.5 per-episode `trace.jsonl` files, including `strategy.objectives`, raw structured `model.response` records, `capability.validation_failed` events, and the absence of `reward.indicators_discovered`, measurement, reward, and learning events; registration validation in `harnesses/rewards.py` and `harnesses/hybrid.py`; V8.2 scope and acceptance in `docs/roadmap.md`. No gameplay was run and no files were changed.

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

The V8.8.5 benchmark does not demonstrate the requested end-to-end path. All four episodes have committed objective models, but none registered an indicator or recorded a reward or learning update. Indicator discovery ran repeatedly and produced proposals: for example, Asteroid Capitalist proposed IDs `maximize_kill_dollars` and `stay_alive`, while its accepted objective model uses `survive_and_kill` and `start_game`. Blarglike also proposed a HUD region `[0.4, 0.375, 0.62, 0.42]`, which extends beyond normalized screenshot bounds. Cavebots had both empty proposals and nonempty proposals. The trace records a generic “no valid visible indicators” failure, obscuring per-indicator rejection reasons. The run’s discovery response records identify screenshot frame IDs, but the corresponding image files were not present at the expected retained paths, so visual claims could not be checked against those exact images.

**Cause assessment**

Confirmed contributing cause: proposed indicator objective IDs and regions can violate the strict registration contract, leading to rejection before registration. For example, Asteroid Capitalist’s `maximize_kill_dollars`/`stay_alive` IDs do not match accepted objective IDs; the cited Blarglike region exceeds the screen bounds. Empty responses also occurred. The artifacts do not allow attributing every failed attempt to a specific validation rule or confirming whether all proposals were unsuitable for their source screenshots. With no registered indicators, downstream extraction, reward attribution, and learning had no eligible input. This is a demonstrated production-path failure, but not a complete diagnosis of every failed discovery attempt.

**Confidence**

High that objective models were committed in all four games and that no indicator registration, reward event, or applied learning update occurred. High that at least some nonempty proposals failed objective-ID or region validity. Medium on those being the dominant causes across the run; exact image verification and per-attempt validation details are unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "V8.2 is the authoritative milestone for objective reward extraction and its learning foundation. The benchmark confirms that the production path did not accept indicators or demonstrate downstream reward learning; malformed proposals show a concrete contract failure. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The exact retained screenshots for the cited response frame IDs were unavailable at their expected evidence paths. Empty versus invalid proposals cannot be fully apportioned across all discovery requests because the trace reports a generic failure rather than each proposal’s validation error. The investigation therefore does not confirm a single cause for every failure or demonstrate a successful downstream chain.

**Proposed change**

Keep strict objective-ID, provenance, and normalized-region validation. Give discovery requests the accepted objective IDs explicitly and require proposals to use those IDs; reject or correct out-of-bounds regions before registration only when the source screenshot supports the correction. Emit per-proposal validation reasons, accepted IDs, empty-response outcomes, and source observation/frame references in the trace. Preserve the image for any proposal used to establish objective registration, then verify extraction, physical-dispatch attribution, and the resulting applied update through their linked event IDs.

**Regression test**

No tests or gameplay were run. Read-only artifact checks found zero accepted indicators and zero reward or learning events. Representative raw responses contain an objective-ID mismatch and an out-of-bounds region; exact screenshot verification and complete per-attempt rejection accounting remain unavailable.

**Acceptance criteria**

On a subsequent standard four-game run, reconcile every discovery request as explicitly empty, rejected with a per-indicator reason, or accepted. For each game with a visible measurable progress indicator, demonstrate at least one accepted indicator tied to a committed objective and source screenshot, then a valid measurement and reward. For an attributed reward, show its eligible physical dispatch and exactly one corresponding applied learning update. Keep unsupported or unavailable indicators as explicit empty outcomes; do not infer learning from evaluator-only scores.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-06 — Rejection cues remain unattributed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Three rejection cues in the current run were unattributed (unattributed fraction 1.0). No action rejections were counted in the per-game summary, so the run does not demonstrate target-specific penalties or changed CPU selection. Prior evidence recorded recognized cues without resulting penalties; cue onset and competing eligible actions have made attribution uncertain.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl`, the retained screenshot `.../evidence/frame_00003240.jpg`, and the cue attribution path in `harnesses/hybrid.py` around `causal_boundary_valid` and `collect_eligible_dispatches`. The penalty and counterfactual selection paths are in `harnesses/cpu/adaptive_explorer.py`. Roadmap association checked against `docs/roadmap.md` V8.3.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.3 — Contextual learning and active mechanics discovery

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Read-only trace inspection found two `perception.action_rejection_cue` events in the Cavebots episode, while the supplied ABTI summary reports three. At observation 1082, the cue describes a defeat screen and explicitly says no action is identified; the trace marks it unattributed. At observation 1383, the retained screenshot shows “Error: can’t dig here” and “Unreachable block,” and the cue text identifies a `click_hold` at (800, 562.5). However, that cue’s capture timestamp is marked uncertain, and the trace lists 18 candidate physical dispatches spanning observations 1361–1381. No attributable rejection, penalty, or rejection-driven next CPU selection appears in the inspected evidence. The screenshot supports a rejection and apparent target, but not a unique causal dispatch.

**Cause assessment**

The runtime deliberately treats uncertain cue capture ordering as an invalid causal boundary, so it will not penalize an action. For the actionable-looking cue at observation 1383, timestamp uncertainty and multiple eligible dispatches prevent the one-dispatch uniqueness check from succeeding. The defeat-screen cue is also not evidence of a specific rejected action. The third cue in the supplied summary is not present as a raw cue event in the inspected Cavebots trace, leaving the evidence count unresolved.

**Confidence**

Medium for the immediate cause of non-attribution: the code explicitly blocks attribution when cue timestamp uncertainty is true, and the trace records that condition. Low for whether timestamp uncertainty alone explains all three reported cues, because only two raw cue events were found and no penalty-to-selection chain was observed.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The unresolved question concerns whether attributed rejection feedback changes contextual CPU action selection, which falls under V8.3 in the authoritative roadmap. Current evidence does not establish the runtime effect, so retain the investigation and progression block. This is a proposal only and does not update the persistent register.", "roadmap_milestone": "V8.3 — Contextual learning and active mechanics discovery", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied ABTI count says three cue onsets, but only two raw cue events were found in the Cavebots trace. The first cue is a defeat-screen message rather than an action-specific rejection; the second has an uncertain capture timestamp and many candidate dispatches. The unavailable third event and absence of a penalty/selection chain prevent a complete answer to whether a fresh cue can be uniquely linked and change the next CPU choice.

**Proposed change**

Preserve conservative attribution. For a future fresh cue, use a reliably ordered cue capture timestamp and retain the cue screenshot plus the physical dispatch records in the same trace. Resolve the cue against the dispatch that matches its visible action and target region; apply one penalty only if the eligible dispatch set is unique. Then record the penalty reference and the next eligible CPU selection with a no-penalty counterfactual. Treat end-of-battle summaries without an identified action as unattributed. Reconcile the reported three cues against raw trace events before drawing a run-wide conclusion.

**Regression test**

No gameplay or tests were run, as requested. Existing deterministic coverage is described in the supplied register evidence, but it does not establish the fresh runtime chain. The raw trace currently has two cue events, both unattributed; no target-specific penalty or changed next CPU choice is evidenced.

**Acceptance criteria**

On a fresh runtime cue with reliable capture ordering and one matching physical dispatch/target, trace exactly one cue-to-dispatch-to-execution-to-penalty chain; apply exactly one target-specific 0.8 penalty; apply no penalty to unrelated candidates; do not add another penalty while the cue persists; and show the next eligible CPU choice differs from the recorded no-penalty counterfactual. Also reconcile the raw cue-event count with ABTI’s cue count. Until these checks are evidenced, the investigation remains open.

### V81-02 — Decision-boundary overruns in Cavebots

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

Run 20261203_2048 missed 79 decision boundaries: 46 overlapped visual recognition, 31 CPU assessment/selection, and 2 overlapped both. Earlier V8.1 findings also recorded overruns. Recognition optimizations were made after this run, but their runtime effect and the CPU-phase contribution remain unmeasured.

**Source**

Read-only inspection of the Cavebots trace and trace metrics under data/experiments/V8.8.5/20261203_2048, data/experiments/V8.8.4/20261203_2006, and data/experiments/V8.1b/20261202_1214; phase instrumentation in harnesses/hybrid.py around lines 4080–4100; V8.8.5 scope in docs/roadmap.md around lines 389–396. The provided ABTI R-04 attribution identifies the 46/31/2 overlap counts. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**



**Target version**

V8.8.5

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In V8.8.5 Cavebots, the saved trace records 79 missed decision boundaries across 56 events. The provided ABTI attribution divides them into 46 recognition overlaps, 31 CPU-assessment/selection overlaps, and 2 overlapping both. At the reported late interval, observation 1352 took 0.190140 s in CPU assessment/selection and 0.181424 s in visual-signature recognition (0.372188 s combined), exceeding the 0.2 s decision cadence and overlapping two boundaries. Across recorded decisions, phase means were 0.0151 s CPU and 0.0092 s recognition; maxima were 0.2149 s and 0.2028 s. V8.8.4 recorded 44 missed boundaries, with corresponding phase means 0.0103 s and 0.0044 s. These are descriptive run-to-run comparisons, not controlled timing measurements. V8.8.5 Cavebots reached a best score of 92, reset around 218.7 s, and ended at 80; V8.8.4 ended at 135 and V8.1b at 296. The runs differ in code/configuration and gameplay trajectory, so those score differences do not establish timing causality.

**Cause assessment**

Both CPU assessment/selection and visual-signature recognition still contribute to missed boundaries after the reported recognition changes. Individual phase records show that either can be substantial, and their combined work can exceed the 0.2 s cadence. The available cross-run timing and score records do not establish that recognition changes caused the timing differences or that timing explains Cavebots score behavior. The specific internal cost drivers and score impact remain unconfirmed.

**Confidence**

Moderate for identifying CPU assessment/selection and visual-signature recognition as continuing contributors, based on per-decision phase timing and persisted boundary attribution. Low for attributing score behavior to those timings: there is no controlled comparison or per-boundary causal score evidence.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The evidence answers which phases still overlap missed boundaries, but does not resolve phase-level cost drivers or explain score behavior. The authoritative roadmap assigns V8.8.5 lifecycle correctness and ABTI evidence reliability, explicitly without gameplay validation; no supported milestone association for this unresolved performance/score investigation is established.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

Incomplete: determining whether timing changes explain score behavior requires matched repeated gameplay evidence, which was unavailable and outside this read-only investigation. Memory context was also consulted for the prior caution against inferring causes from recognition matches alone.


**Proposed change**

For a performance claim, separately profile CPU assessment/selection and visual-signature recognition under matched Cavebots conditions, then optimize only the measured dominant cost. Preserve per-phase timings and the existing per-boundary attribution; record controller/action behavior and score progression so timing effects can be distinguished from strategy and score resets. The current evidence alone does not justify a specific implementation change.

**Regression test**

On a future authorized, matched Cavebots comparison, record each decision’s CPU and recognition phase durations, missed-boundary count and attribution, score progression/resets, and final score. Compare identical game set, seed, duration, agent/model configuration and code except for the targeted change. Do not infer a timing speedup from a score change or a score effect from fewer missed boundaries without repeated controlled runs.

**Acceptance criteria**

For every missed boundary, retain an explicit phase attribution or mark it unresolved. To claim a speedup, demonstrate reduced phase latency and fewer missed boundaries in matched runs against the baseline. To claim that timing explains score behavior, additionally show a repeatable score improvement under the same controlled comparison; otherwise document the score relationship as unresolved. The current investigation cannot meet the score-causality criterion.

### V81-03 — Score regression against compatible benchmark

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots; aggregate benchmark

**Evidence**

Against compatible V8.8.4, aggregate score fell from 0.0709691546 to 0.0638227595; Cavebots fell from 0.225 to 0.1533333. The other games improved. This is a single-run comparison and does not establish cause or significance. The V8.1b comparison is historical context and is not compatible.

**Source**

Benchmark comparison and regression records in supplied run evidence; issue register V81-03.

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

Unknown. Available evidence does not establish whether the Cavebots change relates to runtime timing, action choices, or another cause.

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
