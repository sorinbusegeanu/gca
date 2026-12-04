# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (2), INVESTIGATION (6)

**Counts by severity**

high (8), medium (3)

**Counts by target version**

Unresolved (2), V8.1 (2), V8.2 (1), V8.7 (1), V8.8.6 (2), V8.8.7 (3)

## Current-version corrections

### V887-04 — Objective and actionable guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Evidence**

Actionable guidance arrived at 17.4 seconds for Asteroid Capitalist, 36.2 seconds for Blarglike, 19.8 seconds for Cavebots, and 25.2 seconds for Off Line, exceeding the 20-second target in two games. Validated objective delay was 36.2 seconds for Blarglike, 94.8 seconds for Cavebots, and 25.2 seconds for Off Line; Cavebots exceeded the 15-second objective target. Asteroid Capitalist had no validated objective delay recorded.

**Source**

V8.8.7 run 20261204_0917: E-05 and E-04; prior V887-04 in docs/abti-issues.md.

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

Strategic initialization did not meet the recorded objective and guidance timing targets. The evidence does not isolate whether request scheduling, inference duration, or response validation caused each delay.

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

### V81-05 — Lifecycle confirmation and recovery exhaustion persist

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Evidence**

Lifecycle was uncertain for 100% of Asteroid Capitalist and Cavebots, and 99.5% of Blarglike. Off Line was recovery-exhausted for 98.6% of the episode after three start attempts. Only Blarglike had a confirmed lifecycle dispatch; no game had confirmed active gameplay time.

**Source**

Read-only inspection of `data/experiments/V8.8.7/20261204_0917/episodes/20261204_0917_r01_off_line/trace.jsonl`, its retained initial screenshot `.../evidence/frame_00000005.jpg`, `harnesses/lifecycle.py` (`_capture_metadata`, `_confirm_pending_dispatch`, and state transition logic), and the V8.1 lifecycle acceptance text in `docs/roadmap.md`.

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

In the V8.8.7 Off Line trace, observation 0 reports a reliable CDP capture (`capture_timestamp_uncertain=false`, `capture_completed_monotonic_s` present), but `lifecycle.evidence` records `capture=None`. The retained initial screenshot visibly says “press space to start.” The lifecycle manager proposes Space at 0.201s; the trace confirms its physical keydown/keyup at about 0.405–0.456s. It waits through transition verification, then records `recovery_exhausted` by 4.401s. The same trace shows 3 start attempts, 3 confirmed lifecycle dispatches, 0 successful transitions, and 0 active seconds. Asteroid Capitalist and Cavebots likewise record `capture=None` in lifecycle evidence. The supplied metrics show uncertainty throughout those episodes and 99.5% of Blarglike; Blarglike’s initial R dispatch is confirmed, but active play is not.

**Cause assessment**

The lifecycle integration does not receive the capture timestamp under the field it reads. `VisualLifecycleManager._capture_metadata` checks `visual_frame.captured_at_monotonic_s` and then `observation.captured_at_monotonic_s`; the trace’s observations instead expose `capture_completed_monotonic_s` and `capture_started_monotonic_s`. Consequently lifecycle evidence has no capture time. This prevents time-bound positive evidence and dispatch verification from being trusted. With Off Line’s title screen still unresolved, repeated Space dispatches reach the three-attempt limit and recovery remains exhausted. The saved evidence confirms the timestamp-interface mismatch and retry behavior; it does not confirm whether the first Space press actually changed the screen, because no post-press retained screenshot was supplied.

**Confidence**

High for the capture metadata mismatch and its effect on evidence eligibility; medium for attributing the entire Off Line exhaustion to it, since the post-dispatch screen result is unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The implementation’s timestamp reader does not consume the capture fields present in the recorded observation, directly preventing lifecycle confirmation and contributing to recovery exhaustion. V8.1 is the authoritative roadmap association and explicitly owns visual lifecycle evidence and bounded recovery. This is a concrete implementation defect within that milestone; classification is only a proposal and does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The saved material does not include a retained post-Space Off Line screenshot or equivalent agent-visible lifecycle finding, so it cannot establish whether Space failed to start play or whether play began but went unrecognized. No direct relevant trace interval was inspected for every other affected game; the supplied per-game metrics and trace excerpt establish the reported pattern, while the concrete timestamp mismatch is directly confirmed in Off Line and Asteroid Capitalist.

