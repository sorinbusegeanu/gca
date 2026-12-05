# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (4), INVESTIGATION (2), OPTIMIZATION (1)

**Counts by severity**

critical (2), high (7), medium (3)

**Counts by target version**

Unresolved (1), V8.1 (1), V8.8.6 (3), V8.8.7 (3), V8.8.9 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains uncertain despite interactive gameplay; recovery can exhaust

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games; current uncertainty in Asteroid Capitalist, Blarglike, and Cavebots; current recovery exhaustion in Off Line

**Evidence**

Current run: lifecycle uncertainty occupied 100% of Asteroid Capitalist and Cavebots and 99.53% of Blarglike; Off Line spent 69.56% in recovery_exhausted. Off Line had one successful transition, one recovery failure, and one exhaustion. These observations match the previously open issue; the run does not establish its cause.

**Source**

Read-only inspection of the E05 lifecycle metrics and selected trace events, the four retained screenshots, `harnesses/lifecycle.py` capture metadata, dispatch confirmation and retry logic, and the V8.8.9 roadmap entry. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In E05, all three episodes recorded lifecycle evidence with `capture=None`; lifecycle observations therefore lack the capture timestamp needed to verify a dispatched transition. The retained screenshots show Asteroid Capitalist and Blarglike on loading screens and Cavebots at its title menu, so these screenshots do not prove active gameplay at capture time. Off Line’s retained frame shows its title screen and explicit “press space to start” instruction. Its trace records a Space start action, then lifecycle retry exhaustion at about 4.4 seconds; lifecycle remained recovery_exhausted until later active evidence was eventually recorded. The summary reports one successful transition, one recovery failure, and one exhaustion. The relevant V8.8.9 lifecycle code requires fresh post-dispatch evidence and limits retries, but the available evidence does not establish why capture timestamps are absent or which subsequent Off Line transition ended exhaustion.

**Cause assessment**

Partially established. Lifecycle confirmation is unable to use capture-time ordering when observations reach it without capture provenance (`capture=None`). This explains why the trace cannot confirm active gameplay from timestamp-dependent evidence, but the retained frames do not show whether later gameplay frames also lacked usable evidence. Off Line exhaustion follows the bounded retry path while its startup screen persists; the trace provided here does not identify the precise later evidence that allowed the eventual successful transition, so it cannot establish whether exhaustion was premature or recovery merely succeeded much later.

**Confidence**

Medium for missing capture provenance as a contributor; low for the specific cause of its loss and for the timing/cause of Off Line’s eventual recovery.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The current evidence supports a lifecycle evidence-provenance investigation and bounded-recovery concern. V8.8.9 explicitly covers fresh post-input active confirmation and lifecycle evidence accounting, so it is a supported association. The issue remains unresolved because this read-only evidence does not locate the timestamp loss or explain Off Line’s eventual recovery.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The source excerpt is empty, and the supplied trace excerpts do not include the later Off Line lifecycle transition details or the full observation/frame metadata. These are required to confirm where capture provenance is dropped and why Off Line recovered after exhaustion. The proposal is an investigation result only; it does not update the persistent register.

**Proposed change**

Trace capture provenance end-to-end from screenshot/frame creation through the observation object consumed by `VisualLifecycleManager`; preserve the authoritative frame capture timestamp and uncertainty flag. Add diagnostic evidence that distinguishes missing, stale, uncertain, pre-dispatch, and post-dispatch captures. For Off Line, keep retries bounded but allow fresh, agent-visible post-input gameplay evidence to clear `recovery_exhausted`; record the evidence and dispatch that caused the transition. Do not infer active gameplay from evaluator-only score data.

**Regression test**

No tests or gameplay were run, as requested. For a later authorized validation, replay saved observations through the lifecycle manager to verify capture metadata propagation and post-dispatch ordering, then run the prescribed benchmark to confirm real gameplay behavior.

**Acceptance criteria**

A successful four-game benchmark records non-null, episode-bound capture provenance for lifecycle evidence; active state is confirmed only by fresh agent-visible evidence captured after a physical dispatch; uncertainty permits ordinary CPU decisions; and any recovery exhaustion can be cleared only by documented fresh transition evidence. In Off Line, report the dispatch-to-confirmation interval and ensure lifecycle state does not remain exhausted after that confirmation. Preserve the benchmark’s documented recovery and active-evidence thresholds.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games; current uncertainty in Asteroid Capitalist, Blarglike, and Cavebots

**Evidence**

The current run still shows lifecycle uncertainty for nearly the entire duration in Asteroid Capitalist, Blarglike, and Cavebots, despite hundreds of completed actions per game. This is the latest observation of the same lifecycle-confirmation cause tracked by V81-05.

