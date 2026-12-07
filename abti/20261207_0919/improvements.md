# Improvements

**Counts by category**

CAPABILITY_GAP (7), DEFECT (7), INVESTIGATION (9)

**Counts by severity**

critical (2), high (16), medium (5)

**Counts by target version**

Unresolved (4), V10 (2), V8.1 (2), V8.2 (1), V8.8.3 (3), V8.8.6 (3), V8.8.7 (4), V8.8.9 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-01 — Stagnation handling may repeatedly cancel CPU action trials

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

The register records 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations in a historical run, with a code correction pending live confirmation. Current R-13 reports zero cancellation fraction among 30 terminal executions, and R-12 reports 206 completed actions; this single Off Line run does not establish resolution across four games.

**Source**

`harnesses/cpu/adaptive_explorer.py` (`_select_from_assessment`, around lines 1017–1020 and 1170–1255; persistent-input continuation around lines 1395–1401; `_end_active_trial` around lines 1990–2010). Trace evidence: `data/experiments/V9/20261206_local-score-validation2/episodes/*/trace.jsonl`; corroborating single-game trace: `data/experiments/V10.2/20261207_0919/episodes/20261207_0919_r01_01_off_line_off_line/trace.jsonl`. Roadmap records V8.8.9 implementation with benchmark validation pending at `docs/roadmap.md` lines 105 and 444.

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

The compatible four-game V9 run (`20261206_local-score-validation2`) records 27 stagnation signals and 41 `sustained_stagnation` trial endings across Blarglike, Off Line, CaveBots, and Asteroid Capitalist. Across those traces, action execution feedback records zero cancellations. The current V10.2 Off Line trace likewise records six stagnation signals, zero cancelled actions, and 206 completed actions. The V9 evidence answers the four-game question; the single-game V10.2 trace is supporting evidence only.

**Cause assessment**

The historical failure came from ending CPU trials on repeated stagnant frames before an action had a useful observation window, causing release/restart churn and action cancellations. The current implementation delays stagnation interruption until at least 0.8 seconds of active trial time and coordinates trial endings with input release; continued `set_keys` actions can retain input ownership across evidence windows. In the four-game traces, stagnation still ends trials, but those endings do not produce action cancellation feedback.

**Confidence**

High for the observed four-game traces; moderate that the correction is durable across runs, since the available post-correction evidence is one four-game run.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The targeted behavior is absent in the compatible four-game trace set, so the evidence does not support keeping this issue as a current progression blocker. The authoritative roadmap gives V8.8.9 as the corrective implementation milestone but no supported association for this investigation’s updated classification or target version; retain Unresolved rather than infer one.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The traces establish zero action cancellations in one compatible four-game run, not across repeated runs. The V9 run contains trial endings for other reasons as well; counts above isolate only `sustained_stagnation` endings. This investigation proposes a register update only and does not change the persistent register.

**Proposed change**

The implementation’s 0.8-second minimum useful observation window and coordinated trial/input ownership behavior are consistent with the observed reduction in cancellations. No further correction is indicated by these traces. To establish durability, repeat the same compatible four-game protocol and compare stagnation-triggered trial endings and action-cancellation counts per game.

**Regression test**

Read-only trace accounting across the four V9 episodes: Blarglike 8 stagnation signals / 12 sustained-stagnation endings / 0 cancellations; Off Line 6 / 12 / 0; CaveBots 7 / 8 / 0; Asteroid Capitalist 6 / 9 / 0. Inspected the directly relevant trial-selection and trial-ending implementation. No gameplay or tests were run.

**Acceptance criteria**

For each of the four games, trace-account stagnation signals, `sustained_stagnation` trial endings, and cancelled action executions; confirm cancellations do not recur at a rate resembling the historical 5,955/5,971 (99.7%) and that completed action executions remain present. The available V9 run meets the cancellation part of this criterion in all four games (zero recorded cancellations), but repeated-run durability is not established.

### V889-02 — Lifecycle confirmation after interaction remains incompletely validated

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games

**Evidence**

