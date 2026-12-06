# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (5), INVESTIGATION (10)

**Counts by severity**

critical (3), high (12), medium (4)

**Counts by target version**

Unresolved (10), V8.2 (3), V8.3 (2), V8.8.8 (1), V8.8.9 (3)

## Current-version corrections

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Previously observed across all four games, especially Off Line; not demonstrated by this Cavebots run

**Evidence**

Prior register evidence records zero confirmed active gameplay time and recovery exhaustion, with an active playfield sometimes visible while lifecycle remained unconfirmed. This run spent 93.62% in active state and 4.03% uncertain, with one successful lifecycle dispatch and no recovery exhaustion. That is positive current-run evidence for Cavebots, but does not close the multi-game issue or validate all affected transitions.

**Source**

Issue register V81-05/V883-02; `data/experiments/V1/F08-20261205-dynamic-candidates-r3/episodes/F08-20261205-dynamic-candidates-r3_r01_cavebots/trace.jsonl` around 0–4.4 s and lifecycle metrics in `results.json`; F02 Cavebots trace and `startup_diagnostics/battle_confirmed.jpg`; `harnesses/lifecycle.py` activity confirmation and retry-limit logic; `docs/roadmap.md` V8.8.9 acceptance.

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

Neither supplied artifact is a compatible full-suite run: each contains only Cavebots. In F08, the trace records `uncertain` initially, then `active` at 4.0007 s with fresh gameplay HUD text; it reports 55.8002 s active, one confirmed lifecycle dispatch, zero recovery failures, and zero exhaustion. The trace also records retained lifecycle screenshots for the transition, but the referenced F08 image files are absent. The F02 startup diagnostic screenshot visibly shows the CaveBots playfield and HUD; its trace reports no recovery exhaustion. This supports Cavebots startup/active behavior only, not confirmation across all previously affected games.

**Cause assessment**

The original multi-game failure is not confirmed or disproved by these Cavebots-only runs. Current evidence shows a working Cavebots path; the remaining blocker is missing compatible full-suite evidence. The implementation requires two changing agent-visible frames following dispatched input for activity confirmation and marks recovery exhausted when attempt limits are reached while state remains non-active.

**Confidence**

High that Cavebots reached active state in F08 and did not exhaust recovery; insufficient to determine whether the multi-game issue is resolved.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The milestone directly covers lifecycle confirmation and recovery evidence, but the supplied Cavebots-only runs cannot establish the required multi-game acceptance. Keep progression blocked pending compatible full-suite confirmation; this proposed classification does not change the persistent register.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The F08 screenshots referenced by the trace were not present at their recorded paths. The supplied runs do not include the other previously affected games, so their active-play confirmation and bounded-recovery behavior remain unverified.

**Proposed change**

Keep the V8.8.9 lifecycle confirmation and bounded recovery logic. To resolve the investigation, obtain compatible full-suite evidence for every previously affected game, retain lifecycle transition screenshots, and reconcile dispatches, state transitions, and recovery outcomes per episode. If any game remains uncertain despite fresh active evidence or recovery reaches exhaustion without a verified terminal condition, correct the corresponding evidence arbitration or retry scheduling path.

**Regression test**

Read-only inspection only; no files modified and no gameplay run. A full-suite confirmation was unavailable in the supplied artifacts.

**Acceptance criteria**

A compatible full-suite run covers all previously affected games. For every episode, trace evidence shows positive active gameplay time after agent-visible confirmation, applicable recovery instructions result in a bounded dispatch and verification attempt, no recovery exhaustion occurs while ordinary play remains possible, and uncertain lifecycle state permits CPU decisions. Preserve per-game transition screenshots and report active seconds, recovery attempts, confirmed dispatches, and exhaustion counts.

### V889-01 — Stagnation-driven trial termination and repeated action cancellation

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games; current Cavebots run

**Evidence**

Current run recorded 93 completed actions, 1 cancelled execution, and 1.55 completed actions/s, with no execution errors or timeouts. This is not the repeated cancellation pattern observed historically (5,955 of 5,971 in V8.8.8 A), but one cancellation and an incomplete proposal lifecycle remain. V8.8.9 correction was implemented; live confirmation across games remains pending.

**Source**

