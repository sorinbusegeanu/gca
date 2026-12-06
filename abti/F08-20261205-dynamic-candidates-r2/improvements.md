# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (6), INVESTIGATION (6)

**Counts by severity**

critical (2), high (11), medium (3)

**Counts by target version**

Unresolved (3), V8.1 (3), V8.2 (2), V8.3 (2), V8.5 (1), V8.8.3 (1), V8.8.7 (1), V8.8.9 (3)

## Current-version corrections

### V889-01 — CPU action trials repeatedly end from stagnation and cancel execution

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games historically; current evidence is Cavebots

**Evidence**

The issue register records historical 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations in V8.8.8 A. In this run, 99 actions completed, 2 were cancelled, and action starvation passed. This is a previous observation, not evidence that the correction is validated across games.

**Source**

`harnesses/cpu/adaptive_explorer.py` (stagnation recovery and trial interruption); `docs/roadmap.md` V8.8.9 scope and validation status; Cavebots metrics and trace under `data/experiments/V1/F08-20261205-dynamic-candidates-r2/episodes/`; prior investigation `abti/V889E11-20261205T000517Z/improvements.md`.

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

V8.8.9 delays stagnation-based reassessment until an action has run for at least 0.8 seconds, but sustained stagnation remains an explicit trial-interruption reason in `harnesses/cpu/adaptive_explorer.py`. The supplied Cavebots metrics report 99 completed and 2 cancelled actions, but the trace evidence supplied for this run does not identify those cancellations’ causes or establish whether any trial ended from stagnation. No corresponding run evidence for the other three standard games was provided. The prior V8.8.9-E11 investigation found 76 `sustained_stagnation` trial endings, separately from 583 action cancellations; that is not validation of this run or proof of cross-game behavior.

**Cause assessment**

The correction prevents repeated short-interval stagnation assessments from immediately releasing an action, but it does not remove sustained stagnation as a trial interruption condition after the minimum evidence window. The available current-run evidence cannot establish whether that interruption caused an action cancellation.

**Confidence**

High for the implementation behavior; low for whether the correction prevents stagnation-driven cancellation across the standard game set.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "V8.8.9 directly addresses CPU trial cancellation and evidence accounting. The implementation still contains a sustained-stagnation interruption path, while current-run cause linkage and evidence from all four standard games are unavailable; the cross-game correction question therefore remains unresolved.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V8.8.9"}

**Remaining uncertainties**

The current Cavebots trace has not established causes for its two cancelled actions, and the supplied material does not provide directly relevant trace intervals/screenshots for all four standard games. Thus whether V8.8.9 prevents stagnation-driven trial cancellation across that set cannot be confirmed.

**Proposed change**

Retain reason-specific linkage between `trial_interrupted` events and action-execution terminal events, including interruption reason, action/trial identifiers, and cancellation reason. If the intended correction is that stagnation must not cancel execution, keep the action running through that interruption or hand control off without cancelling it unless ownership actually changes; otherwise document that the correction only prevents premature trial termination.

**Regression test**

For an authorized standard four-game benchmark, reconcile every trial interruption to action execution IDs and terminal outcomes. Report per game the `sustained_stagnation` trial-ending count and resulting action cancellation count, distinguishing these from handoff, replacement, and episode-end cancellations.

**Acceptance criteria**

Across all four standard games, every cancelled action has a recorded reason and linked initiating trial/controller. No action is cancelled solely because of a `sustained_stagnation` trial interruption; any such interruption either preserves execution or records a distinct justified ownership handoff. Report counts per game and in aggregate, and confirm zero missing reason/linkage records.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games historically; current evidence is Cavebots

**Evidence**

The register records this as live-validation-pending after generic post-input visual-activity confirmation was added. This run reports 0 recognized signatures, 56.8 seconds active gameplay and one successful lifecycle transition; E-01 and E-02 pass. Those observations do not establish the registered behavior across games.

**Source**

`harnesses/lifecycle.py` generic activity checks and active-state transition; Cavebots trace events at 2.0–3.0 s and decision/action events through 2.8 s in `data/experiments/V1/F08-20261205-dynamic-candidates-r2/episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl`; reference Cavebots trace in `data/experiments/F02-20261205-startup-repaired-r2/episodes/F02-20261205-startup-repaired-r2_r01_cavebots/trace.jsonl`; V8.8.9 scope and validation status in `docs/roadmap.md`.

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

