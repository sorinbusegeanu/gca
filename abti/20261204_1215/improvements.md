# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (2), INVESTIGATION (11)

**Counts by severity**

high (10), low (1), medium (5)

**Counts by target version**

Unresolved (2), V8.1 (4), V8.2 (1), V8.8.6 (3), V8.8.7 (5), V8.8.8 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion persist

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games; current run shows uncertainty in Asteroid Capitalist, Blarglike, Cavebots, and recovery exhaustion in Off Line

**Evidence**

Current run reports zero active gameplay seconds and zero recognized signatures for all games. E-01 records uncertainty for 100% of Asteroid Capitalist and Cavebots lifecycle time and 99.53% of Blarglike; E-02 records Off Line recovery exhaustion for 98.6%. Off Line had three start attempts and one exhaustion. Earlier register entries document the same unresolved lifecycle problem.

**Source**

Run artifacts: `data/experiments/V8.8.8-A/20261204_1215/episodes/20261204_1215_r01_{asteroid_capitalist,blarglike,cavebots,off_line}/trace.jsonl` and the four referenced `evidence/frame_*.jpg` screenshots. Implementation: `harnesses/lifecycle.py` (`_capture_metadata`, `observe`, pending-dispatch confirmation, and the three-attempt exhaustion check). Roadmap: `docs/roadmap.md`, V8.8.5 lifecycle-evidence scope.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.5

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Read-only review of the supplied run’s early lifecycle decisions, four referenced screenshots, current lifecycle implementation, and roadmap. Asteroid Capitalist and Blarglike screenshots show loading screens; Cavebots shows its title menu; Off Line shows its title screen with “press space to start.” Lifecycle evidence in the traces repeatedly records `capture=None`, no recognized visual signatures, and no positive gameplay confirmation. The Off Line trace later records `recovery_exhausted` with “lifecycle retry limit exhausted”; the supplied metrics show three confirmed start dispatches and exhaustion for 98.6% of sampled time. OCR results and the full transition sequence for every episode were not established here.

**Cause assessment**

The current run does not establish a single confirmed cause across all four games. The directly evidenced failure path is that loading/title screens lack recognized lifecycle signatures and produce no positive active evidence, so the lifecycle manager remains in a non-active state. In Off Line, it recognizes the title and dispatches Space, but subsequent evidence does not confirm active play; after three confirmed attempts, the configured retry limit exhausts. A contributing provenance gap is visible in the trace: lifecycle evidence reports `capture=None` even though decision records have source frame IDs and capture latency. In `lifecycle.py`, positive confirmation requires a certain current capture timestamp, so any explicit positive gameplay evidence without that timestamp is rejected. This provenance gap alone does not explain why the positive-evidence input was false or why signatures were absent.

**Confidence**

Medium for the observed failure path and Off Line retry-limit behavior; low-to-medium that missing capture provenance caused the positive-confirmation failure. The traces and screenshots support the path, but do not establish why signature recognition and positive-evidence production failed.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The persistent gap concerns lifecycle confirmation and bounded recovery (F2/F7). V8.8.5 explicitly covers lifecycle evidence timestamps and source identity, matching the confirmed provenance symptom. The run does not support attributing the broader signature-detection and recovery-policy failures to a different roadmap milestone; this association is provisional and does not alter the persistent register.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

No gameplay or implementation changes were made. The available evidence does not identify why visual signatures were not recognized, why active-gameplay evidence was not produced, or the exact sequence of the three Off Line attempts. The supplied register describes the desired CPU fallback, but the sampled trace excerpts do not independently establish fallback behavior after exhaustion in every game. Full causality and acceptance therefore remain incomplete.

**Proposed change**

First repair and verify capture-time/frame provenance from the authoritative observation frame through visual/OCR evidence and the lifecycle decision. Then ensure startup/loading observations can produce a fresh, correctly bound lifecycle classification and that recovery uses only validated controls/actions from public instructions. Keep retries bounded, but on exhaustion permit ordinary CPU decisions while lifecycle remains unresolved, as the existing register acceptance requires. Add saved-trace/screenshot regressions for the loading screens, Cavebots menu, and Off Line start screen; do not infer a single game-specific correction from this run alone.

**Regression test**

