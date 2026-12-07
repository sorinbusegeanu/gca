# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (3), INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

high (5), medium (5)

**Counts by target version**

Unresolved (2), V10 (1), V8.1 (4), V8.8.7 (1), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery behavior remain open for prior affected games

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games, especially Off Line

**Evidence**

The register leaves V81-05 open pending live evidence of positive active confirmation, bounded recovery, and CPU fallback under uncertainty. The current Off Line run has 77.44% active lifecycle time and zero lifecycle uncertainty, but does not report positive confirmation or recovery behavior; it also does not cover the other games.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0940/config.json`, the Off Line `trace.jsonl` lifecycle-evidence, decision, dispatch, and request-outcome intervals, and screenshots 000000008.jpg and 000000236.jpg. Relevant implementation paths inspected in `harnesses/hybrid.py` and `harnesses/lifecycle.py`; authoritative roadmap V8.1 section and issue-register entry V81-05 inspected. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The supplied artifact is a 60-second, single-game Off Line subset, not a complete four-game run (`config.json`: games=[off_line], duration_override_s=60). In that episode, the title screenshot `screenshots/000000008.jpg` visibly says “press space to start”; the trace records a lifecycle title decision and a dispatched Space input at 0.4–0.6s. The trace later records active state at 1.6s and repeated source-grounded increasing HUD values with post-input visual change (for example, lifecycle evidence around observations 236–244); `screenshots/000000236.jpg` shows live play with score 10. Those decisions select ordinary CPU actions while lifecycle source timestamps remain marked uncertain, and `cpu_suppressed_by_lifecycle` is false. Early title verification is bounded in the trace: after the start input, the agent uses skip decisions while checking fresh frames, then enters active state. The run therefore supports positive active confirmation and CPU operation despite timestamp uncertainty for Off Line. It does not prove a recovery action from failure/restart, bounded failure recovery, or behavior on Asteroid Capitalist, Blarglike, and Cavebots. The artifact summary reports two completed lifecycle-recovery requests, but their completion alone does not establish a recovery action and verified post-recovery transition.

**Cause assessment**

The acceptance question remains unresolved because available evidence does not satisfy its four-game scope. The current run provides meaningful Off Line evidence, including active confirmation and CPU decisions under uncertain source timestamps, but has no episodes for the other three games and no trace-confirmed failure recovery with a bounded retry/action followed by verified state transition. This is an evidence gap, not confirmation of a new implementation defect.

**Confidence**

High that this artifact is not four-game acceptance evidence; high that Off Line reached evidence-backed active state and continued ordinary CPU decision-making with uncertain timestamps; low on recovery behavior because request completions and title-start verification do not demonstrate failure recovery.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap explicitly associates visual lifecycle management with V8.1 and F2/F7. The run supports partial Off Line evidence but misses the required four-game coverage and verified bounded failure recovery; the issue should remain open and blocking.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

It is unknown whether the other three games show the required behavior, or whether recovery opportunities occur and are handled within this artifact, because only Off Line is present and no failure/restart recovery transition was confirmed. The V8.1 classification is a proposed update only; the persistent register was not changed.

**Proposed change**

Retain V81-05 as open. For confirmation, capture a complete four-game run with source-linked lifecycle evidence showing a transition into active state, explicitly bounded recovery attempts from applicable failure/restart states, and ordinary CPU decisions while lifecycle evidence is uncertain. Keep recovery request, proposed action, physical dispatch, post-action observation, and verified transition separately traceable; do not treat request completion as recovery success.

**Regression test**

No test or gameplay run performed, per the read-only investigation request. Existing trace evidence was examined directly. To resolve the open question, inspect one valid complete four-game artifact for all three acceptance paths; require each game to have observable lifecycle opportunity/evidence or explicitly report the missing opportunity, and require recovery evidence to show a bounded attempt count/deadline and a fresh verified transition.

**Acceptance criteria**

Accept only when one complete four-game run demonstrates evidence-backed active confirmation, bounded recovery with traceable dispatch and post-recovery verification when recovery is applicable, and ordinary CPU decisions during uncertainty. Record per-game coverage and leave any unexercised recovery path explicitly unresolved. The supplied one-game subset does not meet this gate.

### V81-06 — Rejection cue penalties remain unverified in gameplay

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots; current run covers Off Line

**Evidence**

The register requires a fresh runtime cue onset to produce a target-specific penalty and change the next eligible CPU selection. The current run records zero action rejections, so it provides no qualifying evidence for that chain.

**Source**

Issue register V81-06; current per-game action_rejections

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

A qualifying rejection onset and its downstream selection effect were not observed in this run; the historical attribution issue remains open.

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

### V889-03 — Objective indicator measurement and reward learning remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line; prior issue evidence covers all four games

**Evidence**

Current checks V82-01 through V82-10 report zero indicator discoveries, measurements, reward events, attributed rewards, and learning updates; the offline alignment check has zero pairs. E-06 also reports zero applicable guidance events followed by attributed progress. The register already tracks this objective-to-measurement-to-reward path under V883-01, V886-01, V887-01, and V889-03; these are consolidated here as the same unresolved outcome chain.

**Source**

Trace: `data/experiments/V10.2/20261207_0940/episodes/20261207_0940_r01_01_off_line_off_line/trace.jsonl` (events around lines 2866–2877 and final cancellation at line 3955); screenshot `.../screenshots/000001012.jpg`; implementation `harnesses/hybrid.py` strategic request eligibility/scheduling and `harnesses/rewards.py` indicator registration/measurement; `docs/roadmap.md` V8.2 and V8.8.9 criteria.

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

In the supplied Off Line trace, objective understanding was requested at 45.07 s and completed at 45.07 s after 24.62 s inference latency; `objective.initialized` followed at 45.21 s. The next `indicator_discovery` response record is at 60.13 s and is cancelled because the official agent process exited. No indicator registration, measurement, reward attribution, or learning update appears. A retained screenshot shows a clear numeric score (`38`) and visible playfield indicators, so at least one candidate visual progress indicator existed. The ABTI evaluator-isolation check found zero reward records and zero leaks, which does not establish end-to-end isolation. This is a 60-second single-game run; its benchmark configuration check failed against the four-game profile, so it cannot answer the complete-benchmark question.

**Cause assessment**

For this run, strategic inference serialized objective understanding ahead of indicator discovery, and the objective request itself completed late. Indicator discovery was therefore only pending at episode end and cancelled before it could register a definition. The reward and learning stages had no registered indicator to measure. This establishes a run-level scheduling/latency bottleneck, but not that it is the sole cause across a complete benchmark.

**Confidence**

High for the observed run and missing downstream chain; low for generalizing to a complete benchmark or concluding evaluator isolation is preserved end to end.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap directly assigns objective-aligned reward extraction, physical attribution, learning influence and evaluator isolation to V8.2. The proposed correction target is unresolved because this incomplete V10.2 single-game run does not establish which current version should own corrective work.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The complete benchmark was not available in the supplied evidence, and no gameplay rerun was performed. Thus cross-game behavior and end-to-end evaluator isolation remain unconfirmed. The visible score and late cancelled discovery support the run-level explanation but do not prove whether the underlying extraction, attribution, and learning implementations work when discovery completes.

**Proposed change**

Prioritize indicator discovery immediately after objective initialization, avoid tying its first attempt to a long-running inference slot, and record request start, completion/cancellation, registration, measurement, attribution, learning application, and evaluator-field isolation at each boundary. Keep evaluator score access confined to offline ABTI diagnostics. This is a proposed correction; no files were changed.

**Regression test**

Run the complete fixed-profile benchmark, then inspect trace evidence per game. Confirm at least one valid objective-linked indicator is registered and freshly measured; any emitted reward references an eligible physical dispatch; any learning update references that attributed reward exactly once; gameplay payloads contain no evaluator-only values. If a game has no identifiable indicator, retain an explicit no-valid-indicator result rather than treating missing events as a pass.

**Acceptance criteria**

For each game with a visually identifiable objective indicator, show trace-backed discovery and fresh finite measurements, at least one physically attributable reward and exactly-once applied learning update when a qualifying change and dispatch occur. Confirm evaluator-only score fields are absent from all gameplay reward/discovery inputs, and verify any score alignment only in offline analysis. Record uncovered games and missing opportunities explicitly; the current run does not meet this bar.

### V889-05 — Tactical recommendations lack attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line; current run covers one episode

**Evidence**

T-05 reports 137 recommendations, 50 changed CPU decisions, 87 dispatched recommendations, and zero outcomes. E-06 reports no applicable guidance followed by attributed objective progress. The evidence establishes influence and dispatch in some cases, but not beneficial or harmful outcomes.

**Source**

`data/experiments/V10.2/20261207_0940/episodes/20261207_0940_r01_01_off_line_off_line/trace.jsonl` (tactical recommendation, selection, dispatch and outcome events; reward/objective event absence); retained screenshots `screenshots/000000024.jpg` and `screenshots/000000040.jpg`; `harnesses/hybrid.py` (`_tactical_authority_for`, `record_tactical_dispatch`, `_record_tactical_reward`, reward observation path); `docs/roadmap.md` V8.8.8–V8.8.9.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2 Off Line trace, 137 recommendations and 87 physical recommendation dispatches are recorded; 50 selections changed the CPU decision. There are zero `tactical.outcome` events and no objective reward, measurement, or attribution events. The trace records 21 recommendations with `authority_reason=bounded_outcome_exploration`, so the exploration path ran, but it yielded no classifiable outcomes. Two retained screenshots near the early dispatch interval show the playfield and changing numeric HUD; their semantics are not established by the trace.

**Cause assessment**

Outcome recording is conditional on an objective `RewardEvent` whose `attributed_execution_ids` match a recorded tactical dispatch. The dispatch linkage and outcome recorder exist, but this episode produced no objective reward events to pass through that path. Evaluator score changes cannot establish agent-visible recommendation outcomes. Consequently, exploration can expose recommendations to execution but cannot distinguish beneficial, harmful, or neutral results without a valid observed and attributed outcome signal.

**Confidence**

High that the trace lacks attributable outcomes and that bounded exploration was exercised; low that this establishes whether recommendations help or harm in gameplay. The run contains one 60-second episode.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F5", "F7", "F8", "F9"], "justification": "The V8.8.9 roadmap explicitly retains periodic fresh tactical influence for outcome collection, while V8.8.8 defines contextual arbitration from physically dispatched outcomes. This run confirms influence and bounded exploration but produces no attributable outcomes, leaving the intended outcome-calibrated behavior unvalidated.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The numeric HUD visible in retained screenshots has not been semantically validated as a suitable progress or health indicator. A single episode cannot establish outcome-class coverage or recommendation effectiveness. This is a proposed classification update only; the persistent issue register was not changed.

**Proposed change**

Validate an agent-visible Off Line progress or health indicator from visual evidence and emit measurements with source observation, confidence and classification. Carry the dispatched execution and changed-decision identity through the observation window, then emit an outcome record for positive, negative, neutral, or explicitly unknown evidence. Keep bounded exploration limited to fresh, applicable recommendations and report its opportunity, selection, dispatch, and outcome denominators separately. Do not use evaluator-only score as an agent outcome signal.

**Regression test**

In a fixed-seed, read-only-analysis-ready benchmark artifact, verify each emitted outcome references an eligible physical dispatch and reward event, and that no evaluator-only fields enter the gameplay attribution path. Include fixtures for positive, negative, neutral, unknown, missing-indicator, and unmatched-execution cases. Confirm exploration opportunity and dispatch counts, and that its configured cap is respected.

**Acceptance criteria**

Across at least three fixed-protocol Off Line episodes, record outcome coverage as attributed outcomes divided by eligible changed-decision dispatches; require at least 80% coverage, zero unmatched or evaluator-derived attributions, and at least one observed positive, negative, and neutral outcome across the set. Report unknown and unmeasurable cases separately. This establishes outcome classification and evidence coverage, not causal benefit; a matched intervention/control comparison is still required to claim effectiveness.

### ABTI-NEW-01 — Benchmark configuration does not match the standard four-game profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

B-01 FAIL: the run used one game, Off Line, where the expected standard set contains Asteroid Capitalist, Blarglike, Cavebots, and Off Line. B-02 confirms completion only for the configured one-game subset. The result is not a standard four-game version benchmark.

**Source**

20261207_0940, check B-01 and B-02

**Roadmap milestone**

Unresolved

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

The run was configured as a custom_game_subset with one game and 60 seconds, rather than the standard four-game benchmark profile.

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

### V887-04 — Strategic objective and actionable guidance initialization is too slow

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line; current run covers one episode

**Evidence**

E-05 reports objective request delay 20.24 seconds, validated objective delay 45.01 seconds, and actionable guidance delay 45.01 seconds, exceeding the listed 2-, 15-, and 20-second targets. E-04 confirms the objective was initialized within 60 seconds, but does not meet the tighter E-05 targets.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0940/episodes/20261207_0940_r01_01_off_line_off_line/trace.jsonl` around startup and correlated objective request `c287bb688a5946dfaea8e761cb257b04`; scheduling and request-routing logic in `harnesses/hybrid.py` (`_select_v81c_request_type` and strategic request routing); authoritative roadmap entry `docs/roadmap.md` V8.8.7. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2 Off Line trace, a public-instruction provisional objective was available before the first decision. The objective request was reported 20.24 seconds after the first informative observation; the objective and actionable guidance were both validated at 45.01 seconds. The correlated `model.response` for that objective request reports 24.62 seconds latency, and `objective.initialized` follows shortly afterward. The trace also records two `lifecycle_recovery` model requests before the objective response. The one-episode artifact cannot establish whether this schedule recurs across runs.

