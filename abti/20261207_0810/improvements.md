# Improvements

**Counts by category**

CAPABILITY_GAP (8), DEFECT (9), INVESTIGATION (5)

**Counts by severity**

critical (2), high (15), medium (5)

**Counts by target version**

Unresolved (2), V10 (2), V8.1 (4), V8.2 (3), V8.3 (1), V8.7 (3), V8.8.3 (3), V8.8.8 (1), V8.8.9 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-01 — Stagnation-driven action trial cancellation correction lacks live confirmation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

Historically all four games; current Off Line

**Evidence**

The register records 5,984 historical stagnation-driven trial ends and 5,955/5,971 cancellations in A; correction is in code with live confirmation pending. Current R-13 reports zero cancelled fraction among 24 terminal executions, and R-12 reports 24 completed programs, but does not report trial-end causes or reconcile against historical failure conditions.

**Source**

data/experiments/V10.2/20261207_0810/official_runtime/20261207_0810_r01_01_off_line/off_line/episode.json and steps.jsonl; V9 config.json and run.json; harnesses/cpu/adaptive_explorer.py (trial arbitration and end-reason recording); docs/experiments/V8.8.9.md and docs/roadmap.md (historical cause and correction).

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

The V10.2 artifact is a 60-second Off Line-only run, so it cannot confirm behavior across multiple games. Its ABTI summary reports 24 completed programs and zero cancelled actions, but does not expose action-trial end causes or reconcile action replacements against the historical stagnation condition. The official step log records gateway actions, not trial-end reasons. The final screenshot shows active gameplay but cannot establish whether trials were ended prematurely. The named V9 artifact covers all four games, but its config identifies hybrid_config V8.1; it does not establish compatibility with the V8.8.9 correction.

**Cause assessment**

Live confirmation is unavailable because the current run is single-game and its retained runtime evidence omits action-trial end causes. Completion and cancellation totals alone cannot show whether stagnation prematurely ended trials or caused repeated action replacement.

**Confidence**

High that the available artifacts do not resolve the investigation question; no conclusion about corrected live behavior.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The authoritative roadmap directly associates V8.8.9 with correcting repeated CPU action cancellation and identifies multi-game gameplay validation as pending. The supplied evidence does not confirm the correction under compatible live conditions; this is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

Whether stagnation still ends trials prematurely and causes repeated cancellations remains unresolved. The four-game V9 artifact is not shown to use the V8.8.9 correction, and the V10.2 trace lacks trial-end causes. Persistent register state was not changed.

**Proposed change**

Retain the V8.8.9 correction: arbitrate stagnation through the unified trial lifecycle, preserve at least the 0.8-second directional evidence window, and continue a held direction across a trial boundary when it remains selected. For confirmation, capture per-trial start/end events with end reason, action/execution identity, duration, replacement identity and cancellation cause in a compatible four-game runtime.

**Regression test**

No gameplay was run, as requested. Existing artifacts were inspected read-only. A compatible four-game confirmation run remains outstanding.

**Acceptance criteria**

On a compatible runtime across all four games, emit reconcilable trial and execution lifecycle evidence. Show that directional trials are not ended by stagnation before the 0.8-second evidence window, and that stagnation does not cause repeated premature cancellations or replacement of a still-selected held direction. Report per-game counts and causes for every trial end, cancellation and replacement; unexplained or missing lifecycle records fail acceptance.

### V889-02 — Lifecycle remains uncertain despite recorded input and activity evidence

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Current Off Line; historical all four games

**Evidence**

