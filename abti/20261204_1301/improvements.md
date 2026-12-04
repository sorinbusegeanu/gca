# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (3), INVESTIGATION (8)

**Counts by severity**

high (8), low (1), medium (4)

**Counts by target version**

Unresolved (3), V8.1 (1), V8.2 (1), V8.8.6 (2), V8.8.7 (3), V8.8.8 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and exhausted recovery remain unresolved

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games; current run shows uncertainty in Asteroid Capitalist, Blarglike, and Cavebots, and recovery exhaustion in Off Line

**Evidence**

Current run: E-01 reports uncertain/unknown lifecycle for 100% of Asteroid Capitalist and Cavebots and 97.6% of Blarglike; E-02 reports Off Line recovery exhausted for 92.8% of lifecycle time. No confirmed active gameplay or successful recovery transitions were recorded. The issue register says live confirmation and bounded recovery remain acceptance criteria.

**Source**

Read-only inspection of the specified run’s trace and retained screenshots; `harnesses/lifecycle.py` lifecycle evidence arbitration and three-attempt recovery limit; `harnesses/hybrid.py` CPU/lifecycle arbitration; `docs/roadmap.md` V8.1, V8.8.3 and V8.8.5; `docs/abti-issues.md` V81-05.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.5

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run 20261204_1301, the retained frames show Asteroid Capitalist and Blarglike on loading screens, Cavebots on its title menu, and Off Line on its start screen. Early lifecycle decisions repeatedly cite `capture=None`; per-game metrics show zero active gameplay and zero successful recovery transitions. Off Line issued three start attempts, then spent 54.4 of 58.6 lifecycle seconds in recovery_exhausted. Under uncertainty, CPU decisions continued and `cpu_suppressed_by_lifecycle` was zero. The screenshots and trace support the reported states, but do not establish how the games would respond after loading completed or whether later gameplay could be confirmed.

**Cause assessment**

The run does not establish a single code defect as the cause. For the sampled intervals, no active-play visual signature was recognized, and lifecycle evidence lacked capture timestamps (`capture=None`), leaving the manager unable to verify freshness and transition evidence. The supplied frames are loading/title screens, so they provide no positive active-play evidence. Off Line’s bounded three-attempt recovery limit then exhausted without a verified transition. The observed evidence does not show whether this was caused by delayed game startup, unavailable/mismatched signatures, timestamp provenance loss, or a combination.

**Confidence**

High that the sampled run failed to confirm active play and that Off Line recovery exhausted; medium that missing capture provenance and absent recognized signatures explain the unresolved lifecycle state; low on the underlying cause because no post-loading gameplay evidence or source of `capture=None` was established.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns lifecycle recognition, verified recovery and CPU play under uncertainty to V8.1, whose blocking acceptance remains open. V8.8.3 and V8.8.5 contain related corrections, but do not replace V8.1’s live acceptance criteria or support reassignment of this issue.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

Confirmation remains unavailable: this run has no valid lifecycle capture timestamp in the cited decisions, no recognized visual signatures, and no retained post-loading active-play frame. Consequently it cannot determine whether fresh applicable evidence would confirm active gameplay or whether recovery would work once a game is ready. The classification is a proposal only; no persistent register was changed.

**Proposed change**

Preserve authoritative monotonic capture time, frame and observation identity from screenshot capture through `HarnessObservation` and visual/OCR lifecycle evidence; retain CPU decisions while evidence is uncertain; and allow recovery only from fresh, applicable visible instructions or signatures, verifying each attempt against a newer capture. Investigate the capture timestamp handoff and signature coverage using saved inputs/screenshots before proposing a code change. This is a recommendation, not an implementation.

**Regression test**

No tests or gameplay were run, as requested. Existing run evidence confirms CPU fallback under uncertainty, but not successful active confirmation or recovery. A later authorized benchmark should report, per episode, the number and fraction of lifecycle decisions with valid capture provenance, positive active confirmations, successful bounded recovery transitions, failed/exhausted attempts, CPU decisions during uncertainty, and lifecycle-suppressed CPU decisions.