**Proposed change**

Normalize the observation capture-completion timestamp into the lifecycle manager’s authoritative capture field, or extend `_capture_metadata` to read the actual observation/frame provenance fields. Preserve the uncertainty flag and frame/episode identity while doing so. Then evaluate title-to-active evidence only from a reliable post-dispatch capture. For recovery, keep the bounded retry policy but distinguish an unconfirmed transition from a confirmed failed transition; retain ordinary CPU decisions after uncertainty/exhaustion rather than treating the retry counter as proof of a failed start. Verify the actual post-Space screen in a saved trace interval before deciding whether Off Line needs a different start action.

**Regression test**

Offline regression using saved observation shapes: an observation with `capture_completed_monotonic_s` and a reliable timestamp must produce a non-null lifecycle capture; a timestamped post-dispatch active finding must confirm active state and the transition; missing or uncertain timestamp evidence must not falsely confirm dispatch or active state; Off Line title evidence with documented Space control must yield bounded retries and then CPU fallback. No gameplay was run.

**Acceptance criteria**

In a valid benchmark trace, lifecycle evidence must carry the same reliable capture time as the source observation. A reliable post-dispatch active observation must yield active state and a recorded successful transition. For Off Line, document the screen after each confirmed Space dispatch; if the title remains, recovery must use bounded retries and return to CPU play when exhausted. Under uncertain evidence, ordinary CPU decisions must continue. Acceptance needs a successful benchmark, since this inspection cannot establish the post-Space visual outcome.

### V883-03 — Managed Qwen tactical server startup failed again

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7

**Affected games**

All four games

**Evidence**

Tactical VLM was enabled, but warm-up failed because the SGLang server exited during startup with status 2. The benchmark records zero operational tactical requests in its compatibility evidence. The supplied register previously marked the server startup issue fixed after a local smoke test; this run shows startup reliability remains unresolved.

**Source**

Read-only inspection of `data/experiments/V8.8.7/20261204_0917/tactical_server.log`, its `config.json`, the corresponding V8.8.6 log/config, `docs/experiments/V8.8.3.md`, `harnesses/tactical.py`, `tools/serve_model.py`, `docs/roadmap.md`, and the V883-03 row in `docs/abti-issues.md`. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The V8.8.7 config records the managed server interpreter as `/usr/bin/python3.12`. Its `tactical_server.log` contains argparse’s explicit error: “SGLang is not installed in this project environment; install it in an isolated environment.” The trace records startup exit status 2 and skipped tactical requests. V8.8.6 shows the same interpreter and startup error. By contrast, the documented successful V8.8.3 local smoke used `/home/zodrak/gca/.venv-sglang/bin/python` with SGLang 0.5.23. That smoke validated the isolated environment, not the system interpreter used by these benchmarks.

**Cause assessment**

The benchmark’s managed launch selected `/usr/bin/python3.12`, which lacks SGLang. The server exits at the dependency check in `tools/serve_model.py`, before model loading or warm-up. The V8.8.3 PATH correction makes helper executables such as `ninja` discoverable for the selected interpreter; it cannot supply SGLang to a different Python environment. The recorded configuration therefore differs from the interpreter used in the successful smoke.

**Confidence**

High. The run log directly identifies the missing dependency, and the configs identify the interpreter; the prior smoke document identifies the working isolated interpreter. This explains the repeated status-2 exit without inference from gameplay behavior.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7"], "justification": "The authoritative roadmap associates V8.7 with the fast tactical VLM and says SGLang/model compatibility awaits live validation. The managed backend is enabled but unavailable in repeated benchmark runs, so tactical runtime validation remains blocked.", "roadmap_milestone": "V8.7", "severity": "high", "target_version": "V8.7"}

**Remaining uncertainties**

The evidence establishes the immediate cause: the selected system interpreter lacks SGLang. It does not establish why benchmark configuration selected `/usr/bin/python3.12` instead of the isolated interpreter, because the exact upstream CLI/environment override that supplied this value was not established from the inspected evidence. No persistent issue register was changed.

**Proposed change**

Configure the managed tactical server to use the SGLang-enabled isolated interpreter (`/home/zodrak/gca/.venv-sglang/bin/python` in the recorded smoke environment), or resolve that interpreter from an explicit tactical runtime setting. Before launching, verify that the selected interpreter can import SGLang and run the model-serving entry point; report a clear configuration error if it cannot. Keep the existing PATH adjustment for helpers such as `ninja`.