The register says post-input visual-activity confirmation was added and unit-tested, with live validation pending. Current Off Line remains uncertain for 79.8% of lifecycle samples and has zero active gameplay seconds despite 241 physical input events and 297 spatial updates.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0810/episodes/20261207_0810_r01_01_off_line_off_line/trace.jsonl`, the retained frame-8 screenshot, episode evaluator record, `harnesses/lifecycle.py` activity and startup-transition predicates, `agents/gga_adapter.py` timestamp/frame conversion, and the V8.8.9 roadmap acceptance text. No gameplay was run and no files were modified.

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

In the retained Off Line episode, frame 8 visibly shows the title and “press space to start.” Space is physically dispatched at 0.6s. The first completed visual assessment arrives at 0.8s with no change; at 1.0s the screen changes substantially (difference 0.0182, changed fraction 0.110), but lifecycle evidence remains title and then uncertain. Later assessments frequently show small changes (roughly 0.002–0.004 difference) marked static/repetitive. The official evaluator reports playing for 50.1s, and the episode records score gains and resets, confirming that gameplay did occur. The lifecycle implementation only increments activity confirmation when a fresh frame follows actual input, exceeds an input-free idle baseline, and is not explicit title/terminal evidence; it requires two qualifying frames. The startup baseline and title-transition reference are gathered only before dispatch. Because the first visual assessment was unavailable when the automatic Space action was dispatched, the retained trace does not show that baseline/reference being established before input. I could not verify the later internal baseline values from the retained trace.

**Cause assessment**

The leading cause is a startup evidence-ordering gap: the initial automatic start action can be dispatched before the asynchronous visual assessment produces usable input-free baseline and title-reference frames. Generic post-input motion then cannot satisfy the implementation’s baseline-relative two-frame confirmation predicate. When the recognizer continues to report title, that explicit title finding resets the generic activity streak. Physical input dispatch is therefore present but is not itself accepted as lifecycle evidence. This explains the episode’s missing active confirmation, but the trace does not expose enough internal predicate state to prove that the baseline was empty on every subsequent sample.

**Confidence**

High that lifecycle confirmation failed despite actual play and dispatched input; medium-high that startup baseline/reference readiness is the primary mechanism. The episode evidence confirms the mismatch, while missing internal baseline/predicate telemetry prevents complete confirmation of every rejection.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The issue directly matches V8.8.9’s lifecycle-confirmation scope and acceptance requirement for fresh post-input visual evidence. The episode confirms actual play but no active lifecycle time. This is a proposal for classification only; it does not modify the persistent issue register.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The artifact does not retain idle-baseline sample counts, calculated thresholds, official-frame-order predicate values, or a per-sample activity rejection reason. Therefore the startup baseline race is the best-supported mechanism, but exact rejection attribution remains partially unconfirmed. The reported evaluator playing state is used only as offline evidence and is not proposed as gameplay-agent input.

**Proposed change**

Ensure lifecycle start verification has a usable pre-dispatch visual baseline and title reference before issuing the automatic start input. If the startup action must be dispatched before assessment is ready, record that baseline/reference is unavailable and use a bounded post-dispatch transition check based on distinct ordered frames plus explicit title/terminal precedence; do not count input alone as active evidence. Add trace fields for official-frame ordering, baseline sample count/thresholds, confirmed-input interval, activity streak, and the specific promotion rejection reason so the next run can distinguish missing baseline from insufficient visual response.

**Regression test**

On the next authorized benchmark, inspect the startup interval and confirm that baseline readiness or the documented fallback is recorded before/after the dispatched start action. For a playable transition, require two distinct agent-visible qualifying frames after dispatch and an active lifecycle transition within 2 seconds; retain title/terminal precedence. Also verify that repeated title frames and unrelated menu animation do not promote active. Use an existing synthetic lifecycle fixture for the bounded fallback before live validation; this investigation did not run tests.

**Acceptance criteria**

On a retained Off Line episode, lifecycle evidence must transition to active within 2 seconds of the start input when the official evaluator is in playing state, with source-frame IDs proving two qualifying post-dispatch observations. Lifecycle uncertainty must be below 50% of observed lifecycle time for this episode. Title, loading, overlay, failure, and success evidence must continue to prevent generic-motion promotion. Trace records must expose the baseline/fallback decision and rejection reason.

### V10-01 — Spatial model effectiveness and held-out transfer remain unestablished

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F8

**Affected games**

Current Off Line; prior V10 evidence across four games

**Evidence**

Current S-01 records 297 spatial updates and timing within a 200 ms budget; S-02 records 29 confirmed identity observations and 241 physical inputs but explicitly requires annotated fixtures to establish accuracy. No V82 reward alignment pairs are available. The run is one 60-second custom subset and cannot establish benchmark effectiveness or held-out transfer.

**Source**

Read-only review of `docs/roadmap.md` V10 scope/acceptance/current gate, `harnesses/cpu/spatial.py` identity and navigation output conditions, `tools/abti/checks.py` S-01/S-02 criteria, and the spatial.world_state events in `data/experiments/V10.2/20261207_0810/episodes/20261207_0810_r01_01_off_line_off_line/trace.jsonl` for 0.4–59.6 seconds. No gameplay was run and no files were changed.

**Roadmap milestone**

V10

**Candidate future roadmap associations**



**Target version**

V10

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The authoritative roadmap V10 acceptance requires annotated multi-game fixtures for identity, tracking, motion prediction and navigation, plus transfer games not used for tuning. In the inspected V10.2 Off Line trace, 297 spatial updates are recorded and navigation suggestions are false throughout; the world state reports no confirmed player identity in most updates, with only short-lived provisional track `cpu-provisional:gga-1:off_line:137` around 1.8–5.2 seconds. The grid is 20×20 but has no reconstructed traversable cells. Spatial updates therefore establish runtime operation and timing, not accurate world state or useful navigation. The supplied artifact has one 60-second game episode; it cannot establish multi-game gameplay benefit or held-out transfer. No annotated-fixture results were present in the supplied evidence.

**Cause assessment**

The available validation evidence measures spatial update activity and input-motion identity confidence, but does not compare spatial outputs against annotations or link navigation outputs to gameplay outcomes. In this episode, the required outputs were largely absent: stable player identity, reconstructed navigation grid, and navigation suggestion. Multi-game and held-out evaluations are also unavailable.

**Confidence**

High that the supplied evidence does not establish the requested accuracy, navigation effectiveness, gameplay benefit, or transfer. The specific cause of absent or unstable tracking is not confirmed by this investigation.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F3", "F8"], "justification": "The V10 roadmap explicitly associates spatial/world modelling with V10. The issue remains a capability gap because current evidence shows operation but not annotated accuracy, navigation effectiveness, gameplay benefit, or held-out transfer. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10"}

**Remaining uncertainties**

The provided paths and evidence do not include the annotated fixtures or compatible multi-game/held-out evaluation results needed to answer whether those results exist elsewhere. No causal attribution for unstable or absent tracking was made.

**Proposed change**

Keep V10 effectiveness and transfer unvalidated until the existing pipeline is evaluated against annotated fixtures and compatible multi-game and held-out runs. Use the fixtures to measure player-identification precision/recall, tracking precision/recall and ID stability, camera-motion error, velocity/trajectory error, navigation-grid reconstruction, and path cost. Then compare gameplay outcomes against a compatible baseline and evaluate transfer on games excluded from tuning. Investigate the tracking failure only if those artifacts show a repeatable failure mode; current evidence does not identify a specific implementation defect to patch.

**Regression test**

Read-only evidence check only; no tests or gameplay were run. The supplied artifact contains one 60-second Off Line episode, with no spatial navigation suggestion or reconstructed traversable grid in its spatial updates. No annotated multi-game fixture report or held-out evaluation is available in the supplied materials.

**Acceptance criteria**

For the roadmap's V10 gate: report annotated multi-game measurements for player identification, camera motion, entity detection/tracking and ID stability, velocity/trajectory prediction, navigation reconstruction and path cost; show navigation outputs from source-grounded tracks; report compatible baseline gameplay outcomes and a separate held-out transfer result on games excluded from tuning. Retain the existing real-time budget and agent-visible provenance constraints. Until those results exist, mark spatial gameplay effectiveness and held-out transfer as unestablished.

### V81-05 — Lifecycle confirmation remains uncertain during interactive play

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Current Off Line; historical evidence across all four games, especially Off Line

**Evidence**

E-01 reports uncertain/unknown lifecycle state for 47.4 of 59.4 seconds (79.8%). Current run records title 20.2% and uncertain 79.8%; no active gameplay time is reported. The register says live confirmation remains open.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0810/episodes/20261207_0810_r01_01_off_line_off_line/trace.jsonl`, focused lifecycle and visual-assessment logic in `harnesses/lifecycle.py`, and lifecycle roadmap records in `docs/roadmap.md`.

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

