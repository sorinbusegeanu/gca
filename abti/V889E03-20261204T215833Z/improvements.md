# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (8)

**Counts by severity**

critical (1), high (4), low (1), medium (5)

**Counts by target version**

Unresolved (9), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains unconfirmed or recovery becomes exhausted

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Lifecycle was uncertain for 100% of Asteroid Capitalist and Cavebots, 99.5% of Blarglike, and recovery-exhausted for 98.6% of Off Line. No positive active-gameplay seconds or recognized signatures were recorded. The register documents this as a previously observed unresolved issue; V8.8.9 added post-input visual activity confirmation, but the present run does not demonstrate it working.

**Source**

Read-only inspection of the E03 per-game traces and retained startup screenshots; `harnesses/lifecycle.py` capture metadata, activity-confirmation, dispatch-confirmation and retry-limit paths; `harnesses/hybrid.py` idle-baseline and lifecycle scheduling paths; `docs/abti-issues.md` and `docs/roadmap.md`. The E03 lifecycle evidence entries explicitly include `capture=None`; `feature_valid` requires a finite capture timestamp and dispatch matching requires a capture timestamp. The retained Off Line screenshot shows “press space to start.”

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

In the Off Line trace, lifecycle evidence repeatedly records `capture=None` even though input dispatches are recorded. The manager uses capture provenance to validate feature frames and to decide whether a start key was dispatched before the observed frame. Startup screenshots retained for the episode show the title screen; the available retained screenshot does not show a post-input state. All four games report zero active lifecycle seconds and zero recognized signatures. Off Line records three start attempts, then enters `recovery_exhausted` at about 4.4 seconds; its score changes later in the episode are evaluator-only and cannot confirm play for the agent.

**Cause assessment**

Strong evidence points to missing capture-time provenance in the observations consumed by lifecycle management. Without a current capture timestamp, generic post-input activity cannot pass `feature_valid`/`positive_is_current`, and visual evidence cannot be ordered against a dispatch. In Off Line, the unchanged startup-frame fallback continues to classify the screen as `title`; after three attempts, the retry cap converts that unresolved state to `recovery_exhausted`. The available saved screenshot and trace do not establish whether the game itself failed to start or started without lifecycle recognition.

**Confidence**

High that missing capture provenance prevents visual confirmation; medium that this fully explains Off Line exhaustion, because no post-dispatch screenshot or complete lifecycle input-to-frame sequence is available to confirm what appeared on screen after the starts.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The evidence supports a lifecycle evidence-provenance defect affecting confirmation and bounded recovery, within the authoritative V8.1 lifecycle scope. V8.8.9 contains corrective work but its gameplay validation is pending; the issue remains a progression blocker until visual confirmation and recovery behavior are demonstrated.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The saved E03 evidence does not include a post-dispatch screenshot for Off Line or enough retained post-input visuals from the other affected episodes to determine whether the game transitioned on screen. The investigation therefore identifies the confirmation-path failure with high confidence but cannot determine whether Off Line also had a separate game-start or input-response failure. This is a proposed classification only; no persistent register was changed.

**Proposed change**

Propagate authoritative frame capture timestamps, uncertainty, episode/scene identity and frame identity from the observation source into `HarnessObservation` and the lifecycle feature record. Preserve these fields through any observation adaptation. Keep retry accounting tied to confirmed physical dispatches, but do not let repeated unchanged startup-frame evidence alone exhaust recovery when a fresh post-dispatch frame is unavailable; retain uncertainty and ordinary CPU fallback until bounded verification evidence is available.

**Regression test**

Add offline regressions using saved observations/traces: (1) a fresh, uniquely identified post-input gameplay frame with valid timestamp transitions to active; (2) a stale, missing-timestamp, uncertain or pre-dispatch frame cannot confirm active or count as verified post-dispatch evidence; (3) Off Line title evidence followed by three confirmed Space dispatches and unchanged fresh title frames reaches bounded recovery exhaustion, while missing or unverifiable frames remain uncertain and permit CPU fallback. Then confirm in an authorized benchmark with retained post-dispatch screenshots and lifecycle event timestamps.

**Acceptance criteria**

For each affected game, lifecycle evidence must retain non-null, certain capture provenance for at least 99% of evaluated frames. Where a fresh post-input active frame is visible, active state must be confirmed within two qualifying changing frames and its capture timestamp must be at or after the dispatch. In Off Line, three confirmed starts must not cause recovery exhaustion if the post-dispatch visual state is missing or unverifiable; with fresh title evidence, recovery must remain bounded and explicitly report the unresolved title state. A standard benchmark must show positive active lifecycle time where the screenshots demonstrate play, and preserve screenshots sufficient to audit each start and verification interval.

