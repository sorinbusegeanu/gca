# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (3), INVESTIGATION (2)

**Counts by severity**

high (5), medium (2)

**Counts by target version**

Unresolved (7)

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

Blarglike, Cavebots, Off Line; previously all four games

**Evidence**

The run has no active lifecycle confirmation for Blarglike, Cavebots, or Off Line. Lifecycle uncertainty covered 99.5% of Blarglike and 100% of Cavebots; Off Line was recovery-exhausted for 98.6% of its episode despite three start attempts. The final Off Line frame showed active play and score 39, but does not establish when the transition occurred or whether the supplied scheduler and capture-time fixes work live. The issue register marks this unresolved and progression-blocking.

**Source**

V8.8.5 artifact `data/experiments/V8.8.5/20261203_2048`, affected episode traces and retained Off Line startup screenshot; `harnesses/lifecycle.py` (`_capture_metadata`, `observe`, `_confirm_pending_dispatch`); `gca/gga_benchmark.py` observation construction; `docs/roadmap.md` V8.8.5 scope. Read-only inspection only; no gameplay run or file changes.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.8.5

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The run confirms no active lifecycle state in any of the three affected episodes: active_gameplay_s is 0 for Blarglike, Cavebots and Off Line. Lifecycle evidence for Blarglike and Off Line records `capture=None`; Cavebots does too, even though the corresponding `observation.available` records include capture start/completion times and timestamp uncertainty. Cavebots continued to produce ordinary CPU decisions while uncertain. Off Line dispatched three lifecycle start attempts, recorded no successful transition, and spent 98.6% of sampled time recovery-exhausted. Its retained initial screenshot visibly shows the title screen (“press space to start”), which confirms the first start attempt had not yet transitioned at that observation. These records do not establish whether later positive observations were captured after dispatch or whether the final active-looking frame represents play.

**Cause assessment**

Unresolved. The saved trace exposes a mismatch between observation-level capture metadata and lifecycle evidence (`capture=None`), which is consistent with lifecycle verification lacking usable capture provenance. The inspected `_capture_metadata` implementation reads capture time from `observation.visual_frame` or `observation.captured_at_monotonic_s`, and the benchmark constructs observations with both fields. The available evidence does not show why the lifecycle call received no value, so this path cannot be confirmed as the cause. Ordinary CPU decisions do occur under uncertainty in Cavebots; bounded recovery is attempted in Off Line but fails to establish a transition.

**Confidence**

High that live confirmation failed in this run and that Cavebots allowed ordinary uncertain-state decisions; medium that Off Line recovery was bounded but unsuccessful; low on the underlying cause because trace and implementation evidence do not explain the `capture=None` discrepancy.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The run confirms the lifecycle confirmation and recovery acceptance conditions remain unmet, but does not isolate the runtime cause or show that the supplied capture-time and scheduler corrections work live. Keep the issue open and progression-blocking pending direct trace confirmation.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace does not preserve the lifecycle-call observation object's capture fields, so the cause of `capture=None` cannot be confirmed. No later source-linked active observation was established for the three games; the final Off Line frame and evaluator score are insufficient to prove when or whether the transition occurred. The authoritative roadmap associates V8.8.5 with lifecycle correctness but does not specify a target version for resolving this finding.

**Proposed change**

Trace the observation object and `visual_frame` provenance at the lifecycle call boundary, then correct the field propagation or metadata lookup so lifecycle decisions receive the authoritative capture timestamp and uncertainty for the same source frame. Preserve ordinary CPU decisions while state remains uncertain. Keep lifecycle recovery bounded, but ensure exhaustion cannot mask later fresh evidence of active play; investigate and fix the current source of Off Line's unrecognized/recovery-exhausted state before treating the visible final frame as proof of confirmation.

**Regression test**

No tests were run, per the read-only investigation scope. To resolve the gap, add a deterministic regression using a captured frame with known timestamp and uncertainty, verifying that the lifecycle evidence retains that timestamp and confirms active state only for a certain post-dispatch frame. Then validate with an authorized benchmark trace that records source observation/frame, capture time, physical dispatch time, resulting lifecycle state, ordinary CPU decisions during uncertainty and bounded recovery outcomes.

**Acceptance criteria**

In a successful affected-game benchmark, fresh agent-visible post-dispatch evidence must produce an active lifecycle transition with source observation/frame and certain capture timestamp at or after dispatch. While evidence is uncertain, ordinary CPU decisions must continue. When recovery instructions apply, recovery must remain within configured bounds and either transition successfully or report exhaustion without suppressing later fresh active evidence. Report per-game counts/timing for these outcomes; do not infer confirmation from evaluator score or a final screenshot alone.

