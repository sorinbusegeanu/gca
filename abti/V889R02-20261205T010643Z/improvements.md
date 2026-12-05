# Improvements

**Counts by category**

CAPABILITY_GAP (2), INVESTIGATION (4)

**Counts by severity**

critical (1), high (2), medium (3)

**Counts by target version**

Unresolved (1), V8.2 (1), V8.8.7 (1), V8.8.9 (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-02 — Lifecycle confirmation remains uncertain, with Off Line recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, and Off Line

**Evidence**

E-01 reports lifecycle uncertainty for nearly the full episode in Asteroid Capitalist, Blarglike, and Cavebots. E-02 reports Off Line recovery exhausted for 98.6% of the episode. All four had zero active gameplay time in the per-game summary. This repeats the previously recorded lifecycle-confirmation and recovery issue (V81-05).

**Source**

Read-only review of the R02 Off Line trace around startup and retry exhaustion, per-game lifecycle/recovery metrics supplied with the issue, `harnesses/lifecycle.py` activity confirmation and bounded-attempt logic, and `docs/roadmap.md` plus `docs/abti-issues.md`. No files were modified and no gameplay was run.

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

In the Off Line trace, lifecycle begins at `title` with a Space start action. Subsequent observations remain `title` during bounded transition verification; the visible-feature assessments report very low change (about 0.001 difference and 0.005 changed fraction) and stagnation. Three start attempts are counted as physically dispatched, but there is no confirmed active transition, no recovery restart, and the manager enters `recovery_exhausted`. This explains the long exhausted interval: after the attempt limit is reached, lifecycle management suppresses further actions. Across the other episodes, decisions repeatedly report `capture=None` and no positive gameplay/lifecycle evidence despite actions being dispatched. The provided retained screenshots and metrics support visual non-confirmation, but do not establish that gameplay was active in those frames.

**Cause assessment**

The common failure is that the lifecycle detector’s activity confirmation requires two fresh, timestamp-valid feature observations that both exceed fixed change and changed-fraction thresholds relative to an idle baseline, after a recent dispatched gameplay input. The recorded evidence does not satisfy that gate: the supplied trace has `capture=None` in lifecycle evidence, and Off Line’s measured visual deltas stay far below the required thresholds while the state remains title. Consequently the Space starts are dispatched but never confirmed; three attempts exhaust the bounded retry budget and stop further recovery. The trace does not prove why capture provenance is absent from lifecycle observations or whether Off Line’s low-change image reflects a game that did not start versus a detector blind spot, so that part of the causal chain remains unconfirmed.

**Confidence**

Medium-high for the control-flow cause (strict fresh-activity gate plus three-attempt exhaustion); medium for the trigger (missing capture provenance and subthreshold visual change are evidenced, but the underlying capture wiring and visual state are not confirmed).

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The issue remains a progression blocker. The roadmap identifies V8.1 lifecycle progression (V81-05) as the narrowest supported milestone and explicitly keeps it open until live active confirmation and bounded recovery are demonstrated. V8.8.9 has the current correction target, but the available run does not validate that correction. The confirmed control-flow failure is understood; the underlying missing-provenance/low-visual-change trigger is not fully established, so INVESTIGATION best reflects the remaining uncertainty.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The available trace does not establish whether the start input failed to launch the game, the game remained on a visually static startup screen, or runtime adaptation dropped capture provenance before lifecycle analysis. The provided retained screenshots omit the startup/retry sequence needed to visually distinguish these cases. The run therefore supports the failure path and likely detector gate, but cannot confirm the underlying reason the post-input view failed to provide qualifying evidence. The proposed classification is not a persistent register update.

**Proposed change**

Ensure every lifecycle observation and feature result carries the authoritative `VisualFrame` capture timestamp, episode/scene identity, and uncertainty flag through the runtime adapter; reject only genuinely stale or uncertain evidence. For title/start recovery, preserve explicit title/loading precedence, but after a dispatched start attempt collect fresh post-dispatch frames and diagnose whether the control caused a visual transition. Make the confirmation threshold responsive to measured idle noise so small but repeatable post-input changes can qualify; when no change occurs, retain actionable retries or mark the attempt as failed with its observed reason instead of silently exhausting without further recovery. Keep the retry bound, but ensure each attempt is evaluated against distinct, fresh post-dispatch evidence.

**Regression test**

No test or gameplay validation was run, as requested. A future read-only regression should assert timestamp/frame provenance reaches lifecycle observation, stale/uncertain frames cannot confirm, two qualifying fresh post-input frames confirm activity, explicit title/loading cues retain precedence, and failed start attempts produce a bounded but evidenced retry/exhaustion outcome.

**Acceptance criteria**

On a matched four-game validation run, lifecycle must leave `uncertain`/`recovery_exhausted` only after fresh agent-visible evidence supports a state; Off Line must either confirm active gameplay within 5 seconds of a dispatched start or record a concrete per-attempt failure reason and continue bounded recovery. Require zero `capture=None` lifecycle evidence when a timestamped visual frame is available, no false active confirmations on static title/loading controls, and report active-transition latency and attempt outcomes per game. Compare against the same seed and duration; keep V889-02 open until this is demonstrated.

### V889-05 — Tactical recommendation outcome evidence remains unavailable

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

Tactical VLM is explicitly disabled; T-04 and T-05 are not applicable, and model calls are zero. Prior register evidence says recommendation exploration was added but no attributed outcomes were observed. This run cannot validate tactical recommendation influence or outcomes.

**Source**

Current tactical configuration and T-04/T-05; prior issue register entry V889-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.9

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical recommendations were not enabled, so no outcome evidence could be collected.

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

### V889-01 — CPU action cancellations recur; stagnation cause is unconfirmed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F9

**Affected games**

All four games in prior traces; current cancellation evidence is aggregate across all four

**Evidence**

Current run recorded 1,969 cancelled and 1,897 completed executions (50.9% cancelled). It recorded no execution errors or decision timeouts. This shows cancellations remain common but does not establish that stagnation caused them; the current check passed its terminal-cancellation criterion.

**Source**

Read-only review of the R02 episode traces under `data/experiments/V8.8.9-E02/V889R02-20261205T010643Z/episodes/`, plus [gga_benchmark.py](/home/zodrak/gca/gca/gga_benchmark.py:1359), which records cancellation reasons and cancels replaced executions, and [adaptive_explorer.py](/home/zodrak/gca/harnesses/cpu/adaptive_explorer.py:986), which records CPU trial interruption reasons. The V8.8.9 roadmap scope calls for full-trace cancellation reporting and explicit cancellation reasons ([roadmap.md](/home/zodrak/gca/docs/roadmap.md:436)). Screenshots were not needed to distinguish these logged lifecycle causes. No files were changed and no gameplay was run.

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

In the four V8.8.9-E02 traces, all 1,969 cancelled executions have explicit lifecycle reasons: 1,781 `controller_handoff`, 187 `replaced_by_new_execution`, and 1 `episode_end`. Joining execution trial IDs to CPU trial-end events shows 1,966 cancellations associated with `maximum_duration` trial ends, 2 with `confirmed_scene_transition`, and 1 with no matching trial end at episode termination. Separately, 512 CPU trials ended with `sustained_stagnation` (65 Asteroid Capitalist, 140 Cavebots, 307 Off Line). Off Line recorded no cancelled executions; those trial endings therefore did not cause the observed cancellations.

**Cause assessment**

The cancellations reflect action-execution replacement and controller handoff during normal control/lifecycle transitions, primarily when trials reach their maximum duration. Stagnation still ends some CPU trials, but the trace evidence does not attribute the cancellations to stagnation.

**Confidence**

High for this run: cancellation reasons, trial IDs, and trial-end reasons reconcile directly in the saved traces. This establishes the observed cause in R02, not whether every cancellation in other runs has the same cause.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "The investigation question is resolved for R02: cancellations are attributed to replacement and controller/lifecycle handoff, not stagnation. V8.8.9 explicitly includes full-trace cancellation reporting and recorded cancellation reasons. The high cancellation fraction remains measurable, but this evidence does not support treating stagnation as its cause or keeping this investigation as a progression blocker.", "roadmap_milestone": "V8.8.9", "severity": "low", "target_version": "V8.8.9"}