### V883-01 — Objective indicator discovery does not yield valid measurements or reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Objective reward was disabled in this run, making V82 checks not applicable. E-04 has no objective initialization measurements. The register records prior indicator discovery/measurement failures and V8.8.9 indicator-anchor corrections, but this run cannot verify those changes or reward attribution.

**Source**

Read-only inspection of E03/E02 configs and episode traces, the retained Off Line screenshot, indicator/reward gates in harnesses/hybrid.py and harnesses/rewards.py, CPU reward update and scoring in harnesses/cpu/adaptive_explorer.py, and the V8.2/V8.8.9 roadmap entries. No gameplay was run and no files were modified.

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

The E03 config sets objective_reward_mode to disabled. Its four traces contain no indicator, measurement, reward, or objective-learning events. E02 is also disabled, so it does not supply an enabled comparison. The retained Off Line screenshot shows the title screen and public instructions identifying the green line, blue healing squares, and orange hazards; it does not show an active gameplay measurement. In code, disabled mode skips indicator observation and removes progress_indicators from incoming updates. The enabled path registers indicators, measures them asynchronously, and only applies learning in learn/coach mode when a reward has eligible attributed executions. Objective reward statistics are read during CPU candidate scoring. These code paths establish capability, not successful operation in an enabled run.

**Cause assessment**

The current run cannot determine whether the end-to-end issue persists: objective reward extraction and learning were explicitly disabled, preventing registration, measurement, attribution, and reward-driven selection from being exercised. No enabled run in the supplied E02/E03 references confirms the behavior. An enabled-mode defect is therefore not established.

**Confidence**

High that E03 provides no evidence about enabled-mode behavior; moderate that the inspected implementation supports the intended registration-to-selection path. Confidence in end-to-end runtime success is low because no enabled trace is available.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap assigns objective indicators, reward extraction, physical attribution, and optional CPU learning to V8.2; V8.8.9 identifies objective measurement as a correction area but states gameplay validation remains unverified. Since the supplied run disables the feature under investigation, retain high-priority investigation status and do not classify an enabled-mode defect as confirmed. Progression remains blocked pending enabled end-to-end evidence.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied artifacts do not confirm whether indicators register, yield fresh valid measurements, receive attributed rewards, or alter CPU selection with reward enabled. The screenshot is from the title state, so it cannot confirm active-play indicator visibility or extraction.

**Proposed change**

No code correction is confirmed by this evidence. To resolve the issue, capture an authorized run configured with objective_reward_mode=learn or coach and retain event-level evidence for indicator registration, fresh valid measurements, reward attribution to a physical dispatch/candidate, applied learning updates, and CPU selection scores before and after the update. If any stage fails, correct that specific gate and record an explicit skip reason; do not infer an implementation fix from this disabled run.

**Regression test**

Not run: the request prohibited gameplay, and the supplied artifacts do not include an enabled-mode run. Existing traces and implementation were inspected read-only.

**Acceptance criteria**

In a four-game enabled-mode validation, report each stage of the chain per episode. Meet the roadmap's objective timing targets (reasoning request within 2 seconds, validated objective within 15 seconds, actionable guidance within 20 seconds of the first informative observation) and extraction p95 at or below 20 ms. For each episode with a visible applicable indicator, demonstrate at least two fresh valid temporally ordered measurements, at least one nonzero reward attributed to an eligible physically dispatched execution and candidate, exactly one applied update for that qualifying reward, and a CPU selection score reflecting the learned estimate. Record explicit reasons for every skipped stage; keep evaluator-only scores out of gameplay inputs.

### V889-04 — ABTI action/request lifecycle reconciliation has unmatched terminals

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

R-07 reports 18 unmatched lifecycle items across the episodes: 116 requests and responses, 106 proposals, and 18 proposals lacking acceptance, rejection, or expiry. The register identifies full-trace ABTI reconciliation as a previously observed issue and notes historical action-accounting evidence gaps.

**Source**

Read-only inspection of the flagged IDs in the four E03 `trace.jsonl` files, plus `tools/abti/checks.py` R-07 reconciliation and `harnesses/hybrid.py` `_record_macro_terminal`. Roadmap association checked against `docs/roadmap.md` V8.8.9.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

All 18 flagged IDs have `proposal.lifecycle: produced` and completed inference records. For 16 proposals, the trace also records a matching terminal in `macro.lifecycle`: 14 rejected for `program_provenance_failed:recovery_intent_not_applicable`, one completed, and one interrupted after controller handoff. Two proposals (one in asteroid_capitalist and one in blarglike) have no matching terminal event in the trace. The R-07 check in `tools/abti/checks.py` builds proposal terminals only from `proposal.lifecycle` events, so it misses the 16 terminals recorded under `macro.lifecycle`.

