# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (3), INVESTIGATION (5)

**Counts by severity**

critical (2), high (6), medium (3)

**Counts by target version**

Unresolved (2), V8.2 (1), V8.8.6 (2), V8.8.7 (3), V8.8.9 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-01 — CPU action trials are repeatedly cancelled

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games; current run has action accounting for Asteroid Capitalist, Blarglike, and Off Line

**Evidence**

The register records 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations in historical run A. This run records 589 cancellations among 3,059 terminal executions (19.3%); action persistence check passes, so the current cancellation count alone does not establish renewed stagnation-driven cancellation.

**Source**

Read-only review of the named run’s four episode traces, especially Off Line trial-ending events and cancellation outcomes in Asteroid Capitalist and Blarglike; `harnesses/cpu/adaptive_explorer.py` trial arbitration and `_end_active_trial`; V8.8.9 scope and evidence in `docs/roadmap.md`. No gameplay was run and no files were modified.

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

In the current run, cancellations do not follow the old `sustained_stagnation` pattern. Of 589 cancelled executions, Asteroid Capitalist has 292 `controller_handoff`, 279 `replaced_by_new_execution`, and 1 `episode_end`; Blarglike has 16 `controller_handoff` and 1 `episode_end`. Off Line has no cancelled executions. Its 300 trial endings are `sustained_stagnation`, each after about 1.0 second, with replacement candidates; executions nevertheless complete. Asteroid Capitalist reached score 300, Blarglike reached 1, and Off Line reached 52 early and then plateaued. Thus cancellations are not shown to prevent execution, while sustained-stagnation trial turnover remains and useful progress is mixed. Cavebots has no action evidence in this run.

**Cause assessment**

The corrected run separates trial turnover from executor cancellation: stagnation still ends CPU trials after the evidence window, while most counted cancellations are attributed to controller handoff or a newer execution replacing an older one. The available trace establishes these reasons but does not show whether every handoff or replacement was operationally necessary.

**Confidence**

High for the cancellation-reason distribution and persistence of stagnation-driven trial endings; medium for their effect on usefulness because only one run is available, Cavebots has no actions, and the trace does not establish a counterfactual for replaced or handed-off executions.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "V8.8.9 is explicitly associated with CPU action cancellation and full-trace cancellation reporting. The original stagnation-cancellation behavior is not confirmed in this run, but 589 cancellations remain, most attributed to handoff/replacement, while Off Line still has repeated stagnation-driven trial endings. Their necessity and effect on useful action execution remain unresolved, warranting follow-up before treating the issue as resolved.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied issue summary states 589 cancellations, whereas the episode traces expose 573 Asteroid Capitalist plus 17 Blarglike cancellations (590). Cause and disposition of this one-event discrepancy were not established. Screenshot content was not required to classify these explicit trace reasons and was not inspected. The trace does not establish whether controller handoffs/replacements were avoidable or whether suppressed action time caused missed progress.

**Proposed change**

Do not attribute the current 589 cancellations to restored stagnation-triggered cancellation. Keep trial-ending reason distinct from executor cancellation reason in ABTI and issue evidence. For the remaining issue, inspect why CPU executions are handed off or replaced and whether those events terminate useful input; preserve the bounded stagnation reassessment unless additional evidence shows it releases input before an adequate evidence window.

**Regression test**

Read-only trace reconciliation: cancellation reasons sum to 573 in Asteroid Capitalist and 17 in Blarglike; 590 total observed cancellations, while the issue summary reports 589 among terminal executions, indicating a one-event denominator/accounting discrepancy. Off Line: 300 `sustained_stagnation` trial endings and zero cancellations. No gameplay or tests were run, as requested.

**Acceptance criteria**

On a subsequent fixed-protocol run, reconcile every terminal execution with its cancellation reason and trial ID; show no unexplained accounting delta; demonstrate that stagnation-ending trials meet the configured minimum evidence window and do not cause unintended executor cancellation; report completed actions and objective progress after handoff/replacement. Include all four games or explicitly record missing coverage. Require zero unexplained cancellations and show whether any remaining cancellations interrupt otherwise useful execution.

### V889-02 — Lifecycle remains uncertain or recovery becomes exhausted during play

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Off Line; Cavebots has no lifecycle evidence because its episode errored before decisions

**Evidence**

Lifecycle uncertainty occupies 100% of Asteroid Capitalist and 99.6% of Blarglike; Off Line is recovery-exhausted for 98.4%. No recognized signatures were recorded. These reproduce the registered lifecycle-confirmation concern after the V8.8.9 correction.

**Source**

