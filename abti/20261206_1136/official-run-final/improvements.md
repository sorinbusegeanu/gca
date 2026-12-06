# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (4), INVESTIGATION (1), OPTIMIZATION (1)

**Counts by severity**

high (6), medium (2)

**Counts by target version**

V8.1 (2), V8.8.7 (2), V8.8.9 (1), V9 (3)

## Current-version corrections

### V889-04 — ABTI lifecycle and action accounting is incomplete or inconsistent

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

R-07 found 106 requests but 105 responses, with one unmatched inference request in Off Line. R-12 lacks dispatch and physical-input counts for all games, reports zero completed actions in three games despite 4,453 effective actions across them, and reports only 77 completed actions in Off Line despite 1,373 effective actions. R-09 classifies nearly the full 299.4-second span in every game as action starvation despite 5,826 effective actions overall (4.855/s).

**Source**

Read-only inspection of the V9 episode `trace.jsonl` files, `results.json`, `tools/abti/runtime_evidence.py`, and the R-09/R-12 logic in `tools/abti/checks.py`. The missing Off Line `trace_metrics.json` also prevents using that artifact as an alternate episode summary. No screenshot evidence was available in the supplied issue evidence.

**Roadmap milestone**

V9

**Candidate future roadmap associations**



**Target version**

V9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The four episode traces do not support a complete request-to-physical-action reconciliation. Request/response counts are 29/29, 30/30, 25/25, and 22/21; the sole unmatched request is in Off Line. All four traces contain zero `input.dispatched` events. Action executions are: Asteroid Capitalist 7 started and 7 interrupted; Blarglike 5 started and 5 interrupted; Cavebots 6 started and 6 interrupted; Off Line 96 started, 77 completed, and 1 interrupted. The reported effective-action counts (1,490; 1,471; 1,492; 1,373) therefore cannot be reconciled to physical dispatch or completed executions from these traces. R-09 derives its gaps from decision events: `episode_runtime` reads `action`/`cpu_action` candidates and input dispatches, while decisions encode tool names such as `wait`, `sequence`, and `press_key`. Its wait check looks for `action` values `wait`/`noop`; that does not match the observed `tool: wait` schema. The reported near-episode starvation intervals consequently do not establish that valid actions went undispatched for those full spans.

**Cause assessment**

ABTI joins incompatible representations and treats missing telemetry as if it described runtime behavior. R-09 interprets tool-based decisions as non-wait candidates and finds no dispatches; R-12 counts only `action.execution` terminal records and dispatch events, while the benchmark's `effective_actions` metric is a separate count that the traces do not substantiate. This makes the R-09 starvation result unreliable as classified, but the available records also cannot establish that gameplay input was physically dispatched.

**Confidence**

High that the trace evidence is insufficient for reconciliation and that R-09's full-span classification is unsupported by the observed decision schema. Low on whether actual input starvation occurred because dispatch evidence is absent.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The current evidence confirms a material telemetry and classification defect affecting action execution accounting. The authoritative roadmap identifies V9 broadly as official runtime integration but provides no supported issue-specific association, so the proposed V9 association is not confirmed.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

No physical dispatch events are recorded, and three games have only started/interrupted execution records. The benchmark effective-action metric's precise source and semantics are not established by the inspected trace evidence. Thus whether actual gameplay suffered action starvation remains unconfirmed; the existing R-09 classification should be treated as unsupported pending corrected accounting evidence.

**Proposed change**

Normalize decision actions before checking waits and opportunities: recognize the trace's `tool` field and the corresponding action representation. Keep proposed/selected decisions, execution starts and terminals, physical dispatches, and benchmark effective-action counts as distinct measures. Reconcile them per episode using execution IDs and explicit terminal states; report unavailable counts as unavailable rather than inferring zero. R-09 should classify starvation only from eligible non-wait opportunities and dispatch/completion evidence, with missing dispatch telemetry producing an indeterminate result.

**Regression test**

On saved traces and synthetic fixtures, verify that tool-based `wait` decisions do not create action opportunities; that each execution ID reconciles to at most one start and a valid terminal state; that dispatch counts derive from physical-input events; and that benchmark effective-action values are not equated with execution completions. Include fixtures for missing dispatch evidence and an unmatched inference request.

**Acceptance criteria**

For every episode, requests resolve to a response or explicit terminal, and execution starts resolve to completed, canceled, failed, or explicitly incomplete states. Dispatch and physical-input counts are reported separately from completed executions and benchmark effective actions, with all available values reconcilable by ID or explicitly marked unavailable. On the current trace schema, the R-09 result must not claim a 299.4-second starvation interval solely from tool-based wait decisions or missing dispatch records; it must return indeterminate when dispatch evidence is absent.