**Source**

Read-only inspection of the supplied E05 metrics and trace excerpts, the three retained E05 screenshots, `harnesses/lifecycle.py` capture metadata and activity-confirmation logic, the saved V81-05 investigation result, and the V8.8.9 roadmap entry. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.1

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

E05 shows no confirmed active gameplay in Asteroid Capitalist, Blarglike, or Cavebots. The retained frames show loading screens in Asteroid Capitalist and Blarglike, and Cavebots’ title menu. Thus these selected frames do not contain visible active-play evidence. The early trace records lifecycle evidence with `capture=None`, so it cannot establish whether later fresh frames carried usable capture timestamps or whether they showed post-input activity. The E05 investigation record for V81-05 independently identifies missing capture provenance as a contributor, but says the point where provenance is lost remains unknown.

**Cause assessment**

Partially established: the lifecycle manager’s post-dispatch confirmation path requires valid capture ordering and, for generic activity, two changing agent-visible frames that exceed an input-free baseline. The current selected evidence is from loading/title screens, and the early lifecycle records lack capture timestamps. This explains why those observations cannot confirm active play. It does not establish whether suitable activity evidence appears later and is rejected, or is absent altogether; nor does it identify where capture provenance is lost.

**Confidence**

High that the selected frames do not show active-play evidence and that capture provenance is missing in the cited early records; low on whether other fresh post-input frames contain qualifying activity or on the exact transition failure across the full episodes.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "V8.8.9 explicitly scopes fresh post-input visual confirmation of active gameplay and lifecycle evidence accounting, supporting this association. The investigation remains incomplete because the available selected frames and early trace excerpts cannot establish whether qualifying activity appears later or where capture provenance is lost. This is a proposed classification only; the persistent register was not changed.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The available evidence does not include later post-input frame metadata/features for all three games, so it cannot determine whether activity evidence should have confirmed active gameplay, or which exact transition failed in those intervals. The cause of `capture=None` is not localized. V8.1 is the historical lifecycle milestone, while V8.8.9 is the current roadmap scope directly addressing post-input confirmation; no persistent classification or register update was made.

**Proposed change**

Trace authoritative capture timestamp and uncertainty from frame creation through the observation consumed by VisualLifecycleManager. For each dispatched input, record the linked source observation, dispatch time, subsequent frame capture time, activity feature values, baseline comparison, streak result, and state transition or rejection reason. This will distinguish absent activity from unusable provenance and from a classifier rejection without relying on evaluator-only scores.

**Regression test**

No tests or gameplay were run, as requested. A later authorized validation should replay saved observations through the lifecycle manager and verify provenance propagation and post-dispatch ordering; then a benchmark should measure whether qualifying activity frames confirm active state.

**Acceptance criteria**

For each episode, lifecycle evidence records non-null, episode-bound capture time and uncertainty for every evaluated frame. Active state is confirmed only from eligible agent-visible evidence captured after actual input dispatch. For generic activity confirmation, record two distinct increasing capture times, both frames meeting the configured activity and baseline thresholds, and the resulting transition. ABTI should report per-game counts of eligible post-input frames, confirmed transitions, and frames rejected for missing, stale, uncertain, pre-dispatch, or insufficient-activity evidence; the cause must be attributable from those counts. Do not use evaluator-only score changes as gameplay evidence.

### V886-01 — Objective regression protection and reward influence remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All four games

**Evidence**

Previously open with objective reward and learning influence unverified. Current objective reward mode is disabled, so no evidence here tests whether objective progress takes precedence over visual novelty or controllability.

**Source**

Register entry V886-01; current disabled objective reward configuration and V82 checks marked NOT_APPLICABLE.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Objective-aligned reward influence has not been validated in a gameplay run with the capability enabled.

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

### V886-02 — Rejection eligibility effect remains unverified in gameplay

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All four games

**Evidence**

Previously open pending live rejection attribution and selection evidence. Current run records zero action rejections, and F9-04 is not applicable because no qualifying failure opportunities occurred.

**Source**

Register entry V886-02; current per-game rejection counts and F9-04.

**Roadmap milestone**

V8.8.6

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

The run had no qualifying rejection opportunity, so it cannot establish whether rejection eligibility changes candidate selection.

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

### V886-03 — Visual difference is not confirmed action-effect evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

The issue remains open in the register because no confirmed action/entity relationships were established in earlier live traces. Current F9-05 reports contextual retention and reuse, but does not establish causal action/entity effects; current action-cancellation accounting is not a causal-effect measure.

**Source**