**Remaining uncertainties**

This conclusion applies to the supplied R02 run. It does not establish whether replacement/handoff frequency is desirable overall, or whether other runs contain cancellations caused by different paths. This classification is a proposal only and does not update the persistent issue register.

**Proposed change**

No corrective code change is indicated by this investigation. Retain the explicit cancellation reason and trial-ID correlation in trace reporting so future runs can distinguish execution replacement/handoff from stagnation-driven trial termination.

**Regression test**

No tests or gameplay were run, as requested. The saved R02 traces were reconciled by cancellation reason and trial ID against CPU trial-end reason.

**Acceptance criteria**

For a matched four-game run, report cancellation counts by explicit cancellation reason and reconcile each cancelled execution's trial ID to its terminal trial reason. Acceptance for this finding: no cancellations attributed to `sustained_stagnation`; reasons reconcile to replacement, handoff, or episode lifecycle, with unmatched records explicitly counted. R02 meets this criterion: 0 stagnation-attributed cancellations out of 1,969.

### V889-03 — Objective indicator measurement and reward learning remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Objective reward is disabled in this run, so V82 checks are not applicable. E-04 and E-06 lack sufficient evidence, and the run records zero model calls. The current run therefore neither validates nor refutes the previously observed absence of valid indicator measurements, attributed rewards, and CPU updates (V883-01, V887-01, V889-03).

