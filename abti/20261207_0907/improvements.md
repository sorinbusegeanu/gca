# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (11), INVESTIGATION (3)

**Counts by severity**

critical (2), high (11), medium (3)

**Counts by target version**

V8.1 (4), V8.2 (1), V8.8.3 (3), V8.8.6 (3), V8.8.7 (3), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains uncertain during interactive play

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Off Line in current evidence; all four games in prior register evidence

**Evidence**

The current Off Line episode spent 49.2 of 59.4 lifecycle seconds uncertain or unknown (82.8%). Earlier register evidence also records missing active confirmation and recovery exhaustion; this run does not demonstrate resolution.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0907/episodes/20261207_0907_r01_01_off_line_off_line/trace.jsonl`, retained screenshot frame 8, `harnesses/lifecycle.py` around active-HUD, numeric-indicator and transition verification gates, and the V8.1 acceptance text in `docs/roadmap.md`. No gameplay was run and no files were changed.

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

In the Off Line trace, the initial screenshot (frame 8) visibly shows “press space to start.” The agent dispatches Space, but lifecycle stays title through verification, then becomes uncertain. Later OCR reads numeric HUD values, but lifecycle evidence repeatedly records official_frame_order=false and official_after_dispatch=false, so it does not confirm active play. The episode has zero confirmed active seconds and no recorded recovery exhaustion. Evaluator score changes are not agent-visible confirmation. The inspected frame 8 supports the title classification; the later title screenshot could not be inspected because that file was not retained.

**Cause assessment**

The active-state gate requires source-grounded, fresh post-dispatch evidence. In this run, the observation carries frame IDs and elapsed time, while its capture timestamp is explicitly uncertain; the lifecycle check does not recognize authoritative frame ordering for its numeric-HUD and transition gates. Consequently, OCR readings and visual changes cannot establish that gameplay began after the Space dispatch. The trace therefore confirms an evidence/provenance gap in this episode, but cannot establish that recovery exhaustion is defective or that the gap affects all four games.

**Confidence**

High that active play was not confirmed in this trace; medium that missing recognized frame/game-clock ordering is the direct cause, because the relevant runtime public_info fields were not fully inspected. Low on recovery exhaustion behavior: this run does not exercise it.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative V8.1 lifecycle acceptance explicitly requires distinguishing active play, verifying dispatched lifecycle actions, and allowing safe CPU play under uncertainty; it also makes closure of V81-05 a progression gate. Current evidence does not satisfy those criteria.", "roadmap_milestone": "V8.1", "severity": "critical", "target_version": "V8.1"}

**Remaining uncertainties**

Confirmation remains unavailable for whether the runtime supplied the expected frame-rate/game-clock metadata, whether later retained screenshots visually show the transition, and whether recovery reaches its retry bound. No complete benchmark or cross-game evidence was inspected; the investigation resolves the observed evidence gap, not the full acceptance question.

**Proposed change**

Preserve and propagate authoritative observation ordering for this runtime: bind each screenshot/frame identity and episode time to the accepted physical-dispatch time, then use that ordering to admit only fresh post-input OCR and distinct visual transitions. For Off Line, confirm active play from a full-frame scan that no longer shows the start prompt plus either a current gameplay-state cue or a numeric indicator supported by three increasing readings from the same region after the dispatch. When evidence remains ambiguous, retain ordinary CPU decisions; for a confirmed title/death/recovery state, issue only the documented transition action, verify against a later ordered frame, and stop retrying at the configured attempt bound while recording exhaustion.

**Regression test**

Not run, per read-only/no-gameplay scope. Offline regression should replay ordered and unordered frame/dispatch fixtures: ordered post-input start-screen exit and supported HUD progress confirm active; stale/pre-dispatch evidence and evaluator-only scores do not; uncertain evidence permits CPU decisions; repeated failed transitions stop at the configured bound and emit recovery exhaustion.

**Acceptance criteria**

On a valid complete four-game benchmark, demonstrate at least one trace-backed positive active confirmation after a physical lifecycle dispatch where applicable; report per-game active-confirmation and recovery attempt/exhaustion counts; keep lifecycle uncertain/unknown below the configured 50% limit; verify that unresolved uncertainty still permits CPU decisions. Include a failed-transition fixture showing retries stop at the configured maximum. The current single-game run is not acceptance evidence.

### V889-01 — Stagnation-driven action cancellation requires live confirmation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games in prior evidence

**Evidence**

The register records the historical cancellation defect and says the correction is unit-tested but live confirmation is pending. Current run reports 223 completed actions and 29 completed programs, with no excessive terminal cancellation; it does not report whether the prior stagnation condition was exercised.

**Source**

`data/experiments/V10.2/20261207_0907/episodes/20261207_0907_r01_01_off_line_off_line/trace.jsonl` (stagnation events and trial endings, including sequences 43, 259, 448, 648, 774, 1069, 1133, 1244, 2178 and 2289); retained screenshot `screenshots/000000472.jpg`; `harnesses/cpu/adaptive_explorer.py` around lines 1168–1195 and 1255; `docs/roadmap.md` V8.8.9 entry and acceptance scope.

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

The V10.2 `off_line` trace contains six explicit `strategy.event` stagnation opportunities (at 1.0, 11.0, 21.0, 31.2, 41.4 and 51.6 seconds). Nine dispatched action trials ended with `sustained_stagnation`; each lasted about 0.802–0.811 seconds. The same episode records 80 trials completing at their maximum duration, 29 completed action programs, and zero `action.execution` records marked canceled. A retained screenshot in this interval shows an active game scene, consistent with the trace’s changing visual evidence. This is one live episode, not the required four-game confirmation.

**Cause assessment**

The historical repeated-cancellation failure is not reproduced in this episode. The current controller waits for at least 0.8 seconds of dispatched-action evidence before treating stagnation as an interruption, then ends the trial and can select another action. The nine observed interruptions are consistent with that threshold; no action-program cancellation is recorded. Remaining uncertainty is cross-game coverage, not an identified runtime failure in this episode.

**Confidence**

High for the inspected `off_line` episode; insufficient to confirm behavior across all four games or close the register issue.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The live episode supports the corrective behavior under exercised stagnation conditions, but the issue explicitly covers all four games and this artifact contains only `off_line`. Keep progression blocked pending the remaining game confirmations; V8.8.9 is the roadmap milestone directly associated with the cancellation correction.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V8.8.9"}

**Remaining uncertainties**

The inspected evidence establishes behavior only for `off_line`. It does not establish whether the other three games exercise the same condition or whether their action programs avoid repeated cancellation. The run’s configuration check reports a one-game set instead of the four-game profile, reinforcing that this artifact cannot close the cross-game confirmation.

**Proposed change**

No further code correction is supported by this trace. Preserve the existing minimum 0.8-second evidence window before stagnation interrupts a dispatched trial. To resolve the outstanding issue, validate the same trace criteria on the remaining three official games and confirm interruption reasons and action-program completion/cancellation outcomes.

**Regression test**

Read-only inspection only. No gameplay was run and no files were changed. In this episode: 6 stagnation events; 9 sustained-stagnation trial interruptions, all after approximately 0.8 seconds with dispatch confirmed; 80 maximum-duration trial completions; 29 completed action programs; 0 canceled action-program records.

**Acceptance criteria**

For the complete four-game live validation, require stagnation-triggered trial interruptions to occur only after at least 0.8 seconds of confirmed dispatch, with zero premature stagnation interruptions and zero repeated action-program cancellations. Report per-game stagnation opportunities, trial interruption reasons/durations, and completed versus canceled action programs. This run satisfies those observed episode-level thresholds for `off_line` only; the four-game acceptance remains open.

### V81-06 — Recognized rejection cues lack live penalty-effect evidence

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots; prior evidence

**Evidence**

The issue register records historical rejection matches without penalties and says live onset-to-selection validation remains open. The current run has zero action rejections, so it does not exercise the chain.

**Source**

Issue register V81-06; current R-05 and per-game action_rejections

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

No fresh rejection onset was observed to verify target attribution, penalty application, and subsequent selection change.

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

### V883-01 — Objective indicators do not reach measured reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line currently; all four games in prior evidence

**Evidence**

The current run discovers one objective-linked indicator but records zero measurements, reward events, attributed rewards, or learning updates. The supplied checks mark those stages insufficiently evidenced; prior register entries describe the same end-to-end gap.

**Source**

Current trace: `data/experiments/V10.2/20261207_0907/episodes/20261207_0907_r01_01_off_line_off_line/trace.jsonl`, events 2626–2627, 3980–3983, 3988–3993, 4014–4024; retained screenshots `screenshots/000000792.jpg` (active play) and `screenshots/000001176.jpg` (title). Comparison: `data/experiments/V9/20261206_local-score-validation2/episodes/20261206_local-score-validation2_r01_off_line/trace.jsonl`, events 1272–1277. Implementation: `harnesses/hybrid.py` indicator routing/measurement flow and `harnesses/rewards.py` applicability gate. Roadmap: `docs/roadmap.md`, V8.2 scope and acceptance.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the current Off Line trace, indicator discovery was routed from observation gga-1:off_line:796 at elapsed 39.8s (sequence 2626), after 10.21s eligible wait. The model response took 19.05s and arrived at elapsed 58.68s (sequences 3980–3982); indicators were registered at 58.81s (sequence 3988). The next observations produced measurement skips for both indicators: at 59.0s, lifecycle `uncertain`; at 59.4s, lifecycle `title` (sequences 3992–3993 and 4023–4024). The retained frame 000001176.jpg shows the title screen. No indicator measurements, reward events, physical-dispatch-attributed rewards, or objective reward learning updates follow. The earlier V9 Off Line trace repeats the pattern: registration at 52.23s followed by title-state skips at 52.4s. The applicable lifecycle gate in `harnesses/rewards.py` deliberately rejects uncertain state unless fresh configured anchors support it.

**Cause assessment**

Discovery scheduling and inference latency defer registration until the useful active window has ended. The current discovery request waited about 10.2s while eligible, then required about 19.05s for inference. Registration therefore used an old source observation and occurred as the episode showed the title state. The applicability gate correctly skipped measurements there; with no valid measurements or reward events, physical-dispatch attribution and learning had no input. The repeated prior-run pattern supports a recurring timing gap rather than a defect in downstream attribution or learning execution.

**Confidence**

High for the current episode’s pipeline stop and timing cause; downstream stages were never reached, so their behavior is not implicated by this evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The evidence locates the recurring failure in objective indicator discovery timing, before measurement, attribution, and reward learning. V8.2 explicitly owns objective-aligned reward extraction and CPU learning, with applicable acceptance criteria for physical-dispatch attribution and measurable learning influence. This classification is a proposal only; no persistent register was changed.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The supplied current evidence covers only Off Line, and the earlier trace inspected for comparison also covers Off Line; the stated historical all-four-games scope was not independently verified. The episode shows a title-state transition by the time measurements were attempted, but this investigation does not establish why the lifecycle classifier remained uncertain during the earlier active-looking frame.

**Proposed change**

Proposed corrective work: give indicator discovery sufficient scheduling priority to start while an informative, applicable scene is fresh; attach source age to the response and reject or re-request definitions whose source observation is stale or whose lifecycle/scene has changed before registration. Keep lifecycle applicability checks intact. Add trace evidence for request eligible wait, source-to-response age, registration lifecycle, and why a definition was rejected or refreshed. After timely registration, allow fresh observations to establish measurements before testing physical-dispatch attribution and applied learning.

**Regression test**

Read-only investigation only; no files were changed and no gameplay or tests were run. The evidence for follow-up validation should demonstrate, on a fresh Off Line episode, discovery registration while the indicator remains applicable, at least two fresh valid measurements, a change event linked to an eligible physical dispatch, and exactly one applied CPU learning update for that attributed reward. Include a stale-response case that is rejected or refreshed without bypassing lifecycle gating.

**Acceptance criteria**

For each episode in the agreed V8.2 evaluation, record bounded trace evidence of discovery eligible wait and source age. Require at least one valid measurement per registered applicable indicator while its scene/lifecycle is current; for a measurable change, require a reward event referencing fresh ordered observations and an eligible physical dispatch; for each learning-eligible reward, require exactly one applied update with the matching candidate identity. Stale discovery responses must not register silently, and uncertain/title observations must remain gated unless explicitly supported by the indicator’s fresh visual applicability conditions. Evaluate gameplay benefit separately under the roadmap’s matched benchmark protocol.

### V883-02 — Lifecycle evidence may remain stale or fail to confirm transitions

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime in prior evidence

**Evidence**

Current lifecycle uncertainty remains high despite clean lifecycle telemetry accounting. The evidence does not establish stale OCR in this run, but the previously observed lifecycle-confirmation issue remains unresolved in the supplied register.

**Source**

Read-only inspection of `harnesses/lifecycle.py` freshness and transition checks; episode `trace.jsonl` around sequences 2243 and 4014–4019; screenshots `000001176.jpg` and `000001184.jpg`. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In episode `gga-1:off_line`, lifecycle evaluation at 59.2 s labeled observation 1184 `title` and chose Space, using OCR `title` from observation 1176. The corresponding screenshots show the mismatch: frame 1176 is the title screen (“press space to start”), while frame 1184 shows the active playfield. The source recognition event records the older OCR as applied to current state; its source age was about 0.4 s. Earlier in the same episode, numeric HUD evidence was repeatedly marked active in its gate diagnostics but rejected as unable to verify the newer dispatch. All observed lifecycle events retain the episode ID, so the concrete failure is stale evidence being applied across observations, not missing episode identity.

**Cause assessment**

Lifecycle classification does not consistently use ordered source-frame freshness when capture timestamps are uncertain. In this official trace, `official_frame_order` is false despite ordered frame IDs, so current-state checks cannot use that ordering to prevent delayed OCR from an older frame overriding a newer observation. The classifier then issues lifecycle actions from the stale title state.

**Confidence**

High. The trace decision, OCR provenance, and two corresponding screenshots directly establish a stale title classification overriding an active frame. The precise reason official frame ordering was unavailable in this run is inferred from the classifier gate and emitted diagnostics.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "V8.8.9 explicitly covers lifecycle confirmation from fresh post-input visual evidence and includes F2/F7. This retained V10.2 trace shows that lifecycle confirmation remains incorrect when delayed OCR from an older frame overrides current visual evidence; classification is a proposed register update only.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace establishes the stale classification and its effect. It does not establish why the run reports `official_frame_order=false` despite ordered frame IDs, nor whether the same failure occurs in other games. No persistent register update was made.

**Proposed change**

Use episode-scoped frame order as an authoritative freshness signal when frame IDs are monotonic and valid, even if wall-clock capture timestamps are uncertain. A delayed OCR result from an older frame must not set or preserve the current lifecycle state when a newer frame is available; classify the current frame or retain uncertainty until fresh evidence resolves it. Apply the same ordering rule to numeric HUD evidence and post-dispatch confirmation.

**Regression test**

Add deterministic regression cases where delayed title OCR from frame N arrives while frame N+1 shows active gameplay, and where stale numeric HUD evidence arrives after a newer dispatch. Assert the stale result cannot classify the newer frame or authorize a title recovery action. Add a positive case where current-frame evidence confirms the transition. Acceptance: zero stale-source lifecycle state applications across these cases; every confirmed transition cites the current or a later episode frame and satisfies the post-dispatch condition.

**Acceptance criteria**

For retained traces, every lifecycle state that authorizes an action must be supported by fresh evidence from the current or newer frame in the same episode. Specifically, frame 1184 must not be classified as title from frame 1176 OCR; it must classify active from current visual evidence or remain uncertain without dispatching a title action. Confirm with focused regression cases and a retained benchmark artifact.

### V886-01 — Objective reward availability and influence remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

Off Line currently; all games in prior evidence

**Evidence**

Current evidence has no objective reward events or learning updates, and the offline alignment check has zero pairs. The issue register records this as open pending live reward influence evidence.

**Source**

Current checks V82-04–V82-10; issue register V886-01 and V887-01

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Objective reward evidence has not been demonstrated through extraction, attribution, and influence on action selection.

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

### V886-02 — Rejection eligibility effect remains unverified in live selection

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games in prior evidence; no rejection observed in current Off Line run

**Evidence**

The current run has zero action rejections, so it cannot verify rejection penalties or selection effects. The register leaves live rejection effect open.

**Source**

Issue register V886-02 and V81-06; current per-game action_rejections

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

No attributable rejection cue occurred to demonstrate that centralized candidate scoring respects rejection eligibility in gameplay.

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

### V886-03 — Visual changes do not establish causal action/entity effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games in prior evidence; current run lacks confirmed relationships

**Evidence**

The register says live traces had no confirmed action/entity relationships. Current evidence reports one confirmed player identity observation but does not establish repeated causal action/entity effects or their use in learning.

**Source**

Issue register V886-03; current check S-02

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

Observed visual or identity changes do not yet provide repeated, uniquely dispatched evidence sufficient to validate action/entity relationships.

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

### V887-02 — Routine coaching may be underserved by focused strategic requests

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All games in prior evidence; current Off Line run

**Evidence**

The register reports few routine coaching requests amid focused requests. Current evidence shows five model calls, but does not provide a request-type distribution sufficient to determine whether the issue persists.

**Source**

Issue register V887-02; current model call and request evidence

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

Prior request allocation favored focused investigations, while current evidence is insufficient to establish whether fairness changes resolved the imbalance.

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

### V887-03 — Persistent guidance effectiveness remains unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All games in prior evidence; current Off Line run

**Evidence**

Current ABTI associates 150 applicable guidance events with zero followed by attributed objective progress. The report explicitly cautions that this is temporal association, not causal evidence. Earlier register evidence also left guidance effectiveness open.

**Source**

Current check E-06; issue register V887-03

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

No attributed objective progress is available to establish whether persistent guidance improves outcomes or whether diagnostic responses disrupt it.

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

### V887-04 — Validated objective and actionable guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5, F8

**Affected games**

Off Line currently; all games in prior evidence; Off Line only in current run

**Evidence**

Current objective request delay is 10.03 seconds, validated objective delay 29.21 seconds, and actionable guidance delay 29.21 seconds, exceeding the supplied 2, 15, and 20 second targets respectively for the latter two stages. First committed objective appears at 29.41 seconds.; B-01 fails because the run contains only Off Line rather than the declared four-game set. The run is a 60-second custom subset and its references are classified incompatible; its score cannot be treated as standard version benchmark evidence.

**Source**

Current checks E-04 and E-05; issue register V887-04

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

Objective validation and actionable guidance arrive later than their stated initialization targets.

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

### V889-04 — Tactical influence and outcome accounting lack attributable outcomes

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line currently; all four games in prior evidence

**Evidence**

Current tactical analysis records 25 changed CPU decisions and 51 dispatches, but zero attributable outcomes. Earlier register evidence identifies tactical influence and outcome accounting as open; current warning provides no outcome evidence.

**Source**

Current check T-05; issue register V889-04 and V889-05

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

Recommendations and dispatches are recorded, but outcome attribution is absent, preventing validation of tactical benefit.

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

### V883-05 — Persistent rejection cues lack live deduplication validation

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots; prior evidence

**Evidence**

The register says cue/dispatch deduplication was implemented but live verification remains open. The current run records no action rejections and cannot validate deduplication.

**Source**

Issue register V883-05 and V81-06; current per-game action_rejections

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No fresh persistent cue was observed to verify one-time attribution and penalty behavior.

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

### V883-04 — Cavebots missed-boundary cause remains unvalidated

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; prior evidence

**Evidence**

Prior register evidence attributes missed boundaries to recognition and CPU assessment/selection in one run, and notes that a targeted recognition optimization did not establish a runtime reduction. The current run is Off Line and cannot validate Cavebots timing.

**Source**

Issue register V883-04 and V81-02; current run game scope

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

The identified historical phase costs have not been shown to resolve missed boundaries in a subsequent relevant benchmark.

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

### V81-02 — Decision boundary overruns and timing attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist; prior evidence

**Evidence**

The supplied current run records no missed decision boundaries. Earlier register evidence attributes missed boundaries to CPU selection and visual recognition in one run, but does not establish that the broader issue is resolved.

**Source**

Issue register V81-02 and V883-04; current checks R-04, R-09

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

Historical timing costs were identified in some phases, but their causes and improvement have not been consistently validated across runs.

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

### V81-03 — Score regressions lack matched behavioral attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots; prior evidence

**Evidence**

The current one-game, 60-second custom subset is incompatible with the cited references, so its score cannot establish a valid comparison. The register records earlier score regressions without a confirmed cause.

**Source**

Issue register V81-03; checks B-01, B-04 and supplied reference classifications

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

Historical score changes were not tied to matched trace intervals and confirmed behavior changes.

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
