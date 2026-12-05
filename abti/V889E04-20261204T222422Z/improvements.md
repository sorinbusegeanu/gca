# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (3), INVESTIGATION (4)

**Counts by severity**

critical (1), high (4), medium (3)

**Counts by target version**

Unresolved (2), V8.8.7 (2), V8.8.9 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains uncertain despite interactive gameplay and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

E04 reports lifecycle uncertainty for essentially the full episodes in Asteroid Capitalist, Blarglike, and Cavebots; Off Line is recovery-exhausted for 98.6% of its episode. The per-game summary records zero active gameplay seconds and zero recognized signatures in all four games. Register history already records missing active confirmation and exhausted recovery.

**Source**

E04 Off Line trace lines 6, 9, 11, 15, 96 and 107; Blarglike, Cavebots, and Asteroid Capitalist initial lifecycle-evidence events. Implementation: [hybrid.py](/home/zodrak/gca/harnesses/hybrid.py:3510), [lifecycle.py](/home/zodrak/gca/harnesses/lifecycle.py:630), [lifecycle.py](/home/zodrak/gca/harnesses/lifecycle.py:1122), [lifecycle.py](/home/zodrak/gca/harnesses/lifecycle.py:1163), [lifecycle.py](/home/zodrak/gca/harnesses/lifecycle.py:1238), [lifecycle.py](/home/zodrak/gca/harnesses/lifecycle.py:1283), and [gga_benchmark.py](/home/zodrak/gca/gca/gga_benchmark.py:2142). Roadmap: [roadmap.md](/home/zodrak/gca/docs/roadmap.md:433).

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

Read-only review of the E04 traces, lifecycle implementation, and roadmap. In Asteroid Capitalist and Cavebots the first lifecycle evidence records `capture=None`; Asteroid also reports `uncertain=True`. Blarglike and Off Line likewise log lifecycle evidence with `capture=None`. The trace still has source frame IDs and shows evaluator score changes, but those are evaluator-only and cannot establish agent-visible state. In Off Line, the first observation classified the screen as `title` using unchanged startup imagery and public instructions, then requested `Space` recovery. The trace later reports three confirmed lifecycle dispatches, zero successful transitions, and exhaustion; the first strategic recovery request contains only `recent_recovery_actions: []`. Lifecycle code selects the documented bootstrap key for `title` and switches to `recovery_exhausted` after `MAX_ATTEMPTS` (3).

**Cause assessment**

Strongly supported immediate cause: confirmation is freshness-gated on certain, post-dispatch capture metadata and two changing agent-visible frames after dispatched input. The run's lifecycle evidence repeatedly lacks capture timestamps, and no active signatures or usable positive HUD evidence are recorded, so the gate cannot confirm active play. Off Line has an additional recovery weakness: an unchanged startup screen is treated as a title based on instructions/startup hash, the prescribed `Space` action is retried under a fixed three-attempt cap, and exhaustion ends lifecycle ownership without a demonstrated alternative action. The trace does not prove whether `Space` failed to start the game or whether the visual state remained unchanged because the capture/analysis path was stale or misattributed. Blarglike also began as title and soon became uncertain. Thus the lifecycle gate explains the recorded failure, but the underlying capture-field omission and game-side reason for unsuccessful Off Line recovery are not fully confirmed.

**Confidence**

High that E04's recorded lifecycle gate could not pass with absent capture provenance and no recognized active evidence; medium that fixed retries and insufficient alternative recovery explain Off Line exhaustion. The four-game causal diagnosis is incomplete because only selective lifecycle intervals/screenshots were examined and no capture-to-frame propagation defect was isolated.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap explicitly makes V8.8.9 responsible for fresh post-input active confirmation and identifies V8.8.5 immutable evidence as a dependency; this investigation confirms a lifecycle evidence/confirmation gap and unresolved bounded recovery weakness. The issue remains progression-blocking under the V8.1 lifecycle acceptance criteria. Severity is reduced from critical to high because CPU decisions and physical inputs continued and evaluator scores changed, although those facts do not establish agent-visible lifecycle confirmation.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied evidence package’s broad assertion that all four games were at zero active time is consistent with lifecycle metrics, but evaluator-only score progression is not proof of agent-visible active state. The precise field propagation point producing `capture=None` is not confirmed: benchmark observation construction supplies a visual frame and timestamp, but lifecycle traces lack capture values. No raw screenshot inspection or full recovery-interval replay was completed, so it remains unknown whether Off Line’s start key failed, its screen was static while gameplay ran, or capture/feature provenance prevented detecting a transition. The proposed milestone association is supported by the roadmap; no persistent issue register or roadmap was changed.

**Proposed change**