**Source**

Read-only inspection of config.json, the four episode trace.jsonl files and retained early screenshots under data/experiments/V8.8.9-E02/V889R02-20261205T010643Z; harnesses/hybrid.py (objective-mode gates, indicator registration, measurement and learning update); harnesses/rewards.py (measurement applicability and physical-execution attribution); docs/roadmap.md (V8.2 scope and acceptance; V8.8.9 corrective evidence); docs/abti-issues.md (V889-03 status).

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The run config at data/experiments/V8.8.9-E02/V889R02-20261205T010643Z/config.json sets objective_reward_mode to "disabled". All four episode traces have zero indicator-measurement, reward-event, and objective-learning-update events. The retained early screenshots show loading screens or the CaveBots title screen; they do not establish indicator measurement behavior during active gameplay. The supplied run therefore cannot answer whether indicators measure, receive attributable rewards, or influence CPU selection when enabled.

**Cause assessment**

For this run, the capability was explicitly disabled. The implementation gates indicator discovery/registration and measurement on objective reward being enabled; CPU learning further requires learn/coach mode and a reward event that passes attribution and eligibility checks. This explains the absent events here, but does not confirm or refute the prior enabled-mode measurement concern.

**Confidence**

High that this run is non-informative for the investigation question; low on enabled-mode end-to-end behavior. The implementation has distinct registration, fresh-measurement, attribution, and learning-update paths, but this run exercised none of them.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap associates this corrective investigation with V8.8.9 and explicitly leaves lifecycle duration, objective reward attribution, and learning influence live-unverified. The current run disables the capability, so the question remains open and the existing progression block should remain until enabled-mode evidence is collected.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

Enabled-mode end-to-end behavior remains unconfirmed. This investigation did not modify the persistent issue register; any classification is a proposal only.

**Proposed change**

Keep objective rewards enabled in the next authorized end-to-end validation, using learn or coach mode and a functioning strategic inference path. Record the chain per episode: indicator proposal and registration, fresh valid measurements from distinct observations, classified change, physical dispatch/trial attribution, and an applied CPU reward update. Include skip reasons and verify that the matched candidate/context estimate changes only once for an eligible attributed event. Do not use evaluator-only scores as agent evidence.

**Regression test**

No gameplay or tests were run. For the next authorized validation, run the standard four-game benchmark with objective reward mode set to learn or coach, then inspect only applicable indicator intervals and reconcile trace events with per-episode metrics and the screenshots that anchor each measurement.

**Acceptance criteria**

For every episode where an indicator is registered and applicable, trace evidence shows at least two valid measurements from distinct fresh observations. Any claimed reward has a unique reward-event ID, classified change, source observations, and matching actual physical dispatch/trial IDs. At least one eligible attributed reward produces exactly one recorded CPU learning update whose candidate/context estimate changes in the reward-consistent direction; duplicate replay produces no second update. Report inapplicable indicators and skip reasons separately. Gameplay benefit remains unclaimed absent a matched benchmark comparison.