In the V10.2 Off Line trace, Space was dispatched at 0.6s from a title observation. Subsequent observations and visual assessments occurred, but lifecycle changed from title to uncertain at 1.6s and never reported active. Visual assessments show small changes and mostly stagnation; they do not establish active gameplay. Separately, ordinary CPU decisions did run while lifecycle was uncertain: the trace reports 297 CPU opportunities and later decisions explicitly select CPU actions with `cpu_suppressed_by_lifecycle: false`. The run therefore supports uncertainty fallback, but does not confirm active play from fresh post-input visual activity.

**Cause assessment**

Lifecycle logic receives fresh observations, but the available visual activity signals do not qualify as positive gameplay evidence. In this trace, visual assessments report low change and stagnation, leaving the lifecycle state uncertain. CPU fallback under uncertainty is functioning in the observed decisions.

**Confidence**

High that CPU decisions were allowed under uncertainty; high that this run did not confirm active play. The cause of missing positive visual evidence is not isolated by the trace, so confidence in the underlying lifecycle detection cause is moderate.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The central question remains only partially resolved: the trace confirms ordinary CPU decisions under uncertainty but contains no positive active-play confirmation. The authoritative roadmap retains V81-05 as a V8.1 progression blocker pending benchmark evidence, so that association is supported.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The saved trace does not establish whether the missing active confirmation comes from the visual detector, the captured frames, or the game’s visible activity cues. Reference trace intervals were not needed to answer the supported portion, and no saved evidence in the inspected run confirms active play.

