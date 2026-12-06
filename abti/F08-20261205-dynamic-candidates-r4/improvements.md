# Improvements

**Counts by category**

CAPABILITY_GAP (6), DEFECT (7), INVESTIGATION (2)

**Counts by severity**

critical (2), high (11), medium (2)

**Counts by target version**

Unresolved (11), V8.8.7 (1), V8.8.9 (3)

## Current-version corrections

### V889-01 — Stagnation ends every CPU action trial and repeatedly cancels execution

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

Cavebots

**Evidence**

R-13 reports 93 completed actions and 1 cancelled execution out of 94 terminal executions. Effective actions were 93 (1.55/s); there were no execution errors or decision timeouts. The repeated cancellation defect is not reproduced in this episode, but the register says live confirmation of the correction is pending.

**Source**

Read-only inspection of F08 Cavebots trace and results/config, `harnesses/cpu/adaptive_explorer.py` trial arbitration and termination, `docs/roadmap.md` V8.8.9, and `docs/abti-issues.md` V889-01. No files modified and no gameplay run.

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

The supplied F08 Cavebots episode is 60 seconds, not a full benchmark episode. Its trace records 93 completed actions and one cancellation; that cancellation is explicitly `episode_end`. It does not show repeated execution cancellations. However, the episode contains `sustained_stagnation` events and some trial interruptions for other reasons, so it does not establish that stagnation can never end a trial. The directly relevant code now routes stagnation through trial arbitration and gives directional input a minimum 0.8-second evidence window; trial interruption records include their reason. The roadmap says V8.8.9 gameplay validation remains pending.

**Cause assessment**

The historical defect was that the CPU assessment path ended active trials on each stagnant observation, at a 200 ms observation cadence, triggering input release or replacement before action effects could be assessed. The inspected correction defers stagnation handling to arbitration and preserves directional input for an evidence window. The supplied short episode is consistent with reduced cancellation but cannot verify the fix across full benchmark episodes.

**Confidence**

High that the historical mechanism and code correction are identified; insufficient to confirm full-benchmark behavior.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The historical execution defect has a concrete code correction, but the supplied episode is only 60 seconds for one game and cannot satisfy the register’s pending full-benchmark confirmation. V8.8.9 is explicitly associated with this defect in the authoritative roadmap and issue register.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

Full-duration, four-game confirmation is unavailable in the supplied artifacts. The current episode shows a single expected episode-end cancellation, but it cannot establish cross-game or standard-duration reliability; classification remains unresolved pending that evidence.

**Proposed change**

Keep stagnation from directly ending each action trial; handle it through unified arbitration, preserve selected directional `set_keys` input for at least 0.8 seconds for evidence collection, and retain explicit interruption/cancellation reasons in trace outcomes. This correction is present in the inspected implementation.

**Regression test**

The supplied trace provides partial episode evidence: 93/94 terminal executions completed, with the one cancellation attributed to episode end. It is a single 60-second Cavebots episode, so it does not answer whether full benchmark episodes confirm the behavior.

**Acceptance criteria**

Run the authorized full four-game benchmark at the standard 300 seconds per game. For each episode, inspect full-trace action executions and trial outcomes: no repeated execution cancellation attributable to stagnation; cancellations must carry an explicit reason; actions should complete or end under a documented arbitration reason. Record completed/cancelled counts and stagnation-linked trial interruptions per game, and compare against the historical 5,955/5,971 canceled executions in the V8.8.8 trace.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Cavebots

**Evidence**

This run reports 95.3% active lifecycle state, a successful lifecycle transition, 2.35% uncertainty, and zero recovery exhaustion. It does not reproduce the historical uncertain-lifecycle behavior in Cavebots, while V889-02 remains live-unverified in the issue register.

**Source**

Read-only review of data/experiments/V1/F08-20261205-dynamic-candidates-r4/episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl (initial uncertain/title/uncertain/active interval, input dispatch, observations); data/experiments/F02-20261205-startup-repaired-r2/episodes/F02-20261205-startup-repaired-r2_r01_cavebots/trace.jsonl (uncertain-to-active interval after input); docs/experiments/V8.8.9.md (implementation and validation limits); docs/roadmap.md (V8.8.9 scope and acceptance); docs/abti-issues.md (V889-02 remains benchmark-unverified).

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

The current reference roots contain complete 60-second Cavebots episodes only; they do not contain episodes for the other three previously affected games. In F08, lifecycle was initially uncertain at 0.20s, changed to title on OCR evidence, returned to uncertain at 2.00s, then became active at 3.00s. Before that transition, ArrowDown input was physically dispatched at about 2.41s and observations continued; the active decision cites fresh gameplay HUD text. F02 independently shows Cavebots moving from uncertain to active at 0.95s after ArrowDown dispatch at 0.80s, also citing fresh gameplay HUD text. Thus Cavebots uncertainty resolved during both episodes, but these traces do not establish the specific two-changing-frames confirmation path or cross-game behavior.

