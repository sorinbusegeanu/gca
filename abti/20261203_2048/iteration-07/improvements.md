# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (3), INVESTIGATION (4)

**Counts by severity**

high (6), medium (2)

**Counts by target version**

Unresolved (3), V8.1 (1), V8.2 (1), V8.3 (2), V8.8.3 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line; prior evidence also includes Asteroid Capitalist

**Evidence**

Current run has no confirmed active gameplay for Blarglike, Cavebots, or Off Line; lifecycle uncertainty occupies 99.5% of Blarglike and 100% of Cavebots, while Off Line is recovery-exhausted for 98.6%. Three Off Line start attempts produced one recovery failure and exhaustion. A retained final Off Line frame shows an active playfield and score 39, but does not identify when the transition occurred. Supplied notes describe scheduler and capture-time provenance fixes as code-level evidence only.

**Source**

Read-only inspection of V8.8.5 episode traces for Blarglike, Cavebots, and Off Line; the three referenced retained screenshots; lifecycle code in harnesses/lifecycle.py, especially VisualLifecycleManager._capture_metadata, observe, dispatch confirmation, retry limits, and ownership watchdog; and V8.1/V8.6 roadmap entries. No gameplay or file changes.

**Roadmap milestone**

V8.1 — Visual lifecycle and rejection feedback

**Candidate future roadmap associations**

V8.6 — Real-time event-driven visual processing

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.5 trace, the first Blarglike and Cavebots lifecycle decisions record evidence with `capture=None`; the corresponding `observation.available` records contain fresh frame IDs and certain capture timestamps. The retained Blarglike frame shows a loading screen; the Cavebots frame shows its title menu. Their metrics show no confirmed active gameplay. Off Line’s retained frame shows its start screen, and its trace records a Space start action followed by lifecycle uncertainty and later three start attempts, one recovery failure, and exhaustion. The retained frame does not establish when the later active-looking playfield and score 39 appeared. Across all three games CPU decisions and actions continued under uncertainty/exhaustion; lifecycle ownership was brief. Thus recovery was bounded and ordinary decisions were allowed, but fresh timestamped lifecycle confirmation was not demonstrated.

**Cause assessment**

The live observation passed to lifecycle evaluation appears to lack capture provenance even though the benchmark capture stream records it. Lifecycle evidence consequently cannot establish freshness or reliably confirm dispatch-to-transition ordering. In addition, the available retained screenshots do not prove subsequent active transitions. The source code contains timestamp freshness checks and bounded retry/ownership logic, but the run does not establish those checks received usable timestamps or that their behavior works end to end.

**Confidence**

High that active-play confirmation is unproven in this run and lifecycle evaluation records missing capture timestamps; medium on the precise cause of provenance loss because the trace does not identify where between capture production and lifecycle evaluation the timestamp is dropped.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.1 explicitly covers visual lifecycle evidence, verified lifecycle actions, uncertainty fallback, and V81-05 as a progression blocker. The supplied V8.6 association is not supported by this issue’s acceptance criteria; V8.6 capture processing does not supersede the V8.1 lifecycle gate.", "roadmap_milestone": "V8.1 — Visual lifecycle and rejection feedback", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The final Off Line frame’s transition time is unavailable, so active gameplay cannot be confirmed from it. The trace shows capture timestamps at observation availability but null capture provenance in lifecycle evidence; the exact handoff point where provenance is lost remains unresolved. This is a proposal only and does not alter the persistent register.

**Proposed change**

Trace the observation-construction path and preserve the authoritative frame capture timestamp, uncertainty flag, frame ID, and episode ID on the exact observation object passed to VisualLifecycleManager.observe. Emit those values in lifecycle.evidence so capture metadata can be reconciled with observation.available. Keep active confirmation dependent on fresh certain visual evidence at or after dispatch; retain bounded retries and return to ordinary CPU decisions when evidence remains uncertain or recovery exhausts. Then verify on a successful benchmark; the current artifacts cannot confirm a transition.

**Regression test**

Acceptance requires a successful benchmark trace showing lifecycle-evaluated evidence has a non-null capture timestamp, correct frame and episode identity, and certain timestamp provenance; active state is recorded only from agent-visible evidence captured at or after the relevant dispatch; visible recovery instructions lead to bounded recovery; and uncertainty or exhausted recovery permits ordinary CPU decisions without prolonged lifecycle ownership. Confirm all criteria for the affected games; code-level tests alone do not close the issue.

**Acceptance criteria**