**Proposed change**

Retain uncertainty as a valid state that permits ordinary CPU decisions, while diagnosing why post-input visual activity does not produce positive active evidence. The trace alone does not justify changing detection thresholds or treating small image changes as proof of active play. Confirm capture-to-assessment frame freshness and validate an active signal using compatible saved observations before choosing an implementation change.

**Regression test**

For a compatible run, correlate each lifecycle evaluation with its source observation/frame and the preceding dispatched input. Show that fresh post-input visual activity yields active when supported; separately show that uncertain state continues to select and execute ordinary CPU decisions. This investigation did not run gameplay or tests.

**Acceptance criteria**

In a compatible live run, at least one fresh post-input visual observation with independently visible gameplay activity must produce lifecycle state `active`; observations without decisive lifecycle evidence must remain `uncertain` while ordinary CPU decisions are selected and dispatched. Preserve source observation/frame correlation in the trace so both outcomes are measurable.

### V883-01 — Objective and indicator discovery has not yielded validated reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Current Off Line; previously all four games

**Evidence**

V82-01 reports zero indicator discovery events; V82-02 through V82-10 have no measurements, reward events, attribution, learning updates, or alignment pairs. Objective initialization occurred at 31.61 seconds, but that does not establish indicator measurement or learning.

**Source**

Issue register V883-01 and V887-01; 20261207_0810 V82-01–V82-10 and E-04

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

The end-to-end objective indicator, measurement, reward attribution, and learning path has no successful runtime evidence in this run.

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

### V883-02 — Cross-episode stale lifecycle OCR remains live-unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line and cross-game runtime

**Evidence**

The register records the stale-evidence correction as implemented but benchmark verification pending. This run is a single Off Line episode and E-01 shows substantial uncertainty; it does not exercise cross-episode stale OCR rejection.

**Source**

Issue register V883-02; 20261207_0810 E-01 and one-episode configuration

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

The supplied run does not provide cross-episode evidence to verify freshness enforcement.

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