### V9-01 — Official benchmark run has no scoring coverage

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8

**Affected games**

All four games

**Evidence**

The run completed all four 300-second episodes, but scoring coverage is 0/4 and every per-game raw and normalized score is null. B-02 fails; reference comparisons are marked incomplete_current_run. The zero aggregate therefore does not provide a gameplay score comparison.

**Source**

Run metrics; B-02–B-04; reference records

**Roadmap milestone**

V9

**Candidate future roadmap associations**



**Target version**

V9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No finite evaluator score was recorded for any configured episode. The supplied evidence does not identify why scores are missing.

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

### V9-02 — Off Line lean run is missing trace metrics artifact

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Off Line

**Evidence**

T-01 reports one malformed artifact line because episodes/20261206_1136_r01_off_line/trace_metrics.json is missing. T-03 reports clean trace-writer shutdowns and no dropped events for three available trace records; that does not resolve the missing Off Line artifact.

**Source**

T-01, T-03

**Roadmap milestone**

V9

**Candidate future roadmap associations**



**Target version**

V9

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The expected trace_metrics.json artifact is absent for the Off Line episode; the supplied evidence does not establish why.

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

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games

**Evidence**

R-11 reports zero lifecycle samples across all four games despite roughly 1,500 decisions per game. R-08 also lacks input cleanup evidence. The run does not establish active-state or recovery transitions; E-01 and E-02 are insufficient evidence, not confirmed lifecycle failures. This is relevant to the previously registered unresolved lifecycle issue.

**Source**

Read-only inspection of `agents/gga_adapter.py` decision emission near lines 840 and 909; `tools/abti/runtime_evidence.py` lifecycle extraction and counters; Blarglike trace decisions around 0.4–0.8 seconds and lifecycle baseline events; V9 per-game trace metrics and supplied R-11 evidence; `docs/roadmap.md` V8.1 and V9 entries. No gameplay was run and no files were changed.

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

All four V9 traces contain thousands of `agent.decision` events, but the recorded payloads omit the `hybrid` object that `tools/abti/runtime_evidence.py::episode_runtime` requires to count lifecycle samples. For example, Blarglike’s first decisions include only action, mode, controller, and a note; lifecycle state appears in notes and `capability.request_routed` events, not in the decision fields ABTI reads. The traces also contain `lifecycle.baseline_pause` events. Some observations have no screenshot reference, and the Off Line episode has no screenshots directory. The provided metrics show zero lifecycle samples for every game. This run therefore does not establish active confirmation or bounded recovery.

**Cause assessment**

The V9 GGA adapter emits a reduced `agent.decision` payload and drops the underlying GCA decision’s lifecycle metadata. ABTI extracts lifecycle samples only from `payload.hybrid.lifecycle.state`, so the state data is unavailable to its counter even when lifecycle-related activity appears elsewhere in the trace. This explains the missing samples; it does not establish whether the lifecycle behavior itself succeeded or failed.

**Confidence**

High that the recorded decision schema causes the zero-sample result. Lifecycle behavior confidence is insufficient: the run evidence cannot verify active confirmation or bounded recovery.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The V9 adapter’s trace payload omits lifecycle fields required by ABTI, preventing verification of the registered V8.1 lifecycle blocker. The roadmap explicitly retains V81-05 as a progression blocker; fixing the current V9 trace path is needed before a run can establish the V8.1 acceptance evidence. This is a proposed classification only and does not change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V9"}

**Remaining uncertainties**

The available run evidence cannot determine whether active confirmation or bounded recovery would pass with complete instrumentation. The supplied run metrics also indicate no evaluator score coverage, further limiting it as acceptance evidence.

**Proposed change**

Preserve the lifecycle decision fields in the V9 adapter’s `agent.decision` trace payload, including state, transition, confidence, evidence, action, recovery status, ownership/suppression, and lifecycle metrics. Ensure the ABTI extractor also recognizes the documented V9 payload shape. Keep screenshot references for observations used to substantiate lifecycle transitions so the trace can be checked against visible evidence.

**Regression test**

For a future complete four-game run, confirm that each game’s lifecycle sample count equals its recorded decision count, and that decision samples include state and ownership fields. Check trace-linked screenshots for positive active evidence and any recovery instruction/transition, and reconcile recovery attempts and outcomes. This investigation did not run tests or gameplay.