Offline regressions should prove: (1) current frame capture time and identity reach lifecycle evidence; (2) stale or pre-dispatch evidence cannot confirm a transition; (3) each supplied startup/loading screenshot remains non-active unless fresh agent-visible evidence supports active play; (4) Off Line’s visible Space instruction yields a bounded attempt sequence and fresh post-dispatch verification; and (5) retry exhaustion yields CPU fallback rather than indefinite lifecycle ownership. Then use an authorized standard benchmark to measure positive active seconds, time to first active, recovery attempts/exhaustions, and CPU fallback under uncertainty for all four games.

**Acceptance criteria**

For each of the four games, a valid run must either record positive active gameplay based on fresh agent-visible evidence or explicitly retain uncertainty while ordinary CPU decisions continue. Applicable visible recovery instructions must lead to a bounded, verified recovery sequence; no episode may remain lifecycle-owned after retry exhaustion. Report per-game active seconds, time to first active, confirmed dispatches, successful transitions, exhaustions, and CPU-fallback decisions. The provided run does not meet this acceptance.

### V886-03 — No confirmed causal action/entity effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

The current evidence package states no confirmed action/entity relationships in the live trace. The register's prior V8.8.6 evidence likewise reported no entity changes or confirmed causal relationships, despite many action-effect samples.

**Source**

Read-only inspection of data/experiments/V8.8.8-A/20261204_1215 episode trace intervals for Asteroid Capitalist and Blarglike; retained screenshot references supplied in the run package; harnesses/vlm/temporal_memory.py ActionEffectRelationshipMemory and TemporalVisualMemory; harnesses/hybrid.py effect processing; docs/roadmap.md V8.8.6 and V9/V10 mappings. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V9, V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The current run contains action_effect_uncertain events and retained screenshots, but the directly sampled opening trace windows do not provide clean repeated trials: in Asteroid Capitalist, the click_hold trial has physical mousemove/mousedown dispatches but is marked cancelled at the next decision, and the trace reports stagnant visual assessment. Blarglike’s initial R key trial completes, but the subsequent trial has candidate=None and is marked interrupted; its evidence likewise reports stagnant visuals. The game-level metrics also show extremely few physical inputs compared with decision counts, so the supplied samples do not establish repeated uniquely dispatched trials. Implementation inspection confirms an episode-local relationship learner that requires one trial identity, physical dispatch provenance, entity changes, and repeated support; ambiguous attribution is retained as unknown. Temporal visual memory retains a bounded 80 effects in memory, but persistence of qualifying effect records to an auditable artifact was not confirmed. The supplied ABTI package has no V886-03 issue detail file, and the investigation did not establish an authoritative per-issue conclusion.

**Cause assessment**

The evidence supports insufficient qualifying opportunities in the sampled windows, rather than proving a defect in causal attribution. Many candidate trials are interrupted or lack an unambiguous candidate/trial dispatch identity; even where physical input is visible, the supplied snippets do not establish before/after entity snapshots with idle-motion comparison. Whether qualifying effects are persisted for audit remains unresolved.

**Confidence**

Medium for the sampled-window finding; low for run-wide root cause and audit retention. Confirmation is incomplete because only directly relevant sampled trace intervals and implementation were inspected, and no clean repeated qualifying trial with retained before/after entity evidence was confirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F3", "F4", "F8", "F9"], "justification": "The exact question concerns repeated action/entity-effect confirmation and audit retention, which are explicitly in V8.8.6’s causal-effects scope and acceptance. V9/V10 are broader follow-on capabilities, not the narrowest supported association. The current package does not confirm a causal effect or audit retention, so the investigation remains open.", "roadmap_milestone": "V8.8.6", "severity": "high", "target_version": "V8.8.6"}

**Remaining uncertainties**

The investigation was constrained to directly relevant trace intervals and implementation; it did not establish whether other episodes contain clean qualifying trials, nor whether the effect deque is exported through a separate trace or report path. Consequently, no run-wide absence or persistence failure is asserted. The persistent register was not modified.

**Proposed change**

For subsequent authorized validation, add or verify a read-only audit record per effect trial containing episode/scene, candidate and trial IDs, physical dispatch event IDs, pre/post observation and capture IDs/timestamps, entity track changes, idle-motion baseline, causal status, confidence, and the reason for unknown/interrupted outcomes. Ensure the record is written to the episode trace or an explicitly retained artifact. Validate using repeated uniquely dispatched trials paired with idle intervals; do not promote uncertain or merely temporal associations as causal.

**Regression test**

