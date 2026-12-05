# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (10), INVESTIGATION (3)

**Counts by severity**

critical (3), high (12), medium (2)

**Counts by target version**

Unresolved (7), V8.1 (1), V8.2 (1), V8.3 (1), V8.8.7 (1), V8.8.9 (6)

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

The register records this issue as open pending live confirmation. V8.8.9-E11 again reports zero active gameplay seconds across all games; Asteroid Capitalist and Cavebots are entirely uncertain, Blarglike is 98.7% uncertain and Off Line is 91.5% recovery_exhausted. Its three lifecycle dispatches yielded no successful transition.

**Source**

V8.8.9-E11 episode traces and the four cited retained screenshots; lifecycle decision and recovery logic in `harnesses/lifecycle.py`; V8.8.9 scope in `docs/roadmap.md`. Relevant implementation paths require fresh post-dispatch evidence for active confirmation and apply a bounded retry limit. No gameplay or file changes were made.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In Off Line, the retained frame shows the title screen with “press space to start.” The trace records Space keydown/keyup and a completed action, but subsequent observations still classify as title; after three start attempts, lifecycle state becomes recovery_exhausted at about 4.4 seconds. Across episodes, lifecycle evidence repeatedly reports `capture=None`. The retained Asteroid Capitalist and Blarglike frames show loading screens; Cavebots shows its PLAY title menu. No episode confirms active gameplay.

**Cause assessment**

The confirmed failure is that lifecycle recovery dispatches do not produce a verified transition: in Off Line, Space is physically dispatched and completed, yet the screen remains at title until retries exhaust. Missing capture timestamps (`capture=None`) also prevent the manager from establishing reliable dispatch-relative freshness for positive gameplay confirmation. The evidence does not establish why Space failed to advance Off Line or what happened after the loading screens in the other episodes.

**Confidence**

High that confirmation failed and Off Line recovery exhausted; low on the underlying reason the start input did not advance the game. The sampled screenshots and traces do not identify a shared cause across all four games.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The register identifies V8.1 lifecycle confirmation as the issue milestone, and V8.8.9 explicitly includes fresh post-input lifecycle confirmation. The new run still has zero confirmed active time, so the documented progression blocker remains open. This is a proposal only and does not change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The evidence cannot determine why Off Line ignored or failed to respond to Space, or whether the loading screens in Asteroid Capitalist and Blarglike eventually resolved. Confirmation requires an authorized run with capture timestamps retained. Memory note used for prior GCA V8.1 investigation context:


**Proposed change**

Preserve a reliable capture timestamp and observation identity through lifecycle evidence so the manager can compare evidence with the last physical dispatch. For Off Line, diagnose the input-to-screen transition using the saved observation/action sequence: distinguish an unrecognized Space input from a delayed or blocked transition before changing the recovery action. Keep bounded retries, but return to ordinary CPU decisions when recovery exhausts or evidence remains uncertain.

**Regression test**

Read-only inspection only; no tests or gameplay were run. Confirmation requires a future authorized standard benchmark with traceable post-dispatch captures and per-episode lifecycle transitions.

**Acceptance criteria**

For each of the four episodes, trace evidence must show either (a) fresh, agent-visible post-dispatch evidence confirming active gameplay, or (b) an explicit bounded recovery failure followed by ordinary CPU decisions under uncertainty. No episode may remain lifecycle-owned or exhausted indefinitely; report dispatch-to-confirmation latency and retry count. This investigation cannot claim acceptance without a new authorized benchmark.

### V889-01 — CPU actions are repeatedly cancelled after stagnation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

Historical V8.8.8 A traces recorded 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations. V8.8.9-E11 still has 583 cancelled of 1,016 terminal executions (57.4%); effective actions total 433. R-13 passes its stated excessive-cancellation check, so this run does not by itself establish a repeat of the earlier defect.

**Source**

V8.8.9-E11 episode trace.jsonl files; harnesses/cpu/adaptive_explorer.py trial interruption logic and event payload; gca/gga_benchmark.py action replacement and controller-handoff cancellation paths; docs/roadmap.md V8.8.9 status.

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

In V8.8.9-E11, the 583 cancelled action executions break down into 493 controller_handoff, 87 replaced_by_new_execution, and 3 episode_end. Separately, all 583 trial_interrupted events record a reason: 488 maximum_duration, 76 sustained_stagnation, 13 strategic_guidance_changed, and 6 unknown_effectiveness_rerank. Stagnation events occur in all four games (asteroid_capitalist 4, blarglike 6, cavebots 13, off_line 5); sustained-stagnation trial endings occur in off_line (48) and cavebots (28). Thus stagnation-triggered trial endings recur, but they account for 76 trial endings, not the 583 action cancellations. These are distinct event populations and should not be conflated.