### V886-01 — Objective reward influence remains unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

Current Off Line; prior evidence across all games

**Evidence**

V82-04 through V82-10 report no objective reward events, attribution, learning updates, or offline alignment pairs. The single-game score is 0.079385, but the run is a custom subset and incompatible with references; it cannot establish reward influence or comparative improvement.

**Source**

Issue register V886-01; 20261207_0810 V82-04–V82-10 and B-04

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

The supplied trace has no objective reward evidence with which to assess whether reward learning affects selection or outcomes.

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

### V886-02 — Rejection eligibility effect remains unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

Current Off Line; prior evidence across all games

**Evidence**

Current run has zero action rejections; F9-04 is NOT_APPLICABLE. The register says live rejection effect remains unverified.

**Source**

Issue register V886-02; 20261207_0810 F9-04 and per_game action_rejections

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

There was no qualifying rejection opportunity to establish the effect on candidate selection.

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

### V886-03 — Visual change is not confirmed action-effect evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Current Off Line; prior evidence across all games

**Evidence**

S-01 and S-02 pass update timing and input-grounded identity evidence, but S-01 explicitly does not establish visual accuracy, and S-02 says accuracy requires annotated fixtures. V82 reward and learning checks show no attributed effect evidence.

**Source**

Issue register V886-03; 20261207_0810 S-01, S-02, V82-05–V82-06

**Roadmap milestone**

V10

**Candidate future roadmap associations**



**Target version**

V10

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Spatial updates and input-linked identity evidence do not by themselves establish accurate entity state changes caused by actions.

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

### V887-02 — Routine coaching may be crowded out by focused strategic requests

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

Previously all four games; current Off Line

**Evidence**

The issue register records historically low routine-coaching share and requests fresh evidence. Current E-05 reports a 10.04-second objective request delay and 31.41-second validated objective/actionable-guidance delays against 2/15/20-second targets; E-06 records zero followed guidance events with attributable progress among 52 applicable guidance events.

**Source**

Issue register V887-02; 20261207_0810 E-05 and E-06

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current evidence shows slow strategic initialization and no attributed progress after applicable guidance, but does not expose request-class scheduling counts to confirm request starvation.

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

### V887-03 — Persistent gameplay guidance has no demonstrated objective-progress effect

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Previously all four games; current Off Line

**Evidence**

E-06 reports 52 applicable guidance events and zero followed by attributable objective progress within 20 seconds. The report explicitly characterizes this as temporal association, not causation; V82 has no reward events or learning updates.

**Source**

Issue register V887-03; 20261207_0810 E-06 and V82-05–V82-06

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributed objective-progress evidence demonstrates that persistent guidance improves outcomes; causal contribution cannot be inferred from the temporal association check.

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

### V887-04 — Strategic objective and actionable guidance initialize too slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Current Off Line; previously all four games

**Evidence**

E-05: objective request delay 10.04 seconds, validated objective 31.41 seconds, and actionable guidance 31.41 seconds; targets are 2, 15, and 20 seconds respectively. E-04's first committed objective at 31.61 seconds is consistent with delayed initialization.

**Source**

Issue register V887-04; 20261207_0810 E-04 and E-05

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

Objective request, validation, and actionable guidance arrive later than their stated timing targets.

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

### V889-03 — Objective indicator measurement and reward attribution remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Current Off Line; historically all four games

**Evidence**

The register records indicator-specific fresh visual anchors as unit-tested, with end-to-end attribution pending. Current V82 checks show no indicator discoveries, measurements, rewards, or learning updates.

**Source**

Issue register V889-03; 20261207_0810 V82-01–V82-10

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

No successful runtime indicator-to-measurement-to-reward path is evidenced in the supplied run.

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

### V889-04 — Tactical influence has no attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Current Off Line; historical all four games

**Evidence**

T-05 reports 132 recommendations, 63 selected, 30 changed CPU decisions, and 87 dispatched, but zero outcomes. T-04 reports 134/134 successful tactical requests and 0.808-second capture-to-arbitration p95. Thus requests and influence are observed without attributable outcome evidence.