`data/experiments/V1/F08-20261205-dynamic-candidates-r3/episodes/F08-20261205-dynamic-candidates-r3_r01_cavebots/trace.jsonl` (trial start/interruption, confirmed dispatch and execution completion; final execution cancellation reason); `harnesses/cpu/adaptive_explorer.py` (stagnation arbitration and trial ending); `docs/roadmap.md` V8.8.9 (scope and validation status). No screenshots were needed to resolve the trace-level cancellation reason.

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

The supplied Cavebots artifact contains one approximately 60-second episode, not standard compatible runs across all four games. Its trace shows dispatched CPU actions completing throughout the episode (93 completed, 1 cancelled, no execution errors or decision timeouts). The sole cancelled execution at episode end has reason `episode_end`. A trial is interrupted at about 2.6 seconds with `termination_reason=sustained_stagnation` after a confirmed dispatch; the trace then selects a replacement candidate. Thus this run shows stagnation-triggered trial reassessment, but not the historical pattern of repeated execution cancellation. The first trial interruption, at about 1.3 seconds, instead says `dispatch_not_confirmed` and has no confirmed dispatch.

**Cause assessment**

The historical repeated action-cancellation mechanism is not demonstrated in this trace. Current code still allows stagnation to set `interrupt_reason=sustained_stagnation`, then ends the active trial and selects another candidate. That is consistent with trial-level reassessment; it does not itself establish repeated cancellation of physical action executions. The single execution cancellation is explicitly attributed to episode end. Whether CPU trials persist through stagnation in standard compatible runs across all four games remains unconfirmed.

**Confidence**

High for the observed Cavebots trace and code behavior; insufficient evidence to answer the cross-game standard-run question.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "The available run does not answer the investigation question across all four standard-compatible game runs. V8.8.9 is the authoritative supported association in the roadmap; this proposal does not update the persistent register.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The provided artifact is V1/F08, one 60-second Cavebots episode, and cannot confirm persistence through stagnation across all four games under the standard compatible protocol. The trace shows trial interruption for stagnation, but the supplied checks do not establish whether that trial-level transition caused any additional physical execution cancellation.

**Proposed change**

No correction is established by this investigation. Preserve the V8.8.9 behavior unless compatible multi-game evidence identifies a regression. To answer the question, obtain standard compatible runs covering all four games and correlate trial interruption reasons with execution terminal states, specifically checking whether stagnation ends trials while physical executions continue or are cancelled.

**Regression test**

Read-only trace and implementation inspection only; no gameplay was run. The inspected artifact is a single Cavebots episode and does not satisfy the requested all-game standard-run coverage.

**Acceptance criteria**

For standard compatible runs across all four games, show per-game trial and execution lifecycle reconciliation: stagnation-triggered trial ends must not create repeated action-execution cancellations; report cancellation counts with reasons and denominators. Confirm no repeated stagnation-linked cancellation pattern across the suite, and retain explicit evidence for any episode-end cancellations.

### V889-02 — Lifecycle confirmation across previously affected games

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games; current Cavebots run shows active confirmation

**Evidence**

Current Cavebots run was active for 93.62% of sampled time, with one successful lifecycle transition and zero recovery failures/exhaustions. This is positive for Cavebots, while prior register evidence still reports unresolved lifecycle confirmation in other games and the V8.8.9 live validation was pending.

**Source**

F08 Cavebots trace and results under data/experiments/V1/F08-20261205-dynamic-candidates-r3; F02 Cavebots trace, results, and startup diagnostic reference under data/experiments/F02-20261205-startup-repaired-r2; lifecycle confirmation and retry-limit logic in harnesses/lifecycle.py; authoritative V8.8.9 scope and status in docs/roadmap.md. The staged manifest lists V889-02 as running without a persisted issue result.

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

The supplied artifacts cover Cavebots only, not every previously affected game. In F08, fresh gameplay HUD evidence led to active state at about 4.0 s; metrics report 55.8002 s active, one confirmed lifecycle dispatch, zero recovery failures and zero exhaustion. The F02 artifact is also one Cavebots episode. Trace-referenced F08 transition screenshots are missing. Thus these runs support Cavebots behavior but do not resolve the multi-game question. In the inspected implementation, active confirmation requires either positive gameplay evidence or two changing agent-visible frames following confirmed input; recovery exhaustion is marked after the attempt limit while state remains non-active.

**Cause assessment**