### V81-06 — Rejection cues lack attributable penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Three cue-onset outcomes were all unattributed (E-03); no rejection penalty opportunities qualified for F9-04. The evidence therefore does not show that a fresh cue produces a target-specific penalty or changes a subsequent CPU selection. The register records this as unresolved; earlier offline attribution corrections do not establish live effectiveness.

**Source**

Read-only inspection of data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl around observations 1082 and 1383; retained screenshot frame_00003240.jpg; harnesses/hybrid.py rejection attribution and penalty application paths; docs/roadmap.md V8.3 scope and acceptance, plus docs/abti-issues.md V81-06. No gameplay or tests were run; no files were modified.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.3, V8.8.5

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.5 Cavebots trace, the cue at observation 1383 (frame 3240, 289.001 s) is visually confirmed by the retained screenshot: it shows “Error: can’t dig here” and “Unreachable block.” The cue text identifies a click_hold at (800, 562.5), but the cue record marks capture_timestamp_uncertain=true. The trace then records learning.rejection_unattributed, with no attributed event, penalty, or selection-change event. Another cue at observation 1082 describes a battle defeat and explicitly says no specific action is identified. The supplied E-03 reports three total onsets; the available trace inspection confirms the two above, so the third onset’s interval is not confirmed here.

**Cause assessment**

For the explicit digging rejection, attribution is deliberately suppressed because the cue capture timestamp is uncertain. The dispatch-to-cue ordering therefore cannot be trusted for safe causal attribution, even though the screenshot and finding name a plausible action. This explains the missing penalty for that cue; it does not establish why timestamp uncertainty occurred or explain the other cue(s). No evidence demonstrates a target-specific penalty changing a later CPU choice.

**Confidence**

Medium for the explicit cue’s non-attribution being caused by timestamp uncertainty; low for the overall issue cause and end-to-end behavior, which remain unconfirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F4", "F8", "F9"], "justification": "The authoritative roadmap places contextual action learning and explicit rejection under V8.3 (F4/F8/F9), including attribution to executed trials and target-specific learning. It states that current-version defects should retain a current correction target. V81-06 remains a documented progression blocker; this classification is a proposal only and does not update the persistent register.", "roadmap_milestone": "V8.3", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The supplied evidence reports three cue onsets, while this inspection confirmed two cue records and inspected the explicit rejection screenshot. Runtime behavior from reliable cue timing through penalty and changed next CPU choice remains unobserved. The exact source of timestamp uncertainty and the remaining cue interval could not be established from the inspected evidence.

**Proposed change**

Preserve the safe refusal to attribute a cue with uncertain capture ordering. Correct the evidence-timing path so a fresh cue has a trustworthy capture timestamp and can be matched to exactly one preceding physical dispatch and its target. Keep ambiguous, untimed, or multi-dispatch cues unattributed; apply at most one target-specific 0.8 penalty per fresh onset, with persistent cues deduplicated. Record the resulting penalty and next eligible CPU choice with linked cue, dispatch, target, and penalty references.

**Regression test**

Read-only investigation only; no implementation test or gameplay confirmation was run. A follow-up validation should use a fresh runtime rejection cue with reliable capture timing and verify the full linked chain through the next eligible CPU decision.

**Acceptance criteria**

For a fresh, uniquely attributable cue: exactly one physical dispatch and target are linked; exactly one 0.8 penalty is recorded; an unrelated candidate/action receives no penalty; a persistent cue creates no duplicate penalty; and the next eligible CPU choice changes consistently with that target-specific penalty. Uncertain or ambiguous cues produce no penalty. Retain linked trace evidence and confirm in runtime gameplay before closing V81-06.

### V883-01 — Objective indicator discovery and reward pipeline remain unvalidated

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 reports zero valid objective-linked indicator discoveries, and V82-02 through V82-10 have no qualifying measurements or reward events. Supplied follow-up evidence identified and fixed a response-adapter omission; offline replay accepted 33 of 52 saved proposals, but the historical run cannot show they would reach registration, extraction, attribution, or learning. The register marks benchmark verification pending and progression-blocking.

**Source**