In Cavebots, lifecycle was uncertain at 2.0 s, while CPU decisions continued and selected `set_keys` actions at 2.0–2.8 s. It transitioned to active at 3.0 s after fresh gameplay HUD text; the event records `positive_gameplay_evidence: false` and does not cite generic visual activity. Across the episode, CPU had 291 opportunities, selected 291 decisions, and was suppressed once by lifecycle. The supplied run therefore shows ordinary CPU decisions under uncertainty and subsequent active confirmation, but does not demonstrate that post-input visual activity caused that confirmation. The current and reference artifacts inspected contain Cavebots episodes; they do not establish behavior across the standard four-game suite. No directly relevant retained screenshot was available for the transition interval.

**Cause assessment**

The implementation requires two distinct, certain post-input feature frames whose change exceeds an input-free baseline before generic visual activity confirms active gameplay. The observed Cavebots transition instead used fresh HUD OCR, so this run provides no runtime evidence for that generic path. Cross-game confirmation coverage is also absent from the supplied artifacts.

**Confidence**

High that Cavebots CPU decisions proceeded during uncertainty and that its transition used HUD evidence; low for generic visual confirmation reliability and across-suite behavior.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap explicitly places post-input activity confirmation in V8.8.9 and says gameplay validation remains unverified. Supplied evidence is limited to Cavebots and its transition was HUD-confirmed, leaving the registered cross-game behavior unresolved.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

Generic post-input visual confirmation was not observed in the inspected transition; no four-game lifecycle trace coverage or relevant transition screenshots were available. The proposed classification does not update the persistent register.

**Proposed change**

No source correction is supported by this evidence. Retain the implemented two-frame, post-dispatch, baseline-relative visual confirmation and explicit lifecycle-state precedence. To resolve the investigation, collect per-game trace evidence showing the confirmation source, dispatch/frame timestamps, lifecycle state, and CPU selection/suppression while uncertain.

**Regression test**

Read-only inspection only; no gameplay or tests run. The available evidence is limited to Cavebots and cannot verify the generic visual activity path or standard-suite coverage.

**Acceptance criteria**

On the fixed standard four-game suite, each episode with applicable fresh post-input activity should record the two distinct eligible frames, causal dispatch timing, and `agent-visible activity confirmed after dispatched gameplay input` (or explicitly identify another confirmation source). Report active-transition latency and CPU opportunities, selected decisions, and lifecycle suppressions while uncertain per game. Acceptance requires evidence from all four games, ordinary CPU decisions continuing under uncertainty, and no generic activity confirmation overriding fresh title, overlay, loading, or terminal evidence.

### V889-05 — Tactical recommendations lack initial outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games historically; tactical VLM is disabled in this run

**Evidence**

The issue register reports no attributed outcomes in historical traces and live effectiveness pending. Tactical inference is disabled here, so T-04/T-05 are not applicable and this run provides no new outcome evidence.

**Source**

ABTI V889-05; T-04/T-05; run configuration

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The tactical recommendation outcome-learning path lacks demonstrated attributed outcomes; this run did not exercise tactical inference.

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

### V81-05 — Lifecycle confirmation and recovery behavior remain unvalidated across affected games

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games historically; current evidence is Cavebots

**Evidence**

The register keeps the issue open pending live evidence for positive active confirmation, bounded recovery and CPU fallback. Current Cavebots evidence includes one successful transition, 56.8 seconds active gameplay, and passing E-01/E-02 checks, but this custom single-game run cannot establish the all-game acceptance criteria.

**Source**

ABTI E-01/E-02 and lifecycle metrics; issue register V81-05

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1, V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Earlier runs lacked reliable active confirmation and showed recovery exhaustion; supplied current evidence covers only one game and does not establish the registered cross-game acceptance criteria.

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

### V886-01 — Objective reward influence remains unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All games historically; current evidence is Cavebots

**Evidence**

The register says live reward influence remains unverified because no objective reward events were recorded. In this run reward mode is disabled, making all V82 objective reward checks not applicable; E-04 is insufficient evidence.

