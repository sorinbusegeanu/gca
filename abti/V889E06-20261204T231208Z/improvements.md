# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (3), INVESTIGATION (1)

**Counts by severity**

critical (2), high (3), low (1), medium (1)

**Counts by target version**

Unresolved (1), V8.1 (1), V8.8.7 (1), V8.8.9 (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-01 — Stagnation ends every CPU action trial and repeatedly cancels execution

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

The register says the correction is implemented but live confirmation is pending. V889E06 reports 1,921 cancelled and 1,966 completed executions (49.4% cancelled), with 1.638 effective actions per second overall. The supplied findings do not attribute these cancellations to stagnation, so this run neither confirms recurrence nor closes the previously observed issue.

**Source**

V889E06 episode trace.jsonl files; harnesses/cpu/adaptive_explorer.py:_select_from_assessment and _end_active_trial; gca/gga_benchmark.py:_replace_program and proposal.release_inputs cancellation path; docs/roadmap.md V8.8.9 scope.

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

In V889E06, all 1,921 cancelled action executions have reasons recorded: 1,743 controller_handoff, 163 replaced_by_new_execution, 3 episode_end, and 12 unspecified_cancellation. None is explicitly attributed to stagnation. Separately, the traces record hundreds of CPU trial interruptions with interruption_reason=sustained_stagnation: 92 asteroid_capitalist, 0 blarglike, 111 cavebots, and 295 off_line. For example, off_line trial c15a1c61… ends at about 1.20s with sustained_stagnation and a replacement candidate. The artifact’s action cancellation reason does not establish whether these trial interruptions caused particular cancellations.

**Cause assessment**

The live trace does not confirm that stagnation directly caused the cancelled executions. It does confirm the trial-level behavior remains: the CPU explorer still ends trials on sustained stagnation after an evidence window. Most cancellations are instead labeled controller handoff or replacement. In gga_benchmark.py, those reasons are passed to task cancellation when a proposal requests input release or a new program replaces a running one. The 12 unspecified cancellations lack enough trace detail to attribute them.

**Confidence**

High that stagnation-driven trial termination recurs; high that recorded execution cancellations are predominantly handoff/replacement; insufficient evidence to causally link individual cancellations to stagnation trial endings.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "V8.8.9 explicitly includes CPU execution continuity and cancellation-reason evidence. The trace confirms trial-level stagnation termination persists despite the stated correction, while event linkage is insufficient to confirm whether it caused the current cancellations. Keep the issue open pending a corrected arbitration path and cause-correlated validation.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

The 12 unspecified cancellations cannot be classified from the available reason field. Trace linkage does not show whether a cancellation occurred because a stagnation-ended trial requested release or because a separate controller handoff/replacement occurred nearby. This prevents a complete causal answer about all cancellations.

**Proposed change**

The V8.8.9 implementation says to defer stagnation-driven trial termination to unified action arbitration, but _select_from_assessment still sets interruption_reason to sustained_stagnation when recovering is true and ends the active trial. Correct that arbitration so a single stagnation assessment cannot terminate a CPU trial or release its inputs before the planned evidence window; retain interruption for corroborated sustained stagnation only through the unified arbiter. Separately ensure ordinary decision refreshes do not request release or replace an equivalent running CPU action. Preserve explicit cancellation reasons and correlate trial and execution IDs in traces.

**Regression test**

Read-only investigation only; no tests or gameplay were run, as requested. For future validation, use deterministic tests for one-frame and sustained stagnation, active execution replacement, and lifecycle/episode termination; then verify with a benchmark trace that reports cancellation reasons and trial/execution correlation.

**Acceptance criteria**

Across a standard four-game run, no CPU trial ends or its input is released solely on a single stagnation assessment; every stagnation interruption has an explicit corroboration/arbiter reason. Every cancelled action has a non-empty cause and linked trial/execution identifiers. Report cancellation counts by cause and verify zero stagnation-attributed execution cancellations; lifecycle or episode-end cancellations remain separately attributable.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, and Off Line

**Evidence**

In this run, lifecycle state was uncertain for 100% of Asteroid Capitalist and Cavebots, and 99.53% of Blarglike. Off Line was recovery-exhausted for 98.6% of the episode after three start attempts. No active gameplay time was recorded in any game. The run reports 327–670 effective actions per game, so uncertainty persisted while actions were being completed.

**Source**

E06 episode traces: lifecycle evidence at startup and Off Line transition to recovery_exhausted; `harnesses/lifecycle.py` (`_capture_metadata`, dispatch confirmation, retry limit); `docs/roadmap.md` V8.8.9 scope; retained Cavebots frame_00000003.jpg.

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

In all four E06 episodes, lifecycle evidence records `capture=None` even while decisions carry `source_frame_id`; the manager therefore lacks capture-time provenance. The Cavebots retained screenshot shows a clear PLAY menu, while its lifecycle remained uncertain. In Off Line, lifecycle evidence repeatedly identifies an unchanged startup frame; three Space start attempts were confirmed as physically dispatched, then the manager entered `recovery_exhausted` at 4.401 s and stayed there. The run’s counters report 0 active seconds. No gameplay was run.

**Cause assessment**

The confirmed common cause is missing capture timestamps at the lifecycle manager boundary. `VisualLifecycleManager` relies on capture provenance to verify that active evidence is fresh and follows a dispatch; its logic also intentionally retains title state while a transition is unconfirmed. This left clear lifecycle evidence unresolved and made the state machine unable to confirm active play. Off Line exhausted because three dispatched start attempts did not yield a verified transition. The trace does not establish why the attempts failed to start that game; an ineffective Space key or a need to click PLAY is plausible but unconfirmed.

**Confidence**

High that missing capture provenance explains the persistent uncertainty; medium that unchanged startup evidence plus the three-attempt limit explains Off Line exhaustion; low on why Space failed to start it.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "V8.8.9 explicitly covers lifecycle confirmation from fresh post-input visual change and identifies F2/F7. E06 shows the intended behavior remains unverified or ineffective; the capture-provenance defect is directly relevant. Off Line’s failed start mechanism still needs confirmation.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The authoritative trace does not explain why the three confirmed Off Line Space dispatches failed; the initial Off Line screenshot and exact public start instructions were not available in the issue’s selected evidence. This investigation is therefore incomplete. This is a proposed classification only; no persistent register was changed.

**Proposed change**

Preserve and pass each observation’s immutable visual-frame capture timestamp and uncertainty flag into lifecycle evaluation; emit those values in lifecycle evidence. Keep active confirmation bound to a fresh post-dispatch frame. For Off Line, inspect the retained startup image and permitted control instructions in a future read-only evidence pass to identify the correct start action before changing recovery behavior.

**Regression test**

In a future authorized benchmark, verify lifecycle evidence has a non-null source capture timestamp for every visual observation; each active transition must reference a fresh frame captured after an actual dispatch. Report per-game active time and time to first active state. For Off Line, record each start action, physical dispatch, subsequent frame identity and visible transition outcome; require recovery to avoid exhaustion when the supported start action succeeds.

**Acceptance criteria**

Across the four standard games, lifecycle evidence has capture provenance on at least 99% of decisions with visual frames; active state is never inferred from a pre-dispatch frame; each episode records either confirmed active play or an explicit, evidence-backed unresolved reason. On Off Line, demonstrate a successful active transition from the supported start action or preserve the exact visible reason all three attempts fail. Reconcile active seconds and recovery-attempt counters against trace events.

### V81-05 — Missing positive lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games; especially Off Line

**Evidence**

The register records this issue as unresolved pending live confirmation of active evidence, bounded recovery, and CPU fallback under uncertainty. V889E06 again reports near-total lifecycle uncertainty in three games and 98.6% recovery exhaustion in Off Line. This overlaps the more recent V889-02 finding and should be consolidated under that cause while retaining V81-05 as the prior issue ID.

**Source**

E06 traces for all four episodes, particularly early lifecycle evidence and Off Line's transition at 4.401 s; retained Cavebots screenshot frame_00000003.jpg; harnesses/lifecycle.py:_capture_metadata, active-evidence freshness checks, and MAX_ATTEMPTS; docs/roadmap.md V8.8.9 scope.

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

E06 is a completed 300-second-per-game live benchmark, but it does not confirm active play on any of the four games: active_gameplay_s is 0 throughout. Lifecycle evidence reports capture=None despite decisions carrying source_frame_id. The retained Cavebots screenshot visibly shows a PLAY menu while lifecycle stays uncertain. In Off Line, three start attempts were physically dispatched; the manager entered recovery_exhausted at 4.401 s and remained there. The trace does not establish why those attempts failed. No gameplay was run during this investigation.

**Cause assessment**

The lifecycle manager receives observations without usable capture-time provenance, so it cannot establish that active evidence is fresh or follows a lifecycle dispatch. This explains persistent uncertainty and prevents verified active transitions. Off Line’s bounded retry logic then exhausts after three unverified start attempts. The specific reason the start attempts did not change the screen remains unknown.

**Confidence**

High that missing capture provenance explains lifecycle uncertainty across the run; medium that the retry limit explains Off Line exhaustion; low on why Off Line did not start.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns V8.8.9 lifecycle confirmation from fresh post-input visual change to F2/F7. E06 demonstrates that active confirmation and bounded recovery remain ineffective or unverified. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace confirms three dispatched Off Line start attempts but does not explain why they failed. The initial Off Line screenshot and exact public start instructions were not verified in this investigation, so the specific recovery-action correction cannot be confirmed. The benchmark verifies the current failure state, not that the proposed code correction works.

**Proposed change**

Preserve each observation’s immutable frame capture timestamp and uncertainty flag through the observation-to-lifecycle boundary, and include both in lifecycle evidence. Continue requiring active evidence to come from a fresh post-dispatch frame. For Off Line, identify the supported start control from the retained startup image and public instructions before changing its recovery action.

**Regression test**

On an authorized future benchmark, verify non-null capture provenance for at least 99% of visual decisions; ensure every confirmed active transition refers to a frame captured after a physical dispatch. Record per-game active time and time to first active state. For Off Line, correlate every start action with its physical dispatch and subsequent frame, and establish whether the supported action produces a visible transition.

**Acceptance criteria**

Across all four standard games, lifecycle evidence includes capture provenance for at least 99% of visual decisions; no active state is inferred from a pre-dispatch frame; and each episode either confirms active play or records an explicit evidence-backed unresolved reason. Off Line must show a successful active transition from its supported start action or preserve evidence identifying why all three attempts failed. Reconcile active seconds and recovery attempts against trace events.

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

The register records indicator-specific fresh visual anchors as implemented but end-to-end reward attribution as live-unverified. In V889E06, objective reward mode is disabled, making V82 checks not applicable; E-04 has insufficient evidence and no objective initialization measurements. This run cannot validate the correction or demonstrate objective reward learning.

**Source**

ABTI issue register; V889E06 configuration and checks E-04, V82-01–V82-10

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

The run disabled the objective reward pipeline, so it supplied no live evidence about indicator measurement or reward attribution.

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

low

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

The register records this issue as awaiting live effectiveness evidence. Tactical inference was explicitly disabled in V889E06, so its tactical checks were not applicable and this run provides no validation of recommendation outcomes.

**Source**

ABTI issue register; V889E06 configuration and checks T-04/T-05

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

No tactical recommendations were produced because the tactical model was disabled.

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

medium

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

The register says full-trace accounting sources were corrected and unit-tested, with live confirmation pending. V889E06 reports 14 unmatched requests/proposals and missing terminal states, all at or after episode duration; eight response parsing failures were also all post-duration. Because the evidence is post-episode, it does not show an in-game impact, but lifecycle reconciliation remains incomplete at episode boundaries.

**Source**

ABTI issue register; V889E06 checks R-06 and R-07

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

Episode termination leaves some requests or proposals without recorded terminal states, while post-duration responses can fail parsing.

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

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

The register reports this issue unresolved. In V889E06, actionable guidance arrived after 24.8 seconds in Asteroid Capitalist, 32.6 seconds in Blarglike, 25.0 seconds in Cavebots, and 18.4 seconds in Off Line. The stated guidance target is 20 seconds. Objective request and validated-objective delays were unavailable.

**Source**

Read-only review of the four V889E06 trace startup intervals, especially `model.request.created`, `model.request`, `model.response`, `strategy.lifecycle`, and `strategy.state_modified`; scheduler branch in `harnesses/hybrid.py` around lines 2329–2339; E-05 thresholds and V8.8.7 acceptance in `docs/roadmap.md` and `docs/experiments/V8.8.7.md`. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In V889E06, a provisional objective was recorded at 0.2s in all four episodes, but no objective-understanding request or validated-objective event was found in the reviewed startup intervals. First actionable guidance was recorded at 24.8s (Asteroid Capitalist), 32.6s (Blarglike), 25.0s (Cavebots), and 18.4s (Off Line), against a 20s target. In each case the first gameplay-coaching request was routed only after earlier focused diagnostic requests: at 20.4s, 20.4s, 20.2s, and 14.4s respectively. The coaching requests then took 4.4–12.8s from routing to model response; validated strategy state followed 0.1–0.2s after response. Blarglike had the longest additional delay: its coaching request was created at 20.4s and the model request/response was not recorded until 33.2s. The trace therefore identifies both delayed coaching admission and substantial request-to-response time, but does not expose enough scheduler/provider sub-stage timestamps to separate queue wait from backend preparation and inference.

**Cause assessment**

The initialization path fails to prioritize the requested objective/guidance work. The scheduler deliberately reserves gameplay coaching until after up to two focused investigations (`_strategic_requests_since_coaching >= 2`), while this run records only provisional objectives and no objective-understanding request. Once coaching is routed, response latency adds several more seconds, especially in Blarglike. Thus the late guidance is not caused by response validation: validation/state application is sub-second after response. The exact share attributable to local queueing versus backend inference remains unresolved because request submission/provider stage timestamps are absent or not matched in the inspected trace.

**Confidence**

High that diagnostic-first scheduling and long strategic request turnaround are material contributors; medium on the complete causal split because per-stage queue and backend timings are missing.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F5"], "justification": "The authoritative roadmap explicitly assigns provisional objective initialization, early validated objective understanding, fair strategic scheduling, and E-05 timing thresholds to V8.8.7. Current evidence confirms the timing failure and reveals diagnostic-first scheduling as a contributor. This is a proposed classification only; the persistent register was not changed.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

Incomplete: the traces do not provide matched queue, backend submission/start, and provider execution timestamps for all initial requests, and the objective-request/validated-objective stages are absent in this run. Therefore the full per-stage delay breakdown and whether the 2s/15s objective targets can be met are not confirmed.

**Proposed change**

Proposed: route primary objective understanding immediately after the first informative observation, ahead of non-urgent diagnostics, and request a minimal actionable coaching response concurrently or as the next eligible strategic request. Keep urgent lifecycle recovery first. Instrument routed, queued, submitted, provider-start, provider-complete, parsed, validated, and guidance-available timestamps under one request ID so queue and model latency can be separated. Consider a bounded startup deadline that allows CPU gameplay to continue while the strategic response is pending.

**Regression test**

On a subsequent authorized four-game run, record per-episode first-informative-observation, objective-request, provider submission/start/completion, objective-validation, and actionable-guidance timestamps. Verify objective request ≤2s, validated objective ≤15s, and guidance ≤20s in each episode; report queue and provider latency separately. This investigation did not run tests or gameplay.

**Acceptance criteria**

All four episodes show a provisional objective before the first decision; objective reasoning starts within 2s, a validated objective is available within 15s, and actionable guidance is available within 20s of the first informative observation. Trace stage timestamps must account for the full elapsed time per request, with no unmeasured interval, and urgent lifecycle recovery remains eligible ahead of routine startup work.