Read-only inspection of V8.8.5 episode traces and metrics, the persisted V883-01 investigation response, `adapt_v81_minimal_response` and indicator handling in `harnesses/hybrid.py`, and the V8.2 scope and acceptance in `docs/roadmap.md`. No gameplay or tests were run; no files were changed.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.5 traces contain 21 indicator discovery attempts and saved model responses with nonempty `progress_indicators` proposals in 19 attempts; two responses had empty lists. Across all four episodes, none produced a registered indicator, measurement, objective reward event, or objective reward learning update. The 21 validation records give only the generic “no valid visible indicators” reason; they contain no per-indicator rejection details. The current adapter `adapt_v81_minimal_response` explicitly copies `progress_indicators` for `indicator_discovery`, and the handler validates and stages those indicators. Thus the earlier claim that response contents were unavailable is superseded by the trace, but the trace does not establish why saved proposals did not result in accepted indicators.

**Cause assessment**

Unresolved at runtime. The persisted model responses prove proposals were made, while the generic failure records do not say whether the handler received an empty field, rejected entries, or whether later staging/registration failed. Since no indicators were registered, extraction, physical-dispatch reward attribution, and objective-reward learning had no demonstrated input. Evaluator isolation is preserved in the inspected flow: discovery context is based on objectives and screenshots, and evaluator score samples are marked evaluator-only. The trace does not show whether any evaluator-derived data entered the reward path beyond the absence of reward records.

**Confidence**

High that this benchmark did not demonstrate registration, extraction, attributed rewards, learning updates, or an evaluator leak. High that saved model responses included proposals. Low on the precise runtime failure branch because proposal-to-validation details and registration records are missing.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The benchmark does not validate the V8.2 objective-aligned reward path: proposals are present but no indicator registration or downstream reward/learning evidence appears. V8.2 is the roadmap’s supported association for objective reward extraction and learning. The runtime failure point and correction target cannot be confirmed from persisted evidence, so the target version remains Unresolved.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The saved response proposals cannot be joined to handler inputs and per-entry outcomes in the available records. Consequently, it remains unknown whether the failure is in response adaptation at runtime, validation, staging, or registration. Evaluator isolation has no observed leak, but absence of reward events prevents validation of isolation through a populated reward pipeline.

**Proposed change**

Retain each discovery request’s raw proposal count and proposal IDs, then emit per-entry validation outcomes and reasons, including the exact field received by the handler. Trace accepted IDs through staging and `ObjectiveRewardEngine.register`, and emit extraction, attribution, learning-update, and isolation audit records linked by indicator, observation, reward, execution, and candidate IDs. Use those records to locate and correct the first broken transition; preserve objective/provenance validation and evaluator isolation.

**Regression test**

No tests or gameplay were run. Existing trace evidence confirms 21 failed discovery outcomes and nonempty proposals in 19 saved model responses, but does not connect those proposals to the handler’s validation inputs or subsequent registration.

**Acceptance criteria**

On a subsequent standard four-game benchmark, for every discovery request record proposals received, accepted/rejected counts, and entry-specific rejection reasons. In every game with a visible measurable indicator, demonstrate at least one accepted indicator and a source-linked measurement. For each reward claimed as attributed, show the source measurement/objective, eligible physical dispatch, and exactly one applicable learning update. Audit all reward inputs and events for evaluator-only fields and show zero leaks. If no usable indicator exists, record an explicit empty outcome. Report incomplete rather than claiming pipeline validation if any link is absent.