**Source**

Issue register V889-04; 20261207_0810 T-04 and T-05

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

The trace records recommendation selection and dispatch but contains no attributed outcomes for evaluating tactical benefit.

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

### V889-05 — Tactical recommendations lack initial outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Current Off Line; historically all four games

**Evidence**

The current run has 132 recommendations, including 30 changes to CPU decisions and 87 dispatches, but T-05 reports zero outcomes. Current data does not show whether bounded exploration opportunities were exercised or yielded attribution.

**Source**

Issue register V889-05; 20261207_0810 T-05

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

No recommendation-to-outcome attribution is recorded, so recommendation effectiveness remains unknown.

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

### B-01-20261207 — Custom subset run does not match declared benchmark profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

B-01 FAIL: configured game set contains only Off Line, while the declared standard profile expects Asteroid Capitalist, Blarglike, Cavebots, and Off Line. This 60-second custom subset is not standard benchmark acceptance evidence.

**Source**

20261207_0810: B-01; benchmark config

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

The run was configured for a custom one-game subset rather than the declared four-game profile.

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

### V883-05 — Persistent rejection cues can be re-credited

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Historically Cavebots

**Evidence**

The register records cue/dispatch deduplication as implemented but benchmark verification pending; current Off Line reports no action rejections and cannot verify persistent-cue behavior.

**Source**

Issue register V883-05; 20261207_0810 per_game action_rejections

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

The current run contains no rejection-cue opportunity to validate deduplication.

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

### V81-06 — Recognized rejection cues lack demonstrated penalty effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Historically Cavebots; current Off Line has no action rejections

**Evidence**

The register leaves runtime onset-to-penalty-to-selection confirmation open. Current Off Line reports zero action rejections, so it supplies no qualifying validation evidence.

**Source**

Issue register V81-06; 20261207_0810 per_game action_rejections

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

The current episode had no rejection cue opportunity; the previously documented attribution chain remains unverified live.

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

### V883-04 — Cavebots missed-boundary cause remains unconfirmed in a new benchmark

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The register preserves this investigation based on historical missed boundaries and phase attribution. Current run contains only Off Line and zero missed boundaries, so it provides no new Cavebots timing evidence.

**Source**

Issue register V883-04; 20261207_0810 R-04 and configured games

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

No current Cavebots timing observations are supplied to establish recurrence or the dominant phase.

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

### V10-02 — Generated macro compilation and acceptance fail in the observed attempts

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Off Line

**Evidence**

Two macros were generated and both passed typed compilation, but compilation successes are 0, accepted macros 0, and completed macros 0. Recorded rejection reasons include scene/episode invalid, applicability failure, and expired; lifecycle reports 20 transitions. These observations do not isolate a single common cause.

**Source**

20261207_0810 T-03 trace metrics and macro lifecycle counters

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Observed attempts fail at compilation or subsequent applicability/freshness admission; supplied aggregate evidence does not identify which stage explains each failure.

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

### V81-02 — Decision boundary overruns and missed-boundary attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Historically Cavebots and Asteroid Capitalist; current Off Line run has no missed boundaries

**Evidence**

The supplied register records historical missed-boundary evidence and keeps this issue open. Current R-04 reports zero missed boundaries; current run does not establish a new regression or resolve historical causes.

**Source**

Issue register V81-02; 20261207_0810 R-04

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

Historically observed missed boundaries had multiple candidate costs; current evidence provides no qualifying misses to attribute.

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

### V81-03 — Historical score regressions remain unexplained

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Historically Asteroid Capitalist and Cavebots

**Evidence**

The register records score decreases against V8.0-corrected and requires matched trace evidence; the current one-game custom run is incompatible with historical references, as B-04 confirms.

**Source**

Issue register V81-03; 20261207_0810 B-04 and references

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

The available comparisons do not isolate behavioral causes under compatible benchmark conditions.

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
