# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (3), INVESTIGATION (6)

**Counts by severity**

high (10), medium (4)

**Counts by target version**

Unresolved (5), V8.8.6 (3), V8.8.7 (2), V8.8.9 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### NEW-01 — Blarglike action starvation leaves a 17.4-second gap

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7

**Affected games**

Blarglike

**Evidence**

R-09 found a 17.4-second gap from gameplay 8.4 to 25.8 seconds despite valid action proposals; the gap was not lifecycle-owned.

**Source**

`harnesses/hybrid.py`: `_initial_objective_pending_for_discrete_controls()` checks that the objective-understanding task is unfinished and that every control is discrete; the decision path clears `selected_plan` while that predicate holds. Authoritative interval: `data/experiments/V10.2/v102_tactical_on_qwen35_2b_fourgame_60_retry/episodes/v102_tactical_on_qwen35_2b_fourgame_60_retry_r01_02_blarglike_blarglike/trace.jsonl`, where 86 pause events align with the gap and the request outcome appears at 34.42s.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the authoritative Blarglike trace, 86 decisions during the 8.4–25.8s gap emitted `strategy.discrete_input_pause` with reason `preserve discrete action budget while initial objective is pending`. Those decisions selected `wait` and had no selected action, while CPU action proposals remained present. The same `objective_understanding` request was still pending until gameplay time 34.42s. The pause was therefore not lifecycle-owned; the trace records the deliberate objective-initialization gate as the immediate cause.

**Cause assessment**

For games whose controls are all discrete, `_initial_objective_pending_for_discrete_controls()` remains true for the lifetime of the outstanding objective-understanding task. The decision path then empties the selected action plan on each decision. Because the strategic request remained pending through the observed gap, this gate repeatedly suppressed otherwise available CPU actions. The evidence establishes this as the cause of the recorded gap, though not why the model request took until 34.42s to complete.

**Confidence**

High for the cause of the 8.4–25.8s gap; the trace directly records the gate and its pending request. The request-latency cause is not established here.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7"], "justification": "The immediate cause is a runtime action-arbitration gate that suppresses selected actions while asynchronous reasoning remains pending. V12 covers performance and policy optimization including F7; this association is a corrective proposal and does not change the persistent register.", "roadmap_milestone": "V12", "severity": "high", "target_version": "V12"}

**Remaining uncertainties**

The specific reason the objective-understanding request stayed pending until 34.42s was not resolved; it is unnecessary to explain why actions were absent during the reported gap. No screenshots were required to confirm the trace-recorded gate, and no gameplay or file modifications were performed.

**Proposed change**

Bound the discrete-input pause by a short deadline or bounded number of decisions, then allow the CPU/native policy to act while objective reasoning continues asynchronously. Preserve any genuinely necessary initial input budget protection, but ensure an unresolved strategic request cannot suppress gameplay for its full latency. Record pause duration, release reason and subsequent effective dispatch for trace attribution.

**Regression test**

Add a deterministic test with all-discrete controls and a deliberately pending objective request: verify the pause occurs only within its configured bound, CPU actions become selectable after the bound, and the later objective response remains usable. Confirm against the saved trace analyzer that pause intervals are not counted as unexplained starvation.

**Acceptance criteria**

In a controlled discrete-controls fixture with the strategic request held pending for at least 30 seconds, at least one valid CPU action is dispatched within the configured pause bound (recommended maximum 1 second), and no continuous input-free interval exceeds that bound solely because objective understanding is pending. Verify the recorded Blarglike gap cause is classified as objective-initialization suppression and not lifecycle ownership.

### V81-05 — Lifecycle remains uncertain during gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike; lifecycle uncertainty also appears in Asteroid Capitalist

**Evidence**

Blarglike spent 97.98% of its episode in uncertain lifecycle state and had zero active gameplay seconds; Asteroid Capitalist spent 27.95% uncertain. This repeats the register's unresolved lifecycle-confirmation finding.

**Source**

Current E-01 and per-game lifecycle metrics; prior ABTI issue register

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Active play was not positively confirmed for most or all of these episodes; the supplied evidence does not identify why.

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

### V883-01 — Objective indicators produce no measured rewards or learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

There were zero indicator discoveries, measurements, reward events, attributed rewards, or learning updates. V82-01 through V82-10 mostly report insufficient evidence. The register already tracks this pipeline as unresolved.