**Acceptance criteria**

A complete four-game run records lifecycle state on every decision in all four traces, with ABTI reporting samples equal to decisions per game. At least one screenshot-grounded positive active observation is recorded; when a visible applicable recovery instruction occurs, recovery is dispatched within the configured attempt bound and its result is recorded. Uncertain observations continue to permit ordinary CPU decisions. Until these criteria are met in a run, lifecycle confirmation and recovery remain unverified.

### V887-03 — Strategic guidance has no attributed objective-progress evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E-06 reports 3,460 applicable guidance events and zero followed by attributable progress; sampled associations contain no objective-progress events. The check explicitly describes temporal association, not causal attribution. This repeats the registered guidance-effectiveness gap. Tactical checks T-04 and T-05 have zero requests and recommendations, so they provide no tactical-effectiveness evidence.

**Source**

`data/experiments/V9/20261206_1136/episodes/*/trace.jsonl` (targeted event-type count); `data/experiments/V9/20261206_1136/official_agent_config.json` (`objective_reward_mode: coach`); `tools/abti/checks.py` (E-06 filter and 20-second same-episode temporal association); `harnesses/hybrid.py` (objective reward emission and coach-mode progress event conditions).

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the four V9 episode traces, there are 3,460 `strategy.guidance_influence` events in total, but zero `learning.objective_reward` or `reward.objective_event` records. The V9 agent config sets `objective_reward_mode` to `coach`. In `tools/abti/checks.py`, E-06 only counts beneficial objective reward events that include `attributed_execution_ids`; it therefore measures trace-recorded attributable progress, not all visual gameplay progress. The supplied evidence also reports that no objective-progress events appear in the sampled associations. No screenshots were available to independently assess whether progress was visible in gameplay.

**Cause assessment**

The trace lacks the reward-event records E-06 requires. The evidence does not establish whether no objective progress occurred in gameplay or whether progress was not recognized, emitted, or retained as an attributable event. The implementation emits objective reward records when reward extraction produces an event, and records `objective_progress` only under additional coach-mode and confidence/classification conditions. This supports an instrumentation/recognition gap as a possibility, but does not confirm it as the cause.

**Confidence**

High that qualifying progress events are absent from the inspected V9 traces; low on whether progress itself was absent versus unrecorded. Investigation remains incomplete without relevant screenshots or another independent progress signal.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F7", "F9"], "justification": "The trace confirms missing attributable progress evidence but cannot discriminate absent gameplay progress from unrecorded or unattributable progress. The supplied candidate V12 association is not enough to establish an authoritative roadmap mapping for this specific issue; leave milestone and target unresolved pending confirmation.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The artifact has no screenshot references in the supplied evidence, and the read-only inspection did not independently verify whether progress was visible. Thus the requested either/or cannot be conclusively resolved. This is an investigation proposal only; it does not change the persistent register.

**Proposed change**

For the next evidence-bearing run, preserve observations/screenshots around applicable guidance and the following 20-second window, and emit an explicit progress-observation record with source observation, objective/reward identity, classification, confidence, and attributed execution IDs—or an explicit unavailable/unrecognized outcome. Keep temporal association separate from causal claims. Then compare the recorded progress signal to the visual observations to determine whether progress was absent or missed by extraction/attribution.

**Regression test**

On a saved trace with known visible progress, verify that the progress event references its source observation and attributed execution, and that E-06 associates it with applicable guidance only within the configured 20-second horizon and same episode. On a trace with no visible progress, verify that no beneficial association is reported and that missing or unrecognized progress remains distinguishable from confirmed absence.

**Acceptance criteria**

A read-only follow-up inspection can classify the cause for each affected episode using retained visual evidence or an independent objective-progress signal. For a future run, every applicable guidance event has either an attributable progress event within 20 seconds or an explicit, auditable no-progress/unavailable outcome; the E-06 report continues to state temporal association only.

### V889-03 — Discovered objective indicators still lack measurements and reward attribution

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 passed with 22/22 valid objective-linked discoveries, but V82-02 through V82-07 report zero measurements, reward events, attributed rewards, and learning updates. V82-08 confirms evaluator isolation; V82-10 has no pairs for reward/progress alignment. This repeats the registered V887-01 and V889-03 evidence gap.

**Source**