**Regression test**

On the next authorized tactical runtime validation, capture the selected interpreter and dependency preflight, verify the server becomes ready and warm-up completes, then verify at least one tactical request is submitted and completed. A four-game run should show successful managed startup and nonzero operational tactical requests in every game; retain the server log and per-game request evidence.

**Acceptance criteria**

All four episodes pass managed-server dependency preflight, server readiness and warm-up; each records at least one completed tactical request; no `tactical.request.skipped` event cites startup exit. The server log must show the isolated interpreter and no missing-SGLang error. Until this runtime evidence exists, mark the issue as unresolved despite the prior local smoke.

### V886-03 — Action effects lack confirmed causal entity relationships

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

The supplied prior V8.8.6 evidence reported no confirmed causal action/entity relationships. The current run provides no new positive causal-effect evidence: V82-05 had zero attributed reward events and V82-06 had zero learning updates. The supplied findings therefore leave causal action/effect validation unresolved.

**Source**

V8.8.7 run 20261204_0917 V82-05/V82-06 evidence and early trace excerpts; harnesses/vlm/temporal_memory.py ActionEffectRelationshipMemory.observe/preferences; harnesses/hybrid.py preference handoff; harnesses/cpu/adaptive_explorer.py candidate scoring; docs/roadmap.md V8.3 scope and acceptance.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V9, V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.7 evidence package reports zero attributed reward events and zero objective reward learning updates. Its early trace samples include action_effect_uncertain events with visual_effect=stagnant; the supplied metrics do not confirm any repeated action-to-entity relationship or resulting selection change. The implementation does contain an entity-effect relationship path: it distinguishes observations without dispatches as environmental motion, requires one uniquely identified trial and certain timestamps for attribution, and exposes preferences after at least two supports. Preferences are passed into CPU candidate selection. This confirms the mechanism exists, but not that the run exercised it successfully.

**Cause assessment**

The evidence does not establish runtime operation of the full chain. The implementation also has limited attribution criteria: non-player changes are supported using coarse entity role, an action-text interaction heuristic, and comparison with a role-level idle-motion average; it does not establish target-specific causal effects. The evidence reviewed cannot determine whether the run lacked usable entity tracks, eligible uniquely attributed dispatches, or whether effects failed the attribution threshold.

**Confidence**

High that the supplied run does not confirm the requested causal distinction or later selection effect; medium that the implementation is insufficiently specific for robust entity-level attribution. The available evidence does not identify which runtime precondition prevented confirmation.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F3", "F4", "F8", "F9"], "justification": "The authoritative roadmap assigns contextual action attribution and learning to V8.3 (F4/F8/F9); its scope also covers trial attribution. Entity-state interpretation touches F3. The capability is partly implemented, but the requested causal distinction and downstream selection effect remain unconfirmed. This is a proposed classification only; the persistent register was not changed.", "roadmap_milestone": "V8.3", "severity": "high", "target_version": "V8.3"}

**Remaining uncertainties**

The narrow trace evidence provided does not show whether stable entity tracks and eligible unique trials were available across the run, nor does it contain a confirmed relationship-to-selection example. Therefore the question cannot be conclusively resolved from this run; the investigation remains incomplete.

**Proposed change**

For the next authorized validation, preserve unique candidate, trial, physical-dispatch, pre/post observation, stable entity-track and target IDs through attribution. Compare repeated dispatched trials against idle windows in the same scene and context; require repeated target-specific effects and contradictions to update confidence, then verify that an eligible candidate’s selection score changes while unrelated candidates remain unchanged. Keep evaluator-only scores out of agent-visible attribution.

**Regression test**

Read-only review only; no files changed and no gameplay run. The supplied run’s summary confirms zero attributed reward events and zero reward-learning updates, while selected trace samples contain stagnant-effect uncertainty. This does not test the relationship memory’s entity-attribution path or candidate-selection effect.

**Acceptance criteria**

In a deterministic fixture, repeated uniquely dispatched trials should attribute the same target-specific entity change while matched idle motion does not; ambiguous/multi-trial or timestamp-uncertain windows must remain unattributed. After at least two supported observations, the matching candidate preference and selection score should change, while unrelated scene/target candidates do not. In a gameplay trace, report counts for eligible trials, attributed effects, idle controls, contradictions, preference updates and actual selection changes; require at least one auditable positive chain and one idle-motion negative control before marking live confirmation complete.