No test or gameplay run was performed, as requested. A measurable validation should show at least two completed trials for one candidate with unique trial IDs, physical dispatch IDs, fresh pre/post entity snapshots and changes exceeding the matched idle-motion baseline; relationship support/confidence should increase and the full evidence should remain recoverable from the episode artifact. Interrupted or ambiguous trials must remain unknown and be auditable with their reason.

**Acceptance criteria**

Confirm at least one repeated action/entity relationship from trace evidence with two or more qualifying unique trials, dispatch provenance, fresh entity snapshots, an idle-motion comparison, and retained audit records. Confirm ambiguous trials are explicitly unknown. Until those conditions are met, keep causal-effect validation open.

### V887-01 — Objective indicators do not produce measured reward or learning evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

V82-01 passes with 15 valid objective-linked discoveries, while V82-02 through V82-07, V82-09, and V82-10 have no qualifying measurement, reward, attribution, learning, processing-latency, or alignment samples. The run records 15 reward records for evaluator-isolation checking, but zero objective reward events in the learning checks. V82-08 passes evaluator isolation.

**Source**

Read-only inspection of data/experiments/V8.8.8-A/20261204_1215/episodes/20261204_1215_r01_asteroid_capitalist/trace.jsonl (indicator registrations and lifecycle evidence), harnesses/hybrid.py (measurement consumption, reward handling and registration), harnesses/rewards.py (measurement applicability checks), and docs/roadmap.md (V8.2 scope).

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the asteroid_capitalist trace, indicators were registered at 133.86 s with valid definitions, but their applicability requires lifecycle_state=active and visible anchors (“life icons” or “dollar score”). The run reports lifecycle as uncertain for essentially the full episode, and the learning context likewise records indicators=unknown. In the relevant observe path, the reward engine is called on observations and only completed measurements are emitted; the saved run contains no reward.indicator_measurement events. The code then gates reward creation on completed measurements and learning on attributed eligible reward events. This establishes discovery/registration, but not a specific extraction failure inside the reward engine.

**Cause assessment**

Most likely the indicator applicability gates never opened: the run remained lifecycle-uncertain while the registered indicators required active gameplay and matching visible anchors. Without applicable measurements, there were no objective reward events to attribute or apply to learning. Confidence is limited because the retained trace evidence does not establish per-indicator applicability decisions or extraction-task outcomes, and this was not confirmed across all four episodes.

**Confidence**

Moderate for an applicability-gate explanation in asteroid_capitalist; low for a confirmed pipeline-wide root cause.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The missing evidence is within the V8.2 objective reward extraction pipeline and its V8.2 checks. The trace supports an applicability-gating hypothesis, but does not prove the exact failed transition. The register remains unchanged; this is an investigation proposal.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

Inspected one episode’s registration and implementation path plus the supplied run evidence. The saved artifacts cited here do not expose per-indicator applicability and extraction outcomes, so it remains unresolved whether missing measurements are caused solely by lifecycle/anchor gating, by extraction task behavior, or by additional per-game conditions. No files were modified and no gameplay was run.

**Proposed change**

Instrument and correct the measurement boundary so each registered indicator records whether it was scheduled, its applicability decision and reason, extraction result/validity, and any lifecycle or anchor gate that prevented measurement. Ensure applicable indicators can be measured when the visible evidence supports them even if lifecycle classification remains uncertain; preserve the public-observation-only boundary. Then verify reward creation, physical-execution attribution and learning application as successive stages.

**Regression test**

On a saved-trace or deterministic screenshot fixture with a registered indicator and changing visible value, verify that a measurement record is emitted with source observation, finite value, confidence and provenance; an applicable change yields one stable reward event; an eligible reward links to a physical dispatch and produces at most one learning update. Add a separate fixture for uncertain lifecycle with visible matching evidence, and verify the intended applicability behavior. No gameplay was run for this investigation.

**Acceptance criteria**

Across the four standard episodes, every registered indicator receives an explicit scheduled-or-skipped measurement outcome with reason. For indicators applicable to observed scenes, measurement samples are present and valid; at least one eligible visible change produces a correctly attributed reward and exactly one learning update. V8.2-09 reports extraction latency p95 at or below 0.020 s, and V8.2-10 has at least three evaluator-offline reward/progress pairs with directional agreement at or above 0.5. Evaluator-only scores remain isolated from gameplay.