Read-only review of E01 lifecycle trace intervals, retained early screenshots, `harnesses/lifecycle.py` capture validation and activity-confirmation logic, E14 comparison intervals, and the V8.8.9 roadmap acceptance description. No files changed and no gameplay run.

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

In the E01 trace, lifecycle evidence for all three games repeatedly reports `capture=None`; no visual signatures are recorded. Asteroid Capitalist is classified uncertain from its first decision, while the retained early screenshot shows a loading screen. Blarglike is classified title after a brief `r` input and becomes uncertain by about 1.5 s; its retained screenshot shows the game’s intro credits over a changing playfield. Off Line receives a `Space` start action, but the lifecycle enters `recovery_exhausted` at about 5.0 s after retry-limit exhaustion. Its retained screenshot shows a clear “press space to start” prompt and score HUD. The evaluator score increases during the run, but that is evaluator-only and cannot confirm what the agent saw.

**Cause assessment**

The strongest common cause is missing capture-time provenance at the lifecycle decision boundary: its evidence source says `capture=None`, so fresh post-dispatch activity cannot be safely ordered against physical input. The implementation requires valid, current feature capture time and certain, unique frames for generic active confirmation. Without it, neither changing visuals nor start input can confirm active play. The trace also records no recognized signatures, leaving Asteroid’s loading screen and Blarglike’s intro without positive lifecycle classifications. Off Line’s retry exhaustion appears downstream: the `Space` start is not confirmed as a transition, retries hit the limit, and the exhausted state persists despite continued CPU inputs. Exact provenance loss location and the specific recognition gap require further trace/frame-source instrumentation.

**Confidence**

High that lifecycle confirmation is blocked by absent capture timestamps in the recorded evidence and that Off Line exhausts its retries after an unconfirmed start. Medium on the game-specific classification causes: the retained screenshots show relevant loading/intro/start-prompt states, but they are sparse and do not prove every frame’s lifecycle appearance.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The trace identifies a concrete evidence/provenance failure that prevents lifecycle confirmation and contributes to retry exhaustion; the authoritative roadmap already associates V889-02 with V8.8.9 and retains it as a progression blocker. The live correction is not validated.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The saved screenshots are selected samples, not a continuous visual record. Trace evidence does not identify where capture timestamps are lost, and evaluator-only score changes cannot establish what the agent’s visual pipeline received. Cavebots remains outside this issue’s lifecycle evidence because its episode errored before decisions. This investigation proposes no persistent register or roadmap change.

**Proposed change**

Propagate the immutable frame’s monotonic capture timestamp, uncertainty flag, episode and scene identity into every lifecycle observation and feature record; reject or explicitly diagnose missing provenance instead of silently treating it as no evidence. Then verify start actions against fresh post-dispatch frames and add/validate visual or OCR recognition for loading, intro/title and start-prompt states. Bound retries with an observable reason and permit fresh positive gameplay evidence to recover from `recovery_exhausted` rather than leaving the state latched.

**Regression test**

No tests or gameplay were run, per the read-only investigation scope. The existing V8.8.9 roadmap describes deterministic tests for post-input activity confirmation, but E01 and E14 show the live behavior remains unverified. A follow-up should use saved trace replay/unit fixtures for missing timestamps and per-game lifecycle evidence; live confirmation requires a separately authorized benchmark.

**Acceptance criteria**

For saved/replayed cases, lifecycle evidence has non-null certain capture times tied to the current episode and scene; active is confirmed only from two distinct changing agent-visible frames captured after actual input, unless a more specific current state applies. On matched 300-second runs, Asteroid Capitalist and Blarglike uncertainty each stay below the configured 50% limit, Off Line recovery-exhausted time stays below 25%, and no start transition is marked successful without qualifying evidence. Preserve the existing V8.8.9 score/protocol comparison and report any uncovered lifecycle interval explicitly.

### V886-01 — Objective reward pipeline is not validated in gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All four games

**Evidence**

Objective reward is disabled for this run and all V82 checks are NOT_APPLICABLE. Prior register evidence says live reward influence remains unverified; this run supplies no enabled-path evidence.

**Source**

Run config: `data/experiments/V8.8.9-E01/V889R01-20261205T004706Z/config.json`. Enabled reference config and inspected trace: `data/experiments/V8.8.9-E14/V889E14-20261205T003915Z/config.json` and its Off Line episode trace. Implementation gates: `harnesses/hybrid.py` around reward observation, attribution, and `apply_objective_reward`; CPU update implementation: `harnesses/cpu/adaptive_explorer.py`. Roadmap acceptance: `docs/roadmap.md` V8.2.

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

