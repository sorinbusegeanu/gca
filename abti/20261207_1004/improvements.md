# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (7), INVESTIGATION (8)

**Counts by severity**

critical (2), high (14), medium (4)

**Counts by target version**

Unresolved (1), V8.1 (4), V8.2 (2), V8.8.3 (4), V8.8.6 (2), V8.8.7 (2), V8.8.9 (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-02 — Lifecycle confirmation and recovery behavior need live validation

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games historically; Off Line in this run

**Evidence**

Lifecycle telemetry reports 21.21% title and 78.79% active state, but this run alone does not establish that post-input visual confirmation, bounded recovery, and CPU fallback under uncertainty work as intended across games. The issue register explicitly leaves live validation pending.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_1004/episodes/20261207_1004_r01_01_off_line_off_line/trace.jsonl, official_runtime/.../off_line/steps.jsonl, and lifecycle transition logic in harnesses/lifecycle.py. No unrelated benchmark metrics were used.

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

The current artifact contains only Off Line, and ABTI marks benchmark configuration B-01 FAIL because the declared four-game profile ran only Off Line. In its trace, the initial title observation led to a physically dispatched Space input at 0.6 s. Later agent decisions report active gameplay; a sampled decision at 59.8 s uses CPU selection with lifecycle state active and cpu_suppressed_by_lifecycle=false. Lifecycle recovery requests completed, but the supplied evidence does not establish bounded recovery behavior across the four affected games or CPU decisions specifically during uncertainty in all of them. No retained screenshot interval or reference artifact examined here closes that gap.

**Cause assessment**

The investigation is limited by missing cross-game evidence in the current standard run. The Off Line trace provides partial evidence of startup input and subsequent CPU operation, but the run cannot confirm the requested behavior across all affected games.

**Confidence**

High that the requested all-games confirmation is unavailable from this run; low on whether the lifecycle behavior is correct across games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The requested live validation remains incomplete, and the supplied authoritative roadmap association is not supported by the inspected evidence. No persistent register update is proposed or made.", "roadmap_milestone": "Unresolved", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The relevant post-input screenshot intervals and the retained V9 and F02 trace evidence were not fully established in this pass. The current artifact has no episodes for the other three games, so cross-game confirmation is unavailable.

**Proposed change**

Use the existing lifecycle policy that waits for fresh visual confirmation after lifecycle inputs, caps retries before marking recovery exhausted, and leaves ordinary CPU decisions enabled when lifecycle ownership does not require an intervention. Confirm these behaviors with retained trace intervals from each affected game; avoid treating state percentages or completed strategic requests as proof of confirmation or bounded recovery.

**Regression test**

Measurable acceptance: in standard runs covering Asteroid Capitalist, Blarglike, Cavebots, and Off Line, each dispatched lifecycle input has a fresh post-input observation with an explicit active confirmation or a recorded bounded retry/exhaustion outcome; every recovery sequence terminates within its configured retry/deadline bound; and CPU decisions execute during uncertain intervals when lifecycle control does not own the action slot. Report per-game event counts and trace references. No gameplay was run for this investigation.

**Acceptance criteria**

Not yet met: the current run covers one game, so the all-affected-games question remains unresolved. Existing evidence supports that Off Line reached active gameplay and ordinary CPU decisions can run after lifecycle ownership ends, but does not confirm bounded recovery or CPU behavior during uncertainty across all four games.

### V81-05 — Lifecycle confirmation and recovery exhaustion remain open across prior runs

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games historically, especially Off Line

**Evidence**

The current Off Line trace contains active lifecycle time and no recovery exhaustion, but does not validate the full acceptance criteria across affected games. Prior register evidence includes zero confirmed active gameplay in an earlier run and near-total Off Line recovery exhaustion; later code changes remain pending successful benchmark validation.

**Source**

Run 20261207_1004, lifecycle state and checks E-01/E-02; issue register V81-05

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical lifecycle evidence did not reliably confirm active play or recover from unresolved title states, and the correction has not been validated under the required multi-game conditions.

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

### V81-06 — Rejection cues lack live confirmation of target-specific penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots historically; no rejection cues in this Off Line run

**Evidence**

This run records zero action rejections and no qualifying rejection cues, so it cannot validate penalty attribution or changed selection. The register records prior rejection matches without penalties and says a fresh runtime onset is still needed.

**Source**

Run 20261207_1004, checks E-03 and R-12; issue register V81-06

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

A fresh, uniquely attributable rejection onset has not been observed through the complete runtime chain from cue to target-specific penalty and subsequent selection.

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

### V883-01 — Objective and indicator discovery requires benchmark verification

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games historically; Off Line in this run

**Evidence**

This run has zero indicator discovery events and no downstream measurements or reward records. The prior register describes implementation corrections but leaves benchmark verification pending.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_1004/episodes/20261207_1004_r01_01_off_line_off_line/trace.jsonl and ABTI checks V82-01–V82-10; data/experiments/V9/20261206_local-score-validation2 episode traces; harnesses/rewards.py and the indicator registration/measurement path in harnesses/hybrid.py; docs/roadmap.md V8.2 status and acceptance notes.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The current V10.2 run is not a complete benchmark: it contains only Off Line, and ABTI reports the expected four-game profile mismatch. The objective was committed at observation gga-1:off_line:412, about 41.0 seconds into the 60-second episode; there are no indicator discovery, measurement, objective reward, or objective reward learning events in its trace. The retained four-game V9 run accepted objective-linked indicators in all four games (2–4 per game, zero rejections). It recorded no indicator measurements except two Off Line skips because the lifecycle was title, and no attributed objective reward or objective reward learning events. Thus valid objective and indicator registration are demonstrated; downstream measurement, attribution, and learning are not.

**Cause assessment**

The available artifacts do not establish an end-to-end pipeline failure. In the current run, objective commitment came late and discovery was never recorded. In the four-game reference, discovery succeeded, but downstream measurements and learning were not evidenced; the Off Line measurement attempts were explicitly skipped in a non-applicable title state. Whether eligible active observations fail extraction or are simply absent from the retained evidence remains unresolved.

**Confidence**

High that objective initialization and indicator acceptance work in the retained four-game run; high that attributed measurements and objective reward learning were not demonstrated there; low on the underlying downstream runtime cause.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The trace confirms indicator registration but does not resolve downstream measurement, attribution, or learning behavior. The authoritative roadmap associates objective-aligned reward extraction with V8.2 and records gameplay acceptance as pending. This is a proposed classification only; it does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The V9 retained benchmark is the only complete four-game evidence inspected. It proves discovery acceptance, but not successful downstream extraction or reward learning. The current V10.2 Off Line episode is too short and objective commitment too late to verify indicator discovery. A complete benchmark with retained eligible active observations and downstream trace evidence is still required.

**Proposed change**

No code correction is justified by these artifacts alone. For verification, run the authorized standard four-game benchmark with sufficient active gameplay after objective commitment, then trace the discovery-to-measurement-to-attribution-to-learning chain. If eligible active observations still produce no measurements, inspect the extraction scheduling and applicability gates in harnesses/rewards.py and harnesses/hybrid.py, using the first failed stage as the correction target.

**Regression test**

No gameplay or tests were run, per instruction. Existing evidence is insufficient to answer affirmatively that a complete benchmark produces attributed measurements and learning evidence.

**Acceptance criteria**

On a complete four-game benchmark, retain at least one valid objective-linked indicator discovery and one valid measurement from an applicable active observation in each game where the indicator is applicable; demonstrate at least one attributed objective reward referencing a physical execution and one corresponding applied learning update, with no invalid or duplicate updates. ABTI V82-01 through V82-07 should report PASS where exercised; document genuinely inapplicable cases explicitly.

### V883-02 — Cross-episode lifecycle OCR freshness requires live verification

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line historically; cross-game runtime

**Evidence**

This single-game episode does not exercise cross-episode or cross-game stale OCR conditions. The register records code changes rejecting stale and previous-episode OCR but leaves live verification pending.

**Source**

Run 20261207_1004, single-game configuration and lifecycle checks; issue register V883-02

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

The benchmark does not cover the episode-boundary conditions needed to verify OCR freshness isolation.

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

### V886-03 — Action effects are not confirmed against entity changes

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Off Line in this run; register scope is all games

**Evidence**

S-02 reports 30 confirmed player-identity observations and 297 spatial updates, but states that accuracy requires annotated fixtures. The run reports no tracked-entity/action-effect evidence establishing confirmed causal relationships. The issue register records no confirmed entity/action relationships in prior live traces.

**Source**

Run 20261207_1004, checks S-01 and S-02; issue register V886-03

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Input-grounded identity and spatial updates do not by themselves validate visual action-effect attribution or entity-state accuracy.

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

### V887-01 — Objective indicators do not yield valid measurements or reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line in this run; previously observed across all four games

**Evidence**

V82-01 reports zero indicator discoveries from zero discovery events. V82-02 through V82-10 report no measurements, rewards, attributed events, learning updates, or alignment pairs. These results show missing exercise/evidence in this subset, not a measured failure of each pipeline stage. The prior register records earlier runs with zero valid measurements, attributed rewards, or CPU updates and says live verification remains pending.

**Source**

Run 20261207_1004, checks V82-01 through V82-10; issue register V887-01

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The end-to-end objective indicator and reward-learning path lacks runtime evidence of valid discoveries, measurements, attribution, and applied learning.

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

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line in this run; previously observed across all four games

**Evidence**

E-05 reports a validated objective after 41.009 seconds and actionable guidance after 41.011 seconds, exceeding the 15-second objective and 20-second guidance targets. The initial objective was recorded at 41.212 seconds. The earlier register reports slow initialization across multiple games.

**Source**

Run 20261207_1004, checks F1-01, E-04, and E-05; issue register V887-04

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

Strategic requests and validation do not produce an actionable objective and guidance within the recorded targets.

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

### V889-03 — Objective indicator measurement and reward attribution need end-to-end validation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games historically; Off Line in this run

**Evidence**

V82-01 reports zero discovery events, V82-02 through V82-07 report zero measurement, reward, attribution, or learning records. The prior register records the implementation as unit-tested but end-to-end reward attribution remains live-unverified.

**Source**

Run 20261207_1004, checks V82-01 through V82-07; issue register V889-03

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run provides no end-to-end evidence that fresh indicator-specific visual anchors produce measurements and attributed reward updates.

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

### V889-05 — Tactical recommendations have no attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line in this run; register scope is all four games

**Evidence**

T-05 reports 134 recommendations, 29 that changed CPU decisions, and 87 dispatched, but zero outcomes. T-04 reports successful recommendation processing and capture-to-arbitration p95 of 0.807 seconds; these establish processing and influence, not benefit. The issue register says live effectiveness remains pending.

**Source**

Run 20261207_1004, checks T-04 and T-05; issue register V889-05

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

Tactical recommendations can change and dispatch decisions, but no attributed outcome evidence establishes whether those interventions help or harm.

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

### B-01 — Benchmark configuration does not match the standard four-game profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line only; benchmark configured one game instead of the four-game standard suite

**Evidence**

Check B-01 fails because the configured game list contains only off_line; the expected profile is Asteroid Capitalist, Blarglike, Cavebots, and Off Line. This is a 60-second custom subset, so its score and reference comparisons are not standard-version evidence.

**Source**

Run 20261207_1004, check B-01 and benchmark configuration

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The run used a custom one-game subset and 60-second duration while labeled benchmark version V10.2.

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

### V883-05 — Persistent rejection cue deduplication needs live verification

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

No rejection cues occurred in this Off Line run, so it cannot verify one-time cue/dispatch attribution or suppression of duplicate penalties. The register records implementation with benchmark verification pending.

**Source**

Run 20261207_1004, check E-03; issue register V883-05

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The benchmark did not exercise a persistent rejection cue after the deduplication change.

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

### V889-01 — Stagnation-driven CPU trial termination and action cancellation need live confirmation

**Category**

INVESTIGATION

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games historically; not established by this Off Line run

**Evidence**

This run recorded 37 completed programs, 1 interruption, and zero cancellation fraction among terminal executions (R-13). That does not exercise or clear the historical issue: the register records 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations in V8.8.8 A, with the correction awaiting live confirmation.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_1004/episodes/20261207_1004_r01_01_off_line_off_line/trace.jsonl`, the four episode traces under `data/experiments/V9/20261206_local-score-validation2/episodes/`, the Cavebots trace under `data/experiments/F02-20261205-startup-repaired-r2/episodes/`, `harnesses/cpu/adaptive_explorer.py` (trial interruption and trial-ending logic), and the V8.8.9 entry in `docs/roadmap.md`. No files were modified and no gameplay was run.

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

The supplied V10.2 run is a single 60-second Off Line episode, so it cannot establish behavior across all four games. Its trace records 10 `sustained_stagnation` trial interruptions, each after confirmed dispatch and about 0.80–0.81 seconds. The V9 four-game reference records 41 such interruptions: Blarglike 12, Off Line 12, Cavebots 8, and Asteroid Capitalist 9; each listed interruption followed confirmed dispatch after about 0.81–0.85 seconds. The V9 traces contain no cancellation records, so cancellation frequency is not established by those traces. The F02 Cavebots reference contains 19 stagnation interruptions and one recorded cancellation, explicitly attributed to `episode_end`.

**Cause assessment**

The implementation still treats sustained stagnation as a direct trial interruption once the recovery condition is met. In `AdaptiveExplorer`, recovery becomes active after 0.8 seconds, sets the interruption reason to `sustained_stagnation`, and ends the active trial. Therefore stagnation continues to terminate trials in the available live traces. Whether those trial endings repeatedly cancel physical actions cannot be confirmed from the V9 traces because they contain no cancellation records.

**Confidence**

High that stagnation-driven trial termination persists: it is visible in all four V9 reference games and in the current Off Line episode, and the inspected code implements that path. Low regarding repeated action cancellation: the available current and V9 trace evidence does not record cancellations sufficient to answer that part.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "V8.8.9 explicitly covers deferring stagnation-driven trial termination, maintaining action ownership for an evidence window, and full-trace cancellation reporting. Available four-game traces show stagnation interruptions remain present, while cancellation behavior remains unconfirmed. The issue therefore remains open pending attributable four-game confirmation.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied run is nonstandard and covers only Off Line. The V9 reference is the only available four-game trace set inspected here; its traces do not expose enough cancellation evidence to determine whether trial interruptions repeatedly canceled physical actions. The evidence confirms persistence of stagnation-driven trial termination but cannot settle the complete investigation question about cancellations.

**Proposed change**

Keep stagnation assessment in unified action arbitration and prevent it from ending a dispatched trial before its required evidence window. Preserve the dispatched input while collecting that window; only interrupt when arbitration confirms a supported replacement or other explicit interruption condition. Record a linked execution outcome and cancellation reason whenever ending a trial cancels an action, so trial termination and physical action cancellation can be assessed separately.

**Regression test**

For confirmation, capture standard runs for all four games with trial start/end, stagnation decision, physical dispatch, action completion/cancellation, cancellation reason, and linked trial/execution IDs. Check all relevant intervals rather than relying on aggregate terminal-execution counts.

**Acceptance criteria**

In a standard four-game run, stagnation alone must not end any dispatched trial before the configured evidence window; every trial end must have an explicit reason and linked execution outcome. Report counts by game for stagnation-driven trial endings and cancellations, with zero repeated stagnation-only early cancellations. Preserve enough trace data to verify each count and calculate its rate against dispatched trials/actions.

### V883-04 — Cavebots missed-boundary cause remains unmeasured

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The current run is Off Line and records no missed boundaries; it provides no new Cavebots phase evidence. The register reports earlier missed boundaries without phase spans, with later instrumentation awaiting benchmark evidence.

**Source**

Run 20261207_1004, check R-04 and configured game; issue register V883-04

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

No current Cavebots timing trace is supplied to identify the dominant source of missed decision boundaries.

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

### V886-01 — Objective reward influence on candidate selection remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

Off Line in this run; register scope is all games

**Evidence**

V82-06 records zero learning updates, and V82-10 records zero objective events and zero aligned pairs. The run therefore does not establish that objective reward influences selection or improves outcomes. The issue register says this remains open pending live reward-influence evidence.

**Source**

`harnesses/cpu/adaptive_explorer.py`: `apply_objective_reward`, `_score_candidate`, and objective/novelty/controllability component calculations. `docs/roadmap.md`: V8.2 acceptance criteria and V8.8.6 objective reward and candidate scoring description. Read-only inspection of the cited V10.2 ABTI checks and relevant V9/F02 trace fields; no gameplay or tests run.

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

The implementation has a separate objective reward path: valid rewards update per-candidate, per-context objective statistics in `apply_objective_reward`, and `_score_candidate` reads those statistics into an `objective_exploitation` term. Novelty and controllability are computed separately. The V10.2 run reports zero objective reward events, learning updates, and aligned pairs. The retained V9 and F02 traces inspected likewise show no objective reward events or updates; F02 records internal novelty/controllability updates, which do not establish objective reward influence. No relevant screenshots showing measured objective changes were available in the supplied issue evidence.

**Cause assessment**

The code permits objective reward to influence candidate scores independently of novelty and controllability, but no inspected run contains a valid attributed reward followed by a score or selection change. Thus the investigation cannot confirm the behavior in live execution. The evidence points to a validation gap, not a demonstrated scoring defect.

**Confidence**

High that the implementation has a distinct objective score component; insufficient to confirm it changes candidate selection after valid reward measurement and attribution.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "V8.8.6 is the authoritative roadmap section that explicitly states objective reward can rank candidates independently of visual trial counts and documents related scoring regressions. Its benchmark evidence still reports zero valid attributed objective rewards or CPU reward updates, leaving this issue unresolved. Classification is a proposal only and does not modify the persistent register.", "roadmap_milestone": "V8.8.6", "severity": "high", "target_version": "V8.8.6"}

**Remaining uncertainties**

No live valid reward-to-selection example was found. The supplied issue evidence lists no screenshots, and the inspected retained traces do not establish objective reward measurements or learning. Therefore it remains unknown whether a valid reward changes actual selection at runtime, or whether broader gameplay outcomes improve.

**Proposed change**

No code correction is justified by the available evidence. To resolve the question, capture a controlled trace with at least one valid, physically attributed objective reward and the candidate score components before and after its application. Hold the candidate set, context, novelty, controllability, and other preferences fixed in a paired scoring comparison; show that changing only the objective reward changes the ranking or selected candidate. Preserve the reward event, learning update, score rows, and selection result with linked IDs.

**Regression test**

Read-only inspection only; no gameplay or tests run. The artifacts inspected do not provide a valid reward event or corresponding objective score change to evaluate.

**Acceptance criteria**

For at least one candidate and context, retain a valid attributed objective reward with its physical-dispatch and trial provenance, then show objective statistics and `objective_exploitation` change. In a paired comparison holding novelty, controllability, candidate eligibility, context, and other score terms constant, demonstrate that changing only the objective reward changes candidate ranking or selection. Verify duplicate reward delivery does not apply a second update. Report the live result separately from the paired score evidence.

### V886-02 — Rejection eligibility and penalty effects remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

Off Line in this run; register scope is all games, with prior Cavebots rejection evidence

**Evidence**

This run records zero action rejections, and F9-04 has no qualifying opportunities. E-03 records zero rejection cues. Thus no evidence tests whether rejection eligibility changes candidate scoring. The issue register says live rejection effect remains unverified.

**Source**

Run 20261207_1004, checks F9-04 and E-03; issue register V886-02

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

No fresh rejection cue or eligible action occurred to validate penalty attribution and its effect on selection.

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

### V887-03 — Persistent gameplay guidance has no demonstrated objective progress

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line in this run; previously observed across all four games

**Evidence**

E-06 found 46 applicable guidance events and zero followed by attributed objective progress within 20 seconds. The check explicitly describes temporal association and makes no causal claim. V82-01 through V82-10 provide no objective reward or learning evidence in this run; most are insufficient evidence, with zero reward events and zero aligned pairs.

**Source**

Run 20261207_1004, checks E-06 and V82-01 through V82-10; issue register V887-03

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The available evidence does not establish whether guidance is effective; objective measurement, reward attribution, and learning evidence are absent.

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

### V889-04 — Tactical influence and action accounting need broader validation

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Off Line in this run; historical concern across all four games

**Evidence**

R-12 reports no accounting faults; R-13 reports no excessive cancellation. T-05 records 134 recommendations, 29 changed CPU decisions, 87 dispatched recommendations, and zero outcome records. Thus decision influence is observed, while attributed outcomes remain absent. This does not establish broad all-game behavior.

**Source**

Run 20261207_1004, checks T-05, R-12, R-13; issue register V889-04

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical accounting gaps were corrected in code, but this subset has no tactical outcome evidence and cannot establish the full multi-game lifecycle and accounting behavior.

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

### V81-02 — Decision boundary overruns and their causes remain unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots and Asteroid Capitalist historically; no missed boundaries in this Off Line run

**Evidence**

R-04 records zero missed boundaries in this run, which does not address the historical Cavebots and Asteroid Capitalist overruns. The register requires attribution for skipped boundaries and demonstrated reduction before claiming a speedup.

**Source**

Run 20261207_1004, check R-04; issue register V81-02

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Earlier runs recorded missed boundaries, but this run has no qualifying events and does not establish whether the underlying causes were resolved.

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

### V81-03 — Historical score regressions lack causal explanation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist and Cavebots historically; this Off Line custom run is not comparable

**Evidence**

The current reference comparisons are explicitly invalid because configurations are incompatible. The register records earlier score drops and requires matched trace intervals before attributing behavior or cause.

**Source**

Run 20261207_1004, references and regressions; issue register V81-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Available score comparisons are not configuration-compatible and do not isolate behavioral causes of the historical regressions.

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