**Cause assessment**

Most cancellations are caused by execution ownership churn: the benchmark loop cancels a running action program on controller handoff, and the execution scheduler cancels a running program when a new execution replaces it. The trace identifies these immediate causes but does not provide enough detail to determine why each generic controller_handoff occurred. Stagnation remains an explicit trial interruption condition in the CPU explorer; 76 trial endings in this run carry that reason.

**Confidence**

High for the recorded cancellation and trial-ending breakdowns and the code paths that issue cancellations; moderate for the broader diagnosis because controller_handoff is generic and does not identify the initiating proposal or full ownership transition for every event.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The run confirms recurring stagnation-triggered trial endings, while most action cancellations have separate ownership-handoff or replacement causes. V8.8.9 is the directly supported roadmap milestone for corrective work on repeated CPU action cancellation and evidence accounting. The generic handoff attribution and 76 stagnation endings warrant follow-up; this run does not support retaining critical severity based on all 583 cancellations being stagnation-driven.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace records 493 controller_handoff cancellations under one generic reason, so the particular upstream events that triggered each handoff are not established. The reported per-game lifecycle uncertainty and the lack of scoring coverage limit conclusions about gameplay effectiveness, but do not prevent answering the cancellation-cause and recurrence question.

**Proposed change**

For V8.8.9 follow-up, retain reason-specific cancellation telemetry and include the initiating controller/proposal and handoff reason. Review whether repeated controller handoffs or replacement executions are necessary while an action is running; preserve bounded trial completion where ownership has not actually changed. Keep stagnation recovery as a separate behavior and validate its sustained_stagnation trial endings independently from executor cancellations.

**Regression test**

Read-only investigation only; no gameplay was run and no files were modified. The proposed measurable validation is a subsequent authorized benchmark with cancellation counts reconciled by terminal reason and initiating controller, plus trial interruption counts by interruption_reason. Confirm that any observed sustained_stagnation endings correspond to explicit stagnation evidence and report them separately from executor cancellation totals.

**Acceptance criteria**

For a subsequent benchmark, reconcile every cancelled action to exactly one recorded cancellation reason and initiating controller; report counts for controller handoff, replacement, and episode end. Report trial_interrupted counts by interruption_reason independently. To demonstrate no recurrence of unexplained cancellation behavior, require zero cancellations with missing or unrecognized reasons, and verify all sustained_stagnation trial endings have corresponding stagnation evidence. Compare the resulting counts with this run's 493 handoffs, 87 replacements, 3 episode-end cancellations, and 76 sustained-stagnation trial endings.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games

**Evidence**

E-01 reports uncertainty for all sampled time in Asteroid Capitalist and Cavebots, and 98.7% of lifecycle time in Blarglike. Off Line spends 91.5% in recovery_exhausted; E-02 reports exhaustion for 91.5% of its lifecycle duration. The current run records zero active gameplay seconds in each game.

**Source**

Read-only review of the E11 Off Line lifecycle trace events at 0.200s and 4.401s, the retained initial Off Line, Asteroid Capitalist, and Blarglike screenshots, `harnesses/lifecycle.py`, `harnesses/cpu/frames.py`, `harnesses/base.py`, `harnesses/cpu/visual.py`, and the V8.8.9 roadmap text. No files changed; no gameplay run.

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

In the E11 trace, the initial Off Line lifecycle decision records `capture=None` and a dispatched Space start action. At 4.4007s, after three confirmed lifecycle dispatches, the decision records the same missing capture provenance, unchanged startup frame, and `recovery_exhausted`. The retained Off Line screenshot shows the explicit “press space to start” menu. Asteroid Capitalist and Blarglike retained screenshots show loading screens, not active gameplay; Cavebots’ reported uncertainty and zero active time are consistent with missing positive confirmation, but its supplied screenshot/interval does not establish its full cause. The current `VisualFrame` exposes `timestamp_uncertain` and `captured_at_monotonic_s`, while `ObservationFrame` exposes `capture_timestamp_uncertain` and `captured_at_monotonic_s`. The actual lifecycle helper also accepts the visual-frame timestamp under its current attribute name, so the trace’s `capture=None` cannot be explained by the suspected field-name mismatch alone. No specific capture pipeline failure is confirmed.