**Cause assessment**

The bulk of the alert is an ABTI correlation gap: runtime macro terminal events carry the `proposal_id`, but R-07 only checks proposal.lifecycle states. Two proposals genuinely lack a recorded terminal in the inspected traces, so the evidence does not support treating all 18 as analyzer-only misses.

**Confidence**

High for the 16 macro-linked terminals and the analyzer omission; high that two proposals lack terminals in the saved traces. Runtime terminal absence does not establish whether those two were intentionally left pending or whether terminal instrumentation failed.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "V8.8.9 explicitly includes full-trace ABTI reconciliation and its scope is relevant. The observed analyzer omission belongs to that work. Two unresolved runtime records remain, so the issue is not fully closed; no roadmap scope change is implied.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The traces establish no terminal event for two proposals but cannot establish the runtime reason for the missing records. No files, persistent issue register, or gameplay state were changed.

**Proposed change**

Extend R-07 proposal reconciliation to count terminal `macro.lifecycle` events keyed by proposal_id (including rejected, completed and interrupted states), while preserving unmatched proposals when neither proposal nor linked macro terminal exists. Separately inspect the two remaining proposals' runtime paths to determine why no terminal was recorded; do not infer expiry from episode end without an explicit event.

**Regression test**

Add deterministic ABTI fixtures for a produced proposal followed by a linked macro rejection, completion, or interruption, plus a proposal with no terminal. Reconcile against the saved E03 traces without gameplay: expected R-07 outcome is 2 unmatched proposals, with all 16 linked terminals recognized.

**Acceptance criteria**

For these 18 IDs, R-07 reports 16 terminal-correlated proposals and exactly 2 genuinely unterminalized proposals. In lifecycle fixtures, linked macro terminal states are recognized by proposal ID, while proposals with no terminal remain flagged; no duplicate or cross-episode association occurs.

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-02 — Strategic objective and actionable guidance initialization is slow

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5, F7

**Affected games**

All four games

**Evidence**

Actionable guidance arrived after 26.0 s in Asteroid Capitalist, 55.0 s in Blarglike, 24.4 s in Cavebots, and 28.8 s in Off Line, exceeding the 20 s guidance target in all four. Objective request and validated-objective delays were unavailable; objective initialization checks therefore lack evidence.

**Source**

Read-only inspection of the startup and first guidance intervals in V889E03 episode traces, the persisted E-05 measurements, the relevant request routing/scheduling and response adaptation code in harnesses/strategy.py and harnesses/hybrid.py, and the V8.8.7 roadmap entry in docs/roadmap.md. No gameplay or file changes.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In V889E03, the first strategic request in Asteroid Capitalist and Off Line was routed as lifecycle_recovery at about 0.20 s; Off Line’s matching model request completed at 8.01 s, about 7.43 s after submission. The available request-routing evidence shows lifecycle recovery/verification, followed later by minimal coaching and repeated strategy reassessment requests. The run’s request counts contain no objective_understanding or indicator_discovery requests. The first actionable guidance still arrived at 26.0–55.0 s across the four games. Provisional objectives were present before the first decision. Decision inference latency was milliseconds, while strategic inference averaged 6.9–9.4 s per game. This supports delays in strategic request selection and long strategic model calls; it does not establish the exact first objective-request or validated-objective timing, which remains unrecorded.

**Cause assessment**

Initialization is routed first through lifecycle recovery/verification when startup frames are uncertain or appear to be title screens. Objective understanding and indicator discovery are not evidenced as having been requested in this run; later generic coaching and repeated reassessment are observed. Thus objective initialization is delayed by request selection/gating, with strategic inference adding several seconds per call. Routine coaching crowding out objective or indicator work is not demonstrated: the trace has no objective/indicator requests to compare, and the lifecycle/request reconciliation warnings limit definitive attribution.

**Confidence**

medium for lifecycle-first routing and slow strategic inference; low for whether routine coaching crowds objective/indicator requests, because the needed request timestamps and queue decisions are unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F5", "F7"], "justification": "The finding directly concerns V8.8.7’s objective initialization and fair strategic scheduling. The traces confirm slow guidance and lifecycle-first routing but do not prove coaching starvation or fully attribute stage delays, so it remains an investigation and does not justify a correction target version or roadmap scope change.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Objective-request and validated-objective timestamps are absent, and the run reports request/proposal lifecycle reconciliation gaps. The trace therefore cannot determine the exact duration spent waiting to schedule objective or indicator work, validate whether routine coaching occupied the scheduler before those requests, or fully apportion the observed guidance delay among scheduling, inference, and response validation.