**Cause assessment**

The evidence supports the intended resolution in Cavebots, but cannot confirm the issue across all previously affected games. The active transitions shown use fresh HUD text evidence; this does not demonstrate that generic post-input visual activity alone resolved uncertainty. The V8.8.9 implementation record says that generic confirmation requires two changing agent-visible observations after actual dispatched or held input, with explicit lifecycle evidence taking precedence.

**Confidence**

High that lifecycle uncertainty resolved in the two recorded Cavebots episodes; insufficient evidence to confirm the requested cross-game claim or isolate generic visual-activity confirmation.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.8.9 is the authoritative milestone for post-input lifecycle confirmation, but cross-game validation remains unavailable. Downgrade severity from critical to high based on positive Cavebots episode evidence while retaining the progression block until all previously affected games are confirmed.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied references contain only Cavebots episodes, not complete episodes for the other three affected games. In the observed active transitions, the traces cite fresh HUD text, so they do not independently prove the generic two-changing-frame visual-activity route.

**Proposed change**

No code correction is supported by these traces. To resolve the investigation, inspect complete episodes for the other three previously affected games and verify that lifecycle becomes active only after fresh agent-visible visual changes following dispatched or held input, while explicit title, overlay, loading, and terminal evidence retains precedence. Retain the Cavebots evidence as partial confirmation.

**Regression test**

Read-only trace evidence only; no gameplay or tests were run. The two Cavebots transitions are visible in the recorded event sequences, but the four-game confirmation criterion is not testable from the supplied artifacts.

**Acceptance criteria**

For each of the four previously affected games, review at least one complete benchmark episode and reconcile input dispatch, subsequent agent-visible observations, lifecycle evidence and transitions. Confirm uncertainty resolves to active after the required post-input visual activity when no higher-specificity lifecycle state applies; record per-game outcomes and any contrary intervals. Current evidence covers Cavebots only, so acceptance is unmet.

### V887-01 — Objective indicator discovery does not reach healthy measurement and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Cavebots

**Evidence**

Objective reward mode is disabled; V82-01 through V82-10 are consequently not applicable. E-03 and E-04 report insufficient evidence, and the run contains no validated objective initialization or attributable reward measurement.

**Source**

`data/experiments/V1/F08-20261205-dynamic-candidates-r4/config.json`; Cavebots `trace.jsonl`; `harnesses/hybrid.py` mode gate and indicator registration/measurement paths; `harnesses/rewards.py` measurement freshness and attribution checks; `docs/roadmap.md` V8.2 and V8.8.9 entries.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The F08 run configuration explicitly sets `objective_reward_mode` to `disabled`. Its `hybrid_config` is V8.1, and V8.2 checks are therefore not applicable. The supplied trace evidence shows no validated indicator measurements or objective reward events. This run cannot establish whether the enabled path works. The implementation contains a mode guard that removes `progress_indicators` proposals when objective rewards are disabled, plus code paths for registering indicators and emitting measurement events when enabled.

**Cause assessment**

For this run, objective indicator discovery and reward measurement were gated off by configuration. The underlying enabled end-to-end behavior—fresh visual measurement, attribution, and learning—remains unconfirmed.

**Confidence**

High that this run cannot answer the enabled-mode question; insufficient evidence to judge enabled-mode correctness.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The roadmap assigns objective-aligned indicator rewards to V8.2 and records gameplay acceptance as pending. The run used disabled mode, so it does not support a defect finding or milestone-specific corrective target. Keep progression blocked pending evidence from enabled mode.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

No enabled-mode Cavebots artifact was confirmed among the directly inspected evidence. Therefore it is unknown whether fresh measurements are produced, whether rewards are correctly attributed, and whether those rewards affect learning.

**Proposed change**

Run a read-only review of an existing Cavebots artifact with objective reward enabled and trace the chain from discovery request to accepted indicator, fresh valid measurement, reward event with supported attribution, and learning update. If no such artifact exists, enabled-mode behavior requires a separately authorized gameplay validation; this investigation did not run gameplay or modify files.

**Regression test**

Measurable acceptance for enabled-mode evidence: at least one registered indicator tied to an accepted objective; at least one valid measurement sourced from fresh visual evidence; an attributable objective reward event linked to its evidence/action; and a corresponding learning update. Confirm rejected, stale, or ambiguous measurements are excluded. No such run was available in the inspected evidence.

**Acceptance criteria**

The investigation question remains unresolved. Existing evidence only confirms that the inspected run disabled the capability; it does not confirm or refute enabled-mode discovery, measurement freshness, attribution, or learning.