Read-only inspection of `data/experiments/V9/20261206_1136/episodes/*/trace.jsonl` and `harnesses/rewards.py` (`observe`, applicability checks, and `record_executions`). No gameplay was run. Discovery screenshot paths point to temporary runtime storage; retained screenshots did not establish the later visual-anchor state. `docs/roadmap.md` identifies objective-aligned reward extraction as V8.2 and V8.8.9 corrective work as implemented with gameplay validation pending.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V9 run, all four episode traces contain indicator discoveries and zero `reward.indicator_measurement` events. They also contain measurement skips: 2 in asteroid_capitalist, 5 in blarglike, 4 in cavebots, and 6 in off_line. The skips cite lifecycle inapplicability; examples include cavebots at 61.0 s (`uncertain`) and off_line at 66.6 s (`title`). The discovery records show registered indicators with source observation IDs, screenshot paths, regions, and required anchors. Implementation in `harnesses/rewards.py` checks lifecycle state and fresh visible anchors before scheduling extraction. The off_line trace also contains action trials marked `dispatch_confirmed: true`; this does not show reward attribution, which requires recorded physical-dispatch execution history. Three games report zero completed actions in the supplied metrics.

**Cause assessment**

The first observed failure stage is the applicability gate between indicator registration and asynchronous extraction scheduling: current lifecycle evidence fails indicator applicability, so extraction is skipped before measurements can be produced. This explains the observed absence of measurements and therefore downstream reward and learning records in these intervals. Fresh discovery anchors are present in the discovery payloads, but the trace does not establish that they were freshly visible at the later skipped observations. Dispatch provenance exists for some off_line action trials, but the evidence does not establish eligible physical-dispatch provenance for reward attribution across the four episodes.

**Confidence**

High that lifecycle/applicability gating prevented scheduling in the inspected skip intervals; moderate that this accounts for the entire run-wide measurement gap. The supplied trace excerpts and retained screenshots do not confirm fresh anchor availability or eligible dispatch provenance for every episode.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F2", "F8", "F9"], "justification": "The failure occurs in objective-indicator applicability and the downstream reward/learning path, which the roadmap assigns to V8.2. V8.8.9 records corrective work for objective indicator measurement, with gameplay validation still pending. The issue therefore remains a high-severity progression blocker; this proposal does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The retained evidence does not confirm fresh visual anchors at the later skipped observations, nor does it prove eligible dispatch provenance for all four episodes. The investigation can locate the observed stop at the applicability gate, but cannot determine whether lifecycle classification, loss of current anchors, or both caused every skipped measurement.

**Proposed change**

Correct lifecycle classification or transition evidence so applicable indicators reach the extraction scheduler when their visual state is active. Preserve and trace the fresh visible-anchor set used by each applicability decision. Separately ensure reward attribution consumes confirmed physical-dispatch records linked to the observation window and candidate/trial identity; do not infer attribution from a trial’s `dispatch_confirmed` flag alone.

**Regression test**

On a read-only replay or a subsequent authorized benchmark, report per episode the counts for registered indicators, applicability decisions by reason, scheduled extractions, valid/invalid measurements, reward events, eligible physical-dispatch records, attributed events, and learning updates. Include observation IDs and timestamps linking each stage. The current investigation performed no test or gameplay run.

**Acceptance criteria**

Across all four games, demonstrate at least one registered indicator that passes applicability using a fresh observation and required anchors, produces a finite measurement with confidence, timestamp and source region, and—where a qualifying change and eligible dispatch exist—produces a reward event linked to that physical execution. ABTI must report zero unexplained gaps between applicable indicators and scheduled extraction, and must distinguish cases with no qualifying reward change or no eligible dispatch from extraction failures.

## Optimization opportunities

### V887-04 — Strategic objective and actionable guidance initialization is slow

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

E-05 reports validated objective delays of about 19.4s, 34.1s, 18.8s, and 29.4s, and actionable guidance delays of about 19.3s, 34.0s, 18.8s, and 29.4s. The 15-second objective and 20-second guidance targets are missed in multiple episodes. This repeats the registered initialization-latency issue.

**Source**

E-05; register entry V887-04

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

The run records substantial delay between episode start and validated objective/actionable guidance. The evidence does not isolate the source of that delay.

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

## Required investigations

### V81-02 — Decision boundary timeout requires attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Blarglike

**Evidence**

R-05 records one decision timeout in Blarglike at 2.8 seconds of gameplay; total benchmark decision timeouts are one, with zero execution errors. The supplied evidence does not give phase attribution. This is relevant to the previously registered decision-boundary investigation.

**Source**

R-05; benchmark metrics; register entry V81-02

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

A single decision timeout occurred, but the evidence does not identify its cause or establish a broader timing regression.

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