Unresolved for the multi-game issue: the available evidence does not include compatible runs for the other affected games, so it cannot establish whether their lifecycle transitions, bounded recovery, and CPU fallback under uncertainty work. The inspected Cavebots trace is consistent with successful confirmation in that game.

**Confidence**

High that F08 Cavebots reached active state and had no recovery exhaustion; insufficient to determine whether the issue is resolved across previously affected games.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "V8.8.9 explicitly covers lifecycle confirmation and recovery evidence, but the available Cavebots-only evidence cannot establish multi-game acceptance. Keep progression blocked pending compatible full-suite confirmation; this is a proposal and does not alter the persistent register.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The other previously affected games are absent from the supplied runs. F08 lifecycle screenshots referenced by the trace are missing. The staged V889-02 investigation is marked running and has no persisted result.

**Proposed change**

No code correction is supported by the available evidence. Retain the implemented confirmation and bounded-recovery logic pending compatible multi-game evidence. If a game fails confirmation despite fresh active evidence, inspect its evidence arbitration; if recovery exhausts while ordinary play remains possible, inspect retry scheduling and terminal verification.

**Regression test**

Read-only inspection only. No files modified and no gameplay run. Confirmed that supplied experiment artifacts each contain one Cavebots episode; no compatible full-suite evidence for the other affected games was located in the directly relevant supplied artifacts.

**Acceptance criteria**

A compatible run must cover every previously affected game. For each episode, trace and retained screenshots must show agent-visible active confirmation, lifecycle dispatch followed by verification, bounded applicable recovery without exhaustion while play remains possible, and CPU decisions permitted during uncertainty. Report per-game active time, recovery attempts, confirmed dispatches, and exhaustion count.

## Future roadmap capabilities

### V883-01 — Objective and indicator discovery does not yield measured reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games; current Cavebots run disabled objective reward

**Evidence**

Objective reward was disabled, so V82 checks were not applicable and this run provides no validation. Prior register evidence records indicator discovery/validation failures, including a response adapter that omitted progress indicators and subsequent corrections; end-to-end registration, measurement, attribution and learning remain unverified.

**Source**

Issue register V883-01, V887-01 and V889-03; current run configuration and V82-01–V82-10.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Earlier confirmed adapter omission was corrected; remaining live pipeline status is unknown because objective reward was disabled in this run.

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

### V886-02 — Candidate rejection eligibility and penalty effect remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games; observed rejection-cue evidence is from Cavebots

**Evidence**

The candidate eligibility correction is recorded as implemented and unit-tested, but current run recorded no action rejections and no attributed rejection outcomes. E-03 reports three unattributed cues. Prior register evidence says live rejection effect remains unverified.

**Source**

Issue register V886-02 and V81-06; current run E-03 and action_rejections=0.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3

**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the current run had no qualifying attributed rejection opportunity.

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

### V886-03 — Visual change does not establish causal action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games

**Evidence**

This run had entity discovery and tracking enabled but semantic learning disabled; it supplies no confirmed action/entity relationship evidence. Earlier register evidence says no confirmed action/entity relationships in live traces, despite an implemented repeated uniquely dispatched effect learner.

**Source**

Issue register V886-03; current capabilities and configuration.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3, V9, V10

**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Generic visual change and environmental motion are insufficient to establish action causality; live confirmed relationships remain absent from supplied evidence.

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

### V889-03 — Objective indicators lack measured rewards and end-to-end attribution

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Current run has objective reward disabled and semantic learning disabled, so it cannot validate indicator-specific fresh visual anchors or reward attribution. Prior register evidence records indicator extraction fixes as unit-tested while end-to-end attribution remains live-unverified.

**Source**

Issue register V889-03 and V883-01; current run configuration.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; objective reward path was disabled for this run.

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

### V889-04 — Proposal and request lifecycle records lack terminal outcomes

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Cavebots

**Evidence**

R-07 reports 6 requests and 6 responses but 5 proposals without matching acceptance, rejection, or expiry terminal states. The trace itself is structurally valid, with no dropped events or write errors. This is current direct evidence of lifecycle reconciliation incompleteness.

**Source**

Run check R-07 and trace integrity checks T-01 through T-03.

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

Proposal terminal lifecycle events are missing or not reconciled in the trace; the supplied evidence does not identify whether terminal handling or event emission failed.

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

### V889-05 — Tactical recommendation outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

