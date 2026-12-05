# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (5), INVESTIGATION (3)

**Counts by severity**

critical (2), high (7), medium (2)

**Counts by target version**

Unresolved (9), V8.8.9 (2)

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

All four games, especially Off Line

**Evidence**

This issue has prior observations of no confirmed active gameplay and prolonged Off Line recovery exhaustion. In the supplied run, lifecycle was uncertain for 100% of Asteroid Capitalist and Cavebots, 99.53% of Blarglike, and Off Line was recovery-exhausted for 98.4% of its lifecycle duration. There were no recognized signatures; Off Line recorded three start attempts, one recovery failure, and one recovery exhaustion. These findings persist after the register's recorded offline lifecycle corrections. E-01 and E-02 warn on the same underlying unresolved confirmation/recovery behavior and are consolidated here.

**Source**

`data/experiments/V8.8.9-E01/V889E01-20261204T210704Z/episodes/*/trace.jsonl` (early lifecycle evidence and Off Line recovery interval); retained `frame_00000002.jpg` screenshots for each episode; `harnesses/lifecycle.py` (`_capture_metadata`, `observe`, activity confirmation and retry exhaustion); `docs/roadmap.md` V8.8.9 scope and acceptance.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Read-only review of the supplied V8.8.9-E01 trace, four retained early screenshots, lifecycle implementation and authoritative roadmap. Lifecycle evidence in all four traces reports `capture=None`; the trace records no recognized visual signatures. The Asteroid Capitalist screenshot shows a loading screen, the Cavebots screenshot shows its PLAY menu, and Off Line shows a visible “press space to start” prompt and instructions. Blarglike’s screenshot shows a live playfield, but the trace later returns to `uncertain` without confirmed active time. Off Line dispatched Space, retried three times, and entered `recovery_exhausted` at about 5 seconds; its trace then reports that state for the remainder. No gameplay was run and no files or persistent register were changed.

**Cause assessment**

The traces do not preserve usable capture timestamps (`capture=None`), so the runtime cannot establish fresh, correctly ordered, post-dispatch visual evidence. The active confirmation path requires valid frame provenance, at least two unique changing frames, actual dispatched input and activity beyond an input-free baseline; a lone visible playfield or evaluator score change does not satisfy it. In Asteroid Capitalist and Cavebots, the retained screenshots show loading/menu states, respectively, rather than active play. In Blarglike, a playfield is visible but there is no trace evidence that the required fresh post-input activity test passed. Off Line’s visible start instructions triggered a Space attempt, but unchanged startup evidence left it in title state; the configured three-attempt limit then exhausted. The trace cannot establish whether later changing pixels existed but were rejected due to missing provenance, or whether the scenes remained unchanged.

**Confidence**

High that missing capture provenance prevented this run from confirming activity and that Off Line exhausted the configured retry bound. Moderate on the exact reason each of the three episodes stayed unconfirmed: the archived evidence does not retain complete, timestamped visual feature sequences needed to distinguish absent motion from invalid or insufficient activity evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.8.9 explicitly covers fresh post-input lifecycle confirmation and lifecycle control, and the roadmap identifies F2/F7 and closing V81-05 as progression requirements. The supplied run still has zero confirmed active time in the three episodes and nearly complete Off Line recovery exhaustion. This is supported as an association, not an applied register update.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

Incomplete confirmation: the supplied artifact does not retain timestamped feature sequences or sufficient early screenshot intervals to determine whether later visual activity was absent or merely unusable to the predicate. Therefore the evidence supports the provenance and retry-limit failure modes but does not resolve the exact visual cause in each episode. The persistent issue register remains unchanged.

**Proposed change**

Preserve certain capture timestamps, frame identity, episode and scene provenance on each observation and visual feature result through lifecycle evaluation. Keep the existing two-unique-frame, post-dispatch activity and idle-baseline checks; make missing provenance an explicit diagnostic and do not treat it as proof of inactivity. For visible start instructions, retain bounded retries, verify each dispatched attempt against a fresh frame, and return to ordinary CPU decisions after the retry bound instead of remaining control-owned in exhaustion. Confirm via trace replay or a later authorized benchmark; no correction was applied in this investigation.