### V887-02 — Routine strategic coaching remains dominated by focused requests

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

Earlier register evidence records 87 requests, of which only four were routine coaching while strategy reassessment and other focused request types dominated. The current run supplies no request-allocation breakdown to establish resolution or recurrence.

**Source**

Register entry V887-02; current run does not provide a contrary request-allocation measure.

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

Unresolved; the supplied current run lacks request scheduling counts by type.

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

### V887-04 — Validated objective and actionable guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

E-05 reports validated-objective delays of 18.6s, 31.4s, 18.2s, and 35.8s, exceeding the 15s objective target in every game. Actionable guidance delays are 18.6s, 31.4s, 18.2s, and 35.8s, exceeding the 20s guidance target in Blarglike and Off Line. Provisional objectives preceded first decisions, but do not meet validated-objective timing.

**Source**

Run 20261204_1215: E-04 and E-05; register entry V887-04.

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

Not established by supplied evidence.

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

### V8.8.8-A-03 — Off Line recovery remains exhausted for nearly the full episode

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line

**Evidence**

E-02 records recovery exhaustion for 295.4 of 299.6 seconds (98.6%), three start attempts, one recovery failure, and one exhaustion, despite no failed lifecycle dispatches. This is current evidence overlapping the broader lifecycle/recovery issue V81-05.

**Source**

Run `20261204_1215`, episode `20261204_1215_r01_off_line`: E-02 metrics, the trace interval around initial observations and Space dispatches, and retained initial screenshot. Implementation: `harnesses/lifecycle.py` (`MAX_ATTEMPTS`, pending-dispatch confirmation, active transition handling, exhaustion) and `harnesses/hybrid.py` (lifecycle ownership/arbitration). Authoritative roadmap: `docs/roadmap.md` V8.1 acceptance; `docs/abti-issues.md` V81-05 remains open. V8.8.3 and V8.8.5 reports describe prior lifecycle evidence and corrections, but do not prove this run’s cue-level cause.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.5

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The retained initial Off Line screenshot shows the title screen and the public instruction “press space to start.” The trace records a completed Space press at about 0.82 s and another at about 2.22 s; lifecycle metrics record three confirmed start dispatches, zero failed dispatches, zero successful transitions, and 295.4 s in `recovery_exhausted`. The displayed score rises to 25 by about 68 s, then resets, while the lifecycle summary reports no active-play time. Thus physical dispatch was confirmed, but the trace does not show positive active-state confirmation. The relevant saved screenshot is `data/experiments/V8.8.8-A/20261204_1215/episodes/20261204_1215_r01_off_line/evidence/frame_00000005.jpg`; the implementation is in `harnesses/lifecycle.py` and lifecycle arbitration in `harnesses/hybrid.py`.

**Cause assessment**

Most likely the lifecycle detector failed to recognize active play from its permitted visual evidence. Dispatch confirmation only counts a physical input; it does not establish that the game started. After three attempts, the lifecycle controller deliberately changes the unresolved state to `recovery_exhausted` and suppresses further lifecycle actions. This explains the prolonged exhausted interval if active evidence was absent. The supplied trace excerpt and retained screenshot do not establish which active-state cue was missing or whether a later visual/OCR finding was rejected, so the precise detector failure is not confirmed.

**Confidence**

Medium for the dispatch-versus-confirmation and retry-exhaustion mechanism; low-to-medium for the specific missing or rejected active cue.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V8.1 explicitly covers visual lifecycle recognition and bounded recovery, and its acceptance requires lifecycle actions to be verified. V81-05 is the corresponding open progression blocker. This classification is a proposal and does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The supplied evidence lacks the later active-play screenshot/trace interval and cue-level lifecycle evidence. Without those, it is not possible to distinguish absent active recognition from valid evidence being rejected by arbitration, or to confirm why the score-changing active period was not classified. No files were modified and no gameplay was run.

**Proposed change**

Make active-state confirmation evidence explicit in the per-observation trace: record the candidate visual/OCR evidence, source observation and capture timestamp, arbitration result, and reason when active confirmation is withheld. Ensure retry exhaustion does not erase or obscure a subsequent valid active finding, and retain a bounded safe gameplay fallback when dispatches are confirmed but the state remains unresolved. First establish from the omitted relevant trace/screenshot interval whether active evidence was absent or rejected; then correct the corresponding recognition or arbitration path rather than treating successful dispatch as proof of active play.