The register records historical uncertain lifecycle state despite interaction and says generic post-input confirmation was added. Current Off Line lifecycle evidence shows active 77.44%, title 22.56%, no recovery data, and passes E-01/E-02; it does not provide four-game post-input confirmation evidence.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0919/episodes/20261207_0919_r01_01_off_line_off_line/trace.jsonl; the four per-game traces under data/experiments/V9/20261206_local-score-validation2/episodes; the Cavebots trace and startup_diagnostics/battle_confirmed.jpg under data/experiments/F02-20261205-startup-repaired-r2; harnesses/lifecycle.py; docs/roadmap.md V8.8.9 scope. No gameplay was run and no files were changed.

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

The V10.2 artifact contains only Off Line. Its trace records a Space dispatch at 0.6s and lifecycle evidence classifies gameplay active at 1.6s using fresh, post-dispatch visual/HUD evidence. The V9 four-game traces do not show active confirmation: Off Line remains title, while Cavebots and Asteroid Capitalist remain uncertain; Blarglike transitions from title to uncertain. A separate Cavebots startup-repair trace records active at 0.95s after physical input, and its battle_confirmed screenshot visibly shows gameplay and HUD. That supports confirmation in two games across separate runs, not all four. No inspected trace demonstrates a conflict between positive activity and explicit title/terminal evidence.

**Cause assessment**

Four-game post-input confirmation and explicit-state precedence have not been demonstrated in the supplied evidence. The implementation requires fresh post-dispatch evidence and retains higher-specificity terminal or overlay evidence over generic activity, but the traces do not establish those behaviors across all four affected games or exercise a conflicting-evidence case.

**Confidence**

High that the four-game validation gap remains; moderate that the current implementation follows the intended arbitration, based on source inspection and single-game examples.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns post-input visual confirmation and explicit-state precedence to V8.8.9. Available evidence confirms active play in Off Line and Cavebots only, with no all-four-game confirmation or precedence conflict case; retain the blocker pending that validation.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The V10.2 run is single-game, and the references do not supply a matched four-game post-input evaluation. The traces inspected also do not show whether explicit-state precedence was triggered during a conflict. This investigation proposes no persistent register change.

**Proposed change**

Keep the V8.8.9 rule: confirm active only from fresh agent-visible evidence after actual dispatched input, and give current explicit title, terminal, loading, or overlay evidence precedence over generic visual activity. The implementation-level correction, if further work is needed, is to ensure lifecycle evidence records source observation/capture time, dispatch linkage, inferred state, and precedence outcome so those conditions can be checked in each game.

**Regression test**

Read-only trace review only. The supplied evidence does not include a four-game post-input validation or a trace that tests explicit-state precedence against concurrent positive activity.

**Acceptance criteria**

On a matched run covering asteroid_capitalist, blarglike, cavebots, and off_line, each game must record an actual physical dispatch followed by two fresh, changing agent-visible frames and an active lifecycle confirmation linked to those frames. Include at least one case with current explicit title or terminal evidence alongside generic activity; the result must preserve the explicit state. Report per-game pass/fail and source observation IDs.

### V10-01 — Spatial model gameplay effectiveness and held-out transfer remain unestablished

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F8

**Affected games**

Off Line

**Evidence**

The authoritative roadmap says V10 gameplay-effectiveness acceptance is open and prior V10 run had no player tracks or navigation paths. Current S-01/S-02 pass spatial update timing/provenance and input-grounded identity checks, with 297 spatial updates and 30 confirmed identity observations; they do not assess visual accuracy, and no held-out transfer or navigation-path evidence is supplied. Current score 0.05890 is a single custom subset run and is not compatible with referenced benchmarks.

**Source**

Roadmap V10 status; current S-01/S-02, run score, and B-04

**Roadmap milestone**

V10

**Candidate future roadmap associations**



**Target version**

V10

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Spatial runtime activity and input-grounded identity evidence do not establish accurate world modelling, gameplay contribution, or held-out transfer.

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

### V81-05 — Lifecycle confirmation and recovery remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games, especially Off Line

**Evidence**