**Regression test**

Not run: user requested read-only investigation and no gameplay. Existing trace evidence is insufficient to replay the activity predicate because capture provenance and full feature sequences are unavailable.

**Acceptance criteria**

On a later authorized benchmark or deterministic fixture replay, every observation used for confirmation has non-null certain capture time and unique frame identity. In a case with two fresh post-dispatch changing gameplay frames above the input-free baseline, lifecycle transitions to `active` and records positive active time; menu/loading/title fixtures remain non-active. For Off Line, a fresh screenshot after Space either confirms active state or keeps the episode in bounded recovery; after at most three failed attempts, recovery relinquishes control and ordinary CPU decisions continue. Record the evidence and transition timestamps so all criteria are measurable.

### V889-01 — Repeated CPU action cancellation and starvation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

Asteroid Capitalist

**Evidence**

The supplied run reports an 11.001-second action-starvation interval in Asteroid Capitalist (40.096–51.097 s) despite valid action proposals. It also reports 816 cancelled executions among 4,639 terminal executions (17.59%). Prior V8.8.8 evidence associated repeated cancellations with stagnation-driven trial ends. The current R-13 interpretation says terminal cancellation is not excessive, so these aggregate cancellations alone do not establish the prior defect's exact cause; the R-09 gap is direct unresolved starvation evidence.

**Source**

V889E01 trace.jsonl, events around 39.7–51.9 s (including input dispatch at 40.002 s and proposal decisions through the gap); supplied R-09/R-13 summaries; docs/roadmap.md V8.8.9 scope and validation status. No files modified and no gameplay run.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the cited gap, decisions continue to propose actions; the preceding execution `1e7565a730404102b98bdd3354bc5069:22aba340` physically dispatches `keydown` at 40.002 s. The trace then shows repeated proposals but the R-09 interval records no successful high-level action dispatch until after 51.097 s. Its lifecycle accounting says `lifecycle_owned=false`; decision/inference latency is not implicated by the supplied metrics. The trace also contains frequent `learning.action_trial` `trial_interrupted`/`action_trial_started` transitions, but the supplied event excerpt and available retained-frame list do not establish that stagnation caused those interruptions or that a specific cancellation caused the dispatch gap. Roadmap V8.8.9 explicitly targets deferring stagnation-driven trial termination, preserving held directional input for 0.8 s, and adding cancellation reasons; its documented validation leaves live control restoration unverified.

**Cause assessment**

The current evidence confirms proposal-to-dispatch starvation but does not resolve execution ownership or cancellation cause. Repeated trial interruptions remain visible; whether current cancellations are still triggered by stagnation is unconfirmed. The single retained screenshot listed in the issue evidence is unrelated to the 40–51 s interval, so visual confirmation for this interval is unavailable.

**Confidence**

High that a proposal-backed dispatch gap occurred; low on the mechanism or whether stagnation caused the gap/cancellations.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "R-09 directly confirms severe action starvation, while the exact cause remains unresolved. V8.8.9 is explicitly associated by the authoritative roadmap with action cancellation, trial termination, dispatch accounting and cancellation-reason evidence; retain the defect classification and progression block pending causal reconciliation and live validation.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

Cannot determine from the supplied interval evidence whether dispatch was prevented by executor cancellation, scheduler arbitration, action ownership/held-input handling, or another path. The current cancellation-to-stagnation relationship is unconfirmed because terminal outcomes with reasons and corresponding interval frames are insufficiently available.

**Proposed change**

Preserve per-proposal/execution correlation through scheduling and terminal outcomes; ensure an eligible action is dispatched when lifecycle ownership is false. Keep stagnation from ending an active trial before its evidence window, and record an explicit cancellation reason on every executor terminal event. This is a proposed correction; the available evidence does not pinpoint which code path needs changing.