**Regression test**

Offline replay the saved Off Line trace and relevant captured frames through the lifecycle detector. Assert that a valid fresh active cue sourced after a confirmed dispatch transitions to `active`, clears exhausted recovery, and records transition evidence; stale or conflicting evidence must not confirm active. In a later authorized benchmark, require active confirmation after the start sequence and measure time-to-first-active and recovery-exhausted duration.

**Acceptance criteria**

For the saved-frame replay, a valid current active cue after a confirmed lifecycle dispatch produces an `active` transition with source observation/capture provenance and clears the exhausted state. In a subsequent benchmark, report finite time-to-first-active and keep `recovery_exhausted` below 25% of lifecycle time for Off Line; include the retry/confirmation evidence needed to explain any failure.

### V81-06 — Rejection-cue penalties and selection effects remain unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots; prior register evidence

**Evidence**

Current run has no action rejections in per-game metrics and F9-04 is not applicable because no qualifying failure opportunities occurred. E-03 has zero rejection cues. The prior register says a fresh runtime onset has not confirmed the target-specific penalty and changed next CPU choice.

**Source**

Run trace `data/experiments/V8.8.8-A/20261204_1215/episodes/20261204_1215_r01_cavebots/trace.jsonl` (early decision, trial, cancellation, and retained screenshot events); screenshot `evidence/frame_00000003.jpg`; ABTI E-03 in `abti/deterministic-evidence.json`; penalty lookup and selection logic in `harnesses/cpu/adaptive_explorer.py` (`_candidate_rejection_penalty`, `_score_candidate`, `_select`). The authoritative association is roadmap V8.8.6, whose acceptance covers rejection eligibility and shared CPU selection.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run 20261204_1215, Cavebots has zero recognized signatures and zero action rejections; ABTI E-03 records zero cue onsets. In the inspected early trace, the retained frame shows the CaveBots title menu, decisions repeatedly selected the same candidate (`action:dc91e3bd84817c5b`), and executions were cancelled. This is not a qualifying fresh rejection onset or a valid penalty-response sequence.

**Cause assessment**

Not established. The current run does not confirm that a uniquely attributable rejection cue occurred. Its menu-state observations and cancelled actions cannot establish whether a target-specific penalty was applied or whether it changed the next eligible CPU selection.

**Confidence**

High that this run cannot answer the question; insufficient evidence to determine runtime penalty behavior.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The question concerns runtime proof of rejection attribution and its effect on shared CPU candidate selection, which the authoritative V8.8.6 milestone explicitly covers. Current-run evidence contains no qualifying cue onset; this proposal does not change the persistent register.", "roadmap_milestone": "V8.8.6", "severity": "high", "target_version": "V8.8.6"}

**Remaining uncertainties**

The inspected trace interval and supplied ABTI evidence do not establish whether any later Cavebots event constitutes a fresh uniquely attributable rejection onset. Therefore target-specific penalty application, persistent-cue deduplication, unrelated-candidate isolation, and changed next selection remain unconfirmed.

**Proposed change**

No code defect is confirmed, so no implementation correction is justified by this evidence. To resolve the investigation, capture a fresh runtime onset with a unique physical dispatch and target attribution, then verify the resulting penalty and the next eligible selection against an otherwise identical no-penalty counterfactual. Preserve an unrelated candidate and persistent-cue observations to check that it is not penalized and that the cue does not apply duplicate penalties.

**Regression test**

Read-only inspection only; no gameplay or tests were run. The inspected screenshot is the title menu, and the early trace contains cancellations rather than a qualifying rejected physical dispatch. The supplied current-run evidence reports no rejection cues or action rejections.

**Acceptance criteria**

On a fresh runtime onset, trace one uniquely supported cue-to-dispatch-to-target chain; show exactly one 0.8 penalty on that target, zero penalty on unrelated candidates, and no additional penalty while the cue persists. At the next eligible CPU selection, record that target’s penalized score or eligibility and show selection differs from the same-decision no-penalty counterfactual. Retain the onset and subsequent screenshots and correlated trace records. Until such evidence exists, keep the issue unresolved and progression blocked.

### V886-01 — Objective reward influence on CPU selection remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All four games

**Evidence**

No objective reward events or learning updates are evidenced in the current run's V82 checks, so reward influence cannot be evaluated. The issue register already tracks this gap under V886-01; it overlaps with V887-01's objective measurement-to-learning pipeline and is retained for its distinct selection-influence acceptance question.