**Source**

Read-only review of `data/experiments/V1/F08-20261205-dynamic-candidates-r2/config.json`, Cavebots `trace.jsonl` decision reward fields and internal reward scope; enabled-mode paths in `harnesses/hybrid.py` and `harnesses/cpu/adaptive_explorer.py`; `docs/roadmap.md` V8.2 scope and acceptance. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The Cavebots run config sets `objective_reward_mode` to `disabled`. Decisions in the trace contain empty `objective_reward_events`; recorded `internal_reward_updates` explicitly identify their scope as visual novelty and controllability, not evaluator score. Those signals cannot establish objective reward measurement or its effect on ranking. Enabled-mode code exists: `harnesses/hybrid.py` only records executions and observes indicators when mode is enabled, then applies eligible attributed rewards in `learn`/`coach` modes; `harnesses/cpu/adaptive_explorer.py` gates objective reward updates on `objective_reward_enabled` and candidate scoring reads objective statistics. This verifies a code path, not live reward influence. The V8.2 roadmap acceptance explicitly requires measurable objective-reward effects on applicable CPU estimates, with evaluator alignment offline.

**Cause assessment**

The supplied gameplay evidence exercised no objective reward mode. The issue remains unresolved because there is no matched enabled-mode run showing a valid reward measured, attributed to an executed CPU candidate, applied to its contextual estimate, and changing ranking independently of novelty and controllability.

**Confidence**

High that this run is non-applicable; low regarding actual enabled-mode end-to-end behavior, which is unconfirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "The current evidence only reconfirms the recorded non-applicability condition. Roadmap V8.2 directly covers objective-aligned reward extraction and CPU estimate influence; the requested enabled-mode runtime behavior remains unverified, so retain severity and progression block pending matched evidence.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

No valid objective rewards or enabled-mode run are present in the supplied artifact. Thus the investigation question cannot be answered as yes or no from available evidence; code inspection establishes intended gating and update paths but does not prove runtime measurement or independent ranking influence.

**Proposed change**

Run a matched Cavebots evaluation with objective reward enabled (prefer `learn` or `coach`) and capture one valid visible progress indicator through extraction, actual-dispatch attribution, learning update, and candidate score comparison. Instrument the selection trace with objective, exploration, and controllability components and a counterfactual ranking with only the objective component removed. If a valid attributed reward is not applied or cannot change an applicable candidate estimate/ranking, correct the extraction-to-learning link or scoring composition accordingly. This is a proposed diagnostic/correction, not an applied change.

**Regression test**

Use a deterministic fixture with two otherwise tied candidates and a valid positive objective reward attributed to a physically dispatched candidate; verify exactly one learning update, the objective-weighted estimate increases by the configured weight, and the rewarded candidate outranks the other when novelty and controllability inputs are held equal. In the matched enabled-mode run, require trace evidence linking indicator measurement → valid reward → actual dispatch attribution → learning update → score/rank delta; run an otherwise identical disabled-mode control showing no objective update.

**Acceptance criteria**

Mark confirmed only when a valid visible objective reward is measured and attributed to a physical CPU execution, exactly one contextual update is recorded, and the candidate estimate/ranking changes by the configured objective contribution while exploration and controllability values are held fixed or reported separately. Evaluator-only scores must remain outside gameplay selection and may be used only for offline ABTI alignment.

### V886-02 — Rejection eligibility effects remain unverified in live gameplay

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games historically; current evidence is Cavebots

**Evidence**

The register says rejection filtering was implemented and unit-tested, but live effect remains unverified because the prior cue was unattributed. This run records 0 action rejections; F9-04 has no eligible failure opportunities.

**Source**

ABTI F9-04; run per-game action_rejections; issue register V886-02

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

No eligible rejection opportunity occurred in the supplied run, so live suppression of rejected targets and subsequent selection effects cannot be confirmed.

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

### V886-03 — Visual change does not establish causal action-effect relationships

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games historically; current evidence is Cavebots

**Evidence**

The issue register says no confirmed action/entity relationships were found in the prior live trace. This run reports 0 recognized signatures and no objective reward events; it does not provide positive causal action/entity evidence.

**Source**

ABTI F9-05 and V889-03 register context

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