**Acceptance criteria**

On a complete four-game run, fresh and applicable visual evidence must produce at least one correctly source-bound active confirmation when gameplay is visibly active; each applicable recovery must be bounded and verified from a newer capture; CPU decisions must continue during uncertainty, with zero lifecycle-caused CPU suppression. Report per-game counts and evidence intervals. This run cannot satisfy acceptance because its retained images are loading/title/start screens and no active transition is confirmed.

### V883-01 — Objective indicator discovery does not produce measured, attributed reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 found 4 valid indicator discovery events, but V82-02 found zero measurements; V82-03/04 found zero reward events; V82-05/06 found zero attributed rewards or learning updates. V82-10 had zero reward/score pairs. Evaluator isolation passed (V82-08).

**Source**

Run 20261204_1301, checks V82-01–V82-10; issue register V883-01 and V887-01 histories

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.3, V8.8.6, V8.8.7

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The supplied history documents earlier adapter and validation corrections, but current evidence still shows no measurement-to-reward-to-learning chain and cannot identify the present failure stage.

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

### V886-03 — Visual and entity action effects lack confirmed causal relationships

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games

**Evidence**

Run totals include seven effective actions, while cavebots had 112 execution errors and zero effective actions. V82-05 found no attributed reward; current evidence supplies no confirmed action/entity relationship. The register's prior run also recorded no confirmed causal relationships and explicitly left validation open.

**Source**

`data/experiments/V8.8.8-C/20261204_1301/abti/deterministic-evidence.json` (V8.2 reward attribution and run evidence supplied); cavebots trace and retained screenshot `episodes/20261204_1301_r01_cavebots/evidence/frame_00001098.jpg`; `harnesses/vlm/temporal_memory.py` (ActionEffectRelationshipMemory.observe and TemporalVisualMemory.observe); `docs/roadmap.md` V8.8.6.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.3, V8.8.6

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run `20261204_1301`, the supplied ABTI evidence records zero attributed objective outcomes and marks V8.2 reward attribution insufficient. The cavebots screenshot at approximately 90 seconds shows the title menu, so it does not establish an entity response to gameplay actions. The available trace/code inspection confirms that action-effect attribution requires physical dispatch provenance and a unique trial; no persisted evidence here demonstrates repeated, uniquely dispatched entity-effect trials against idle motion. The screenshot and trace therefore cannot answer whether such trials can distinguish action-caused changes in gameplay.

**Cause assessment**

The run provides no auditable causal-effect evidence to assess the capability. A likely contributing limitation in the implementation is that its environmental-motion baseline is accumulated only during intervals with no dispatches, and non-player entity changes are supported only for interaction-like actions whose observed motion exceeds that baseline. The inspected artifacts do not establish whether this rule caused the missing evidence or whether the episode simply failed to reach a usable gameplay trial.

**Confidence**

Medium that the run is inconclusive; low on the runtime mechanism responsible. Repeated controlled trials and usable entity observations are absent from the inspected evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F3", "F4", "F8", "F9"], "justification": "The authoritative roadmap assigns repeated action/entity-effect learning and its gameplay validation to V8.8.6. This run does not confirm or refute that behavior, so the existing capability gap and progression block remain appropriate pending controlled evidence.", "roadmap_milestone": "V8.8.6", "severity": "high", "target_version": "V8.8.6"}

**Remaining uncertainties**

The question remains unresolved: inspected evidence does not show whether repeated uniquely dispatched trials can distinguish action-caused changes from idle motion or whether that evidence affects later selection. No files were modified, no gameplay was run, and this proposal does not update the persistent issue register.

**Proposed change**