**Source**

Current V82-01 through V82-10; prior ABTI issue register

**Roadmap milestone**

V8.2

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

The runtime produced no observable end-to-end indicator-to-reward learning evidence; the current run does not isolate the failing stage.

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

### V886-01 — Objective progress does not inform CPU learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All four games

**Evidence**

No objective reward events or CPU learning updates were observed. The aggregate was 0.06353, and the compatible V10.2 reference comparison showed a lower score than one prior run and a higher score than another; these single-run comparisons do not establish cause.

**Source**

Current V82-05 through V82-07, E-06, and reference comparisons; prior ABTI issue register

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

Objective reward evidence was unavailable to the learning path in this run; the evidence does not identify why.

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

### V886-03 — Visual or spatial evidence does not establish causal action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

Spatial updates and input-grounded identity evidence were observed in Asteroid Capitalist, but the supplied checks state that accuracy requires annotated fixtures. No objective reward events or attributed action outcomes were recorded; E-06 reports zero guidance-followed-by-attributed-progress associations.

**Source**

Current S-01, S-02, E-06, and V82 checks; prior ABTI issue register

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10, V11

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run lacks confirmed action-to-outcome evidence; spatial update and identity counts alone do not establish causal effects.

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

Blarglike, Cavebots, Off Line

**Evidence**

Validated objectives arrived after 34.35 seconds in Blarglike, 20.89 seconds in Cavebots, and 31.43 seconds in Off Line. Actionable guidance arrived at similar times. These exceed the register's objective and guidance timing targets in the affected episodes.

**Source**

Current E-05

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

Strategic initialization latency exceeded the recorded targets; the supplied evidence does not establish which request or scheduling stage dominates.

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

medium

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

Tactical recommendations were selected 36 times and changed CPU decisions 25 times, with 66 dispatches reported, but there were zero outcome records. The check warns that influence is not yet connected to outcomes.

**Source**

Current T-05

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

Tactical decision influence was observed without attributable outcome evidence.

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

### NEW-02 — Tactical recommendations are stale by arbitration and frequently fail

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Affected games**

All four games

**Evidence**

T-04 reports capture-to-arbitration p95 age of 1.426 seconds against a 2-second recommendation TTL, 215 successful requests out of 261 submitted, and a failing check. The trace also records four failed model requests; inference outliers were not detected.

**Source**

Current T-04, R-06, and M-05

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical processing has substantial queue and inference latency, with request failures; the supplied evidence does not establish whether age and failures share a cause.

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

### NEW-03 — Four-game score is materially below a compatible reference

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

The aggregate score was 0.06353. Against compatible V10.2 reference 20261207_v102_submission_short4_scipy it was lower by 0.11296, with per-game declines in Asteroid Capitalist, Blarglike, and Off Line; Cavebots matched. A second compatible reference had a lower aggregate than the current run. Each comparison is a single run.

**Source**