Register entry V886-03 and current F9-05 results.

**Roadmap milestone**

V8.8.6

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

Visual-change observations alone do not establish that an action caused an entity or objective effect; confirmed relationships remain absent from the supplied evidence.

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

### V887-01 — Objective indicator discovery does not reach healthy measurement and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Previously observed and still open in the register. Current run disables objective reward, making the relevant V82 checks not applicable; it cannot confirm or clear the earlier measurement and learning gap.

**Source**

data/experiments/V8.8.9-E05/V889R05-20261205T021539Z/config.json; docs/experiments/V8.8.7.md; docs/roadmap.md (V8.2 and V8.8.7 entries); harnesses/hybrid.py (objective reward initialization and observation-to-learning handoff); harnesses/rewards.py.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The supplied V8.8.9-E05 configuration explicitly sets objective_reward_mode to "disabled", so its empty objective reward measurements cannot establish whether the enabled path works. The relevant V8.8.7 record reports coach mode and ten registered indicator definitions, but all 328 subsequent measurement/reward records were uncertain or invalid, with no physical-execution attribution and no CPU learning updates. The current code’s handoff is conditional on the mode being enabled: it records execution evidence, observes indicators, passes reward outcomes to the explorer, and emits measurements from harnesses/hybrid.py. The retained evidence does not show a successful end-to-end run of that path.

**Cause assessment**

The investigation question remains unconfirmed. Existing evidence identifies the concrete failure in the V8.8.7 benchmark: indicator extraction did not yield valid measurements, so reward attribution and CPU learning had no eligible signal. This explains the absence of downstream learning in that run, but the available artifacts do not establish why extraction was invalid or whether later corrections fixed it. E05 cannot resolve that because reward processing was disabled.

**Confidence**

High that E05 is non-evidence for enabled objective rewards, and high that V8.8.7 did not demonstrate valid measurement or downstream learning. Low confidence about the current enabled-path behavior because no applicable confirming run was found in the inspected evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The question is unresolved: V8.8.7’s reward-enabled run did not demonstrate valid indicator measurement or downstream learning, while E05 disabled the feature. V8.2 is the roadmap milestone explicitly associated with objective-aligned reward extraction; retaining the issue as a high-priority investigation is warranted until an applicable run demonstrates the complete evidence chain. This proposal does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

No applicable enabled benchmark after V8.8.7 was identified in the reviewed evidence. The supplied event excerpts and metrics do not include enough measurement skip details or source screenshots to diagnose the extraction failure itself. Roadmap association is to V8.2’s objective-aligned reward extraction, while V8.8.7 is the recorded failing benchmark version; this does not imply a roadmap scope change.

**Proposed change**

For the next authorized benchmark intended to answer this question, enable objective rewards in an observe/learn/coach profile and preserve the per-episode chain linking objective and indicator discovery, validated registration, valid measurements with extraction-health evidence, reward events, physical execution attribution, and CPU learning updates. Keep evaluator-only scores outside the agent-visible reward path. Investigate any invalid measurements from their recorded skip reasons and source screenshots.

**Regression test**

No tests or gameplay were run, per the read-only investigation scope. The applicable existing benchmark evidence is V8.8.7 in coach mode; it failed to demonstrate valid attributed learning. E05 had reward mode disabled and is not a valid test of the question.

**Acceptance criteria**

A reward-enabled benchmark must record at least one registered objective-linked indicator with a valid measurement and confirmed extraction health, followed by a reward event attributable to physical execution and a corresponding CPU learning update. Each step must be correlated to its observation/request and use agent-visible evidence. Report per-game coverage and invalid/skipped measurements; no evaluator-only score may feed the chain.

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

The prior register records indicator discovery without measurements or rewards. In this run objective reward mode is disabled, so V82-01–10 are not applicable and this run supplies no new measurement or attribution evidence. E-05 reports provisional objectives but no objective request or validated-objective timing; actionable guidance arrived after 24.6–25.6 seconds in three games and after 8.4 seconds in Off Line.

**Source**

Read-only review of E05 and E04 config.json and episode traces, the supplied V8.1b config and traces, the cited E05 Asteroid Capitalist screenshot, harnesses/rewards.py, harnesses/hybrid.py, harnesses/cpu/adaptive_explorer.py, and docs/roadmap.md V8.2 acceptance criteria.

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

The supplied E05 run is explicitly configured with objective_reward_mode="disabled". Its four episode traces contain no reward.indicators_discovered, reward.indicator_measurement, reward.objective_event, or learning.objective_reward events. E04 is also disabled and has no such events; the supplied V8.1b reference has no reward events either. The cited E05 screenshot is a loading screen, so it does not establish that a fresh indicator anchor was visible. No supplied gameplay evidence tests the enabled reward path.