## Future roadmap capabilities

### V81-05 — Missing positive lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Cavebots

**Evidence**

The episode reports 95.3% active lifecycle state, one successful lifecycle transition, and no recovery failures or exhaustion. E-01 uncertainty is 2.35% of lifecycle time, below the configured threshold. This is positive evidence for Cavebots in this run, but the register's acceptance remains live validation across affected games.

**Source**

F08-20261205-dynamic-candidates-r4 per-game lifecycle and recovery metrics, checks E-01/E-02, and existing issue register entry V81-05

**Roadmap milestone**

V8.1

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

The historical issue is not reproduced in this Cavebots episode; the single-game subset cannot establish resolution across the registered affected games.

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

### V81-06 — Recognized rejection cues do not yield penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The run recorded zero action rejections and F9-04 found no qualifying failure opportunities. Thus this run provides no fresh cue-to-penalty evidence; the register records the issue as open pending a new runtime onset and changed CPU selection.

**Source**

F08-20261205-dynamic-candidates-r4 per-game metrics and check F9-04; existing issue register entry V81-06

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3, V8.8.6

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No rejection onset was observed in this episode; prior attribution and penalty behavior remains unverified live.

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

### V886-02 — Candidate scoring bypasses rejection eligibility

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

Cavebots

**Evidence**

The run recorded zero action rejections. F9-04 is not applicable because no qualifying failure opportunities were observed, so it provides no fresh evidence about rejection attribution or selection effects.

**Source**

F08-20261205-dynamic-candidates-r4 per-game metrics and check F9-04

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.3, V8.8.6

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection opportunity occurred; the supplied evidence cannot verify or refute the previously recorded candidate eligibility issue.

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

### V886-03 — Visual difference used as action-effect evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The run enables entity discovery and tracking, but F9-05 reports zero compatible context reuses and does not establish any confirmed action/entity relationship. Objective reward is disabled, leaving no objective-aligned outcome evidence in this run.

**Source**

F08-20261205-dynamic-candidates-r4 enabled capabilities, check F9-05, and objective reward configuration

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.3, V8.8.6, V9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

This run supplies no confirmed action/entity effect or objective-aligned outcome evidence; it cannot establish whether the learner's action-effect evidence is reliable.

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

### V887-02 — Focused strategic requests dominate routine coaching

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

Cavebots

**Evidence**

The supplied run makes six model calls but provides no request-category breakdown. Strategic inference mean/p95 is 9.16/18.27 seconds; this does not establish whether routine coaching is being starved.

**Source**

F08-20261205-dynamic-candidates-r4 metrics and check M-05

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

Request scheduling category and fairness evidence are absent from the supplied findings.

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

### V887-03 — Diagnostic responses replace or expire persistent gameplay guidance

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Cavebots

**Evidence**

E-06 found zero attributable progress associations across 30 applicable guidance events. The check states this is temporal association only, not causal evidence. This run does not report guidance replacement, expiry, or persistent-state transitions.

**Source**

F08-20261205-dynamic-candidates-r4 check E-06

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

Guidance effectiveness and persistence behavior cannot be distinguished from temporal non-association in this run; objective reward is disabled.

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

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Cavebots

**Evidence**

E-05 reports actionable guidance at 53.81 seconds, exceeding the listed 20-second target. The run has no validated-objective delay measurement, and objective reward mode is disabled. E-06 found no attributable progress after 30 applicable guidance events, but explicitly describes temporal association only and makes no causal claim.

**Source**

Read-only inspection of data/experiments/V1/F08-20261205-dynamic-candidates-r4/episodes/F08-20261205-dynamic-candidates-r4_r01_cavebots/trace.jsonl, its retained frame_00000006.jpg, harnesses/hybrid.py (_select_v81c_request_type and _schedule_minimal), and docs/roadmap.md V8.8.7. The comparison root had a provisional objective in its Cavebots trace, but the inspected startup events did not establish an operational reward-enabled comparison.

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

In the F08 Cavebots trace, a provisional objective was recorded at 0.201 s, but no objective_understanding request or validated objective was recorded. The first strategic request was lifecycle_recovery at 0.201 s; entity_discovery requests followed at 10.401, 20.401 and 30.602 s. Minimal coaching was not routed until 49.001 s, after 48.798 s of eligibility wait; its response produced a proposal at 55.586 s. The retained first screenshot shows the title menu. The run’s objective reward mode was disabled, so it contains no objective reward evidence for testing progress effects.

**Cause assessment**