Visual change or temporal association alone cannot establish that an action caused an entity or objective change; confirmed action/entity relationship evidence remains absent.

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

### V887-04 — Strategic objective and actionable guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games historically; current evidence is Cavebots

**Evidence**

E-05 reports provisional guidance before the first decision, but actionable guidance arrived at 45.2 seconds, exceeding the supplied 20-second target. Objective request and validated-objective delays are unavailable; E-04 is insufficient evidence.

**Source**

ABTI E-04/E-05; issue register V887-04

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Actionable strategic guidance was initialized later than the recorded target. The evidence does not identify the responsible stage because request and validated-objective timings are unavailable.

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

### V889-03 — Objective indicators lack end-to-end measurement and reward attribution

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games historically; current evidence is Cavebots

**Evidence**

This run has no objective reward events: the objective-reward checks are not applicable because reward mode is disabled, and E-04 lacks evidence. E-05 reports actionable guidance only after 45.2 seconds; E-06 finds no attributable progress after guidance. The register says indicator-specific fresh visual anchors were implemented, with end-to-end reward attribution still unverified.

**Source**

Read-only inspection of `data/experiments/V1/F08-20261205-dynamic-candidates-r2/config.json` (objective reward mode at line 57), both Cavebots traces, and F08 screenshot `evidence/frame_00000896.jpg`; implementation in `harnesses/hybrid.py` (measurement tracing around lines 3195–3237 and gated learning around 3262–3287), `harnesses/cpu/adaptive_explorer.py` (objective reward update around lines 900–946), and `harnesses/rewards.py`; authoritative V8.2 scope and acceptance in `docs/roadmap.md` lines 269–277. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Both supplied runs have `objective_reward_mode: disabled`. The F08 Cavebots trace contains no indicator-discovery, indicator-measurement, objective-reward, or objective-learning events; its CPU reward signals therefore do not establish objective-reward learning. A screenshot near the reported guidance interval shows visible HUD values (Energy, Icon, Stone), but cannot establish that an objective indicator was discovered or measured. The implementation has an enabled path: registered indicators are measured and traced in `harnesses/hybrid.py`; only eligible rewards attributed to physical executions are passed to CPU learning in `learn`/`coach` modes; the explorer rejects disabled, duplicate, unattributed, or invalid-confidence updates. This confirms code-path presence, not live end-to-end behavior.

**Cause assessment**

The supplied evidence does not exercise the behavior asked about: reward mode is disabled in both Cavebots artifacts. Consequently, the investigation cannot confirm whether discovered indicators yield fresh valid measurements, attributed rewards, and CPU learning updates when enabled. No implementation defect in that enabled path is established by these artifacts.

**Confidence**

High that the supplied runs are non-applicable; low on whether the enabled end-to-end path works at runtime, which remains unverified.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The question remains unresolved because neither supplied run enabled objective rewards. V8.2 explicitly covers visual objective reward extraction, physical-execution attribution, and measurable effects on CPU estimates; retain the progression block pending enabled-mode evidence. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

No supplied artifact contains enabled-mode runtime evidence, so it remains unknown whether the complete pipeline works. The screenshot shows visible HUD values but does not prove their objective association, discovery, measurement freshness, attribution, or learning effect. The proposed enabled-mode evaluation is required to confirm or refute the issue.

**Proposed change**

No code correction is justified yet. To resolve the issue, run a matched Cavebots evaluation with objective reward mode set to `learn` or `coach`, and retain trace evidence linking indicator discovery to fresh valid measurements, reward attribution to a physically dispatched CPU action, exactly one learning update, and the resulting contextual estimate or candidate-ranking change. If that chain breaks, correct the specific failing link; include objective, exploration, and controllability contributions separately so the objective effect is identifiable.

**Regression test**

Use a deterministic fixture with two otherwise tied candidates and a valid positive objective reward tied to a physical dispatch. Verify one update only, the configured objective-weighted estimate change, and a corresponding rank change while exploration and controllability are held equal. In an enabled-mode Cavebots run, verify trace linkage from discovery → valid fresh measurement → attributed reward → CPU update → estimate/rank delta; use a disabled-mode control to confirm no objective update. These tests were not run during this read-only investigation.