**Cause assessment**

The activity confirmation gate requires valid, ordered feature frames, observed screen change above the input-free idle baseline, and two qualifying frames after actual gameplay input. The supplied E11 evidence does not show those conditions being met. Off Line exhausts because the visible start menu remains unconfirmed after the three-attempt retry limit; physical dispatch succeeded, but the screenshot inspected is the initial menu and does not demonstrate what appeared after the attempts. The trace reports missing capture provenance despite current object definitions supporting it, leaving the provenance loss point unresolved.

**Confidence**

High that missing lifecycle confirmation caused Off Line retry exhaustion; medium that the shared post-input confirmation gate explains zero active time across games; low on the precise source of `capture=None` and on whether Off Line remained at the menu after all retries.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The issue remains a progression blocker for the V8.8.9 lifecycle and recovery capability. The authoritative roadmap explicitly assigns post-input lifecycle confirmation to V8.8.9. Investigation narrowed the failure to unmet confirmation conditions and an unexplained missing capture value, but did not establish the capture-provenance loss point or Off Line’s post-dispatch visual outcome; keep the classification open.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

Could not inspect the specific post-dispatch Off Line screenshots across the three retries or the supplied Cavebots screenshot in this pass; therefore cannot determine whether Off Line stayed on its menu or transitioned without visual confirmation, nor prove the same precise mechanism in Cavebots. E11’s `capture=None` contradicts current supported observation/frame timestamp fields, and the exact call-path object losing that value remains unresolved. This investigation proposes an updated classification only; it does not alter the persistent register.

**Proposed change**

Trace capture provenance end-to-end at lifecycle evaluation, including observation frame ID, capture timestamp, timestamp uncertainty, feature source timestamp, and why activity evidence is rejected. Resolve why E11 writes `capture=None`. Then adjust or supplement the confirmation gate only where fresh, agent-visible post-input evidence supports active play; preserve specific title/loading/terminal precedence. For Off Line, use the post-dispatch screenshots to determine whether its menu remains or the start transition occurs, and correct the recovery action/verification path from that evidence. Do not treat confirmed key dispatch alone as successful transition.

**Regression test**

No test or gameplay was run per the read-only request. Measurable acceptance for a future authorized validation: in deterministic fixtures with two distinct, fresh, certain post-dispatch feature frames and confirmed control dispatch, lifecycle reaches active on the second qualifying frame; stale, uncertain, duplicate, pre-dispatch, or unchanged-baseline frames do not falsely confirm active; the explicit Off Line title fixture causes a valid start dispatch and a fresh post-dispatch active/menu result; recovery exhausts only after three actually dispatched attempts with no verified transition. On the four-game 300-second benchmark, report active lifecycle seconds separately per game and confirm no episodes have `capture=None` when current frame provenance is present.

**Acceptance criteria**

Validation passes all lifecycle provenance and state-transition fixtures. Each of the four episodes has captured lifecycle provenance wherever its observation has it. Active-state confirmation occurs only from two fresh, distinct qualifying post-input frames or higher-specificity evidence. Off Line’s three-attempt recovery outcome is supported by post-dispatch screenshots and trace records; no false active confirmation occurs. Report per-game active seconds and recovery attempts/exhaustions.

### V81-06 — Recognized rejection cues do not yield validated penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

V8.8.9-E11 E-03 reports zero cues and insufficient evidence for rejection attribution. V889-03's register entry also says live end-to-end reward attribution remains unverified. The register retains V81-06 as open pending a fresh onset, target-specific penalty and changed next CPU selection.

**Source**

Issue register V81-06 and V889-03; V8.8.9-E11 check E-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying cue-onset attribution was observed, so the expected penalty and selection effect were not demonstrated; this run does not establish a runtime defect in attribution.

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

### V886-01 — Objective reward remains unvalidated as an independent learning signal

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All games

**Evidence**

V8.8.9-E11 discovers four objective-linked indicators, but has zero measurements, reward events, attributed rewards, learning updates or offline reward/score pairs. The register says the issue remains open pending benchmark evidence of objective pipeline availability and effect.

**Source**

`harnesses/cpu/adaptive_explorer.py` (`apply_objective_reward`, `_objective_stat`, `_score_candidate`, `_select`); `tests/test_cpu_causal_learning.py` (`test_objective_progress_outranks_regression_even_without_visual_trials`); E11 V82-02–V82-07 and V82-10 evidence; `docs/roadmap.md` V8.2 acceptance.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