### V887-01 — Objective indicators do not produce attributable reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The run recorded 328 objective reward events but zero attributed rewards or learning updates. Indicator discovery passed integrity checks, but reward attribution, learning influence, runtime budget, and offline reward/progress alignment checks had insufficient evidence. Objective initialization was also delayed: Cavebots validated its objective at 94.8 seconds; Blarglike at 36.2 seconds; Off Line at 25.2 seconds. This continues the previously observed V886-01 and V883-01 validation gap.

**Source**

Read-only inspection of `data/experiments/V8.8.7/20261204_0917/episodes/*/trace.jsonl`, the four retained initial screenshots listed in the issue, `harnesses/hybrid.py` objective-reward observation/learning gates, `harnesses/rewards.py` registration and execution-history logic, and V8.2 in `docs/roadmap.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.6, V8.8.7

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.7 trace, Cavebots’ primary objective was committed at 96.55s and its first indicator discovery was recorded at 120.75s; Blarglike’s objective was committed at 36.91s and first discovery at 73.71s. Off Line’s objective was committed at 25.76s, with indicator discovery only at 54.36s and repeated rediscovery later. Its 328 measurement/reward pairs produced 328 `reward.objective_event` records and zero `learning.objective_reward` records. A sampled event at 234.40s has `value: null`, `valid: false`, reason “extraction unavailable or outside expected range,” classification `uncertain`, reward 0, no attributed executions, and no candidate. ABTI reports zero attributed rewards, zero learning updates, zero extraction-latency samples, and no offline reward/progress pairs. The retained Off Line initial screenshot visibly shows the title screen and public instructions; Cavebots’ retained initial screenshot shows its title menu. The trace records substantial lifecycle uncertainty/recovery, and tactical requests report the SGLang server exited during startup.

**Cause assessment**

The pipeline’s failure is downstream of indicator-discovery integrity: successful discovery events do not establish usable extraction, physical attribution, or learning. In the inspected Off Line example, extraction yields no value, so the resulting event is explicitly uncertain and cannot be attributed or learned from. The pipeline’s implementation gates learning on both nonempty `attributed_execution_ids` and `learning_eligible`; it applies learning only when `apply_objective_reward` accepts the event. Late objective and indicator initialization leaves much of gameplay without measurements. The artifacts do not establish whether the other 327 Off Line events failed extraction, attribution eligibility, candidate provenance, or another gate, nor do they prove one common cause across all games.

**Confidence**

High that the observed sample failed at extraction and that learning requires eligible physical attribution; medium that late initialization materially reduces available learning opportunities. Low for a single root cause across all 328 events or all four games because event-level reasons and attribution diagnostics are unavailable for the full set.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The V8.2 roadmap explicitly covers objective indicators, physical reward attribution, CPU learning influence, extraction runtime, offline alignment, and their acceptance criteria. This run confirms no end-to-end attribution or learning and shows delayed initialization; the isolated extraction sample narrows the diagnosis but does not identify the cause of every event.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

Full per-event reward payloads were not exhaustively verified across all 328 events; ABTI has no extraction-latency samples or offline alignment pairs, and the available screenshots are initial-state captures rather than screenshots for every reward event. Therefore attribution-stage causes and cross-game generality remain unconfirmed. This is a proposed classification only; the persistent register was not changed.

**Proposed change**

Preserve per-event gate diagnostics through the runtime trace: extraction result/reason and latency, indicator revision and applicability, matched execution/trial/candidate/physical-dispatch IDs, attribution confidence and eligibility decision, plus the precise reason learning was skipped. Start objective reasoning and indicator discovery from the first informative observation and avoid waiting for repeated rediscovery when a valid indicator is already registered. Keep evaluator scores out of runtime reward inputs; use them only for offline alignment.

**Regression test**

On saved traces and deterministic screenshot/action fixtures, verify the complete chain: committed objective → valid early indicator registration → at least two valid temporally ordered measurements → reward with a physically dispatched execution and candidate identity → one applied update. Cover invalid extraction, inapplicable indicators, missing dispatch/candidate, duplicate reward, episode/scene reset, and extraction-budget timing. Then perform an authorized controlled gameplay validation with retained screenshots and inspect the same event-level chain; this investigation did not run those tests.

**Acceptance criteria**

For each evaluated episode, record a provisional objective before the first decision, begin objective reasoning within 2s, commit a validated objective within 15s, and provide actionable guidance within 20s of the first informative observation. Record extraction p95 at or below 20ms. Demonstrate at least one valid measurement pair, one reward linked to an eligible physical dispatch and candidate, and exactly one applied learning update per qualifying reward; report explicit skip reasons for all nonqualifying events. Offline alignment must have at least 3 pairs and directional agreement of at least 0.5, with evaluator-only values excluded from gameplay inputs.

## Optimization opportunities

No issues recorded.

## Required investigations

### V886-02 — Rejection eligibility and selection effect remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All four games

**Evidence**

No qualifying rejection opportunities were observed: F9-04 was not applicable and E-03 had zero cues. Therefore this run provides no runtime evidence of rejection attribution, penalty application, or resulting candidate-selection changes. The supplied register records this issue as open from V8.8.6.

**Source**

V8.8.7 run 20261204_0917: F9-04, E-03; prior V886-02 in docs/abti-issues.md.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The benchmark did not contain a qualifying attributable rejection cue, so the runtime selection effect could not be assessed.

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

### V887-02 — Strategic request scheduling fairness remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

The supplied register records request-distribution verification as pending. Current evidence reports 87 model requests and long strategic inference durations (per-game p95 19.0–36.8 seconds), but does not provide request-type distribution or establish whether focused requests displaced ordinary planning and coaching.

**Source**

V8.8.7 run 20261204_0917: config and per-game strategic inference metrics; prior V887-02 in docs/abti-issues.md.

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

The evidence package lacks request-type scheduling counts and a direct measure of coaching opportunity lost to focused requests.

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

### V887-03 — Persistent guidance influence remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

Across 3,441 applicable guidance events, none was followed by attributable beneficial objective reward within the 20-second window. This is temporal association evidence and does not establish causality. The supplied register records diagnostic-state isolation and guidance freshness as implemented, with live influence still pending.

**Source**

V8.8.7 run 20261204_0917: E-06; prior V887-03 in docs/abti-issues.md.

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

The run did not demonstrate a link from applicable guidance to followed actions and attributable objective progress; the reward attribution gap also limits this assessment.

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

### R7-01 — Proposal terminal-state reconciliation is incomplete

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F6, F7

**Affected games**

asteroid_capitalist, blarglike, cavebots

**Evidence**

R-07 reports 31 proposals without a matching acceptance, rejection, or expiry terminal state. The cited events occur after episode duration (about 300.5–301.6 seconds), so the evidence does not establish an in-episode gameplay failure. Requests and responses both total 87.

**Source**

V8.8.7 run 20261204_0917: R-07.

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

Terminal-state reconciliation is incomplete for proposals remaining at episode end; the supplied evidence does not show whether the lifecycle should record episode-end cancellation as a terminal state.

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

### V81-02 — Missed decision boundary cause remains unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

cavebots

**Evidence**

One decision boundary was missed during steady capture at 85.37 seconds in Cavebots. The run reports no execution errors or decision timeouts, but the missed boundary remains. The supplied register consolidates V81-04 under V81-02; V883-04 separately records the Cavebots attribution investigation.

**Source**

V8.8.7 run 20261204_0917: R-04; prior V81-02 and V883-04 in docs/abti-issues.md.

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

The evidence identifies a steady-capture overlap but does not identify the dominant phase or cause of the missed boundary.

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

### V81-03 — Historical score regressions lack current compatible confirmation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

asteroid_capitalist, blarglike, cavebots

**Evidence**

The controlled comparison with V8.8.6 improved the aggregate by 0.02417, with increases in Asteroid Capitalist, Cavebots, and Off Line and no change in Blarglike. The listed per-game regressions are against V8.1b, explicitly classified as incompatible historical context. Thus this run does not confirm a compatible score regression; the previously observed V81-03 investigation remains unresolved.

**Source**

V8.8.7 run 20261204_0917: references and regressions; prior V81-03 in docs/abti-issues.md.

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

Historical score changes are not attributable from the incompatible comparison, and the supplied evidence provides no matched trace analysis explaining behavior.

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