Run a controlled, read-only-to-agent validation in a later authorized experiment: collect repeated uniquely dispatched trials for the same candidate and context, interleave idle observations to estimate autonomous entity motion, retain pre/post frames and entity-track provenance, and persist the dispatch/trial IDs, observed change, baseline, confidence, and resulting selection influence. Keep ambiguous or unobserved outcomes unknown; do not promote mere temporal coincidence to causal evidence.

**Regression test**

For each validated candidate/entity relationship, require at least two distinct physical dispatches with unique trial IDs and auditable pre/post observations; compare against interleaved idle observations. Verify that idle motion is never attributed to an action, ambiguous or missing provenance remains unknown, repeated supported effects reach the configured confidence threshold and appear in later candidate scoring, and the evidence links back to retained frames and dispatch records.

**Acceptance criteria**

Complete a gameplay validation with usable entity observations and at least two uniquely dispatched trials per claimed relationship. Persist auditable trial, dispatch, frame, entity-change, idle-baseline, confidence, and downstream-selection records. Demonstrate that matched idle intervals are not attributed to the action and that only repeated supported relationships influence later selection. Until then, causal-effect validation remains open.

### V887-04 — Validated objective and actionable guidance initialize slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

E-05 reports validated objective delays of 21.2s, 32.2s, 18.6s, and 35.0s and actionable guidance delays of 21.2s, 32.2s, 18.6s, and 35.0s. Every episode exceeds the 2s objective-request target; three exceed the 15s objective target and all exceed the 20s guidance target. Provisional objectives preceded first decisions.

**Source**

Run 20261204_1301, checks E-04/E-05 and issue register V887-04 history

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

Not established. Request delays were 0.02s, 10.01s, 0.01s, and 14.41s, while validated-objective delays were longer; evidence does not isolate scheduling, inference, validation, or retry contributions.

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

### V888-01 — Tactical structured warmup fails and tactical recommendations are not operationally validated

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F5, F7, F8

**Affected games**

All four games; tactical service configured for the standard run

**Evidence**

The configured tactical service reports warmup failure: `ValueError: tactical structured warmup must safely abstain`. T-04 reports 318 successful requests from 617 submitted and p95 capture-to-arbitration age of 0.718s, above the roadmap's initial 0.2s target. T-05 reports 147 recommendations, 111 selected, zero changed CPU decisions, one dispatched action, and zero outcomes. The current run and cited references are marked tactically non-operational/incomplete for matched comparison.

**Source**

Run 20261204_1301 tactical configuration, T-04/T-05, and reference classifications; roadmap V8.8.8 evaluation scope

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.8

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The startup warmup's required abstention was not met. Evidence does not establish the cause of the 299 unsuccessful requests or the gap between selection, changed decision, dispatch, and outcome.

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

### V886-02 — Live rejection penalty effect remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games; no qualifying rejection outcome was observed in this run

**Evidence**

T-05 recorded zero recommendations that changed CPU selection, one dispatch, and zero attributed outcomes. F9-04 was not applicable because no qualifying failure opportunities occurred. The issue register keeps V886-02 open pending an attributed rejection cue, target-specific penalty, and changed subsequent CPU selection.

**Source**

Run 20261204_1301, checks T-05/F9-04 and issue register V886-02 history

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the run lacked a qualifying rejection onset and therefore cannot validate or refute penalty attribution or selection influence.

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

### V887-03 — Persistent guidance has no demonstrated objective-progress effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E-06 found zero guidance events followed by attributed objective progress across 1,062 applicable guidance events; the check explicitly cautions that this is temporal association, not causality. V82-05/06 also found no attributed reward or learning updates. F5-03 proposal freshness passed; F9-05 context retention and reuse passed.

**Source**

Run 20261204_1301, checks E-06/F5-03/F9-05/V82-05/V82-06; issue register V887-03 history

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2, V8.8.6

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No objective reward attribution is available to assess guidance effectiveness. Evidence does not show whether guidance replacement/expiry is occurring.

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