The investigated run explicitly sets `objective_reward_mode` to `disabled` (`config.json:60`), so it cannot validate enabled-path extraction, attribution, or CPU learning. Its reported objective reward event lists are empty. The enabled `coach` reference run also shows empty objective reward events in the inspected Off Line trace interval; it therefore does not confirm successful measurements or learning influence.

**Cause assessment**

This run’s disabled profile prevents the reward pipeline from being exercised. The available enabled reference does not provide positive event evidence, so it remains unknown whether the enabled pipeline produces valid, attributed rewards that affect CPU selection.

**Confidence**

High that the current run is non-evidence because reward mode is disabled; low on enabled-path behavior because no valid attributed reward-to-selection example was found.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F8", "F9"], "justification": "The V8.2 roadmap explicitly covers objective reward extraction, physical attribution, CPU estimate updates, and gameplay validation. Current evidence leaves the enabled pipeline and its influence unverified; this investigation does not establish a defect or change the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The provided and inspected artifacts do not establish whether enabled measurements are valid, whether rewards are correctly attributed, or whether they influence CPU selection. The V8.8.9-E14 trace interval contains no confirming reward event. Persistent register status remains unchanged.

**Proposed change**

Run a focused, authorized validation with objective reward mode set to `learn` or `coach` and a game interval that visibly changes a configured objective indicator. Preserve correlated measurement, physical-dispatch attribution, reward-update, and CPU candidate-score/selection evidence. If valid measurements or updates do not appear, diagnose the extractor/attribution path from that interval before claiming gameplay influence.

**Regression test**

No gameplay or tests were run, per instruction. Existing evidence is insufficient for an enabled-path result.

**Acceptance criteria**

Across a predeclared enabled run, retain at least one valid indicator measurement with source observation and confidence; a beneficial or detrimental reward must link to a recorded physical dispatch and unique trial without duplicate credit; the corresponding objective component must update the matching CPU estimate and produce a traceable candidate-score or selection change. Report counts for valid measurements, attributed events, applied updates, duplicate credits, and changed selections. Repeat on a matched baseline before claiming gameplay benefit.

### V886-02 — Rejection eligibility and selection effect remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All four games; no action rejections recorded in the three played games

**Evidence**

The issue register records the candidate-scoring eligibility defect as implemented and unit-tested, with live effect unverified. This run records zero action rejections for each scored game; F9-04 is NOT_APPLICABLE and E-03 has zero cues, so runtime penalty behavior was not exercised.

**Source**

Prior issue register entry; per-game rejection counts; ABTI F9-04 and E-03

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

No eligible rejection cue occurred in this run to verify penalty attribution or its effect on selection.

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

### V886-03 — Visual change has not established causal action effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

The register leaves confirmed action/entity relationships unverified. Current evidence provides no confirmed relationships or action rejections, and E-03 has no cues; no causal action-effect evidence is supplied.

**Source**

Prior issue register entry; ABTI E-03; per-game action rejection counts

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

The supplied run contains no attributed evidence establishing action-caused state change.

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

### V889-03 — Discovered objective indicators produce no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games; run uses a coaching response mode with objective reward disabled

**Evidence**

The register records prior discovery without measurement or reward. This run's objective reward capability is disabled, so V82 checks are not applicable; it has no evidence to validate or resolve the registered end-to-end measurement and attribution concern.

**Source**

ABTI V82-01–V82-10 (NOT_APPLICABLE); run configuration; prior issue register entry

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

No current-run evidence determines whether the indicator measurement and reward pipeline works when enabled.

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

### V887-04 — Strategic objective and guidance initialization is too slow or lacks timing evidence

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Asteroid Capitalist, Blarglike, Off Line; Cavebots has no first observation

**Evidence**

E-05 shows provisional objectives before first decision in the three played games, but validated-objective and actionable-guidance delays are null; request/objective/guidance targets are 2/15/20 seconds. Cavebots has no first observation. The current run therefore cannot show whether the previously observed initialization delays improved.

**Source**

ABTI E-05; prior issue register entry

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

Initialization timing is unavailable in this run; no cause for prior delays is established.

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

### V889-04 — Cavebots execution failure leaves benchmark coverage incomplete

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Cavebots

**Evidence**

Cavebots ended with status error, zero gameplay duration, zero decisions, and one execution error. B-02 fails coverage at 3/4 and R-05 reports one result-side error; the supplied evidence does not identify the execution cause. Historical register entry also notes unreconciled Cavebots result-side errors.

**Source**

