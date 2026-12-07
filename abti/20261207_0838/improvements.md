# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (3), INVESTIGATION (3)

**Counts by severity**

high (6), medium (5)

**Counts by target version**

Unresolved (1), V10 (1), V4 (1), V8.1 (2), V8.2 (2), V8.6 (1), V8.8.7 (2), V8.8.9 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle state remains uncertain for most of the episode

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line

**Evidence**

E-01 reports uncertain/unknown lifecycle state for 39.2 of 59.4 seconds (65.99%). The per-game summary reports 34.01% title and 65.99% uncertain, with no active gameplay time. E-02 reports no recovery exhaustion warning.

**Source**

Read-only inspection of V10.2 Off Line trace and retained screenshots 8, 16, and 32; `harnesses/lifecycle.py` frame-validity and post-dispatch confirmation logic; `docs/roadmap.md` V8.8.9 scope. No gameplay was run.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V10.2 Off Line trace, observation 8 shows the title screen and lifecycle selects Space. The Space key is physically dispatched at 0.6 s. The next retained screenshot (observation 16) shows the game field and score 1; observation 32 shows a changed field and score 5. Despite this, lifecycle remains title through observation 28 and becomes uncertain at observation 32. Later retained OCR records increasing score values, but these are not applied as current active evidence. Trace decisions show 53 CPU opportunities suppressed by lifecycle. The post-input confirmation path added in V8.8.9 did not produce active confirmation in this episode. No recovery exhaustion warning was reported.

**Cause assessment**

The implementation requires valid, correctly ordered frame evidence before counting post-input change toward active confirmation. In the inspected trace, lifecycle source-recognition records mark capture timestamps uncertain, and numeric OCR is processed after its source observation rather than applied to the current observation. The retained screenshots and changing score establish that gameplay visibly began, but the available trace does not establish whether the V8.8.9 visual-change confirmation was rejected specifically because official frame ordering was unavailable or because its required two qualifying frames were not accumulated. The exact gating condition remains unconfirmed.

**Confidence**

High that active confirmation failed despite visible post-input gameplay; medium on the precise gating cause.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.8.9 explicitly covers confirming active play from fresh post-input visual change. The inspected run shows that this confirmation remains unverified in live execution and lifecycle suppression occurred; the issue remains a progression blocker. This is a proposed association only and does not change the persistent register.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace marks source capture timestamps uncertain, but the retained records do not prove whether official frame ordering was available to the lifecycle assessor or why the two-frame confirmation streak failed. The episode demonstrates that the prior fix did not confirm active state in this live run, but cannot isolate the exact runtime gate without the corresponding eligibility/streak evidence.

**Proposed change**

Ensure the official runtime frame number and episode/scene identity reach lifecycle feature validation so distinct post-dispatch frames can qualify even when wall-clock capture timestamps are uncertain. Preserve the existing rule requiring two distinct changing agent-visible frames and precedence for stronger title/terminal evidence. Add bounded trace evidence for each frame’s eligibility or rejection reason and for the accumulated confirmation streak.

**Regression test**

On a saved Off Line episode replay, assert that the title screenshot followed by two distinct changed post-dispatch frames yields active state, even when capture timestamps are flagged uncertain but authoritative frame ordering is present. Assert that duplicate/out-of-order frames and unchanged title frames do not confirm active. Then inspect a live benchmark trace to verify actual active confirmation and CPU decision resumption.

**Acceptance criteria**

In a valid live Off Line run, trace at least one active transition tied to two distinct post-dispatch frames; record positive active gameplay time and nonzero CPU opportunities after confirmation. Keep title/terminal precedence intact. Record the frame eligibility/rejection reason so the transition can be audited. This investigation cannot establish live acceptance from the supplied episode.

### V886-01 — Objective reward is not available to validate objective-first learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

Off Line

**Evidence**