The register records absent active confirmation and recovery exhaustion in prior runs. This run reports title 22.56% and active 77.44%, zero recovery exhaustion, and passes lifecycle uncertainty checks, but the lifecycle sample alone does not establish that the previously observed confirmation and bounded-recovery cases are resolved across affected games.

**Source**

Issue register V81-05; current per-game lifecycle metrics and E-01/E-02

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

Prior runtime evidence showed lifecycle state could remain unconfirmed despite gameplay and recovery could exhaust; supplied evidence is insufficient to establish general resolution.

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

### V883-01 — Objective indicators do not reach verified measurement and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The register records prior indicator discovery and measurement failures. Current V82-01 through V82-10 show no discovery, measurements, reward events, attribution, learning updates, or alignment pairs; the score-alignment check has 61 score samples but zero eligible pairs.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0919/episodes/20261207_0919_r01_01_off_line_off_line/trace.jsonl` and the supplied V82-01–V82-10 results; implementation paths in `harnesses/hybrid.py` (indicator registration and measurement emission) and `harnesses/rewards.py` (objective reward engine); authoritative V8.2 scope and acceptance in `docs/roadmap.md`.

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

The supplied V10.2 artifact contains one episode (`off_line`), while its benchmark check reports that the configured four-game profile was not run. In that trace, lifecycle recognition noted a source-grounded numeric indicator at 1.6s, but no `reward.*` or `capability.indicator*` events appear. The objective-understanding response at 41.8s proposed zero indicator definitions. Thus this episode shows an indicator-like visual cue, but no V8.2 registration, measurement, reward attribution, or reward-driven learning update. Other kinds of action learning are present, but they do not confirm the reward-learning chain asked about. The artifact has no retained screenshots for this episode, so the numeric cue’s meaning cannot be verified visually.

**Cause assessment**

The reward chain is not demonstrated in the available trace. A late objective response with zero proposed indicators is consistent with discovery failing to connect the lifecycle HUD cue to an objective indicator, but the trace alone cannot establish why the response omitted indicators or whether the cue was a valid progress indicator. The missing three benchmark episodes also prevent a complete-suite conclusion.

**Confidence**

High that the V8.2 chain is absent from the available `off_line` trace; low on the cause of the omission and whether it generalizes across games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F8", "F9"], "justification": "The available episode lacks evidence for V8.2 indicator registration through reward attribution and applied learning, and the supplied artifact is not a complete four-game benchmark. V8.2 is the roadmap milestone explicitly covering objective-aligned reward extraction and learning; this is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The artifact contains only `off_line`, despite the issue’s four-game scope. Screenshots are not retained for that episode. The lifecycle numeric cue may not be an objective progress indicator, and the late zero-indicator response does not identify whether the failure arose in visual discovery, request timing, or another stage. Suite-wide status and the specific runtime cause remain unconfirmed.

**Proposed change**

For the next authorized V8.2 corrective change, connect source-grounded HUD candidates to objective indicator discovery and verify that accepted registrations reach the existing measurement, dispatch-attribution, and learning paths. Preserve uncertainty for ambiguous cues; do not treat lifecycle detection alone as a registered objective indicator. Retain correlated trace evidence for each stage so a missing handoff can be localized.

**Regression test**

No tests or gameplay were run, as requested. Confirm in a complete four-game benchmark trace that valid registrations cite an objective, visible region, and source observation; fresh valid measurements cite their source observations and regions; attributed reward events reference eligible physical dispatches; and learning updates cite eligible reward events and candidate identities. Check duplicate prevention and evaluator isolation, then run the offline alignment check on evaluator scores.

**Acceptance criteria**

Use V8.2 acceptance: labelled screenshot/action evidence establishes extraction precision, recall, and calibration; scene resets and uncertainty are handled; attribution references actual dispatches; eligible objective rewards measurably affect applicable CPU estimates without duplicate credit; and offline alignment compares agent reward with evaluator progress without exposing evaluator values during play. For this investigation, additionally require retained traces from all four configured games and at least three eligible alignment pairs before treating the suite-level chain as demonstrated.