**Regression test**

For a future authorized validation, add deterministic coverage proving stagnation cannot cancel a live trial before the 0.8-second directional evidence window, then run a focused trace-reconciliation check on the same scenario showing every selected valid proposal resolves to dispatch, explicit rejection, or cancellation with reason. Confirm no proposal-backed starvation interval exceeds the configured bound and count cancellations by reason; separately confirm whether stagnation appears as a cause.

**Acceptance criteria**

Across the same saved-trace replay/focused scenario and a subsequent live validation, all proposal intervals over the starvation threshold have an attributable terminal cause; no valid, non-lifecycle-owned opportunity remains undispatched beyond the bound; every cancellation has a reason; and no active trial is terminated by stagnation before its applicable evidence window. Live confirmation remains outstanding.

### V883-01 — Objective and indicator discovery does not yield measured reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The supplied configuration enables no objective reward mode and the response mode is v8.1b-coaching; F1-01 and V82 checks are consequently not applicable. E-04 and E-06 lack evidence of objective initialization or attributed progress associations. Prior V8.8.6–V8.8.9 findings record no objective reward events, healthy indicator measurements, attribution, or learning updates; this run cannot verify the implemented corrections.

**Source**

Read-only review of data/experiments/V8.8.9-E01/V889E01-20261204T210704Z/config.json and its supplied per-game evidence; V8.8.8-C traces under data/experiments/V8.8.8-C/20261204_1331 and 20261204_1301; harnesses/rewards.py; harnesses/hybrid.py; harnesses/cpu/adaptive_explorer.py; docs/roadmap.md V8.2 acceptance.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The supplied V8.8.9-E01 config explicitly sets objective_reward_mode="disabled" and response mode "v8.1b-coaching". Its four episodes therefore cannot test the requested enabled-profile path; objective_reward_events and objective_reward_measurements are empty. The V8.8.8-C reference traces show indicator discovery and registration, but no reward.indicator_measurement, reward.objective_event, learning.objective_reward, or learning update events. The current code contains distinct stages for registration, measurement, reward attribution, and CPU updates, but this run does not confirm their end-to-end behavior under an enabled profile.

**Cause assessment**

Not determined. The supplied run disables the feature. Reference traces show that discovery/registration alone did not lead to recorded measurements or rewards, but do not establish whether this came from extraction, freshness/applicability gating, lack of measurable indicator changes, attribution eligibility, or CPU learning gates.

**Confidence**

High that the supplied run is non-diagnostic because reward mode is disabled; low on the enabled-profile root cause because no qualifying run was available.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "V8.2 is the authoritative roadmap association for objective-aligned reward extraction, actual-dispatch attribution, and CPU contextual updates. The issue remains high priority and unresolved because the available run disabled the feature and prior enabled traces do not establish successful measurement-to-learning behavior. This is a proposed classification only; the persistent register was not changed.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The required confirmation under an enabled objective-reward profile is unavailable. The evidence cannot identify which enabled-path stage is failing, nor determine a target version.

**Proposed change**

Use an explicitly enabled objective-reward profile (learn or coach) with objective initialization and indicator discovery active. For each registered indicator, ensure measurement uses fresh agent-visible source frames and satisfies indicator applicability; preserve measurement skip reasons. Verify the resulting event carries the physical execution/dispatch and trial attribution required by the CPU update gate. No source change is justified by this evidence alone.

**Regression test**

No gameplay or tests were run. The available trace evidence is insufficient to answer whether the enabled path succeeds.

**Acceptance criteria**

In an enabled-profile validation, demonstrate for at least one valid registered indicator: a fresh valid measurement; a non-neutral objective reward event linked to an actual physical dispatch/execution and eligible trial; and a corresponding CPU learning update with the same reward event ID. Report counts at each stage and reconcile them, including explicit skip or rejection reasons. Confirm duplicate event delivery does not create duplicate updates. For a broader V8.2 acceptance claim, use labelled fixtures to report extraction precision, recall, and calibration, and demonstrate that objective rewards change applicable CPU estimates without duplicate credit.

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