Tactical VLM was disabled, so this run provides no tactical recommendation or outcome evidence. Prior issue-register evidence says periodic bounded exploration was added but no attributed tactical outcomes had yet been observed.

**Source**

Issue register V889-05; current tactical_vlm.enabled=false and T-04/T-05 not applicable.

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**

V8.7, V8.8.8

**Target version**

V8.8.8

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No tactical recommendations were generated in this run; gameplay influence and outcomes remain unverified.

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

### V81-06 — Rejection cues lack attributable learning effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

This run recorded zero action rejections; E-03 found 48 cues, zero attributed, and 3 explicitly unattributed. No qualifying rejection-penalty opportunity was observed. Earlier register evidence records rejection cues without penalties and persistent-cue deduplication corrections, with live target-specific penalty and next-selection validation still pending.

**Source**

Current artifact: `data/experiments/V1/F08-20261205-dynamic-candidates-r3/episodes/F08-20261205-dynamic-candidates-r3_r01_cavebots/trace.jsonl` (including sequences 464–465); supplied E-03 and Cavebots rejection metrics. Implementation: `harnesses/lifecycle.py` (`collect_eligible_dispatches`, `select_causal_dispatch`, `RejectionFeedback.observe` and `penalties`); `harnesses/cpu/adaptive_explorer.py` (penalty application and `last_penalty_effect`). Roadmap and retained blocker: `docs/roadmap.md` V8.1 and `docs/abti-issues.md` V81-06.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.3, V8.8.9, V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Cavebots trace for F08-20261205-dynamic-candidates-r3, E-03 reports 48 cues, zero attributed, and three explicitly unattributed; per-game metrics report zero action rejections. For example, trace sequences 464–465 show an “Error: can't dig here” cue followed by `learning.rejection_unattributed`. Some cue records have uncertain capture timestamps, while others do not. No target-specific penalty or next-selection effect is confirmed by this run.

**Cause assessment**

Not established. The current trace does not establish whether the unattributed cues failed because dispatch evidence was ambiguous, cue timing was unreliable, or another attribution condition was unmet. The intended penalty and selection path exists in `harnesses/lifecycle.py` and `harnesses/cpu/adaptive_explorer.py`, but this run does not demonstrate that a qualifying attributed cue reached it.

**Confidence**

High that the requested learning effect remains unconfirmed; low on any specific causal explanation for attribution failures.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "V8.1 is the authoritative roadmap milestone for rejection attribution and matching-action selection, and it explicitly retains V81-06 as a progression blocker. This investigation cannot assign a correction target version or close the blocker because the requested runtime effect was not observed. This is a proposed classification only; the persistent register is unchanged.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The current run offers no qualifying attributed onset, so it cannot answer whether a fresh uniquely supported cue produces the specified penalty and changes the next eligible selection. The underlying reason the available cues were unattributed also remains unresolved.

**Proposed change**

No code correction is established by this evidence. Preserve the attribution safeguards and collect a fresh, runtime trace with reliable cue capture time and exactly one compatible preceding physical dispatch; retain linked cue, dispatch, penalty, candidate and selection records to locate any break in the chain.

**Regression test**

No gameplay or tests were run. Read-only inspection found no qualifying attributed rejection in the current run and therefore could not validate penalty application or subsequent selection.

**Acceptance criteria**

Keep the issue open until fresh runtime evidence shows one uniquely supported dispatch receives exactly one target-specific 0.8 penalty; unrelated candidates receive none; repeated observations of the persistent cue do not duplicate the penalty; and the next eligible CPU selection differs from its recorded unpenalized counterfactual because of that penalty. Ambiguous or uncertain cues must remain unpenalized.

### V883-04 — Cavebots missed-boundary cause and runtime cost

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

This run missed 4 boundaries, all during steady capture. Screenshot p95 was 0.085397 s, decision p95 0.019884 s, and observation-to-action p95 0.282841 s. Prior evidence attributed 79 misses in a different run to recognition and CPU assessment/selection; current evidence does not establish whether those causes persist.

**Source**

Issue register V883-04; current run checks R-01, R-04 and latency metrics.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.6, V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; phase attribution is available only at the broad steady-capture level for this run.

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

### V886-01 — Objective regression may be masked by visual novelty or controllability

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All games

**Evidence**