### V887-04 — Strategic objective and guidance initialization timing remains unmeasured

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

E-05 warns that strategic initialization targets could not be assessed: objective-request, validated-objective, and actionable-guidance delays are null in every episode. Provisional objectives preceded first decisions, but this run recorded zero model calls, so it supplies no evidence that validated objectives or guidance initialized promptly.

**Source**

docs/experiments/V8.8.7.md (E-05 results); data/experiments/V8.8.7/20261204_0917/abti/trace-analysis.md (per-episode timings); corresponding episode trace.jsonl events for request routing, objective initialization, and strategy state modification. Current V8.8.9 runs contain no strategic inference lifecycle evidence.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The strategic-inference-enabled V8.8.7 run (20261204_0917) recorded per-episode E-05 timings from the first informative observation. Objective requests started after 0.012s (Asteroid Capitalist), 10.012s (Blarglike), 0.007s (Cavebots), and 4.806s (Off Line). Validated objectives arrived after 36.200s, 94.803s, and 25.200s in Blarglike, Cavebots, and Off Line; Asteroid Capitalist had no validated objective. Actionable guidance arrived after 17.400s, 36.201s, 19.803s, and 25.201s, respectively. The run’s E-05 report confirms these timings; the trace includes matching routed requests, objective initialization, and guidance state modifications. The V8.8.9 E01/E02 traces have no strategic inference lifecycle events and cannot answer the timing question.

**Cause assessment**

In the measured strategic-enabled run, objective and guidance initialization were delayed in several episodes. Objective requests themselves were late in Blarglike and Off Line, and the V8.8.7 roadmap records that the run made 87 strategic requests across multiple request types. This supports request scheduling contention as a contributor, but does not establish a single cause for all delays; Asteroid Capitalist’s missing validated objective remains unexplained.

**Confidence**

High that the reported per-episode timings accurately answer the question for the V8.8.7 run; medium on scheduling contention as a contributing cause. Results come from one run and do not establish repeatability.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F5"], "justification": "The investigation question is answered for the strategic-enabled V8.8.7 run, but timing targets were missed in multiple episodes and the reason for one missing validated objective is unresolved. This remains an investigation against the supported V8.8.7 strategic initialization milestone; no persistent register change is proposed here.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "V8.8.7"}

**Remaining uncertainties**

One strategic-enabled run provides the available timing sample; repeatability is unknown. The Asteroid Capitalist trace has no validated-objective commit, so its completion delay cannot be measured. The V8.8.9 runs are not usable for this question because they record zero model calls and no strategic inference lifecycle events.

**Proposed change**

For the next authorized strategic-enabled evaluation, retain the existing E-05 event instrumentation and measure each episode from its first informative observation through objective request, validated objective, and actionable guidance. Use the existing targets of 2s, 15s, and 20s; record missing commits explicitly and inspect request queue order where a target is missed. Do not infer timing from the current V8.8.9 runs.

**Regression test**

Read-only review only; no gameplay or tests run. The measured-run result is: request delay 0.007–10.012s; validated objective delay 25.200–94.803s in 3/4 episodes, absent in 1/4; actionable guidance delay 17.400–36.201s in 4/4 episodes.

**Acceptance criteria**

A future strategic-enabled run should record all three delays per episode from the first informative observation, including explicit missing outcomes. To meet the registered E-05 criteria, provisional objectives precede first decisions, requests start within 2s, validated objectives arrive within 15s, and actionable guidance within 20s. Preserve per-episode evidence so each threshold can be checked directly.

### V81-03 — Previously observed score regressions remain unexplained

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, and Off Line

**Evidence**

The current aggregate is 0.07633. The report lists declines against V8.1b in all four games, but classifies that reference as historical context and incompatible. The V8.8.9-E01 reference is incomplete and also incompatible; its available comparisons show lower scores for Asteroid Capitalist and Off Line. These comparisons do not establish a matched regression or its cause.

**Source**

Current reference and regression records; prior issue register entry V81-03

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

Unknown. Supplied comparisons are not compatible baselines and provide no trace-level causal attribution.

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