**Cause assessment**

The delay has two evidenced stages: about 20.24 seconds before the objective request is issued, followed by 24.62 seconds of model inference. Validation/commit adds little measurable time after the response. Startup scheduling allowed lifecycle recovery work to precede objective understanding; once submitted, the objective request’s inference latency alone exceeded the 15-second objective and 20-second guidance targets. The available evidence does not fully account for why the request’s recorded submission occurs later than its reported request-delay metric, so the precise scheduling interval accounting remains unconfirmed.

**Confidence**

High that both scheduling and inference materially contribute; medium on the exact scheduler mechanism behind the 20.24-second delay. Low confidence that this single episode represents typical performance.

**Updated classification proposal**

{"blocks_progression": true, "category": "OPTIMIZATION", "functions": ["F1", "F5"], "justification": "V8.8.7 explicitly covers strategic objective initialization and its E-05 startup timing thresholds. This investigation confirms a material startup delay in those capabilities; it does not change the persistent register or establish a new roadmap association.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

The trace excerpt supplied and inspected does not resolve the discrepancy between the 20.24-second objective-request delay metric and the correlated model request’s later recorded submission time. More per-stage scheduler timestamps or a second retained episode are needed to confirm the precise queueing mechanism and repeatability.

**Proposed change**

Give initial objective understanding a reserved startup inference opportunity so lifecycle diagnostics cannot postpone it, while retaining bounded lifecycle handling. Reduce objective request inference latency through a startup-specific compact context and response budget, subject to preserving required validation. Instrument separate timestamps for eligibility, queue wait, provider start, provider completion, validation, and guidance commit so each target is attributable.

**Regression test**

On a subsequent authorized benchmark, record these stage timestamps from the first informative observation for each episode. Acceptance: provisional objective before first decision; objective request within 2 seconds; validated objective within 15 seconds; actionable guidance within 20 seconds. Verify across repeated Off Line episodes and confirm validation failures remain separately counted.

**Acceptance criteria**

The next benchmark must meet all three E-05 timing thresholds per episode and expose stage durations that sum consistently to end-to-end objective and guidance delays. Preserve strict objective/guidance validation and report failures rather than counting unvalidated responses as success.

## Required investigations

### ABTI-NEW-02 — One gameplay inference request failed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Off Line

**Evidence**

R-06 WARNING reports one failed request out of five submitted and four completed. The evidence event occurs at 60.13 seconds, just after the 60-second episode duration; no in-episode parse failures or decision timeouts are reported. The failure cause is not supplied.

**Source**

20261207_0940, check R-06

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

Unknown from supplied evidence; the failed request is recorded at the episode boundary, but its failure class and effect on gameplay are not established.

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

### ABTI-NEW-03 — Spatial-model gameplay effectiveness and identity accuracy remain unestablished

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3, F8

**Affected games**

Off Line

**Evidence**

S-01 passes update timing and observation provenance but explicitly does not establish visual accuracy. S-02 reports one confirmed identity observation and says accuracy requires annotated fixtures. The single-game run scored 0.06018, but the references are marked incompatible, so it does not establish comparative spatial-model benefit.

**Source**

20261207_0940, checks S-01 and S-02; run score and reference compatibility

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10

**Target version**

V10

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence validates processing timing and provenance, but lacks annotated accuracy evidence and a compatible gameplay comparison.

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

### V81-02 — Decision boundary overruns remain unresolved from prior runs

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist; current run covers only Off Line

**Evidence**

The register records 64 missed boundaries in Cavebots and one in Asteroid Capitalist in 20261201_2155, with cause unresolved. The current Off Line run reports R-04 PASS with zero missed boundaries, but does not reassess the affected games.

**Source**

Issue register V81-02; current run R-04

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

Prior missed boundaries were not attributed to a confirmed cause; current evidence does not cover the affected games.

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

### V81-03 — Previously observed score regressions lack compatible follow-up evidence

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots; current run covers only Off Line

**Evidence**

The register records prior declines in Asteroid Capitalist and Cavebots against V8.0-corrected. This run's reference comparisons are marked invalid_current_configuration, and the one-game custom run cannot resolve those historical regressions.

**Source**

Issue register V81-03; current B-04 and references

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

The prior per-game changes were not explained with matched trace intervals; current evidence is not configuration-compatible and omits both affected games.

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