**Cause assessment**

The investigation question cannot be resolved from these runs: the current and E04 configurations disable the pipeline, and the historical reference supplies no enabled-path reward evidence. Source inspection shows an implemented path from indicator measurements through reward assessment and physical-execution attribution to CPU learning updates, but that does not confirm that the path works end to end in gameplay.

**Confidence**

High that E05 cannot confirm the behavior because the feature is disabled and the expected trace events are absent. Low confidence about enabled-path gameplay behavior; it remains unverified.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The investigation question remains unresolved because no supplied gameplay run enables objective reward. V8.2 is the authoritative roadmap milestone for indicator measurement, reward attribution, and learning influence; V8.8.9 is the issue’s stated target. Keep progression blocked until enabled-path gameplay evidence confirms the full chain.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The enabled pipeline’s end-to-end gameplay behavior is unknown. Source inspection cannot establish whether fresh anchors will be discovered and measured reliably, whether reward changes will be attributable in actual episodes, or whether learning updates will occur under the proposed enabled configuration.

**Proposed change**

Run a gameplay validation with objective_reward_mode enabled (coach or learn) and the relevant objective-reward capability configured. Capture a fresh, visually grounded indicator anchor; then verify registration, valid measurements, reward events tied to eligible physical dispatches, and exactly-once learning updates. Treat this as a proposed validation, not a confirmed code correction.

**Regression test**

No gameplay or tests were run. The read-only trace check found zero objective reward events in E05, E04, and the supplied V8.1b reference. Source inspection confirms that learning updates require the feature enabled, a candidate and context, sufficient confidence/relevance, trial IDs, and physical dispatch IDs.

**Acceptance criteria**

In a reward-enabled gameplay run, each tested fresh anchor must have traceable objective association and source observation; produce valid, finite measurements; emit a reward event with valid semantics and eligible physical-dispatch attribution when the observed change supports attribution; and produce at most one learning update for each eligible reward event. Report event counts and per-event provenance. Repeat across the applicable games before claiming general gameplay validation.

### V889-04 — ABTI lifecycle reconciliation reports missing proposal terminal states

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

R-07 reports 10 unmatched items / missing terminal states among 102 proposals, expecting acceptance, rejection, or expiry. The 12 response parsing failures occurred only after configured episode durations and were unavailable to affect gameplay. Trace persistence and sequence checks pass; there were no execution errors or decision timeouts.

**Source**

Current R-06, R-07, T-01–T-03, and R-05 checks; register entry V889-04.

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

Proposal lifecycle reconciliation is incomplete for 10 proposals at episode end; supplied evidence does not determine whether terminal events were omitted or proposals remained unresolved.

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

### V889-05 — Tactical recommendation outcomes remain unverified

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

Previously open pending attributed outcomes. Tactical VLM is explicitly disabled in this run, so tactical checks are not applicable and no tactical outcome evidence is available.

**Source**

Register entry V889-05; current tactical_vlm.enabled=false and T-04/T-05 NOT_APPLICABLE.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical recommendation effectiveness cannot be assessed when the tactical capability is disabled.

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

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

Current E-05 actionable guidance delays were 25.61s, 24.60s, and 25.20s, exceeding the 20s guidance target; Off Line guidance arrived in 8.40s. Provisional objectives preceded first decisions, but no validated-objective delay was recorded.

**Source**

Current E-05 and prior register entry V887-04.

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

Validated objective initialization and actionable guidance arrive late in three episodes; the cause is not established by supplied evidence.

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

### V887-03 — Persistent strategic guidance has no observed beneficial progress association

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

Current E-06 reports 5,522 applicable guidance events and zero guidance-followed-by-attributed-progress associations. Its interpretation explicitly says temporal association only, not causal. Objective reward mode is disabled, limiting what this run can establish. The register also records prior uncertainty about diagnostic responses affecting persistent guidance.

**Source**

Current E-06 and current objective_reward_mode; register entry V887-03.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.5

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. This evidence does not distinguish ineffective guidance from unavailable or unattributed progress signals.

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

### V81-03 — Historical score regressions lack compatible causal comparison

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Current aggregate is 0.087982 with 4/4 coverage. Comparisons to V8.8.9-E04 and V8.1b are explicitly historical_context and incompatible. The supplied per-game deltas against those references therefore do not establish a version regression or its cause.

**Source**

Current reference classifications, per-game regression list, and register entry V81-03.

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

No compatible controlled reference or trace-level causal explanation is supplied for the observed score differences.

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