### V886-01 — Objective regression can be masked by visual novelty or controllability

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All games

**Evidence**

The register describes the scoring correction as implemented and unit-tested but live reward influence as unverified. Current V82 checks report zero objective reward events and zero learning updates; no evidence establishes that objective progress influenced gameplay selection.

**Source**

Issue register V886-01; current V82-04–V82-10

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

Objective reward availability and its influence on candidate selection remain unproven in runtime evidence.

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

### V886-02 — Candidate scoring rejection eligibility lacks live effect validation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games

**Evidence**

The register says centralized rejection eligibility is implemented and unit-tested, but live rejection effect remains unverified. Current run has zero action rejections and no rejection cues in E-03.

**Source**

Issue register V886-02; current per-game rejection metrics and E-03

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

No live rejection opportunity was observed to establish that ineligible candidates are suppressed by scoring.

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

### V886-03 — Visual change does not establish causal action-effect evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games

**Evidence**

The register says entity-effect learning requires repeated uniquely dispatched evidence and remains without confirmed action/entity relationships in live traces. Current S-01/S-02 establish spatial updates and input-grounded identity evidence, but do not report confirmed action/entity effect relationships.

**Source**

Issue register V886-03; current S-01 and S-02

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

Observed visual changes and identity evidence do not establish that a specific action caused a tracked entity change.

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

### V887-01 — Objective indicators lack valid measurements and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All games

**Evidence**

The register records zero valid measurements, attributed rewards, or CPU updates in prior runs, with a post-run correction pending live verification. Current V82-01–V82-10 show zero indicator discoveries, measurements, reward events, and learning updates.

**Source**

Issue register V887-01; current V82-01–V82-10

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

Indicator discovery and measurement do not reach attributed reward and learning in supplied runtime evidence; the precise current-stage failure is not distinguished because no events were emitted.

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

### V887-04 — Strategic objective and actionable guidance initialize slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line

**Evidence**

E-05 records objective request delay 20.26s, validated objective delay 41.63s, and actionable guidance delay 41.63s, exceeding 2s request, 15s objective, and 20s guidance targets. E-04's 60s threshold passes, but the tighter E-05 targets do not.

**Source**

Issue register V887-04; current E-05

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

Strategic request, validated objective, and actionable guidance arrive later than the recorded targets.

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

### V889-03 — Objective indicator extraction and reward attribution remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The register says extraction now requires fresh indicator-specific anchors but end-to-end reward attribution remains unverified. Current V82-01–V82-10 report zero indicators, measurements, rewards, attribution, and learning updates.

**Source**

Issue register V889-03; current V82-01–V82-10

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

No end-to-end indicator extraction and reward evidence is present in the supplied trace.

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

Off Line

**Evidence**

T-05 reports 136 recommendations, 54 changing the CPU decision, 97 dispatched, and zero outcomes; E-06 reports no attributed objective progress. T-04 shows recommendations were processed with 137/137 successful requests and 0.807s capture-to-arbitration p95, but no outcome attribution is present.

**Source**

Issue register V889-05; current T-04, T-05, and E-06

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical recommendations influence selections and dispatches, but their resulting outcomes are not attributed in this trace.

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

### V889-04 — Request lifecycle reconciliation leaves one inference terminal unmatched

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Off Line

**Evidence**

R-07 warns that 4 requests have 3 responses and one request lacks a response or inference terminal; the pending request is not classified as expected episode-end pending. T-03 reports clean trace persistence, while R-06 reports no failed requests and zero parse failures, so this is a lifecycle reconciliation gap rather than a demonstrated transport failure.

**Source**

Current R-07, R-06, and T-03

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

One submitted request has no matching response or terminal trace state.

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

### B-01 — Custom subset does not match standard benchmark profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

B-01 fails because the run contains only Off Line; the declared standard profile expects Asteroid Capitalist, Blarglike, Cavebots, and Off Line. The run is explicitly a custom_game_subset, 60 seconds, rather than the standard four-game 300-second benchmark.

**Source**

Run configuration and check B-01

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