This run configured objective reward as disabled, so it cannot assess objective-aligned selection. Prior register evidence records the correction to finite candidate scoring and objective-first reward ranking, but live objective reward influence was unverified due absent objective reward events.

**Source**

Issue register V886-01; current run config objective_reward_mode=disabled and capability semantic_learning=false.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2, V8.3

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No live objective reward evidence is available in this run; no current root cause can be established.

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

This run made 6 model calls with mean strategic inference time 10.29 s and p95 12.91 s. E-05 reports provisional guidance before the first decision and missing request/objective/actionable-guidance delay values. It does not report request-reason distribution, so it cannot establish whether routine coaching was crowded out. Prior register evidence records low routine-coaching share despite fairness slots.

**Source**

Issue register V887-02; current run model-call and E-05 metrics.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.7, V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established for this run; request-reason distribution and actionable guidance timing are unavailable.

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

### V887-03 — Diagnostic responses may alter persistent gameplay guidance

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All games

**Evidence**

This run's request lifecycle check reports 5 proposals without terminal states, but does not identify them as diagnostic responses or show whether guidance changed. Prior register evidence records candidate-score and selection changes after responses, with objective-progress effectiveness unverified.

**Source**

Issue register V887-03; current run R-07.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.7, V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; current evidence identifies missing proposal terminal records, not diagnostic-response influence.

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

### V887-04 — Strategic objective and actionable guidance initialization timing

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Cavebots

**Evidence**

E-05 warns of provisional objective before the first decision; objective request delay, validated objective delay, and actionable guidance delay are null. Strategic inference mean was 10.29 s and p95 12.91 s, but these do not directly establish initialization completion times. Prior full-suite evidence exceeded timing targets in multiple episodes.

**Source**

Issue register V887-04; current run E-05 and strategic inference metrics.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.7, V8.8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; this run lacks the objective and actionable-guidance timestamps needed to measure the target delays.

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

### V81-02 — Decision boundary overruns, including missed steady-capture boundaries

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

This run missed 4 decision boundaries, all attributed to steady capture. It also had one screenshot capture sample over the 0.500 s threshold. Mean capture latency was 0.040104 s and p95 was 0.085397 s. Prior register evidence includes missed boundaries across Cavebots and Asteroid Capitalist, with later Cavebots timing attributed to recognition and CPU selection but not yet shown to improve in a new run.

**Source**

Run F08-20261205-dynamic-candidates-r3, checks R-01 and R-04; issue register V81-02 includes V81-04.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.6, V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. Current evidence associates four misses with steady capture, but does not establish the cause. Prior runs found recognition and CPU selection contributors in other Cavebots runs.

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

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots

**Evidence**

Cavebots scored 0.095, unchanged from the controlled V8.8.9 reference. The historical-context reference scored 0.100, a -0.005 difference, but is explicitly incompatible. Earlier register evidence records Cavebots regressions in other benchmark comparisons; this subset run does not identify a cause or establish a compatible regression.

**Source**

Run reference comparison and regressions; issue register V81-03.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9, V11

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the available historical comparison is incompatible, and the compatible reference is equal.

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

### V889-06 — Rejection cue onset attribution remains absent

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

E-03 reports 48 cues, 0 attributed, 3 explicitly unattributed, with unattributed_fraction=1.0. Action rejections were zero, and F9-04 had no eligible penalty-attribution cases. Earlier V8.8.9 register evidence concerns tactical outcomes, not this rejection-cue attribution symptom; it is consolidated under existing V81-06 rather than creating a duplicate issue.

**Source**

Current run E-03 and F9-04; issue register V81-06 and V883-05.

**Roadmap milestone**

V8.3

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

Not established; the evidence does not identify uniquely attributable dispatches for any observed cue.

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

### V889-07 — Strategic initialization timing and intervention effectiveness lack evidence

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F5, F8

**Affected games**

Cavebots

**Evidence**

E-05 warns that the episode had a provisional objective before the first decision but reports null delays for objective request, validated objective, and actionable guidance. E-06 has zero applicable guidance events and cannot assess intervention effectiveness. E-04 objective initialization latency is insufficient evidence. These are evidence gaps, not demonstrated strategic defects; related timing is already tracked by V887-04.

**Source**

Current run E-04 through E-06; issue register V887-04.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.7, V8.8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No strategic initialization or follow-through timestamps/associations are available, and objective reward is disabled.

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