E11 provides no objective measurements, reward events, attributed rewards, learning updates, or reward/score pairs, so the run itself cannot demonstrate selection influence. The implementation does show an independent path: `apply_objective_reward` accepts only enabled, nonzero rewards with candidate/context, unique event ID, trial and physical dispatch provenance, and all confidence/relevance dimensions above thresholds. It weights and records the reward in `objective_reward_stats`; `_objective_stat` retrieves that estimate, and `_score_candidate` adds it as objective exploitation in `_select`. The focused tests exercise a negative-versus-positive attributed reward comparison and assert selection changes to the positively rewarded candidate even with no visual trial estimates. No screenshot inspection was warranted because E11 contains no reward-linked source observations.

**Cause assessment**

Objective rewards independently influence candidate ranking in code, but the requested live confirmation is unavailable: E11 never supplied a valid measurement or attributed reward to exercise that path. Thus implementation-level influence is confirmed, while benchmark availability and effect remain unvalidated.

**Confidence**

High for the code path and test-backed selection effect; low for live gameplay influence because the evidence is absent.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F8", "F9"], "justification": "V8.2 explicitly owns objective reward extraction, attribution, CPU estimate updates, and the acceptance requirement that rewards measurably affect applicable estimates. Implementation and a focused test support independent ranking influence, but live extraction-to-selection and gameplay evidence remain unavailable. Retain the issue as open pending that evidence.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

No E11 reward event existed to inspect end-to-end or associate with screenshots; independent influence is supported by implementation and a focused test only. This does not establish that the benchmark pipeline produces valid rewards or that using them improves gameplay.

**Proposed change**

For the next authorized validation, produce valid indicator measurements and attributed reward events, then capture objective estimate components and candidate scores before and after each update. Include a matched no-objective-reward control with the same candidate set/context to establish whether objective reward changes ranking independently of exploration, controllability, advice, and causal preferences. Do not infer gameplay benefit from unit evidence alone.

**Regression test**

Existing focused test verifies that an attributed negative reward for one candidate and positive reward for another change selection toward the positive candidate with no visual trial statistics. E11 runtime validation remains unavailable because it emitted zero reward events and zero learning updates.

**Acceptance criteria**

On a controlled replay or matched benchmark, record at least three valid attributed reward events with distinct candidate outcomes; verify each event updates only its eligible candidate/context once, and show the objective exploitation component changes accordingly. Compare objective-enabled selection with an otherwise identical objective-disabled control and report selection differences. Then satisfy V8.2's labelled screenshot/action precision, recall and calibration criteria; claim gameplay benefit only after a matched repeated benchmark shows it.

### V886-02 — Rejection eligibility effect on candidate selection remains unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games

**Evidence**

V8.8.9-E11 E-03 reports zero cue-onset outcomes, so rejection penalty attribution cannot be evaluated. The issue register keeps V886-02 open because prior live evidence had unattributed cues.

**Source**

Issue register V886-02; V8.8.9-E11 check E-03

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.8.3

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributable rejection event was observed to validate penalty impact; no evidence here identifies a selector defect.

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

### V886-03 — Visual changes do not establish action/entity causal effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games

**Evidence**

The issue register says prior live traces contained no confirmed action/entity relationships. V8.8.9-E11 provides no new confirmed relationships in the supplied evidence; its indicators have no measurement or reward records.

**Source**

Issue register V886-03; V8.8.9-E11 objective indicator evidence

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V9, V10

**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Available evidence does not establish repeated, uniquely dispatched action trials linked to entity changes beyond idle environmental motion.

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

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

The register retains the prior V8.8.7 request mix as an open issue. V8.8.9-E11 makes 19 model calls, but supplied evidence does not give request categories or scheduling fairness, so persistence or resolution cannot be assessed from this run.

**Source**

Issue register V887-02; V8.8.9-E11 model-call count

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

Prior evidence showed routine coaching was infrequent relative to focused requests; the current run lacks category-level scheduling evidence.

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

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

The issue register says state isolation passes tests but objective-progress effectiveness remains unverified due absent attributable rewards. V8.8.9-E11 E-06 records no guidance followed by attributed progress, while reward evidence is also absent, so this run cannot determine replacement or expiry behavior.

**Source**

Issue register V887-03; V8.8.9-E11 checks E-06 and V82-05–V82-06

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