**Proposed change**

Instrument and enforce an initialization request policy: after creating the provisional objective, enqueue objective understanding immediately (within 2 s), retain lifecycle recovery at higher priority only when fresh evidence requires it, and prevent routine minimal coaching/reassessment from taking the sole request slot ahead of objective or indicator initialization. Emit correlated timestamps for request creation, queue entry, dispatch, model completion, validation, and accepted objective/guidance components, including queue wait and request type, so scheduling, inference, and validation delays can be separated.

**Regression test**

Use read-only trace analysis after an authorized validation run to verify per episode: objective request dispatch within 2 s of first informative observation; validated objective within 15 s; actionable guidance within 20 s; and no routine coaching request dispatched ahead of pending objective/indicator initialization. Report queue wait, model latency, validation latency, request types, and terminal outcomes separately. Do not infer missing stage times from guidance arrival.

**Acceptance criteria**

Across the four standard games, every episode has correlated initialization-stage timestamps; objective requests start within 2 s, validated objectives arrive within 15 s, and actionable guidance arrives within 20 s. No routine coaching/reassessment request delays pending objective or indicator initialization. Missing or unmatched lifecycle events are zero, or explicitly prevent acceptance pending repaired evidence.

### V887-03 — Persistent strategic guidance has no demonstrated progress effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E-06 observed 5,068 applicable guidance events and zero guidance-followed-by-attributed progress. Its interpretation explicitly states temporal association only, not causation. Objective reward was disabled, so the absence of attributed progress is not a valid test of objective-reward learning. The register tracks this as previously observed, unresolved guidance effectiveness.

**Source**

Current check E-06 and objective-reward-disabled configuration; issue register V887-03.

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

Not established. No causal test is provided, and this run has no enabled objective reward attribution.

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

### V8-NEW-01 — Decision-boundary miss at Cavebots phase overlap unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

R-04 recorded one missed boundary at 172.9 s and zero attributed boundaries; phase overlap is marked unresolved.

**Source**

Current check R-04.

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

No cause is established; preserve the existing V81-02 register ID for this same unresolved missed-boundary issue.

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

### V8-NEW-03 — Score remains weak across the standard four-game benchmark

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Aggregate normalized score is 0.07024 with complete 4/4 coverage. Against compatible historical context V8.8.9-E02, aggregate delta is +0.00533; comparisons to V8.1b are explicitly historical and incompatible. Score regressions listed against V8.1b therefore do not establish a version regression.

**Source**

Run aggregate, references, and regression list; B-04 marks both references historical_context.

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

Not established. The single run does not identify causes, and no compatible predecessor comparison is supplied.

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

### V81-02 — Decision boundary overruns

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

One missed decision boundary occurred at Cavebots elapsed 172.9 s; its phase overlap is unresolved. The register records prior missed-boundary findings in Cavebots and Asteroid Capitalist, with V8.8.5 trace attribution identifying recognition and CPU assessment/selection work.

**Source**

Current check R-04; issue register V81-02 and V883-04.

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

Not established. Current event has no attributable phase; the prior Cavebots timing findings had multiple contributing phases.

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

### V889-05 — Tactical recommendation outcome evidence is unavailable

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

Tactical inference is explicitly disabled, so T-04 and T-05 are not applicable. The register tracks previously observed lack of initial tactical outcome evidence and added bounded exploration opportunities, but this run does not exercise them.

**Source**

Current tactical configuration and T-04/T-05; issue register V889-05.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not assessed in this run because the tactical model was disabled.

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

### V889-06 — CPU action cancellation and sustained execution remain unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

The run records 1,847 cancelled and 1,987 completed execution states (48.2% cancelled), while R-13 passes its terminal-action cancellation threshold. The register says V8.8.9 corrected repeated stagnation-driven cancellation found in earlier traces, with live confirmation pending. These counts alone do not establish the prior defect recurred.

**Source**

Current check R-13 and execution-state counts; issue register V889-01.

**Roadmap milestone**

V8.8.9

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

Not established. Cancellation share alone does not attribute cancellations to stagnation or distinguish expected replacement from harmful interruption.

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

### V8-NEW-02 — Inference response parsing failures after episode expiry

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Affected games**

Blarglike, Off Line

**Evidence**

R-06 recorded seven response parsing failures, all after the 300 s episode duration; no failures occurred in-episode, and failed requests were zero.

**Source**

Current check R-06.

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

Not established. Failures occurred after gameplay duration and were unavailable to affect decisions.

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