The scheduler only marks objective initialization due when response_mode is v8.1c-coaching or objective_reward_mode is enabled (harnesses/hybrid.py, _select_v81c_request_type). In this run neither condition applied, so the provisional objective from public instructions was never followed by objective_understanding. Meanwhile, missing player tracking made entity discovery a high-priority recurring request, and the reserved coaching slot policy delayed routine coaching until after diagnostic requests. The trace supports this configuration and scheduling explanation for the late guidance. It does not establish that earlier guidance would improve objective progress.

**Confidence**

High for why objective initialization was skipped and coaching was delayed in this run; low/no evidence for whether earlier initialization improves objective progress.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F5"], "justification": "The trace shows missing objective initialization and guidance arriving beyond the V8.8.7 startup targets. The authoritative roadmap associates strategic objective initialization and guidance management with V8.8.7. The proposed correction remains within that milestone; the claimed objective-progress benefit has not been demonstrated.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "V8.8.7"}

**Remaining uncertainties**

The run cannot answer whether earlier initialization improves measurable objective progress: objective reward mode was disabled and no valid attributed objective rewards were available. The exact causal contribution of repeated entity-discovery scheduling versus model response time to the guidance delay is not isolated; however, scheduler evidence shows the coaching request accumulated 48.798 s of eligibility wait before routing.

**Proposed change**

When a provisional objective exists, schedule a bounded objective_understanding initialization request from the first informative observation regardless of objective_reward_mode, while preserving urgent lifecycle handling. Give this startup request precedence over recurring entity diagnostics; retain fair scheduling for subsequent requests. Validate progress effects separately with objective indicators enabled and producing valid attributed rewards.

**Regression test**

No gameplay or tests were run, as requested. A follow-up matched Cavebots evaluation should enable objective_reward_mode, confirm indicator extraction is healthy and emits valid attributed objective events, then compare the current scheduler with early objective initialization under the same model, seed, duration and other settings. Record time to validated objective, time to actionable guidance, valid objective reward events, and objective progress in a fixed post-initialization observation window; report association without claiming causation unless the comparison design supports it.

**Acceptance criteria**

On repeated matched runs, record a validated objective within 15 s and actionable guidance within 20 s of the first informative observation, with the initialization request started within 2 s. Confirm objective indicators are operational and record finite, valid attributed objective progress in the defined post-initialization window. Compare progress against the current scheduler under the same conditions; earlier initialization improves measurable progress only if the predeclared aggregate comparison improves, with uncertainty reported. Until that controlled evidence exists, the progress-effect question remains unresolved.

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Cavebots

**Evidence**

Objective reward mode is disabled, so indicator measurement, reward attribution and learning checks V82-01 through V82-10 are all not applicable. This run cannot verify the registered end-to-end correction.

**Source**

F08-20261205-dynamic-candidates-r4 run configuration and checks V82-01 through V82-10; existing issue register entry V889-03

**Roadmap milestone**

V8.8.9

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

Objective reward capability was disabled for this run; no indicator-to-reward path was exercised.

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

### V889-04 — ABTI opportunity, tactical influence and action cancellation accounting is incomplete

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Cavebots

**Evidence**

R-07 reports 6 requests, 6 responses, 5 proposals and 4 proposals without acceptance, rejection or expiry terminal events. In contrast, R-13 reports only 1 cancelled execution among 94 terminal executions, and F7-07 reconciles 83/83 eligible dispatches. The supplied evidence does not establish whether the four missing proposal terminals represent actual runtime failures or incomplete lifecycle telemetry.

**Source**

F08-20261205-dynamic-candidates-r4 ABTI checks R-07, R-13 and F7-07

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

Unresolved: request/proposal terminal reconciliation flags four unmatched proposals, while separate dispatch and execution checks pass; the evidence does not identify a common cause.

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

### V889-05 — Tactical recommendations lack initial outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Cavebots

**Evidence**

Tactical VLM is explicitly disabled; T-04 and T-05 are not applicable. The run therefore provides no tactical recommendation or outcome evidence.

**Source**

F08-20261205-dynamic-candidates-r4 tactical configuration and checks T-04/T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7, V8.8.8

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical inference was disabled, leaving the recommendation influence and outcome path unexercised.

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

R-04 reports no missed decision boundaries; decision timeouts and execution errors are also zero. The supplied episode therefore shows no recurrence of the historical overruns, while covering only Cavebots for 60 seconds.

**Source**

F08-20261205-dynamic-candidates-r4 checks R-04/R-05 and run scope

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.4, V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved historically; no overrun occurred in this episode to attribute.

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

Cavebots scored 0.09667, matching the controlled V8.8.9 reference exactly. The historical-context reference scored 0.1, a difference of -0.00333, but is explicitly incompatible. This one-game, 60-second run does not provide a compatible standard benchmark comparison.

**Source**

F08-20261205-dynamic-candidates-r4 reference comparisons and regression record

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

No cause can be inferred from an incompatible historical comparison; the controlled comparison shows no score change.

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