Read-only inspection of the named runs’ `episode.json` and `trace.jsonl` files; supplied trace intervals and R-09 action-starvation evidence; relevant lifecycle/action-selection paths in `harnesses/lifecycle.py` and `harnesses/hybrid.py`; V12 scope in `docs/roadmap.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Read-only inspection of the three named runs confirms the score differences but cannot establish a controlled repeated comparison. In the 2B run, Blarglike remained in `uncertain` for 58.2 of 59.4 seconds, reached only raw best score 2, and had 17.4 seconds of action starvation (8.4–25.8s). The 4B run shows the same Blarglike score and nearly the same action mix, so the supplied runs do not implicate model size as the cause. In Off Line, the 2B trace records ten current-score resets; its best score was 53. The 4B run had fewer key presses and more skips/sequences, with best score 27. Asteroid Capitalist best score was 500 for 2B and 530 for 4B, compared with 1040 in the submission reference. The reference uses materially different action patterns, so its higher result is not a controlled behavioral comparison. The artifacts inspected do not provide the required repeated matched episodes.

**Cause assessment**

Partial behavioral explanation only: Blarglike’s low score coincides with prolonged lifecycle uncertainty and a documented action-starvation interval; Off Line’s low final score coincides with repeated current-score resets and weak recovery to its prior best. Asteroid Capitalist’s lower best score coincides with a different action pattern from the reference. These trace associations do not prove causality, and the reference’s different action pattern cannot identify which behavior caused its gain. The 2B and 4B runs matching on Blarglike while differing on Off Line also argues against a single common cause.

**Confidence**

High that the stated trace patterns occurred; low that they explain the between-run score gaps causally. Investigation remains incomplete pending repeated matched episodes.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The trace supports concrete behavioral candidates, but the available runs are single episodes and the reference action/configuration behavior is not controlled against them. The issue’s V12 candidate is not confirmed: the evidence does not yet establish that V12’s planned policy optimization is the narrowest supported association.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

No repeated matched comparison is present. The submission reference has substantially different observed action patterns, and the traces alone cannot determine whether lifecycle uncertainty, policy choices, run variance, or their interaction caused the score gaps. No causal correction or milestone association is confirmed.

**Proposed change**

Run a repeated matched comparison on the same harness revision, runtime, model/backend, game duration, seed protocol, and artifact profile. For Blarglike, inspect lifecycle-state transitions and served-action gaps around 8.4–25.8s; for Off Line, inspect actions immediately preceding score resets and subsequent recovery; for Asteroid Capitalist, compare early objective-directed actions and score progression. If the repeated traces reproduce the Blarglike starvation, correct the lifecycle/control path so valid action opportunities are served while uncertainty is handled. Treat Off Line reset-associated actions as a candidate for targeted policy correction only after repeated evidence identifies a reproducible behavior.

**Regression test**

Not run: user requested read-only investigation and prohibited gameplay. Existing artifacts establish the observed patterns but do not satisfy a repeated controlled comparison.

**Acceptance criteria**

Use at least three matched episodes per compared configuration and game. Report per-seed normalized scores and paired differences; count Blarglike action-starvation intervals and duration, lifecycle-state occupancy, Off Line score resets and recovery-to-prior-best, and Asteroid Capitalist progression. A behavioral explanation is accepted only if the proposed trace signature recurs and covaries with score across the paired repeats; otherwise retain the issue as unresolved/inconclusive.

### V883-04 — Cavebots decision timeout cause remains unidentified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

One decision timeout occurred at elapsed gameplay 29.4 seconds. Current R-04 reports no missed decision boundaries, and the run reports no execution errors; no supplied evidence attributes the timeout to a specific decision phase.

**Source**

Current R-05 and Cavebots episode metrics; prior ABTI issue register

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

Not established by the supplied evidence.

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

### V886-02 — Rejection cues and action-selection effects remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All four games; prior rejection evidence was concentrated in Cavebots

**Evidence**

The current run reports zero action rejections, and F9-04 has no qualifying opportunities. It therefore provides no live evidence that rejection cues affect candidate selection. The register records this as unresolved pending a fresh attributable cue.

**Source**

Current per-game action rejection metrics and F9-04; prior ABTI issue register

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

No eligible rejection event occurred in this run, so the runtime effect could not be assessed.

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

### V887-03 — Strategic guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8, F9

**Affected games**

All four games

**Evidence**

E-06 observed 450 applicable guidance events and 32 temporal associations, but zero guidance-followed-by-attributed-progress outcomes. The check explicitly disclaims causal interpretation; no objective reward events were recorded.

**Source**

Current E-06 and V82-05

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

The run has no attributed progress evidence with which to assess guidance effectiveness.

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

### V889-01 — CPU action trials may end from stagnation and cancel execution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

The register records historical stagnation-driven trial ends and cancellations, with a code correction whose live confirmation was pending. This run reports no action-accounting faults and no excessive cancellation among terminal executions, but does not report trial-end causes sufficient to confirm resolution.

**Source**

Prior ABTI issue register; current R-12 and R-13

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

Historical cause was stagnation-driven trial termination; current supplied evidence is insufficient to determine whether the correction resolved it.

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

### V81-02 — Decision boundary overruns and unmeasured timing causes

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots; Asteroid Capitalist historically

**Evidence**

This run recorded one Cavebots decision timeout. Decision latency passed ABTI thresholds, but the supplied evidence does not identify the timeout's cause. Older register evidence records substantial missed boundaries; current R-04 reports none.

**Source**

Current R-05 and per-game metrics; prior ABTI issue register and V8.8.5 follow-up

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

Unresolved; current evidence does not establish a shared cause for the historical boundary misses and this timeout.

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