`data/experiments/V8.8.9-E01/V889R01-20261205T004706Z/results.json` Cavebots result and traceback; Cavebots `trace.jsonl` and `trace_metrics.json`; `gca/gga_benchmark.py` startup sequence around lines 1682–1714; `env/browser_manager.py` capture freshness check around lines 520–545; Cavebots observations and decisions in the E14 reference trace.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The run result records Cavebots as `status: error`, `duration_s: 0.0`, zero model calls, and one execution error. Its traceback identifies the failure at `gca/gga_benchmark.py:1714`, during the pre-episode `manager.capture_screenshot("gga_capture_warmup.png")` call. `env/browser_manager.py:540` raises because no fresh, fully preprocessed screenshot became available within the 0.2-second wait. At failure, the preprocessor worker was alive, its input queue was empty, its output queue held one frame, and `preprocess_error` was null. The Cavebots episode trace contains only `episode.started`, `runtime.screenshot_archival`, and `episode.ended`; there is no observation or decision. The E14 Cavebots reference run contains successful observations and decisions, supporting that the E01 failure was isolated to startup capture rather than a persistent inability to launch or play Cavebots.

**Cause assessment**

Confirmed immediate cause: the warmup screenshot capture failed its freshness/readiness check before the timed episode began, so `_run_game` aborted before producing an observation or decision. The result-side execution error is therefore reconciled to a startup screenshot preprocessing/fresh-frame availability failure. The available evidence does not establish why the fresh frame was unavailable within the timeout; the live worker, empty input queue, queued output, and absent preprocessing error are consistent with a timing or frame-freshness race, but do not prove its precise mechanism.

**Confidence**

High for the immediate failure and result reconciliation; medium for a transient readiness/freshness race as the underlying mechanism.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "The execution failure is now reconciled to startup screenshot readiness, but the precise cause of the missing fresh frame and whether a corrective change is needed remain unconfirmed. The authoritative roadmap association is unsupported by the supplied evidence, so milestone and target version remain Unresolved. This proposes no persistent register or roadmap change.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

No screenshot artifact was retained for the failed E01 warmup, and the trace does not record frame preprocessing internals. The E14 reference demonstrates successful Cavebots startup but cannot prove the exact trigger for the E01 startup failure.

**Proposed change**

Make the pre-episode warmup capture wait on an explicit fresh-frame readiness condition with a bounded retry or deadline, and report the frame age, episode identity, and preprocessing completion state on expiry. Ensure a warmup readiness failure is recorded distinctly from gameplay action execution failure while still marking the game episode uncovered. Validate that the fix preserves the scored-episode boundary and does not admit the warmup frame as a gameplay observation.

**Regression test**

In a future authorized validation run, exercise the Cavebots startup capture path under the same headless/continuous-capture configuration and verify that warmup either obtains a fresh preprocessed frame before timing starts or emits a diagnostic readiness failure. Confirm the first scored observation and decision occur after the episode boundary, and that result status, execution-error accounting, and trace events agree. This investigation itself ran no gameplay and changed no files.

**Acceptance criteria**

For the standard four-game run, Cavebots produces a scored episode with at least one observation and decision, or a specific startup-readiness failure with a matching trace/result cause. No generic execution error remains unreconciled; warmup frames are excluded from scored decisions, and coverage is 4/4 when all four evaluators return finite scores.

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

The issue register records low routine coaching among focused requests in a prior run. Current E-05 contains no request-delay timing, E-06 has zero applicable guidance events, and R-06 lacks inference lifecycle evidence. The current evidence neither confirms nor resolves request scheduling balance.

**Source**

Prior issue register entry; ABTI E-05, E-06, R-06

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

Current run lacks request lifecycle and guidance influence evidence to assess scheduling fairness.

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

medium

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

The prior register reports candidate-score and selection changes but leaves objective-progress effectiveness unverified. Current E-06 records zero applicable guidance events and R-07 has no lifecycle evidence, so this run cannot assess persistence or influence.

**Source**

Prior issue register entry; ABTI E-06 and R-07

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

No current guidance lifecycle or outcome association evidence.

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

### V81-03 — Score regressions against V8.1b are present but not attributable

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Off Line; Cavebots unscored

**Evidence**

Against V8.1b, current aggregate is 0.029666 versus 0.168956, delta -0.139290, but the current run is incomplete and capability-incompatible. All three scored games are lower; Cavebots has no current score. Against V8.8.9-E14 the aggregate delta is +0.002827, but that reference is also incomplete and incompatible.

**Source**

Run reference comparisons and per-game scores; existing issue register entry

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

The incomplete, capability-incompatible comparisons do not isolate causes of score changes.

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