Previously, 87 requests included only four routine coaching requests despite fairness slots. In the supplied run, strategic initialization latency is warned for all four episodes: no request, validated objective, or actionable-guidance delay is recorded; targets are 2, 15, and 20 seconds. The current v8.1b coaching profile and zero model calls mean these measurements do not establish current request-scheduler starvation or repeat the prior request mix.

**Source**

Issue register V887-02; supplied E-05 and run config/model-call metrics

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Prior request skew is observed, but its cause and persistence are not established here. E-05 indicates missing strategic initialization evidence in this run, not the specific focused-request scheduling mechanism.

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

### V887-04 — Strategic objective and guidance initialization is too slow or absent

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Prior run evidence recorded validated objectives in three of four episodes at 25.2–94.8 seconds and guidance at 17.4–36.2 seconds. The supplied run again warns on strategic initialization in all four episodes; each episode has no objective request, validated-objective, or actionable-guidance delay. The model is configured with zero calls, so this run cannot distinguish slow initialization from an inactive strategic path.

**Source**

Read-only review of V8.8.9-E01 run config, model profile and episode traces; V8.8.8-C config, model profile and relevant request/response/objective/strategy events; `harnesses/hybrid.py` request routing; and the V8.8.7 entry in `docs/roadmap.md`. No gameplay was run.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The supplied V8.8.9 run recorded zero model calls and cannot answer whether an enabled strategic path meets the targets. The enabled V8.8.8-C reference run did make strategic calls. Across its four episodes, objective-understanding requests began at 19.87s, 34.77s, 21.73s and 24.51s; validated objectives committed at 20.06s, 34.91s, 21.86s and 24.56s. Each request missed the 2s target and each commit missed the 15s target. Initial actionable guidance was present in those objective responses: it arrived within 20s only for Asteroid Capitalist (19.87s), and after 20s for the other three. Later active strategy events do not meet the initial-guidance target retroactively.

**Cause assessment**

With the strategic model path enabled, objective reasoning and validation were delayed substantially after episode startup. Trace timing shows the first objective-understanding request itself began late in every episode, while the current-run zero-call configuration disables the path entirely. The evidence establishes target failure under the enabled profile, but does not isolate whether queueing, request scheduling, or model service latency caused the reference-run delays.

**Confidence**

High that the enabled V8.8.8-C run failed the request and validated-objective targets in all four episodes, and actionable-guidance target in three. Moderate on the mechanism behind the delay; available trace evidence does not distinguish scheduler wait from service latency in every episode.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F5"], "justification": "The enabled reference run missed the objective-request and validated-objective initialization targets in all four episodes, and missed actionable-guidance timing in three. V8.8.7 is explicitly associated with strategic initialization and its timing criteria in the authoritative roadmap. No corrective target version is specified there, so it remains Unresolved; this is an investigation proposal and does not update the persistent register.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The enabled reference run demonstrates the timing failures but does not conclusively attribute the delays to queueing, routing, or inference service latency. The supplied zero-call run cannot provide confirmation for an enabled path.

**Proposed change**

Preserve an immediate initialization slot for `objective_understanding` from the first informative observation, ahead of diagnostic and routine coaching work; ensure queued strategic requests are dispatched promptly. Keep provisional objective availability before the first decision. Record separate enqueue, dispatch, response and commit timestamps so queue delay and model latency can be diagnosed independently.

**Regression test**

On a strategic-model-enabled run, calculate each delay from the first informative observation. Confirm an objective request within 2 seconds, a validated objective commit within 15 seconds, and actionable guidance within 20 seconds. Use the same event definitions across all four episodes and report per-episode results; retain enqueue-to-dispatch and dispatch-to-response durations.

**Acceptance criteria**