The benchmark selection and duration differ from the declared standard profile.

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

### V81-06 — Rejection cue attribution and target penalty effectiveness remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The register describes historical rejection matches without penalties and requires fresh cue-onset evidence for a target-specific penalty and changed next selection. The current run reports zero action rejections; E-03 has zero cues and insufficient evidence.

**Source**

Issue register V81-06; current E-03 and per-game action rejection metrics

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

No fresh rejection onset was observed to validate the complete cue-to-attribution-to-selection chain.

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

### V883-02 — Cross-episode stale lifecycle OCR acceptance remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The register says stale lifecycle OCR acceptance was observed historically and corrected in code, with live verification pending. Current lifecycle checks do not provide explicit cross-episode OCR source evidence.

**Source**

Issue register V883-02; current lifecycle checks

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

The supplied run does not exercise or report the stale cross-episode OCR condition sufficiently to establish resolution.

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

The register records 73 missed boundaries without phase spans in an earlier run and later identifies recognition and CPU selection contributions in another artifact, while retaining the issue pending new timing evidence. This Off Line run has no missed boundaries and cannot resolve Cavebots attribution.

**Source**

Issue register V883-04; current R-04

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

Earlier Cavebots timing behavior has not been established as resolved by compatible fresh evidence.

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

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All games

**Evidence**

The register reports a prior imbalance in request types with refinement pending. Current evidence shows four model calls, three completed requests, and one unmatched request; it does not provide request-type fairness counts.

**Source**

Issue register V887-02; current inference and lifecycle metrics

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

The current evidence lacks request-type distribution needed to reassess fairness or persistence of the earlier imbalance.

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

### V887-03 — Diagnostic responses may replace or expire persistent guidance

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All games

**Evidence**

The register reports state-isolation tests passing but objective-progress effectiveness unverified. Current E-06 observes 43 applicable guidance events and zero guidance-followed-by-attributed-progress associations; the check explicitly characterizes these as temporal associations, not causal evidence.

**Source**

Issue register V887-03; current E-06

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

No attributable objective progress followed strategic guidance in the supplied trace, so persistence and effectiveness remain unestablished.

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

### V10.2-01 — Macro proposal lifecycle has rejections and compilation failure

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6

**Affected games**

Off Line

**Evidence**

The run generated one macro, accepted zero, and completed zero; trace metrics record rejection reasons for invalid macro scene/episode, failed applicability conditions, invalid situation, and expiry. Validation succeeded once, typed compilation succeeded once, but compilation succeeded zero times overall; macro compilation attempts/successes are 1/0. This is one short run and does not establish a recurring defect or a common cause for all rejection reasons.

**Source**

Current T-03 agent metrics and trace; current macro counters

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V11

**Target version**

V10

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The single generated proposal was not accepted, and its typed compilation did not produce a successful compilation; evidence does not isolate one common failure cause.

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

### V81-02 — Decision boundary overruns and latency attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist; current Off Line sample has no missed boundaries

**Evidence**

The register records 64 Cavebots and one Asteroid Capitalist missed boundary in earlier findings, with timing attribution unresolved. This run records zero missed boundaries and passes R-04; it does not update those prior observations or provide timing evidence for the earlier episodes.

**Source**

Issue register V81-02 and current R-04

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

Earlier runs had missed decision boundaries; the supplied current run does not establish their cause or resolution.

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

### V81-03 — Historical score regressions lack behavioral attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

The issue register records earlier score drops versus V8.0-corrected. Current score is Off Line only, and its references are marked incompatible; neither comparison supports a matched regression conclusion.

**Source**

Issue register V81-03; current run score and B-04 reference compatibility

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

The historical score differences have not been causally explained with matched trace evidence.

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

### V883-05 — Rejection cue deduplication lacks live onset validation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

The register says cue/dispatch deduplication was implemented but requires a new runtime onset to verify. Current run has zero rejections and E-03 reports no cues.

**Source**

Issue register V883-05 and V81-06; current E-03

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

No runtime cue onset was available to validate deduplication behavior.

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