Persistent guidance influence is unresolved because the run has no attributable progress evidence; no evidence demonstrates a diagnostic-response state-isolation failure.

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

### V887-04 — Strategic objective and actionable guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Validated objectives arrive at 18.2–31.4 seconds; actionable guidance arrives at 18.2–31.4 seconds. E-05 targets are 15 seconds for objective and 20 seconds for guidance. E-04 confirms objective initialization remains below 60 seconds in all episodes. The issue register retains timing failures from V8.8.7.

**Source**

Issue register V887-04; V8.8.9-E11 checks E-04 and E-05

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Validated objective and actionable guidance initialization exceed the tighter timing targets in several episodes despite prompt objective requests.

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

### V889-03 — Objective indicators produce no measurements, rewards or learning updates

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 passes with four valid objective-linked discoveries, but V82-02 through V82-07 report zero measurements, reward events, attributed rewards and learning updates. V82-10 has zero aligned reward/score pairs. E-03 has no rejection-attribution opportunities, which is a separate evidence gap.

**Source**

V8.8.9-E11 checks V82-01–V82-10 and E-03; issue register V889-03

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

The current run confirms discovery but not the subsequent measurement-to-reward-to-learning chain. The supplied evidence does not identify which stage prevents records from being produced.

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

### V889-04 — ABTI opportunity and action lifecycle accounting remains incomplete or inconsistent

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

R-07 reports 10 proposals without terminal acceptance, rejection or expiry among 19 requests, responses and proposals. R-11 has one fewer lifecycle sample than decisions in each game and no recovery sample. R-05 reports four action execution errors. R-13 passes, while historical Cavebots result-side errors remain unreconciled according to the register. The benchmark B-02 coverage failure conflicts with the run metrics' four scored games and complete scoring coverage.

**Source**

V8.8.9-E11 checks B-02, R-05, R-07, R-11 and R-13; issue register V889-04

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

Terminal proposal states and lifecycle telemetry are missing for some records; the coverage check is inconsistent with the run's scoring evidence. The current evidence does not prove a single shared cause.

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

### V889-05 — Strategic recommendations lack demonstrated objective progress

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

E-06 records 617 applicable guidance events and zero guidance events followed by attributed objective progress; the check explicitly treats this as temporal association, not causation. E-05 reports validated objective delays of about 18–31 seconds and actionable guidance delays of about 18–31 seconds, exceeding targets in several episodes. Objective initialization itself passes E-04's 60-second threshold.

**Source**

V8.8.9-E11 checks E-04–E-06; issue register V889-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run does not demonstrate objective progress following guidance, and initial validated guidance is delayed. It does not establish whether guidance quality, execution, absent reward evidence, or another factor explains the lack of association.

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

### V81-01 — Coaching duration omission

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

This issue is recorded as implemented in the register. V8.8.9-E11 F6-04 checks eight rejection/expiry records and finds no missing specific reasons; it does not inspect the historical coaching-duration payloads. No supplied evidence reopens the issue.

**Source**

Issue register V81-01; V8.8.9-E11 check F6-04

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical contract omitted a duration field; the register records the correction as implemented.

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

The issue register retains V883-04 because prior traces showed missed boundaries without phase attribution and later attribution identified recognition and CPU-selection costs but not a complete resolution. V8.8.9-E11 R-04 reports zero missed decision boundaries, so this run provides no new failure sample.

**Source**

Issue register V883-04; V8.8.9-E11 check R-04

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

The dominant cause of earlier Cavebots missed boundaries was not fully resolved; the current run has no qualifying misses to investigate.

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

### V81-02 — Decision-boundary overruns and startup timing

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

The issue register retains earlier missed-boundary and startup timing findings. V8.8.9-E11 R-04 records zero missed decision boundaries; current screenshot, decision and observation-to-action latencies pass their thresholds.

**Source**

Issue register V81-02; V8.8.9-E11 checks R-01–R-04

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical timing attribution was incomplete; the current run does not reproduce a boundary overrun.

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

### V81-03 — Score regressions remain without causal attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

V8.8.9-E11 regresses against V8.8.9-E10 in Asteroid Capitalist and Off Line, and against V8.1b in Asteroid Capitalist, Cavebots and Off Line. Both references are explicitly incompatible because the current run is incomplete; E10 is itself incomplete. The run does not support causal attribution.

**Source**

Issue register V81-03; V8.8.9-E11 references and regression list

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

Behavioral causes are not identified by these single-run, incompatible comparisons.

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
