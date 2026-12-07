# Improvements

**Counts by category**

CAPABILITY_GAP (9), DEFECT (7), INVESTIGATION (6)

**Counts by severity**

critical (2), high (16), medium (4)

**Counts by target version**

Unresolved (22)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-01 — Stagnation-driven CPU trial cancellation needs live confirmation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games historically; current supplied run covers Off Line only

**Evidence**

The register records 5,984 stagnation-driven trial ends and 5,955 of 5,971 cancellations in historical run A, with code correction and live confirmation pending. In the supplied run, R-12 accounting passes and R-13 reports zero cancelled terminal executions, but this is one 60-second game.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0911/official_runtime/20261207_0911_r01_01_off_line/off_line/steps.jsonl`; four V9 traces under `data/experiments/V9/20261206_local-score-validation2/episodes/`; `harnesses/cpu/adaptive_explorer.py` trial arbitration and `_end_active_trial`; `docs/roadmap.md` V8.8.9 scope; and `docs/abti-issues.md` V889-01 evidence.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The supplied V10.2 run has only Off Line for 60 seconds; its summary records zero cancelled actions, but its official-runtime steps contain no CPU trial lifecycle events. The compatible four-game V9 reference has 4/4 scored episodes. Its traces record 41 `sustained_stagnation` trial interruptions: 12 each in Blarglike and Off Line, 8 in Cavebots, and 9 in Asteroid Capitalist. The sampled interruptions were dispatch-confirmed and lasted about 0.81–0.85 seconds. No cancellation reasons were found in those traces; Off Line records 29 completed executions. This supports persistence through an evidence window, while trial interruption itself still occurs after stagnation assessment. The F02 Cavebots reference is single-game and shows 19 stagnation interruptions, so it does not establish suite-wide behavior.

**Cause assessment**

The historical defect was that stagnation ended a trial during assessment before arbitration could honor the execution horizon, leading to repeated execution cancellations. V8.8.9 moved interruption into arbitration and added a minimum 0.8-second directional-input evidence window. The four-game V9 traces are consistent with that correction, but do not fully confirm cancellation outcomes for every game because they lack complete terminal-execution cancellation records.

**Confidence**

Medium for the 0.8-second persistence correction; low-to-medium for absence of repeated execution cancellation across all four games. The available evidence is compatible but does not provide complete execution-level cancellation accounting across the suite.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "Four-game traces support the implemented 0.8-second persistence behavior but lack complete terminal-execution cancellation accounting. Retain as an investigation pending per-game correlated evidence. V8.8.9 is the directly supported roadmap association; no target version is established.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The V9 traces lack complete terminal execution state and cancellation-reason records for all four games. The supplied V10.2 trace has no trial lifecycle events, so its zero-cancellation summary cannot confirm the issue-specific behavior. This is a proposal only; the persistent register was not changed.


**Proposed change**

The V8.8.9 correction is present: stagnation is considered in arbitration, and dispatched directional inputs receive at least a 0.8-second evidence horizon before reevaluation. Keep that behavior. For definitive confirmation, ensure each trial interruption is correlated to terminal execution state and cancellation reason in trace evidence; investigate any stagnation-linked cancellation before treating the issue as resolved.

**Regression test**

No gameplay or tests were run. Existing evidence check: across the four V9 traces, count stagnation interruptions and inspect their dispatch confirmation, actual duration, and correlated terminal execution states. Result: 41 interruptions, sampled events dispatch-confirmed at roughly the 0.8-second horizon, and no recorded cancellation reasons; complete terminal-state coverage is unavailable.

**Acceptance criteria**

A compatible four-game validation must show, per game, that stagnation assessment does not repeatedly cancel dispatched CPU executions: correlate each trial ID to its terminal execution, show evidence-window persistence of at least 0.8 seconds for directional input, and report zero stagnation-driven execution cancellations. Preserve per-game counts so suite-wide absence is measurable.

### V889-02 — Lifecycle confirmation correction needs full benchmark verification

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games historically; current supplied run covers Off Line only

**Evidence**

The register records historical lifecycle uncertainty despite interactive gameplay and says generic post-input confirmation was unit-tested, with live validation pending. The supplied run reports active lifecycle 75.42% for Off Line but does not cover the other games or report recovery transitions.

**Source**

Read-only inspection of the supplied Off Line trace and lifecycle metrics; relevant lifecycle intervals in V9 and startup-repaired Cavebots traces; `harnesses/lifecycle.py` numeric HUD confirmation and title-frame handling; `docs/roadmap.md` V8.8.9 status. No files were modified and no gameplay was run.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The supplied V10.2 run contains only Off Line, so it cannot establish four-game behavior. In that 60-second trace, lifecycle evidence records 22 transitions, repeatedly toggling between title and active; active confirmation cites a numeric HUD gate requiring fresh, post-dispatch, increasing samples. All 298 decisions selected CPU execution, with no decision timeouts or execution errors. The V9 four-game traces show CPU decisions for all episodes but provide little positive lifecycle evidence: mostly unknown-to-title or unknown-to-uncertain, with no confirmed active state. The startup-repaired Cavebots reference shows uncertain-to-active based on fresh gameplay HUD text, but its decisions have no recorded execution mode. Roadmap V8.8.9 records lifecycle confirmation gameplay validation as pending.

**Cause assessment**

The existing evidence establishes CPU fallback under lifecycle uncertainty in parts of the supplied and reference traces, but does not establish reliable active confirmation, bounded recovery, or their joint behavior across all four games. The supplied Off Line trace also shows repeated title/active toggles, so its confirmations alone do not demonstrate stable lifecycle classification.

**Confidence**

High that the requested four-game verification is unavailable; moderate that the supplied Off Line run exhibits lifecycle instability. The trace evidence is insufficient to determine whether the toggles are false positives without checking the corresponding images and additional game episodes.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The investigation question remains unresolved because the supplied run covers one game, and reference traces do not establish all requested behaviors across the suite. V8.8.9 is the supported lifecycle-confirmation milestone; the roadmap provides no supported target version.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The selected intervals and implementation were inspected, but matching screenshots for the repeated Off Line transitions and sufficient recovery evidence across all four games were not confirmed. This proposal does not change the persistent issue register.

**Proposed change**

Treat this as an evidence gap pending a standard four-game validation. In that validation, inspect lifecycle transition evidence alongside the matching screenshots, confirm active state only from fresh supported evidence, and verify recovery attempts remain bounded while CPU decisions continue during uncertainty. The available evidence does not justify a more specific code correction.

**Regression test**

No tests or gameplay were run. Existing trace evidence confirms CPU decisions in the supplied Off Line episode and V9 episodes; it does not provide complete recovery-transition evidence for all four games.

**Acceptance criteria**

A four-game trace set must show, per episode, active confirmation grounded in fresh visual evidence; bounded recovery attempts with observed outcomes; and ordinary CPU decisions while lifecycle state is uncertain. Report lifecycle transition and recovery counts with screenshot-linked examples, and demonstrate no lifecycle-driven suppression of ordinary CPU decisions during uncertainty. Until those records exist for all four games, mark verification incomplete.

### V10-01 — Spatial model gameplay effectiveness and held-out transfer remain unestablished

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F8

**Affected games**

All four games in the prior V10 evaluation; supplied run covers Off Line only

**Evidence**

The authoritative roadmap says V10 run 20261206_1618 scored 0.057780, below V9 and canonical V8.8.9, produced no player tracks or navigation paths, and lacked held-out transfer evidence. In the supplied run S-01/S-02 pass timing and input-grounded identity checks, but S-02 states accuracy requires annotated fixtures; no score-compatible V10 comparison is supplied.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0911/episodes/20261207_0911_r01_01_off_line_off_line/trace.jsonl, selected retained screenshot, harnesses/cpu/spatial.py, harnesses/hybrid.py, docs/roadmap.md, and the supplied V9 results. No files modified and no gameplay run.

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V11

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the supplied 60-second Off Line run, the trace has 297 spatial.world_state events. The player track is absent in most events; when present, identity confidence reaches 0.627 at most. No event reports a navigation suggestion, path cells, or reconstructed grid. The final screenshot shows a simple playfield with a player-like blue square and colored objects, but it does not provide annotations or establish identity accuracy. The run scores 46 (normalized 0.058899), matching the V9 Off Line score in the supplied reference, so this run does not demonstrate a score gain. The other reference is Cavebots and cannot establish held-out transfer for this Off Line-only run.

**Cause assessment**

The runtime emits spatial updates, but the observed world state is not sufficiently grounded to establish reliable identity or navigation. Identity is intermittent and its confidence is unverified against annotations. The grid contains no reconstructed traversable region, and navigation never produces an output. This run therefore establishes neither annotated spatial accuracy nor gameplay benefit or transfer.

**Confidence**

High that this run does not validate annotated identity, navigation, or held-out transfer. Moderate on the mechanism: the trace shows sparse provisional entity state and no grid/path output, but the supplied evidence does not establish why semantic roles or navigable regions were unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F3", "F8"], "justification": "The authoritative roadmap assigns spatial understanding and world modelling to V10 and explicitly keeps its performance validation gated on source-grounded tracks, score-regression investigation, and held-out transfer. This run adds one Off Line trace but does not satisfy those gates. The roadmap does not identify a corrective target version, so that association remains Unresolved. This is an investigation proposal only and does not update the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied run covers only Off Line and has no annotated ground truth. Its score equals the V9 Off Line reference score, but the evidence provided does not confirm that all scoring and run settings are compatible. The available material cannot establish multi-game accuracy, causal gameplay benefit, or held-out transfer, nor isolate why the navigation grid lacks usable cells.

**Proposed change**

Add or use annotated multi-game spatial fixtures to validate identity and navigation outputs against ground truth; inspect the entity semantic-role and grid-input path where runtime traces show empty occupancy and no navigable cells. Then run score-compatible comparisons on the same games and settings, including games withheld from tuning. Keep identity and navigation claims unvalidated until those outputs are accurate and measured.

**Regression test**

No tests or gameplay were run, as requested. The inspected run supplies runtime trace evidence only; it does not contain annotation-based accuracy results.

**Acceptance criteria**

Annotated fixtures across multiple games report player-identification accuracy, entity tracking precision/recall and ID stability, and navigation reconstruction/path-cost metrics against ground truth. Spatial traces show source-grounded identity and usable navigation outputs where applicable. A fixed-protocol comparison reports per-game and aggregate scores against the compatible predecessor, and held-out games not used for tuning demonstrate transfer with finite score coverage. Define numeric accuracy and score-improvement thresholds before evaluation; none are established by the supplied evidence.

### V81-05 — Lifecycle confirmation and bounded recovery remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games historically, especially Off Line

**Evidence**

The register records absent active confirmation and prolonged recovery exhaustion. The supplied Off Line run spends 24.58% in title and 75.42% active, with no recovery telemetry; E-01/E-02 pass for this run, but do not establish cross-game resolution.

**Source**

Trace evidence: `data/experiments/V10.2/20261207_0911/episodes/20261207_0911_r01_01_off_line_off_line/trace.jsonl`; Off Line screenshots `screenshots/000000032.jpg` and `screenshots/000000080.jpg`. Cavebots evidence: `data/experiments/F02-20261205-startup-repaired-r2/episodes/F02-20261205-startup-repaired-r2_r01_cavebots/trace.jsonl` and `startup_diagnostics/battle_confirmed.jpg`. Four V9 reference traces are under `data/experiments/V9/20261206_local-score-validation2/episodes/`. Relevant implementation: `harnesses/lifecycle.py` active-evidence arbitration at lines 1860–1906 and retry/exhaustion/ownership bounds at lines 2029–2096; `harnesses/hybrid.py` emits lifecycle evidence at lines 4177–4245. The authoritative roadmap identifies V8.1 lifecycle management and requires closing V81-05 for progression at `docs/roadmap.md` lines 266–271.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V10.2 Off Line trace records 11 title→active transitions. The active entries include a numeric HUD gate with `fresh`, `official_after_dispatch`, `post_dispatch`, `current_sample_matches`, and increasing samples; screenshot 000000032.jpg shows the active playfield and HUD. Screenshot 000000080.jpg shows a real title screen, so the later title classifications are visually plausible. However, the trace marks capture timestamps uncertain. The F02 Cavebots trace records one active state supported by fresh gameplay HUD text, and its `battle_confirmed.jpg` shows the gameplay HUD and scene; its lifecycle evidence has no capture timestamp. The V9 reference traces have no active lifecycle evidence in any of the four games. The supplied V10.2 run covers only Off Line, and its recovery metric is null; it records two lifecycle-recovery model requests but no bounded-attempt or exhaustion outcomes. Thus the evidence supports active-state recognition in Off Line and partial evidence in Cavebots, but does not establish the requested capability across all historically affected games.

**Cause assessment**

Confirmation is unavailable because the supplied live evidence is split across runs that do not establish comparable four-game coverage, and the traces do not record enough recovery-attempt and outcome evidence to verify bounded recovery. The implementation has limits (three attempts, one-second retry backoff and transition grace, and a five-second ownership watchdog), but configured limits alone do not demonstrate their runtime behavior.

**Confidence**

High that the question remains unconfirmed; moderate on the evidence interpretation. Off Line has repeated frame-ordered, post-dispatch HUD confirmation, but timestamp uncertainty remains. Cavebots lacks source capture time, and no supplied run demonstrates bounded recovery across all four games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The V8.1 roadmap explicitly includes lifecycle recognition, bounded recovery, and closure of blocking V81-05 criteria. The supplied evidence does not verify active confirmation and bounded recovery across all affected games; this proposal does not alter the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The V10.2 Off Line captures are marked timestamp-uncertain even though the numeric HUD gate records frame ordering and post-dispatch freshness. Cavebots active-state evidence lacks a capture timestamp. The references do not contain a compatible four-game live run with recovery-attempt telemetry, so cross-game confirmation and bounded recovery remain unverified.

**Proposed change**

No code correction is established by this read-only evidence. To resolve the issue, capture an authorized compatible four-game live run and retain lifecycle trace fields for source observation/frame, capture-time certainty, post-dispatch freshness, recovery attempts and outcomes, exhaustion, and CPU fallback. This would distinguish genuine recovery from a configured bound that was never exercised.

**Regression test**

No gameplay or tests were run, as requested. Offline inspection found 11 active lifecycle events and 11 title events in the Off Line trace, zero active events in the four V9 reference traces, and one Cavebots active event with missing capture time. The supplied Off Line recovery metric is null; the trace has two lifecycle-recovery requests but no bounded recovery outcome evidence.

**Acceptance criteria**

On a compatible four-game run, each historically affected game must provide at least one fresh, source-bound active confirmation after any required start/recovery action. Where a visible recovery condition occurs, trace the applicable instruction, dispatched recovery action, attempt count, verification result or exhaustion, and CPU fallback. No unresolved episode may exceed three attempts; retry/transition waits must respect the one-second bounds and lifecycle ownership must return to gameplay by the five-second watchdog. Report games without a naturally occurring recovery opportunity as not exercised rather than passing them.

### V883-01 — Objective indicator measurement, reward attribution, and learning remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games; current supplied run covers Off Line only

**Evidence**

The register traces prior objective/indicator failures to response adaptation omitting progress_indicators and records corrective code with live verification pending. In the supplied run, V82-01–04 pass for one indicator/discovery, but V82-05–07 show zero attributed rewards or learning updates; V82-09–10 lack evidence or qualifying pairs.

**Source**

ABTI issue register; supplied V82-01–07 and V82-09–10

**Roadmap milestone**

V8.2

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

The supplied evidence confirms indicator discovery and measurement integrity but does not establish dispatch-linked reward attribution, learning influence, runtime budget, or offline alignment.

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

### V883-02 — Lifecycle OCR freshness across episodes remains unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The register says stale OCR acceptance was corrected in code but remains open pending live verification. The supplied run's E-01 passes for Off Line, but does not test cross-episode or cross-game evidence freshness.

**Source**

ABTI issue register; supplied E-01 and one-game configuration

**Roadmap milestone**

V8.8.3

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

No supplied benchmark evidence verifies that lifecycle OCR is rejected when stale or sourced from a prior episode.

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

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All games; current supplied run covers Off Line only

**Evidence**

The register records no objective reward events in the prior benchmark. The supplied run has one objective-linked indicator discovery, but no attributed rewards or CPU learning updates (V82-05–07).

**Source**

ABTI issue register; supplied V82-01 and V82-05–07

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Candidate scoring cannot be shown to use measured objective reward when the run supplies no attributed reward or applied learning evidence.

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

### V886-02 — Candidate rejection eligibility effect remains unverified in gameplay

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games; current supplied run covers Off Line only

**Evidence**

The register records the eligibility correction as implemented but says historical cues were unattributed. The supplied run records zero action rejections and cannot establish selection effects.

**Source**

ABTI issue register; supplied per-game action_rejections

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.3

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No fresh rejection cue in the supplied run establishes that rejected candidates are excluded from selection as intended.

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

### V886-03 — Visual change does not establish causal action/entity effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games; current supplied run covers Off Line only

**Evidence**

The register records no confirmed action/entity relationships in prior live traces. The supplied run reports input-grounded identity evidence in S-02, while its explanation explicitly says accuracy requires annotated fixtures; no causal action/entity effect validation is reported.

**Source**

ABTI issue register; supplied S-02 and S-01

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Input-grounded identity and spatial update evidence do not by themselves establish repeated, uniquely dispatched causal effects against environmental motion.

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

### V887-01 — Objective indicators do not yet reach attributed reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All games; current supplied run covers Off Line only

**Evidence**

The register reports prior zero valid measurements, attributed rewards, and CPU updates, with corrections pending live verification. The supplied run passes discovery and measurement integrity but has zero reward attribution and learning updates.

**Source**

ABTI issue register; supplied V82-01–07

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Measurement records are present, but the runtime evidence chain from measurement through dispatch attribution to learning is not demonstrated.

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

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All games; current supplied run covers Off Line only

**Evidence**

The register records state-isolation tests and historical candidate/selection changes but no attributable objective rewards. The supplied run observes 40 applicable guidance events and zero followed by attributed progress (E-06); the check explicitly disclaims causal inference.

**Source**

ABTI issue register; supplied E-06 and V82-05

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Guidance-following and selection changes are not linked to measured objective progress in the available evidence.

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

Off Line; historically all four games

**Evidence**

The supplied run's objective request begins after 20.26 seconds; validated objective appears after 42.23 seconds and actionable guidance after 42.23 seconds. E-05 targets are 2, 15, and 20 seconds. The objective is first recorded at 42.43 seconds (F1-01).

**Source**

ABTI issue register; supplied E-05 and F1-01

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Strategic initialization latency exceeds the supplied request, objective, and guidance targets despite provisional objective availability before first decision.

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

### V889-03 — Discovered objective indicators lack end-to-end reward evidence

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games historically; current supplied run covers Off Line only

**Evidence**

The register says fresh visual anchors were added, with end-to-end attribution pending. The supplied run passes indicator discovery and measurement integrity, but records zero attributed rewards and learning updates; reward-alignment pairs are zero.

**Source**

ABTI issue register; supplied V82-01–07 and V82-10

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied trace does not establish that indicator measurements survive through dispatch attribution and reward learning.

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

### V889-05 — Tactical recommendations lack attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games historically; current supplied run covers Off Line only

**Evidence**

The register says bounded exploration was added but no historical outcomes were attributed. The supplied run records 139 recommendations and 98 dispatches, but zero outcomes and no CPU agreement; T-05 is WARNING. T-04 shows successful requests and capture-to-arbitration p95 of 0.807 seconds.

**Source**

ABTI issue register; supplied T-04/T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendation delivery and dispatch are observed, but recommendation-linked outcomes are not measured in the supplied trace.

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

### BENCH-01 — Supplied run does not satisfy the standard benchmark profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line only

**Evidence**

B-01 fails because the declared profile expects four games (Asteroid Capitalist, Blarglike, Cavebots, Off Line), while the run covers only Off Line for 60 seconds. The run is explicitly a custom_game_subset and uses benchmark label V10.2, which is not a roadmap milestone in the supplied valid-label list.

**Source**

Supplied benchmark configuration and B-01; user-supplied valid roadmap labels

**Roadmap milestone**

V10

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

The supplied run uses a custom one-game, 60-second profile rather than the standard four-game 300-second version benchmark.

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

### V883-05 — Persistent rejection cues and duplicate credit prevention lack live verification

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

The register says cue/physical-dispatch deduplication was implemented, with fresh runtime confirmation pending. The supplied run records zero rejections and does not exercise persistent-cue attribution.

**Source**

ABTI issue register; supplied per-game action_rejections

**Roadmap milestone**

V8.8.3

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

No supplied runtime cue onset verifies that a persistent rejection cue is credited only once.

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

### V81-06 — Rejection cue attribution and penalty effect lack fresh runtime confirmation

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The register records 538 decision-level rejection matches but no penalties in the historical run. It describes offline correction and notes that the partial 20261203_0704 run contained no rejection onset. The supplied run records zero action rejections, so it does not exercise the cue-to-penalty path.

**Source**

ABTI issue register; supplied per-game action_rejections

**Roadmap milestone**

V8.1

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

Historical matches did not establish a uniquely supported physical dispatch and fresh cue onset leading to a target-specific penalty and changed selection.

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

### V883-04 — Cavebots decision-boundary cause and optimization remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The register attributes historical 20261203_2048 misses to recognition (46), CPU assessment/selection (31), and two overlaps; later source changes target recognition cost but do not establish runtime reduction. The supplied run has no Cavebots episode.

**Source**

ABTI issue register; supplied custom-game configuration

**Roadmap milestone**

V8.8.3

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

Historical phase attribution is available, but the measured impact of corrective optimization and remaining CPU-phase cost is unknown.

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

### V887-02 — Routine coaching share and strategic request fairness need fresh evidence

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All games; current supplied run covers Off Line only

**Evidence**

The register reports 87 requests in the earlier run, with only four routine coaching requests, and asks for refinement from fresh evidence. The supplied run has five model calls and four completed requests, but provides no comparable request-class distribution.

**Source**

ABTI issue register; supplied model call metrics and R-07

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current evidence does not report request classes or establish whether fairness scheduling corrected the historical imbalance.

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

### V889-04 — Action opportunity and influence accounting lacks broad benchmark confirmation

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games historically; current supplied run covers Off Line only

**Evidence**

The register records corrections to full-trace accounting and R-13 with tests, while historical Cavebots result-side errors remain unreconciled. Supplied R-12 reports zero accounting faults for Off Line; B-01 confirms the run is a one-game custom subset.

**Source**

ABTI issue register; supplied R-12 and B-01

**Roadmap milestone**

V8.8.9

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

The available run validates accounting for one game but does not reconcile the historical Cavebots result-side errors or verify suite-wide behavior.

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

### V81-02 — Decision-boundary overruns and their causes remain unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist; later Cavebots runs

**Evidence**

The register records 64 missed boundaries in Asteroid Capitalist and one in Cavebots in 20261201_2155, and 73 Cavebots misses in 20261203_1738 without phase spans. The supplied 20261207 run records no missed boundaries, but covers only Off Line for 60 seconds.

**Source**

ABTI issue register; supplied benchmark checks R-04 and B-01

**Roadmap milestone**

V8.1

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

Historical runs identify missed boundaries but do not establish a consistent cause or show whether prior corrective work resolves them.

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

### V81-03 — Historical score regressions lack trace-level causal attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

The register records V8.1 score declines from V8.0-corrected in Asteroid Capitalist (640 to 300) and Cavebots (223 to 165). Later supplied benchmark comparisons are incompatible; the current run is a custom single-game subset.

**Source**

ABTI issue register; supplied benchmark references and B-01

**Roadmap milestone**

V8.1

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

No compatible matched trace comparison in the supplied evidence attributes the historical score declines to a specific behavior or defect.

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