All four episodes meet the 2s request, 15s validated-objective and 20s actionable-guidance limits. The provisional objective precedes the first decision. Missing timing evidence counts as a failure to demonstrate acceptance.

### V889-03 — Objective indicators still lack demonstrated measurement and reward attribution

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The supplied run has no applicable objective-reward checks because objective reward mode is disabled. E-03 and E-04 have insufficient evidence, and E-06 records zero applicable guidance and progress associations. The issue register says fresh visual anchors were added but end-to-end reward attribution remains live-unverified.

**Source**

Issue register V889-03; supplied config and E-03/E-04/E-06/V82 checks

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not assessable in this run because the objective-reward pipeline is disabled; no live evidence tests the indicator-anchor correction.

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

### V889-04 — ABTI opportunity, tactical influence, and cancellation accounting

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

R-13 reports 816 cancellations (17.59%) but concludes terminal action records do not show excessive cancellation; R-09 independently identifies one 11-second starvation gap. R-12 reconciles physical inputs and completed actions. Tactical inference is disabled, and R-06/R-07 lack lifecycle evidence, so this run does not test tactical influence or request/proposal reconciliation. Prior register status says full-trace sources were corrected and unit-tested; historical Cavebots result-side errors remain unreconciled.

**Source**

Issue register V889-04; supplied R-06/R-07/R-09/R-12/R-13 and tactical-disabled configuration

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied results expose an unresolved interpretation/reconciliation gap between cancellation counts and action starvation, while tactical and request lifecycle paths are not exercised. Historical Cavebots errors remain unresolved.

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

### V889-05 — Tactical recommendations lack demonstrated outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

The supplied configuration disables tactical VLM and records zero model calls; T-04/T-05 are not applicable. Prior issue-register evidence states that periodic bounded exploration was added, but no attributed outcomes were present in historical traces and live effectiveness remains pending.

**Source**

Issue register V889-05; supplied tactical-disabled config, T-04/T-05 and model-call metrics

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the tactical recommendation and outcome-learning path is disabled in this run, so no current outcome evidence can be collected.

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

### V887-03 — Persistent gameplay guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

The register records guidance replacement/expiry concerns and no attributable objective rewards in the prior run. In the supplied run, strategic guidance initialization is warned for all episodes, but model calls are zero and E-06 has zero applicable guidance events, so persistence and influence cannot be assessed.

**Source**

Issue register V887-03; supplied E-05/E-06 and zero model calls

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unknown. No applicable guidance events or model inference lifecycle evidence are present to determine whether guidance persists, expires, or changes gameplay selection.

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

### V81-02 — Decision boundary overruns and CPU/visual processing latency

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

Previously observed boundary misses: 64 in Cavebots and one in Asteroid Capitalist in 20261201_2155; a later trace attributed 79 Cavebots misses to recognition (46), CPU assessment/selection (31), and two overlaps. In the supplied run, decision latency p95 was 0.014764 s and observation-to-action p95 was 0.400318 s, but this does not explain prior boundary misses. Comparisons to V8.8.8-C and V8.1b are historical context only.

**Source**

Issue register V81-02 and V8.8.5 follow-up; supplied R-02/R-03 and references

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not fully established. Recognition and CPU assessment/selection contributed to a later observed set of Cavebots misses; the supplied benchmark does not show a latency failure or establish whether the prior causes persist.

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

### V81-03 — Score regressions across games

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

The supplied run aggregate is 0.037039. Relative to the explicitly historical V8.8.8-C reference (0.034339), scores rose in Asteroid Capitalist and Off Line and fell in Blarglike and Cavebots. Relative to historical V8.1b (0.168956), Blarglike, Cavebots, and Off Line are lower. Both references are marked incompatible; the run configuration has the hybrid V8.1 profile while its benchmark label is V8.8.9-E01, and the comparisons do not establish cause.

**Source**

Issue register V81-03; supplied run results and reference compatibility classifications

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unestablished. The supplied evidence records per-game score differences but does not include trace-level behavioral analysis or a compatible controlled comparison.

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