Trace and validate frame provenance at the lifecycle call boundary: retain source frame capture time and uncertainty from the authoritative visual frame, and record the exact source frame/timestamp used for each lifecycle decision. For uncertain startup, collect the bounded idle baseline while preserving CPU fallback; after an actual start dispatch, verify against fresh post-dispatch frames. In Off Line, make recovery attempts evidence-driven: correlate each attempt with its physical dispatch and resulting fresh frame, consult the recovery response for alternatives after a failed attempt, and avoid treating repeated unchanged evidence as a new actionable attempt. Keep retries bounded, but ensure exhaustion returns control to CPU play and schedules a later fresh reassessment rather than persisting as an absorbing state.

**Regression test**

No tests or gameplay were run, per instruction. Static acceptance should verify provenance propagation with certain and uncertain frame fixtures; offline trace replay should confirm a fresh post-dispatch active frame can reach active, stale/pre-dispatch evidence cannot, and two changing frames are required when no specific HUD evidence exists. Replay Off Line saved recovery inputs to verify every attempt is correlated and an unsuccessful attempt can yield a supported alternative, while exhaustion stays bounded and returns CPU decisions.

**Acceptance criteria**

On a successful, authorized standard benchmark, lifecycle traces must contain non-null source frame IDs and capture timestamps for decisions wherever those fields exist in the visual frame; stale or uncertain evidence must never confirm active. Each game with fresh agent-visible active evidence must transition to active within two qualifying post-dispatch changing frames, with a recorded source and time. On Off Line, the trace must show bounded, physically dispatched start/recovery attempts; either active is confirmed or exhaustion occurs once and CPU decisions resume within one decision interval, with a fresh reassessment subsequently allowed. No persistent recovery exhaustion or zero-active conclusion may be accepted without confirming the source-frame evidence path.

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

E05 recorded provisional objectives before first decisions but no objective request or validated-objective delay. Actionable guidance arrived after 21.0–46.0 seconds in all four games, exceeding the 20-second guidance target. Register history has this issue open; E04 reproduces the late guidance and lacks objective timing evidence.

**Source**

Read-only inspection of E04 config.json, four episode trace.jsonl files around startup and first guidance, harnesses/hybrid.py objective-request selection and initialization instrumentation, tools/abti/checks.py E-05 timing calculation, and docs/roadmap.md. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

E04 configuration uses hybrid_response_mode=v8.1b-coaching and objective_reward_mode=disabled. The scheduler requests objective_understanding only when response_mode is v8.1c-coaching or objective rewards are enabled, so neither condition is met. The four E04 episodes therefore record zero objective attempts and no objective_understanding requests; they do record provisional objectives. In asteroid_capitalist, for example, lifecycle recovery is routed at 0.20 s and minimal coaching is first routed at 20.40 s with reason reserved_gameplay_coaching_slot_after_diagnostics. Guidance is committed at 25.20 s. Across all four games, guidance arrives at 21.00–46.01 s; strategic inference itself averages 6.91–10.07 s per game. This shows both request scheduling and inference latency contribute to late guidance.

**Cause assessment**

Objective initialization is accidentally conditional on objective-reward enablement or the v8.1c response mode, even though E04 runs the v8.1b coaching mode with objective rewards disabled. That suppresses the objective request and leaves its request/validation timing absent. Separately, urgent lifecycle diagnostics take priority, and coaching waits for the reserved slot after diagnostics; then multi-second strategic inference adds further delay.

**Confidence**

High. The scheduler gate matches the E04 configuration and absent objective request records. Trace event timing confirms coaching is deferred until the reserved slot and then incurs substantial inference latency. The precise contribution to each episode’s guidance delay varies, but the gating defect and scheduling/inference contributors are directly supported.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F5"], "justification": "The defect prevents objective initialization in the E04 configuration and delays actionable strategic guidance beyond its target in all four games. V8.8.7 is the roadmap milestone for strategic objective initialization; V8.8.9 is the current corrective target. This is a proposal only and does not update the persistent issue register.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The investigation identifies the objective-request suppression gate and confirms multi-second strategic inference and diagnostic scheduling contribute to guidance delay. It does not establish whether the first informative observation always equals the first available observation in every run; the acceptance check should use the benchmark’s defined informative-observation timestamp.

**Proposed change**

Schedule a bounded objective_understanding initialization request from the first informative observation independently of objective_reward_mode and v8.1c response mode. Keep objective initialization ahead of non-urgent diagnostics, while retaining urgent lifecycle recovery; use a compact request/response budget or early partial result so objective validation and actionable guidance do not wait for a long strategic inference.

**Regression test**

No tests or gameplay were run, per the read-only investigation scope. Validate with trace fixtures for both v8.1b-coaching plus objective_reward_mode=disabled and the enabled configuration, asserting that the first informative observation routes one objective_understanding request and emits request, validation, and guidance timestamps. Then verify in a standard benchmark when authorized.