Keep V81-05 open. In a successful benchmark, demonstrate fresh timestamped active confirmation, bounded recovery, and ordinary CPU decisions under uncertainty. The current run cannot establish the active transition or prove that dispatch verification used fresh evidence.

### V883-01 — Objective and indicator discovery, extraction, and learning remain unvalidated

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

Current run registered zero valid objective-linked indicator discoveries; all V82-02 through V82-10 checks have insufficient evidence, including zero measurements, reward events, learning updates, and alignment pairs. Supplied follow-up identifies a production adapter omission: normalized responses dropped progress_indicators. The field is now preserved with regression coverage, but the run cannot establish registration, extraction, attribution, or learning through the corrected path.

**Source**

Read-only inspection of the supplied run’s issue evidence, V8.8.5 episode traces, the referenced Asteroid Capitalist screenshot, the current `harnesses/hybrid.py` indicator response/validation paths, and V8.2 scope in `docs/roadmap.md`. No files were modified and no gameplay was run.

**Roadmap milestone**

V8.2 — Objective-aligned reward extraction

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The supplied V8.8.5 run contains 21 `capability.validation_failed` records for `objective_indicator` across the four episodes. Each inspected record says only “indicator discovery returned no valid visible indicators.” The run has no `capability.indicator_discovery`, reward measurement/event, or objective reward learning-update records. Its ABTI checks V82-01 through V82-10 consequently show no accepted discoveries, reward events, dispatch attributions, learning updates, or alignment pairs. The inspected Asteroid Capitalist screenshot is still a Loading screen, so it does not establish that a suitable visible indicator was available there.

**Cause assessment**

The benchmark does not demonstrate the requested end-to-end path. Discovery was attempted, but no indicator reached registration; without one, extraction, physical-dispatch attribution, and learning influence were not exercised. The trace does not preserve the raw proposals or specific per-indicator validation errors, so it cannot establish whether this run’s failures arose from empty model responses, invalid proposals, or whether the supplied adapter correction was active in the run.

**Confidence**

High that this benchmark failed to demonstrate registration or downstream reward learning. Low on the specific underlying failure mechanism and on whether the corrected adapter was exercised.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The benchmark shows no accepted indicators or downstream learning evidence for the authoritative V8.2 objective reward extraction path. This is a proposed issue classification only; it does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

Raw model responses and per-item proposal/validation details were unavailable in the inspected trace, preventing confirmation that the corrected adapter was used and preventing identification of the failure branch. The sampled screenshot is a loading screen; availability of suitable visible indicators in other intervals or games is not established by this sample.

**Proposed change**

Keep the `progress_indicators` field through every response-normalization and routing stage, then trace each discovery request’s proposed count, rejected items and reasons, accepted IDs, and objective/source-observation provenance. Correct the specific failing stage once raw evidence identifies it. Preserve strict objective and provenance validation; do not infer successful registration from request completion.

**Regression test**

No tests or gameplay were run. Existing run evidence shows 21 generic indicator validation failures and no downstream reward or learning records. Current source inspection shows an indicator response conversion path, but that does not prove the benchmark used the corrected adapter.

**Acceptance criteria**

In a subsequent benchmark using the corrected adapter, record accepted, objective-linked, screenshot-provenanced indicators in games where visible measurable indicators are available; record explicit empty or per-item rejection outcomes for every discovery request. Demonstrate the chain from indicator measurement to reward event to eligible physical dispatch and, where learning is enabled, a unique applied learning update. Verify evaluator-only score data is absent from gameplay reward inputs. Until that evidence exists, benchmark acceptance remains pending.