**Source**

Run artifacts: `data/experiments/V8.8.8-A/20261204_1215` supplied V82-02–V82-07 evidence and per-game metrics. Implementation: `harnesses/cpu/adaptive_explorer.py`, `_score_candidate`, `_objective_stat`, and `_select`. Roadmap: `docs/roadmap.md` V8.8.6 entry and `docs/experiments/V8.8.6.md`.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In run 20261204_1215, all four games have empty objective_rewards_by_execution_type; V82-02–V82-07 record zero measurements, reward events, attributions, and learning updates. The supplied per-game evidence also shows zero CPU opportunities. In `harnesses/cpu/adaptive_explorer.py`, `_score_candidate` adds `objective_exploitation` to `final_score` separately from exploration and controllability. `_objective_stat` supplies its estimate from objective reward statistics. This establishes an implemented scoring path, but the run cannot confirm its behavior after a valid reward is applied.

**Cause assessment**

The selection influence remains unverified because this run produced no qualifying objective reward or learning update, and recorded no CPU opportunities. The evidence does not establish a defect in the scoring path or show that objective reward changes a live selection.

**Confidence**

High that the run is insufficient to answer the question; moderate that the code path is wired to affect selection, based on direct inspection. No behavioral confirmation with valid rewards is available.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "The selection-influence acceptance question remains unanswered by the current run. The roadmap explicitly identifies V8.8.6 as objective-first CPU learning and leaves gameplay-effectiveness validation open; retain the issue association pending qualifying evidence.", "roadmap_milestone": "V8.8.6", "severity": "high", "target_version": "V8.8.6"}

**Remaining uncertainties**

No qualifying live reward/update or CPU opportunity exists in the supplied evidence, so selection influence independent of novelty and controllability cannot be confirmed. This investigation is read-only; the proposed correction and classification do not update the persistent register.

**Proposed change**

Preserve the separate objective exploitation term. Add or use a deterministic selector-level validation that seeds two otherwise equivalent candidates with distinct valid attributed objective rewards, holds novelty, controllability, trial counts, guidance, tactical preferences, and rejection penalties constant, then records component scores and selected candidate. This isolates whether reward affects selection without relying on gameplay reward production.

**Regression test**

With matched candidate state and a valid reward applied only to candidate A, assert A's objective exploitation and final score increase by the expected configured-weight transformation, and selection switches to A when that score makes it the unique maximum. Repeat with reward removed or applied to B and verify the result reverses. Confirm the trace records reward event, candidate identity, applied update, component scores, and chosen candidate; no duplicate event may apply twice.

**Acceptance criteria**

Selector-level checks pass for both positive and negative valid rewards with other scoring inputs fixed; per-candidate objective component and final score are recorded; changing only the objective reward changes the winning candidate in the constructed tie/near-tie case; duplicate reward replay leaves scores and selection unchanged. Separately, a gameplay run must produce at least one valid attributed reward and corresponding learning update before claiming live selection influence.

### V886-02 — Rejection eligibility effect on candidate selection remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All four games

**Evidence**

No qualifying failure opportunity occurred: F9-04 has zero eligible samples, and the per-game metrics report zero action rejections. The register already tracks this as V886-02; retain it as distinct from V81-06 because this is the selector eligibility behavior, while V81-06 concerns cue attribution and runtime penalty confirmation.

**Source**

`harnesses/cpu/adaptive_explorer.py` (`_candidate_rejection_penalty`, `_score_candidate`, `_select`); `tests/test_cpu_causal_learning.py` (`test_rejection_filter_covers_normal_and_stagnation_selection`); run `20261204_1215` F9-04 and per-game rejection metrics; `docs/roadmap.md` V8.8.6.

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.1

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The selector implements rejection eligibility: `_select` excludes candidates with penalty ≥0.75 when any candidate has a lower penalty, then scores only eligible candidates. If all candidates meet the threshold, it selects among the least-penalized candidates. `_score_candidate` subtracts the candidate’s resolved penalty from its final score. A focused test verifies exclusion in normal and forced-exploration selection. In the supplied run, all four games recorded zero action rejections and F9-04 had zero eligible samples, so live behavior with eligible rejection evidence was not observed.

**Cause assessment**