V82-01 through V82-10 record zero indicator discoveries, objective events, reward events, attributed rewards, learning updates, or evaluable alignment pairs. The evaluator has 61 score samples, but the checks state evaluator data is diagnostic only and excluded from gameplay.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0838/config.json`, the Off Line episode trace around the objective response and entity-discovery routing, archived screenshots, `harnesses/hybrid.py` indicator scheduling/registration and reward application path, `harnesses/rewards.py`, and `docs/roadmap.md` V8.2 acceptance. No gameplay was run.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.6

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the 60-second Off Line episode, `objective_reward_mode` was `coach`, but no indicator discovery, measurement, reward, attribution, or objective-reward learning event was recorded (V82-01–V82-10). The objective was not validated until 34.4 s, after an objective-understanding response took 24.1 s. The next routed strategic request was entity discovery, and the trace shows `indicator_attempts: 0`. Archived screenshot frame 40 shows the score and game elements; the final archived frame shows the public instruction that score is time spent on the line. The objective response’s visible-progress descriptions are not registered reward indicators. The 61 evaluator score samples are diagnostic-only and provide no gameplay reward evidence.

**Cause assessment**

The episode did not reach indicator discovery: objective initialization was late, and the subsequent strategic request went to entity discovery. With no registered indicator, the observe/measure/reward/apply path had no input. This explains the missing runtime evidence in this episode; it does not establish that the downstream pipeline fails when given a valid indicator.

**Confidence**

High that the pipeline was not exercised in this run; medium on scheduling as the general root cause. A successful extraction, attribution, learning update, or end-to-end isolation check is unavailable here.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "V8.2 is the roadmap milestone for objective-aligned reward extraction and learning. Its acceptance explicitly requires measurement, attribution, learning influence, duplicate prevention, evaluator isolation, and gameplay evidence; this episode confirms none of the runtime stages. Keep progression blocked pending direct pipeline validation. The V8.6 candidate association is not supported for this reward issue.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The source observation for the late objective response has no directly retained screenshot in the inspected archived set, so its visual content was not independently checked. The run cannot determine whether a registered indicator would extract correctly, produce an attributable reward, update learning, or preserve isolation end to end. This proposal does not change the persistent issue register.

**Proposed change**

After objective validation, prioritize an `indicator_discovery` request from the next informative public screenshot, before lower-priority entity discovery when reward evidence is a required capability. Preserve evaluator isolation: indicators and measurements must use only public observations; evaluator scores may be joined only in offline analysis. Add trace-backed evidence for discovery attempts and outcomes, measurements, attribution, applied updates, and evaluator-field exclusion.

**Regression test**

Use deterministic public screenshot/action fixtures to verify indicator registration, finite source-linked measurement, reward semantics, physical-dispatch attribution, exactly-once candidate-estimate update, and rejection of evaluator fields. Then run an authorized focused benchmark episode and confirm the corresponding trace events; compare offline alignment only after gameplay.

**Acceptance criteria**

On a focused public-observation fixture, demonstrate at least one valid measurement, one correctly classified reward, one reward attributed to an eligible physical execution, and exactly one applied update to the identified candidate. Verify reward inputs/events contain no evaluator-only fields. In a focused runtime episode, record discovery after objective initialization and the resulting measurement/update events; any evaluator alignment must remain offline-only.

### V886-03 — Visual change does not establish action effect or objective progress

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Off Line

**Evidence**

S-02 confirms only one player-identity observation and says accuracy requires annotated fixtures. E-06 found 0/29 strategic guidance events followed by attributable progress within 20 seconds; the report explicitly limits this to temporal association. No objective reward events or learning updates were recorded (V82-01 through V82-10).

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0838/episodes/20261207_0838_r01_01_off_line_off_line/trace.jsonl, the retained screenshot frame 32, harnesses/cpu/spatial.py, harnesses/rewards.py, and the V10 scope and acceptance in docs/roadmap.md. The trace contains uniquely identified dispatches and spatial updates, but no objective reward or learning events. No gameplay was run and no files were changed.

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V8.2, V10

**Target version**

V10

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the retained Off Line trace, actions have unique execution IDs and later observations produce spatial updates. For example, ArrowDown execution ec1cc8e1… dispatched at 1.8s and completed at 1.8s; the subsequent spatial updates report varying entity counts, while player identity is absent or provisional. The episode also contains repeated world-state updates and visual change events, but no objective reward or learning events. The retained screenshot at frame 32 shows a blue player square and orange objects; it does not provide annotated identity or progress labels. Therefore, unique dispatch is established, but accurate entity-change attribution and objective-aligned progress are not.

**Cause assessment**

The trace supports the evidence gap in the issue: spatial estimates are not sufficiently grounded to establish stable player/action relationships, and no objective reward measurements were produced. The displayed implementation links input vectors to entity motion only when track positions are available; player identification depends on repeated correlation evidence. This run does not establish whether detection/tracking accuracy or reward extraction is the limiting implementation defect.

**Confidence**

High that this retained episode does not confirm the requested action-to-entity-to-objective link; low on the underlying algorithmic cause without annotated fixtures and successful reward measurements.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F3", "F4", "F8", "F9"], "justification": "The retained evidence demonstrates dispatches and visual/spatial changes but does not establish accurate action-to-entity attribution or objective-aligned progress. This is directly within V10's spatial understanding and actual-input effectiveness-monitoring scope. Classification remains a capability gap pending annotated validation; the persistent issue register is unchanged.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10"}

**Remaining uncertainties**

The episode’s visual entity detector emits many changing entity counts and provisional player identities, but the available evidence does not prove why those estimates are unreliable. The screenshot sample is not annotated, and there are no objective reward or learning records to assess reward-pipeline behavior. No numerical acceptance threshold for action/entity/progress linkage is specified in the authoritative roadmap.

**Proposed change**

Before treating this as fixed, use annotated multi-observation fixtures to validate stable entity IDs, player identity from repeated dispatched actions, and measured entity changes against those actions. Ensure reward extraction records source observations and objective associations, and that reward attribution references eligible physical executions. Do not infer progress from visual change alone; retain uncertain or unattributed outcomes explicitly.

**Regression test**

On annotated retained or synthetic sequences, require repeated uniquely dispatched actions to link to the correct entity changes with reported precision/recall and ID stability; verify objective-aligned reward extraction and execution attribution against labelled outcomes, including negative and ambiguous cases. Then inspect a retained gameplay trace for those linked events. The current artifacts cannot supply a measurable pass rate because they contain no annotations or attributed reward pairs.

**Acceptance criteria**

V10 roadmap acceptance remains unmet: annotated multi-game fixtures must quantify player-identification accuracy, entity detection/tracking precision and recall, and ID stability. For this issue, additionally report the fraction of eligible uniquely dispatched action windows with correctly attributed entity change and objective-aligned progress, using labelled ground truth and explicit uncertainty accounting. Acceptance thresholds require owner-defined or roadmap-approved values; none were found for this specific link.

### V887-01 — Objective indicator discovery and reward learning lack runtime evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line

**Evidence**

V82-01 reports zero indicator discoveries; V82-02–V82-09 have no measurement, reward, attribution, learning, or runtime samples. V82-10 has no objective events or reward pairs despite 61 evaluator score samples. F1-01 and E-04 show objective initialization at 34.41 seconds, while E-05 reports validated objective and actionable guidance delays of about 34.2 seconds.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0838/episodes/20261207_0838_r01_01_off_line_off_line/trace.jsonl, including the 33–35s interval and episode-wide event types; screenshot screenshots/000000688.jpg; data/experiments/V10.2/20261207_0838/config.json; relevant discovery and registration handling in harnesses/hybrid.py; V8.2 reward implementation in harnesses/rewards.py; and the V8.2 scope and acceptance criteria in docs/roadmap.md. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.7

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the complete 60-second Off Line episode, the trace has one provisional objective at 0.4s and objective.initialized at 34.41s, but no indicator-discovery, indicator-registration, reward-measurement, objective-reward, attribution, or objective-learning events. OCR did recognize numeric indicators repeatedly; at 34.40s it read “25” from the score region in screenshot 000000688.jpg. These records are lifecycle.source_recognition events marked applied_to_current_state=false, and they do not establish objective-linked indicator registration. The episode includes physical dispatches, but none are linked to objective rewards. The configured reward mode was coach. The episode lasted 60 seconds; the finding is specific to this episode, not evidence about other episodes or games.

**Cause assessment**

The visible numeric OCR output is not connected to the objective-reward path in this run. The trace shows no indicator_discovery request or accepted indicator definition; without a registered indicator there is no reward measurement to attribute to a physical dispatch or apply to learning. The objective was initialized late, leaving about 25.6 seconds in this episode, but the trace does not establish that the delay alone caused the absent registration. This is a runtime capability gap, not a demonstrated failure inside measurement, attribution, or learning after valid indicators are registered.

**Confidence**

High that the end-to-end path did not run in this episode; medium on the exact upstream cause, because the trace does not show whether discovery was never scheduled, returned no definitions, or failed before a discovery outcome was emitted.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap explicitly assigns objective indicator discovery, reward extraction, physical-execution attribution, and objective-weighted learning to V8.2. This episode has no runtime evidence that any of those stages executed, so the V8.2 acceptance gate remains unsupported. This proposed classification does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The episode answers the question negatively for this run, but does not establish behavior on other episodes. The absent discovery outcome prevents distinguishing scheduling, empty model output, and an unlogged failure. The nearby screenshot confirms a visible numeric score, but does not by itself prove that OCR output was eligible for reward registration. Memory context was used only to follow the project's ABTI evidence interpretation.

**Proposed change**

Ensure objective understanding promptly produces a stable objective ID and requests visible progress-indicator discovery; connect existing numeric OCR evidence to objective-linked indicator registration when its region and meaning are validated. Emit trace outcomes for discovery attempts, accepted or rejected definitions, measurements, dispatch attribution, and applied learning updates, including explicit skip/error reasons. Preserve evaluator isolation.

**Regression test**

On a complete benchmark episode with a known visible indicator and valid physical actions, inspect the trace for a registered indicator tied to a nonempty objective ID, at least two timestamped measurements from source observations, and a reward event attributed to an eligible physical dispatch. For learn mode, verify one corresponding learning update and no duplicate update. Use observe mode to confirm measurements without learning changes. Check evaluator-only score data is absent from gameplay reward events.

**Acceptance criteria**

A retained full-episode trace demonstrates the entire registered-indicator → valid measurement → physical-dispatch attribution → learning-update chain in learn mode, with stable indicator/objective identity, finite confidence and timestamped source-region evidence, no duplicate credit, and no evaluator-data leakage. ABTI V82-01 through V82-09 pass on exercised evidence; V82-10 is assessed separately offline. Measure the objective request, validated-objective, and actionable-guidance delays against the documented 2s, 15s, and 20s targets.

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

E-05 records a 10.03-second objective request delay, 34.21-second validated objective delay, and 34.21-second actionable guidance delay, exceeding its 2-, 15-, and 20-second targets. E-04 independently records first committed objective at 34.41 seconds.

**Source**

ABTI checks E-04 and E-05; issue register V887-04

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

Strategic initialization did not produce a validated objective and actionable guidance within the stated timing targets.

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

### V889-05 — Tactical recommendations lack outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line

**Evidence**

T-05 reports 137 recommendations, 79 selected, 57 that changed the CPU decision, and 130 dispatched, but zero outcomes. T-04 shows recommendations were processed successfully (138/138) with capture-to-arbitration p95 of 0.807 seconds.

**Source**

ABTI checks T-04 and T-05; issue register V889-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace records recommendation influence and dispatch but no outcome attribution, preventing assessment of tactical effectiveness.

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

Off Line; configured subset contains only Off Line

**Evidence**

Check B-01 failed because the configured game list contains only Off Line, while the declared profile expects Asteroid Capitalist, Blarglike, Cavebots, and Off Line. This was a completed custom one-game 60-second run, not a standard benchmark.

**Source**

ABTI check B-01; run 20261207_0838 configuration

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The run used a custom game subset and 60-second duration, incompatible with the standard profile.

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

### V889-06 — CPU macros are generated and validated but none are accepted or executed

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Off Line

**Evidence**

Trace metrics report two generated macros, two validation successes, two compilation attempts and typed-compilation successes, but zero compilation successes, zero accepted macros, and zero completed macros. Rejection reasons include invalid scene/episode, failed applicability conditions, and expiry; the corresponding macro rejection check has insufficient evidence for specific reasons.

**Source**

ABTI check T-03 trace-writer metrics and F6-04; run 20261207_0838

**Roadmap milestone**

V4

**Candidate future roadmap associations**

V10

**Target version**

V4

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Macros did not pass the recorded acceptance/compilation lifecycle, and available evidence does not isolate a single cause among invalid context, applicability, or expiry.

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

### V81-06 — Rejection cue attribution and penalty effectiveness remain unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F4, F8, F9

**Affected games**

Off Line

**Evidence**

The run records zero action rejections and no qualifying opportunities for F9-04 or E-03; the per-game summary also records zero rejections. This does not establish a defect in penalty application.

**Source**

ABTI checks F9-04 and E-03; issue register V81-06

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No rejection onset or attributable cue occurred in this run, so runtime penalty behavior could not be observed.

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

### V886-02 — Rejection eligibility effects were not exercised

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F7, F9

**Affected games**

Off Line

**Evidence**

The run records zero action rejections, with F9-04 not applicable because no qualifying failure opportunity was observed. No evidence demonstrates a bypass or penalty defect in this run.

**Source**

ABTI check F9-04; issue register V886-02

**Roadmap milestone**

V8.6

**Candidate future roadmap associations**



**Target version**

V8.6

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection cue occurred, so rejection filtering and its effect on candidate selection were not exercised.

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

### V887-05 — Strategic guidance has no attributed progress evidence

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Affected games**

Off Line

**Evidence**

E-06 reports 29 applicable guidance events and zero followed by attributable objective progress within the 20-second horizon. The check states this is temporal association only and makes no causal claim.

**Source**

ABTI check E-06; issue register context on V887-03 and V887-05 in supplied evidence

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2, V12

**Target version**

V8.8.7

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace contains no attributed objective-progress events following guidance, so its practical influence is unestablished.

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