### V883-02 — Lifecycle evidence can remain stale or fail to confirm live transitions

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The supplied register says the stale cross-episode OCR defect was corrected offline, but this run still reports no active confirmation for Off Line and 98.6% recovery exhaustion. A final active-play frame cannot establish the transition time or validate the fix in live operation. Keep this prior issue associated with the unresolved lifecycle evidence in V81-05; supplied evidence does not establish that the exact stale-OCR mechanism recurred.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_off_line/trace.jsonl`, its retained initial screenshot, `harnesses/lifecycle.py` (`_capture_metadata`, `_confirm_pending_dispatch`, and `observe`), `tests/test_v81_lifecycle.py`, `docs/abti-issues.md` (V81-05 and V883-02 follow-up), and `docs/roadmap.md` (V8.8.5 and V81-05 progression criteria).

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.5

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The Off Line trace records episode-scoped observations and frame IDs, with capture start/completion times and `capture_timestamp_uncertain=false`. The cited implementation’s `_capture_metadata()` prefers the authoritative visual-frame timestamp and ID; lifecycle dispatch verification uses that metadata and rejects uncertain frames. However, lifecycle evidence entries in this run report `capture=None`, so the trace does not confirm which frame timestamps the lifecycle decision actually used. Three lifecycle dispatches were confirmed, but no active transition was recorded. The lifecycle reached `recovery_exhausted` by 4.4 seconds and remained there for 295.4 seconds. The only retained Off Line screenshot is the initial title screen; the later active-play frame cited in the follow-up cannot establish when the transition occurred.

**Cause assessment**

The exact cause of Off Line exhaustion remains unconfirmed. Available evidence is consistent with missing positive lifecycle evidence after the start inputs: the live classifier remained on the title/recovery path, while this lean trace does not retain the later frames needed to determine whether fresh visual or OCR evidence was available or misclassified. The event metadata/lifecycle provenance discrepancy also prevents confirming that the timestamp correction was exercised end to end. The trace does not establish recurrence of the prior cross-episode stale-OCR mechanism.

**Confidence**

High that recovery exhaustion and lack of active confirmation occurred; low on the underlying runtime cause. The recorded frame metadata supports episode-scoped capture provenance, but lifecycle evidence reports `capture=None`, and post-start screenshots are unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The observed unresolved behavior matches the open V81-05 lifecycle-confirmation blocker. V8.8.5 implements freshness and provenance corrections, but this run does not demonstrate their live effect or identify the remaining Off Line cause. The authoritative roadmap keeps V81-05 open pending live benchmark acceptance; the candidate V8.8.5 association does not supersede that record.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace’s lifecycle evidence says capture=None despite observation events carrying frame IDs and capture times. Without retained post-dispatch frames or consistent decision-level provenance, it is not possible to establish whether the runtime used fresh episode-scoped frames for each lifecycle decision, what the later visual/OCR evidence showed, or why Off Line recovery stayed exhausted.

**Proposed change**

Keep the live lifecycle failure under V81-05. For a confirming run, record each lifecycle decision’s source episode, frame ID, authoritative capture timestamp and uncertainty flag; retain a bounded set of post-dispatch frames around each transition attempt. Check that positive active evidence from a fresh frame changes lifecycle state, while pre-dispatch and cross-episode evidence cannot confirm it. The present artifacts are insufficient to prescribe a narrower code correction.

**Regression test**

No tests or gameplay were run, as requested. Existing focused tests cover authoritative visual-frame timestamps, uncertain timestamps, dispatch confirmation and exhausted-title inspection, but their existence does not validate this live run.

**Acceptance criteria**

On a live Off Line episode, trace each start/recovery dispatch and its subsequent lifecycle evidence with matching episode ID and a frame captured after dispatch. Confirm active state from positive evidence within the configured recovery window; verify pre-dispatch, uncertain and cross-episode evidence do not confirm transitions. Report active-confirmation and recovery-exhaustion rates across the affected games, with Off Line recovery exhaustion below the V81-05 limit and no unexplained lifecycle ownership extending beyond its configured bound.

### V883-05 — Persistent rejection cues may be re-credited without confirmed attribution

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

All three observed cue-onset outcomes were unattributed in E-03. The run provides no qualifying penalty attribution (F9-04 NOT_APPLICABLE), so it neither confirms a duplicate penalty nor validates the supplied cue/dispatch deduplication. The register says implementation is present but benchmark verification is pending.

**Source**

V8.8.5 run 20261203_2048, checks E-03 and F9-04; issue register V883-05

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.3, V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Deduplication is implemented, but the supplied run lacks attributable cue outcomes to establish whether persistent cues are credited once or repeatedly.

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

### V81-02 — Decision boundary overruns, including V81-04

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; previously Asteroid Capitalist

**Evidence**

The V8.8.5 run missed 79 decision boundaries in Cavebots: 46 overlapped visual recognition, 31 CPU assessment/selection, and 2 both. The supplied register records this issue as unresolved and includes V81-04 as an alias. The score/run evidence does not establish a cause or a reduction from prior runs.

**Source**

V8.8.5 run 20261203_2048, check R-04; issue register V81-02 (includes V81-04); supplied follow-up analysis

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. This run attributes missed boundaries to recognition and CPU phases, but does not establish the dominant underlying cause.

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

Cavebots; Asteroid Capitalist; Off Line

**Evidence**

Against compatible V8.8.4, the aggregate fell from 0.0709691546 to 0.0638227595. Cavebots fell by 0.0716667 normalized points and Asteroid Capitalist improved by 0.0086806; Off Line improved by 0.0332907. This is a single-run comparison and does not establish cause. The supplied register previously records score regressions as unresolved.

**Source**

V8.8.5 run 20261203_2048, compatible V8.8.4 comparison and regression list; issue register V81-03

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Cavebots is the principal regression in the compatible comparison; the evidence does not causally link the score change to a specific behavior or runtime cost.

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