Live confirmation is unavailable because the run produced no qualifying rejection evidence. The inspected implementation and focused test support the intended selector behavior; they do not establish that runtime rejection evidence reaches this path correctly.

**Confidence**

High for the inspected selector behavior and test coverage; low for end-to-end runtime confirmation.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F4", "F7", "F9"], "justification": "The selector implementation and a focused regression test support the intended behavior, but the live evidence needed to confirm that eligible rejection evidence affects selection is absent. V8.8.6 explicitly covers centralized candidate scoring and rejection eligibility; this remains distinct from V8.1 rejection cue attribution.", "roadmap_milestone": "V8.8.6", "severity": "high", "target_version": "V8.8.6"}

**Remaining uncertainties**

No qualifying rejection event or eligible F9-04 sample was recorded, so runtime evidence ingestion and selection impact remain unconfirmed. This read-only investigation does not change the persistent issue register.

**Proposed change**

No selector code correction is indicated by this evidence. To close the live question, capture a qualifying rejection event and verify its candidate/context penalty appears in selection scores and excludes that candidate when a lower-penalty alternative exists. Also verify the least-penalized fallback when every candidate meets the exclusion threshold.

**Regression test**

Existing focused test passes by inspection for penalty 1.1: the rejected candidate is not selected across eight normal and eight forced-exploration selections, and its recorded eligibility is false. Add or use deterministic coverage for penalty-threshold boundaries, context-scoped penalties, and the all-penalized fallback; then confirm those score and eligibility records in a run with qualifying rejection evidence.

**Acceptance criteria**

For a qualifying rejection with penalty ≥0.75, trace evidence shows the matching candidate is ineligible whenever a lower-penalty alternative exists, and no selection chooses it. When all candidates meet the threshold, selection is restricted to candidates sharing the minimum penalty. Confirm this in at least one live rejection opportunity; the current run does not meet that condition.

### V887-03 — Persistent guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E-06 finds zero applicable guidance events followed by attributable objective progress among 3,776 applicable guidance events; it explicitly limits interpretation to temporal association, not causality. Prior register evidence also leaves objective-progress effectiveness unverified. This run does not establish that diagnostic responses replace or expire guidance.

**Source**

Read-only review of `episodes/20261204_1215_r01_off_line/trace.jsonl` (sequences 1220 and 2489) and `harnesses/hybrid.py` response application around scene strategy updates. The authoritative roadmap’s V8.8.7 scope covers guidance management and measurement.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, sequence 1220 records an actionable `active_strategy` from an `objective_understanding` response: press Space, then steer using the visible line. At sequence 2489, a later `minimal_coaching` response changes `active_strategy` to `decision: continue` with an empty `approach`, no expected outcomes, and no reassessment conditions. The prior actionable strategy is visible in the event’s `previous` value. This confirms that a diagnostic/coaching response can overwrite persistent gameplay guidance. E-06’s zero associations do not establish guidance effectiveness: no objective-reward events with attributed executions were available for the required link.

**Cause assessment**

The response-application path applies any validated `scene_state.strategy` to `active_strategy` without requiring the response to contain actionable strategy content or checking whether its request type is diagnostic. A sparse diagnostic response can therefore replace richer retained guidance. The trace confirms the overwrite in this episode; it does not establish that it occurred in every game.

**Confidence**

High for the overwrite mechanism and the cited Off Line instance; low for cross-game frequency and guidance-to-progress effectiveness.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F5", "F7", "F9"], "justification": "A concrete trace event and the response-application code confirm that a sparse minimal-coaching response can overwrite retained actionable guidance. This matches V8.8.7 guidance management scope. Progress-effectiveness attribution remains unverified, so this finding does not resolve that part of the investigation question.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

The direct trace excerpt confirms an overwrite in Off Line, while the other episode traces were not fully audited for the same response pattern. No attributable objective-progress evidence links applied guidance to progress, so guidance effectiveness remains unresolved. This is an investigation proposal only; the persistent issue register was not changed.

**Proposed change**

Preserve `active_strategy` across diagnostic responses unless the response supplies a validated, nonempty actionable strategy for the current objective, or explicitly invalidates the component with a reason. Keep diagnostic state updates component-scoped; do not let an empty/default scene strategy erase retained guidance. For efficacy analysis, correlate accepted guidance with subsequent objective-progress evidence that has a traceable attributed execution, reporting temporal association only.

**Regression test**