**Acceptance criteria**

Across all four standard games, traces show a provisional objective before the first decision, objective_understanding request within 2.0 seconds of the first informative observation, validated objective within 15.0 seconds, and actionable guidance within 20.0 seconds. All three timing fields must be populated in every episode; report per-episode times and request/inference latencies.

### V889-03 — Objective indicators receive no measured progress or reward

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Objective reward is disabled in E04, making V82 checks not applicable. E-04 has no objective initialization latency data; E-06 found no attributable objective progress following 5,175 applicable guidance events. The register already tracks indicator discovery/measurement failures and says end-to-end reward attribution remains live-unverified.

**Source**

Benchmark E04 checks E-04, E-06 and V82-01–V82-10; issue register V883-01, V887-01, V889-03

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No live objective measurement or reward attribution is demonstrated. This run cannot distinguish absent extraction from the explicitly disabled reward capability.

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

### V889-04 — ABTI lifecycle reconciliation reports unmatched proposals at episode end

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

R-07 reports 11 proposals missing acceptance, rejection, or expiry terminal states among 95 proposals. The unmatched records occur at episode end, around or after the 300-second duration; 16 response parsing failures are likewise explicitly post-duration. Trace persistence and identity checks pass, and action dispatch reconciliation passes.

**Source**

Benchmark E04 checks R-06 and R-07; issue register V889-04

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Episode-end lifecycle terminalization or ABTI reconciliation does not account for some remaining proposal states in its report. The supplied evidence does not localize producer versus analysis behavior.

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

### V887-03 — Strategic guidance has no demonstrated progress association

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E06 recorded zero guidance events followed by attributed objective progress among 5,175 applicable guidance events; the report explicitly limits interpretation to temporal association and makes no causal claim. Objective reward was disabled, so the run could not establish whether persistent guidance improved objective progress. This continues the register's open effectiveness evidence gap.

**Source**