### V883-02 — Lifecycle OCR and active-state transition verification remain open

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The current run still has no confirmed active lifecycle state for Off Line and records recovery exhaustion for 98.6% of its duration. Supplied notes report fixes for fresh numeric HUD OCR, episode-scoped source evidence, exhausted-state inspection scheduling, and lifecycle capture-time provenance; the retained active frame does not establish transition timing or validate these fixes live.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_off_line/trace.jsonl`, retained `evidence/frame_00000005.jpg`, `harnesses/lifecycle.py` (capture metadata, OCR consumption, and transition confirmation), and `docs/roadmap.md`. No gameplay was run.

**Roadmap milestone**

V8.8.3 — Gameplay capability corrections and ABTI reliability

**Candidate future roadmap associations**

V8.6 — Real-time event-driven visual processing

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, observations report capture completion times and frame IDs, but lifecycle decisions repeatedly record `capture=None`. The initial decision labels the screen `title` at 0.20s and dispatches Space; later decisions remain `title`, then enter `recovery_exhausted` at 4.40s. The retained frame shows the title screen, but there is no retained post-dispatch frame establishing when play began. Evaluator score changes are not agent-visible lifecycle evidence.

**Cause assessment**

The lifecycle path does not receive usable capture-time provenance for these observations, so its OCR freshness and post-dispatch checks cannot establish causal evidence. The implementation contains episode, scene, age, and dispatch-time validation, but this run does not demonstrate those checks working on populated timestamps. Episode-scoped OCR use and active confirmation after recovery therefore remain unconfirmed.

**Confidence**

High that lifecycle decisions lacked capture timestamps in this run; low on whether OCR itself was episode-scoped or whether active confirmation works when provenance is present.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The trace confirms a lifecycle provenance failure in the investigated run, but does not establish the stated candidate V8.6 association or a supported corrective milestone in the authoritative roadmap. The issue-register classification is only a proposal; no persistent register was changed.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The retained frame is only the title frame. No suitable post-dispatch frame or trace evidence confirms active-play transition timing, and the run does not establish whether fresh numeric HUD OCR or episode-scoped OCR was actually consumed. Live confirmation is unavailable, so this investigation is incomplete.

**Proposed change**

Trace the observation-construction path and preserve the authoritative frame capture timestamp, frame ID, episode ID, and uncertainty flag into the `Observation`/`visual_frame` fields consumed by `LifecycleManager`; do not infer freshness from observation time when capture provenance is missing. Ensure OCR results retain that same source identity and are rejected across episodes or when captured before the latest lifecycle dispatch. Then perform a live recovery check with retained pre/post-dispatch evidence.

**Regression test**

For a future live recovery episode, verify every lifecycle decision cites a non-null capture timestamp and current episode/frame. Confirm active only from certain post-dispatch OCR or visual evidence, with its capture time at or after the physical dispatch. Record the dispatch-to-confirmation latency and retain the corresponding frames; verify stale and cross-episode evidence cannot confirm the transition.

**Acceptance criteria**

Across at least one live Off Line recovery, lifecycle evidence has valid capture provenance and matches the current episode; active play is confirmed from a retained, certain post-dispatch frame; measured recovery latency is finite; and stale or cross-episode evidence does not produce active state. Until that evidence exists, keep the issue open.

### V883-05 — Persistent rejection cue deduplication lacks live confirmation

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

All three current rejection cues were unattributed, so this run does not verify the expected target penalty or deduplication behavior. Supplied notes say V883-05 deduplicates one cue/physical-dispatch pair; V81-06 remains open pending a fresh attributed onset and changed next CPU choice. Treat this as part of V81-06's unresolved attribution-and-effect issue.

**Source**

Current run E-03; issue-register entry V883-05 and supplied follow-up notes.

**Roadmap milestone**

V8.3 — Contextual learning and active mechanics discovery

**Candidate future roadmap associations**



**Target version**

V8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Runtime attribution was insufficient to verify cue-to-dispatch pairing or whether persistent cues are credited only once.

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

### V81-06 — Rejection cues lack confirmed attribution and learning effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Current run recorded three rejection cues, all unattributed (unattributed fraction 1.0). No action rejections were counted in the per-game summary. Earlier evidence found learned invalid-dig signatures but no penalties; the supplied register requires a fresh onset with uniquely supported dispatch, target-specific penalty, no duplicate penalty for persistent cues, and a changed next eligible CPU choice.

**Source**

data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl sequences 13340–13341 and 17727–17728; retained screenshot evidence/frame_00003240.jpg; harnesses/hybrid.py lines 3271–3330; harnesses/lifecycle.py RejectionFeedback.observe/penalties; harnesses/cpu/adaptive_explorer.py penalty counterfactual selection path; docs/roadmap.md V8.3 and ABTI classification guidance.

**Roadmap milestone**

V8.3 — Contextual learning and active mechanics discovery

**Candidate future roadmap associations**



**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

At Cavebots observation 1383 (trace sequences 17727–17728; gameplay time 289.001 s), the retained screenshot shows “Error: can't dig here” and “Unreachable block.” The cue’s capture timestamp is marked uncertain, and attribution records 18 eligible physical dispatch IDs. At observation 1082 (sequences 13340–13341; 216.601 s), the cue describes a defeat screen without identifying an action, with 50 dispatch candidates. The run records zero rejection penalties and zero action rejections in its metrics. No target-specific penalty or resulting CPU selection change is evidenced.

**Cause assessment**

Attribution correctly fails closed: hybrid.py accepts a causal boundary only when a cue has a capture timestamp that is not uncertain, and only attributes when the union of eligible dispatches across matching hints contains exactly one dispatch. The defeat cue is not action-specific and has many eligible dispatches; the actionable dig cue has uncertain timing and multiple eligible dispatches. Thus neither safely reaches RejectionFeedback.observe, so no penalty is applied. The current run cannot establish whether a uniquely attributable fresh cue would affect a later CPU selection.

**Confidence**

High that this run does not demonstrate the requested chain; medium-high that the two inspected onsets were unattributable for the stated reasons. Runtime behavior after a uniquely attributable onset remains unverified.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The evidence confirms rejection recognition and explicit safe non-attribution, but not the required causal dispatch-to-penalty-to-selection chain. The authoritative roadmap associates contextual action learning and mechanics experiments with V8.3, so the supplied association is supported; progression remains blocked pending runtime acceptance.", "roadmap_milestone": "V8.3 — Contextual learning and active mechanics discovery", "severity": "high", "target_version": "V8.3"}

**Remaining uncertainties**

The supplied metrics report three cues, while the directly inspected trace output yielded two cue-onset/unattributed pairs; the remaining cue was not located in the inspected intervals. No uniquely attributable fresh onset, penalty application, or changed next eligible selection is confirmed. The persistent register is unchanged; this is an investigation proposal only.

**Proposed change**

Keep uncertain or multi-dispatch cues unattributed. For a runtime confirmation, use a fresh, action-specific rejection onset with a reliable capture boundary and exactly one eligible dispatch after unioning all applicable hints. Then verify the penalty is applied only to that action identity and target region, persistent cue frames do not add another penalty, and the next CPU selection reflects the penalty. The code already contains these fail-closed and target-matching mechanisms; this evidence points to missing qualifying runtime evidence, not a demonstrated code defect in those mechanisms.

**Regression test**

No tests or gameplay were run, per instruction. Read-only trace inspection found no `learning.rejection_penalty_applied` event or attributed rejection event for the inspected onsets. The saved screenshot confirms the specific dig rejection cue, while the trace marks its causal timestamp uncertain.

**Acceptance criteria**

On a fresh runtime onset, trace exactly one physical dispatch as the causal action with a reliable cue boundary; record one target-specific penalty of 0.8; show no penalty on an unrelated candidate; show no additional penalty while that cue persists; and record the next eligible CPU selection with a changed candidate relative to its no-penalty counterfactual. If no qualifying onset occurs, retain the issue as unconfirmed rather than treating recognition or offline replay as runtime acceptance.

### V81-02 — Missed decision boundaries: recognition and CPU selection costs

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The run missed 79 decision boundaries: 46 overlapped visual recognition, 31 CPU assessment/selection, and 2 both. Prior V8.8.3 evidence recorded 73 Cavebots misses without phase spans. Recognition optimizations were applied, but this run does not establish their effect or explain the CPU-selection misses.

**Source**

Current run R-04; issue-register entry V81-02 includes V81-04; prior evidence and follow-up in the supplied V8.8.5 run notes.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.6 — Real-time event-driven visual processing

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Partially attributed to visual recognition and CPU assessment/selection; the specific contributors and optimization effect remain unverified.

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

### V883-04 — Cavebots missed-boundary causes and optimization effect remain unresolved

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

Current R-04 attributes the 79 missed boundaries to recognition (46), CPU assessment/selection (31), and two overlaps. Supplied notes identify an avoidable recognition path for signatures without actionable hints and repeated template reconstruction; code was optimized, but this run does not establish runtime reduction or explain CPU-phase misses. This is the same boundary-overrun cause family as V81-02 and is consolidated there.

**Source**

Current run R-04; issue-register entry V883-04 and supplied follow-up notes.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.6 — Real-time event-driven visual processing

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recognition and CPU selection/assessment both contribute; the remaining component causes and measured effect of the optimization are unknown.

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

### V81-03 — Score regressions against compatible and historical references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots; Asteroid Capitalist; Off Line

**Evidence**

Against compatible V8.8.4, Cavebots fell by 0.0716667 normalized points and the aggregate fell by 0.0071464; Asteroid Capitalist and Off Line improved. Against historical V8.1b, Cavebots, Asteroid Capitalist, and Off Line are lower. The supplied evidence says this single-run comparison does not establish significance or cause.

**Source**

Current run reference comparisons and regression list; issue-register entry V81-03.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.5 — Adaptive strategy and controller selection

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; trace-level behavioral analysis and matched validation are required before attributing the changes.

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