Add focused unit regressions: commit actionable guidance, apply a diagnostic response with an empty/default strategy, and assert the guidance remains unchanged; then apply an explicit valid replacement and an explicit invalidation and assert each is handled. No tests were run during this read-only investigation.

**Acceptance criteria**

Across the four episodes in a follow-up saved run, every diagnostic response lacking actionable strategy content leaves the prior `active_strategy` value and source identity unchanged; explicit valid replacements and reasoned invalidations are recorded. Report guidance-to-progress association only where an objective-progress event is linked to an attributed execution within the configured 20-second window; otherwise mark effectiveness unverified. Do not claim causal effect.

### V8.8.8-A-02 — Lifecycle uncertainty dominates episodes despite complete decision telemetry

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

E-01 reports uncertainty for effectively the entire lifecycle duration in these three games. R-11 confirms lifecycle samples for every decision, and R-08 reports consistent input ownership and cleanup. Thus telemetry exists, but it does not establish a lifecycle state.

**Source**

Run 20261204_1215: E-01, R-08, R-11 and per-game lifecycle metrics.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.3, V8.8.5

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; complete sample coverage coexists with persistent uncertain classifications, but the evidence does not identify the recognition or confirmation failure.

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

### V8.8.8-A-01 — Strategic request and proposal lifecycle reconciliation leaves unmatched terminal states

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F6, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

R-07 reports 100 requests, 100 responses, 94 proposals, and 42 unmatched lifecycle records lacking acceptance, rejection, or expiry terminal states. F6-04 finds specific rejection reasons for 41 records; this does not reconcile the 42 missing terminal records.

**Source**

Run 20261204_1215: R-07 and F6-04.

**Roadmap milestone**

V8.8.8

**Candidate future roadmap associations**



**Target version**

V8.8.8

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; supplied data does not identify whether terminal events were omitted, proposal identities failed to correlate, or the records are expected episode-end cancellations.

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

### V8.8.8-A-04 — Blarglike objective request is delayed before strategic initialization

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F5, F7

**Affected games**

Blarglike

**Evidence**

E-05 reports a 10.21-second delay before objective request, above the 2-second request target; validated objective and guidance then arrive at 31.4 seconds.

**Source**

Run 20261204_1215: E-05 Blarglike episode timing.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

V8.8.7

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the run records the delay but not its scheduling cause.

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

### V81-02 — Decision-boundary timing attribution and score regressions remain unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Affected games**

Cavebots, Asteroid Capitalist, Off Line; historic register also includes Cavebots score regression

**Evidence**

The current run has no missed boundaries, execution errors, or decision timeouts, and relevant runtime latency checks pass. However, it records only one run and comparisons to V8.8.7 and V8.1b are explicitly historical and incompatible. Aggregate score is 0.053836; per-game normalized scores are 0.0, 0.0, 0.183333, and 0.032010. These results do not establish a compatible regression against the register's earlier baselines or resolve the prior score-regression investigation.

**Source**

Run 20261204_1215: R-01–R-05, references and per-game scores; register entries V81-02 and V81-03.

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

No current timing failure observed; the prior timing and score-regression causes remain unestablished. The supplied incompatible historical comparisons cannot establish regression cause.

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

### V887-05 — Strategic guidance has no observed attributable progress association

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

All four games

**Evidence**

E-06 reports 3,776 applicable guidance events and zero followed by attributed objective progress; 32 sample associations contain no objective progress events. The check cautions that this is temporal association only and does not establish causality.

**Source**

Run 20261204_1215: E-06.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**



**Target version**

V8.8.7

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the evidence does not determine whether guidance failed to improve play or progress was not captured or attributable.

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

### V8.8.8-A-05 — Response parsing failures occur after episode duration

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Affected games**

Blarglike, Off Line

**Evidence**

R-06 reports three parsing failures, all after configured episode duration, with zero in-episode parsing failures and zero failed requests. These events were unavailable to affect gameplay.

**Source**

Run 20261204_1215: R-06.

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

Not established; no in-episode impact is evidenced.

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

## Post-run runtime finding

A completed all games; raw publication backfilled after its ABTI report had already been generated.

Follow-up code correction after this run: selected tactical recommendation provenance is now retained by CPU action trial ID so the authoritative executor can reconcile dispatches after a recommendation is consumed. This is covered by deterministic tests; the saved run metrics are unchanged and live validation remains open.