Read-only review of E04 `config.json`, its E-06 evidence and selected episode traces, `harnesses/hybrid.py` diagnostic proposal handling and reward recording, `docs/roadmap.md` V8.2 and V8.8.7 entries, and `docs/experiments/V8.8.7.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2, V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The E04 config sets `objective_reward_mode` to `disabled`. Its E-06 records 5,175 applicable guidance events and zero attributed progress, but that is not evidence of no effect: the measurement path was disabled. The trace also contains evaluator-only score changes, which cannot establish agent-visible objective progress. In `harnesses/hybrid.py`, diagnostic response types are handled in a separate branch that commits strategic knowledge without replacing active guidance; only the initial objective-understanding response may seed an empty strategy. This supports code-level isolation, but the benchmark trace does not confirm that diagnostic responses left active guidance unchanged during gameplay.

**Cause assessment**

Objective progress attribution is unconfirmed because objective reward measurement was disabled for this run. Diagnostic isolation is implemented by request-type routing, but runtime confirmation against active guidance is unavailable from the reviewed evidence.

**Confidence**

High that E04 cannot answer the progress-association question; moderate that diagnostic responses are isolated based on the implementation branch. No causal claim is supported.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F7", "F9"], "justification": "V8.8.7 explicitly defines E-06 guidance-to-progress association and requires diagnostic findings to remain separate from active strategy. Its dependency on V8.2 objective/reward evidence is relevant, but the unresolved issue is the V8.8.7 acceptance gap. This is an investigation proposal only; it does not change the persistent register.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

The available run cannot establish whether persistent guidance produces objective progress because reward measurement was disabled. The reviewed source supports diagnostic isolation structurally, but the trace evidence supplied does not confirm that runtime behavior across all diagnostic response types.

**Proposed change**

For a future authorized validation, enable objective reward measurement and ensure each accepted progress indicator is linked to its objective, current observation, and physical execution. Record guidance request/proposal identity, active guidance before and after each diagnostic response, attributed reward events, and whether guidance changed. Keep evaluator scores outside gameplay attribution.

**Regression test**

No tests or gameplay were run, per the read-only investigation scope. A measurable validation should report progress-association coverage and rate over the configured 20-second horizon, with evidence linking each progress event to an agent-visible indicator and physical execution. It should also show zero diagnostic responses replacing existing active guidance, except initial objective understanding seeding an empty strategy.

**Acceptance criteria**

Incomplete. Resolve only when objective measurement is enabled and the trace supports attribution for applicable guidance events, while showing diagnostic responses preserve active gameplay guidance. Report temporal association without claiming causation.

### V889-01 — CPU action execution is repeatedly cancelled by ongoing decisions

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

E04 reports 1,905 cancelled and 1,994 completed terminal executions (48.9% cancelled). The aggregate action accounting also shows dispatched/completed differences, including Cavebots 496/404. Unlike earlier V8.8.8 historical evidence cited in the register, E04 does not attribute these cancellations to stagnation. Register records the correction as implemented but awaiting live confirmation.

**Source**

E04 per-episode `trace.jsonl` files and `trace_metrics.json` under `/home/zodrak/gca/data/experiments/V8.8.9-E04/V889E04-20261204T222422Z`; `harnesses/cpu/adaptive_explorer.py` trial interruption logic; `docs/roadmap.md` V8.8.9 scope and validation status. No gameplay was run and no files were modified.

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

E04 traces show cancellation is not generally paired with a `sustained_stagnation` trial interruption. In a read-only correlation of terminal action events with nearby trial-end events, the most common nearby reason was `maximum_duration` (asteroid_capitalist: 612 cancelled; blarglike: 803; cavebots: 397). Smaller cancellation counts were near `strategic_guidance_changed` (25, 17 and 18 respectively) and `sustained_stagnation` (5, 0 and 19). Off_line had 5 cancellations total, 3 near `sustained_stagnation`. This proximity correlation is suggestive, not authoritative: `action.execution` cancellation events do not record their cancellation reason or a direct trial-end correlation. Stagnation-driven trial endings do occur, but many nearby executions are recorded as completed. Independently, E04 reports Off_line spent 295.4/299.6 seconds in `recovery_exhausted`; its other three games report no active gameplay time. These facts confirm premature lifecycle/recovery failure in Off_line, but do not establish that it caused the 48.9% action cancellations.

**Cause assessment**

Unresolved at the executor level because terminal action records omit the cancellation cause. Trace proximity suggests many cancellations coincide with maximum-duration trial replacement, with fewer associated with strategic-guidance changes or stagnation. The implementation explicitly ends trials for maximum duration and sustained stagnation, but the trace does not prove which event cancels each execution. Off_line's prolonged recovery exhaustion is a separate confirmed premature-progress failure; its causal link to action cancellations is unsupported.

**Confidence**

Medium for the observed nearby trial-end patterns and Off_line recovery exhaustion; low for attributing individual cancellations to those reasons. Exact cancellation-reason attribution is unavailable in the persisted E04 terminal events.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "V8.8.9 is explicitly the corrective milestone for gameplay execution and action-cancellation evidence. E04 confirms the issue remains unresolved at individual-cause level and confirms prolonged Off_line recovery exhaustion, so live confirmation remains necessary.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The E04 action.execution terminal schema does not contain a cancellation reason or trial ID, preventing exact attribution of all 48.9% cancellations. Nearby trial-end reason counts are a heuristic correlation, not a complete accounting. The supplied evidence does not support determining whether most cancellations were harmful or expected replacement behavior.

**Proposed change**

Persist a structured cancellation reason and the triggering decision/trial identifier on each action execution terminal event, and reconcile cancellations against trial ends by execution/trial identity rather than time proximity. Preserve the existing bounded trial and interruption policy unless attributable benchmark evidence demonstrates harmful premature cancellation. Investigate Off_line recovery exhaustion separately as lifecycle failure.

**Regression test**

For the next authorized standard four-game benchmark, require every terminal action execution to have a reason and reconcilable execution/trial identity; report exact cancellation counts by reason. Compare cancellation and completion outcomes with the preceding compatible run. Confirm whether Off_line recovery exhaustion recurs; no such confirmation was available in this read-only investigation.

**Acceptance criteria**

Every cancelled action execution has one explicit cause and a matching triggering event or documented episode-end cause; reason totals sum exactly to the terminal cancellation count. Stagnation attribution uses exact trial/execution links. Premature termination is confirmed or ruled out per game from lifecycle durations and recovery outcomes, with Off_line not remaining recovery-exhausted for more than 25% of lifecycle time (the E02 configured threshold).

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

E04 recorded one missed decision boundary in Cavebots at 294.0s, overlapping the CPU phase. This run narrows the timing context but does not identify the underlying cause. Earlier register evidence includes missed-boundary investigation in Cavebots and Asteroid Capitalist.

**Source**

Benchmark E04 check R-04; issue register V81-02, V883-04

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.6, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. E04 attributes the single miss to a CPU phase overlap but supplies no lower-level cause.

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

### V81-03 — Score regressions across games

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

E04 aggregate score is 0.066909. Versus the non-compatible E03 historical context it is lower by 0.003331; versus V8.1b historical context it is lower by 0.102047. Current scores regress in Asteroid Capitalist and Off Line versus E03 and in all four games versus V8.1b. These references are explicitly classified historical_context, not compatible comparisons. Earlier register evidence already tracks score regressions.

**Source**

Benchmark E04 run score and reference comparisons; issue register V81-03

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Reference configurations are not compatible with E04, and this single run does not establish the cause of the score differences.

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