### V888-02 — Partial gameplay execution and high action errors prevent benchmark completion

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games, especially Cavebots

**Evidence**

Run status is partial although scoring coverage reports 4/4; B-02 says completed/scored configured episodes 0/4. Episode durations were 156.8s, 59.0s, 88.0s, and 58.8s against 300s configured. There were 115 execution errors, including 112 in Cavebots and zero Cavebots effective actions. R-05 fails; decision timeouts were zero. The evidence does not identify the execution error cause.

**Source**

Run 20261204_1301, B-02/R-05, episode statuses, and per-game metrics

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.4, V8.8.8

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The supplied summary shows incomplete episodes and concentrated action execution errors, but no error details that establish a shared cause.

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

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

Run configuration enables a 10-second strategic event cooldown and 60-second periodic requests. It records 30 total model calls and 1,062 applicable guidance events, but supplied checks do not break down request purposes or establish routine-coaching starvation. Prior register evidence found routine coaching was low despite fairness slots.

**Source**

Run 20261204_1301 configuration and R-07; issue register V887-02 history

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

Unresolved. Current evidence lacks request-purpose counts and cannot confirm whether the earlier imbalance persists.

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

### V888-06 — Current benchmark is incomplete and incompatible with cited comparisons

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F8

**Affected games**

Cavebots regression; overall four-game comparison

**Evidence**

B-02 reports 0/4 completed/scored despite finite evaluator scores for 4/4 episodes; references V8.8.8-A and V8.8.8-B are classified incomplete_current_run and incomplete_reference. The run is partial and aggregate is 0.0080. Cavebots is 0.0 versus 0.1833 in the cited A reference, but capability compatibility is false and A is not a compatible comparison.

**Source**

Run 20261204_1301, B-02/B-04, references and regressions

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

The current run did not complete configured episodes; the reference runs are incomplete or capability-incompatible. Evidence does not support attributing the Cavebots score difference to a specific change.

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

### V888-03 — Proposal, macro, and controller lifecycle records lack terminal reconciliation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, and Off Line

**Evidence**

R-07 reports 30 requests, 30 responses, and 30 proposals, but 14 proposals lack an acceptance, rejection, or expiry terminal state. F6-04 passes for the 16 rejection/expiry records present; F7-07 dispatch reconciliation passes for its seven eligible samples.

**Source**

Run 20261204_1301, R-07/F6-04/F7-07

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.4

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The report identifies missing terminal records but does not locate whether the gap is in runtime event emission, trace capture, or reconciliation.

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

### V888-05 — Strategic intervention shows no attributed progress association

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

All four games

**Evidence**

E-06 reports zero guidance events followed by attributed beneficial objective reward within 20 seconds, across 1,062 applicable events. The check labels the measure temporal association only and makes no causal claim. Objective reward events were absent in V82 checks.

**Source**

Run 20261204_1301, E-06 and V82-03–V82-06

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**

V8.2, V8.8.7

**Target version**

V8.8.8

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Objective reward attribution is absent, so the reported zero association cannot distinguish ineffective guidance from unavailable progress measurement.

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

### V888-04 — Lifecycle telemetry is missing for a decision in each episode

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

R-11 reports lifecycle samples one fewer than decisions in each game: 783/784, 294/295, 439/440, and 293/294. R-09/R-10 report insufficient evidence, so these counts do not establish action starvation or lifecycle ownership failure.

**Source**

Run 20261204_1301, checks R-09/R-10/R-11

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the one-sample-per-episode discrepancy is observed, but its source and gameplay effect are unknown.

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

## Post-run runtime finding

C ended early in all four games after a tuple-form objective-indicator region caused tactical prompt construction to raise AttributeError. This was a harness bug, not a model/server failure. The fix accepts list/tuple/mapping region representations and is unit-tested after the run; no gameplay rerun was performed.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