**Acceptance criteria**

Confirm only after enabled-mode evidence shows at least one fresh valid measurement for a discovered objective indicator, a beneficial or detrimental reward attributed to a recorded physical CPU dispatch, exactly one applicable contextual CPU learning update, and a measurable estimate or ranking change attributable to the objective reward with other score components reported separately. Keep evaluator values out of gameplay selection; use them only for offline ABTI alignment.

### V81-01 — Coaching responses may omit action duration

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line historically

**Evidence**

The register records seven historical responses without trial_duration_s and notes the current contract defaults omission to the configured duration. The supplied run does not provide new duration-omission evidence.

**Source**

ABTI issue register V81-01

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical coaching responses omitted an optional duration; current contract behavior is documented, but the supplied evidence does not establish whether saved responses satisfy the recorded acceptance criteria.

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

### V81-06 — Rejection cue attribution and target-specific penalties lack live confirmation

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The register says runtime confirmation remains open until a fresh onset yields one target-specific penalty and changes the next eligible CPU choice. This run reports 0 action rejections; F9-04 has no qualifying opportunities and E-03 records one unattributed cue among one covered cue.

**Source**

ABTI E-03/F9-04; issue register V81-06

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1, V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

There is no uniquely attributable rejection onset with a qualifying failure opportunity to verify penalty application, deduplication, and subsequent selection.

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

### V883-04 — Cavebots decision-boundary timing attribution remains unresolved

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

This run reports zero missed decision boundaries and a 10.3 ms mean decision latency, but the register retains the earlier investigation into timing attribution. The current single Cavebots run has no qualifying misses to attribute.

**Source**

ABTI R-04/R-02; issue register V883-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.3, V8.8.9

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current run has no missed boundaries, so it cannot establish whether prior recognition or CPU assessment/selection timing causes recur or were resolved.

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

### V887-03 — Strategic guidance has no attributable objective progress evidence

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games historically; current evidence is Cavebots

**Evidence**

E-06 reports 73 applicable guidance events and zero followed by attributable progress within 20 seconds. Its interpretation explicitly says temporal association only and makes no causal claim. V82 reward checks are not applicable because objective reward is disabled.

**Source**

ABTI E-06 and V82 checks; issue register V887-03

**Roadmap milestone**

V8.5

**Candidate future roadmap associations**

V8.5, V8.2, V8.8.7

**Target version**

V8.5

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run provides no attributed objective progress for assessing guidance effectiveness; disabled objective reward and the non-causal temporal association limit the conclusion.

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

### V81-02 — Decision-boundary overruns and latency attribution remain open

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots; Asteroid Capitalist historically

**Evidence**

The register records earlier missed-boundary counts and requires attribution for skipped boundaries. This run records zero missed boundaries and passing R-04; it does not resolve whether earlier overruns were fixed under standard multi-game conditions.

**Source**

ABTI R-04; issue register V81-02

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.3, V8.8.9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Prior missed boundaries were observed, but this run has no qualifying misses and cannot establish the cause or cross-game resolution.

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

### V81-03 — Historical score regressions lack matched behavioral attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist and Cavebots historically; current evidence is Cavebots

**Evidence**

The register records earlier score drops from V8.0-corrected and requires matched trace intervals to explain behavior. Current Cavebots scored 0.0967 normalized, equal to its compatible V8.8.9 reference; an incompatible historical reference is lower by 0.0033. Neither comparison resolves the older regressions.

**Source**

Benchmark references and regressions; issue register V81-03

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

The available comparisons do not provide matched behavioral evidence explaining the historical score regressions; the custom one-game comparison is not sufficient to resolve them.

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

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Cavebots

**Evidence**

R-07 warns that 4 of 5 proposals lack acceptance, rejection, or expiry terminal events, although all 6 requests have responses. The run ends at 61.6 seconds against a configured 60-second duration. R-13 reports only 2 cancellations among 101 terminal executions; other lifecycle and dispatch checks pass.

**Source**

ABTI R-07/R-13; episode trace evidence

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

The supplied evidence identifies missing proposal terminal states at shutdown but does not determine whether these are expected episode-end cancellations, missing telemetry, or a runtime lifecycle defect.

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
