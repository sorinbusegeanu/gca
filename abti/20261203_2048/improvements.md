# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (2), INVESTIGATION (3)

**Counts by severity**

high (4), medium (3)

**Counts by target version**

Unresolved (2), V8.1 (2), V8.2 (1), V8.3 (1), V8.8.3 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation remains absent and recovery can exhaust

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line

**Evidence**

The V8.8.5 run reports lifecycle uncertainty for 99.5% of Blarglike and 100% of Cavebots, and recovery exhaustion for 98.6% of Off Line. No active gameplay was confirmed for these games. The Off Line final frame showed an active playfield, but did not establish when the transition occurred or verify the current lifecycle corrections. The supplied register records this issue as an open progression blocker.

**Source**

Read-only evidence: `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_{blarglike,cavebots,off_line}/trace.jsonl`; retained frames `blarglike/evidence/frame_00000004.jpg`, `cavebots/evidence/frame_00000003.jpg`, and `off_line/evidence/frame_00000005.jpg`; lifecycle decision logic in `harnesses/lifecycle.py` around lines 890–1155; authoritative V8.1 and V8.8.5 entries in `docs/roadmap.md` around lines 250–255 and 389–396.

**Roadmap milestone**

V8.1 — Visual lifecycle and rejection feedback

**Candidate future roadmap associations**

V8.8.3 — Gameplay capability corrections and ABTI reliability, V8.8.5 — Lifecycle correctness and ABTI evidence reliability

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Read-only inspection of V8.8.5 episode traces and retained startup screenshots confirms no live active-state confirmation in Blarglike, Cavebots, or Off Line. Blarglike starts on a loading screen; its initial `r` press is physically dispatched, but subsequent lifecycle evidence is uncertain and does not confirm active play. Cavebots’ retained frame shows its title menu; lifecycle stays uncertain while ordinary CPU actions are still selected. Off Line’s retained frame shows “press space to start” with score 0, and its trace reaches `recovery_exhausted` by about 5 seconds after three dispatched lifecycle attempts; it then continues ordinary CPU actions. The benchmark’s reported active gameplay time is zero in all three. The retained Off Line frame is a startup frame, so it does not establish the timing or nature of any later playfield transition.

**Cause assessment**

The live evidence does not establish the episode’s actual lifecycle after dispatch. In particular, Off Line’s lifecycle controller exhausts its retry budget despite ordinary CPU decisions continuing; those decisions are not counted as lifecycle confirmation. The traces support a failure of bounded lifecycle recovery/verification, but do not determine whether positive gameplay cues were absent, stale, or failed to reach the lifecycle evaluator. V8.8.5’s source-timestamp freshness and arbitration changes are present, but this run cannot confirm their effectiveness on active-state evidence.

**Confidence**

High that the requested end-to-end behavior is not demonstrated in this run; moderate on the underlying implementation cause because the relevant post-dispatch transition timing and contemporaneous screenshots are unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap explicitly associates V81-05 with V8.1 acceptance and progression blocking, requiring lifecycle actions to be dispatched and verified, bounded recovery, and safe CPU play under uncertainty. V8.8.3 and V8.8.5 are implementation milestones, but neither supersedes the V8.1 acceptance association. This is a proposed classification only; no persistent register was changed.", "roadmap_milestone": "V8.1 — Visual lifecycle and rejection feedback", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The run cannot confirm whether the current lifecycle corrections resolve active-state recognition or recovery behavior because it records no active gameplay time and lacks temporally linked evidence of the Off Line transition. This investigation is therefore incomplete; the register remains unchanged.

**Proposed change**

For lifecycle-owned uncertainty, preserve a bounded verification path that uses only fresh, agent-visible evidence tied to a post-dispatch capture. When the retry budget ends without confirmation, return control to ordinary CPU decisions and keep the lifecycle state explicitly unresolved; do not treat those decisions as active confirmation. Retain dispatch-to-capture timestamps and selected screenshots around each attempted transition so later traces can determine when the screen changed. The current evidence does not justify a more specific detector or threshold change.

**Regression test**

No tests or gameplay were run, as requested. Confirmation requires a successful authorized benchmark or equivalent saved-evidence replay covering all three affected games, with trace-linked post-dispatch observations and screenshots.

**Acceptance criteria**

For Blarglike, Cavebots, and Off Line, demonstrate in recorded runs that fresh positive gameplay evidence from a capture at or after dispatch yields `active`; applicable visible recovery instructions trigger no more than the configured retry limit; and unresolved uncertainty permits ordinary CPU decisions without lifecycle ownership starving them. Record dispatch and capture times, lifecycle transitions, recovery attempts/exhaustions, and evidence IDs. A saved Off Line final frame alone is insufficient.

### V81-06 — Rejection cues lack confirmed attribution and effective penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The V8.8.5 run recorded 3 rejection cues, all explicitly unattributed. No qualifying failure opportunities were observed for the rejection-penalty check. This neither verifies a target-specific penalty nor demonstrates that unrelated actions were protected. The supplied register keeps the issue open pending a fresh runtime onset.

**Source**

Read-only inspection of the supplied run's Cavebots trace around observations 1082 and 1383; `harnesses/hybrid.py` rejection attribution and penalty application; `harnesses/lifecycle.py` `RejectionFeedback`; and `docs/roadmap.md` V8.1 acceptance criteria. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.1 — Visual lifecycle and rejection feedback

**Candidate future roadmap associations**

V8.3 — Contextual learning and active mechanics discovery

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In Cavebots, the trace records a defeat-screen cue at observation 1082 that explicitly identifies no rejected action. It is followed by `learning.rejection_unattributed` listing 50 candidate dispatches; the next decision remains CPU-selected, and no attributed rejection or penalty event follows. At observation 1383, the cue reports “Error: can't dig here” and identifies a `click_hold` at (800, 562.5) as the matching attempt, but its capture timestamp is marked uncertain. The trace records 18 candidate dispatches and `learning.rejection_unattributed`; the next decision remains CPU-selected. No `learning.rejection_attributed`, `learning.rejection_penalty_applied`, or rejection-driven selection change is present in the inspected cue intervals. The supplied E-03 summary reports three cues, all unattributed; the inspected trace excerpts confirm two onset records, and the third onset could not be confirmed in the available interval inspection.

**Cause assessment**

The latest relevant onset cannot pass the runtime's safe attribution checks: its capture ordering is explicitly uncertain, while the other cue does not name an action and has many eligible dispatches. The implementation deliberately declines to penalize when cue timing is uncertain or the union of eligible dispatches is not unique. Thus this run does not show whether a uniquely attributable, timestamp-valid onset produces the intended penalty and changes the next CPU selection.

**Confidence**

High that the inspected onsets were not attributed or penalized; low on whether the complete penalty chain works for a fresh, valid uniquely attributable onset. Confirmation is unavailable in this run.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap assigns visual rejection attribution and matching-action selection changes to V8.1 and explicitly makes closing V81-06 an acceptance gate. This investigation leaves that gate unresolved; the candidate V8.3 association is not supported by the roadmap for this issue.", "roadmap_milestone": "V8.1 — Visual lifecycle and rejection feedback", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

A fresh cue onset with reliable capture ordering and a uniquely supported dispatch was not available in the inspected intervals. The supplied summary reports three cues, but only two onset records were confirmed in the inspected trace excerpts. Therefore the requested target-specific penalty and its effect on the next eligible CPU selection remain unverified.

**Proposed change**

No confirmed code defect in the penalty application chain can be established from these intervals. For a confirming runtime observation, ensure the cue has a reliable capture timestamp and matching scene, use the existing action/target hint matching to reduce eligible physical dispatches to exactly one, and retain the cue-to-dispatch-to-penalty references through the next CPU selection. Keep ambiguous or timestamp-uncertain cues unattributed and penalty-free.

**Regression test**

No test or gameplay run was performed, as requested. The inspected trace shows no eligible attributed onset, so it cannot validate penalty amount, duplicate suppression, unrelated-candidate protection, or changed CPU selection.

**Acceptance criteria**

On at least one fresh Cavebots onset with a reliable timestamp and exactly one eligible preceding physical dispatch, the runtime trace must show one cue onset, one attributed dispatch, and exactly one initial 0.8 penalty for its matching same-scene action/target. At the next eligible CPU selection, that candidate must lose selection versus the same candidate state with feedback disabled. Unrelated candidates must receive zero rejection penalty, and a persistent cue must cause zero additional attribution or penalty. Preserve trace references across the entire chain.

### V883-01 — Objective indicator discovery and reward learning remain unverified in gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

The V8.8.5 run registered zero indicator discoveries and recorded zero reward events, measurements, attribution events, or learning updates. The supplied follow-up identifies an adapter omission of progress_indicators; the pass-through fix and regression coverage are reported, but the current run does not verify registration, extraction, attribution, or learning. Checks V82-02 through V82-10 therefore have insufficient evidence.

**Source**

Read-only inspection of the V8.8.5 run traces and supplied per-game metrics; the retained Asteroid Capitalist screenshot; harnesses/hybrid.py adapter and reward-processing paths; harnesses/rewards.py recording and observation paths; docs/roadmap.md V8.2 scope and acceptance; docs/abti-issues.md and abti/20261203_2048/improvements.md supplied follow-up evidence. No gameplay was run and no files were changed.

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

The V8.8.5 run has zero indicator discoveries, measurements, reward events, attributed outcomes, and learning updates. The saved trace contains completed indicator_discovery requests and model responses with proposed progress indicators, but no reward.indicators_discovered, reward.indicator_measurement, reward.objective_event, or learning.objective_reward records. The retained Asteroid Capitalist screenshot is a loading screen, so it does not itself confirm an indicator. Current adapt_v81_minimal_response() passes progress_indicators through for indicator_discovery. The ABTI follow-up reports offline replay accepted 33 of 52 proposals, but explicitly says this cannot establish production-path behavior.

**Cause assessment**

The supplied follow-up identifies a prior adapter omission: progress_indicators was discarded before HybridHarness.propose() could validate or stage indicators. The current adapter includes that field, consistent with the reported fix. This benchmark still provides no evidence that the corrected runtime completed registration, extraction, attribution, or learning; the original cause of the run's zero downstream records cannot be confirmed from it.

**Confidence**

High that the required end-to-end behavior remains unverified; medium-high that the prior adapter omission caused the earlier proposal loss, based on source inspection and reported regression coverage. The current run cannot establish successful production-path operation.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F8", "F9"], "justification": "V8.2 is the authoritative milestone for objective-aligned reward extraction and its learning dependency, explicitly including physical-execution attribution, evaluator isolation, ABTI checks, and gameplay acceptance. The observed gap is end-to-end capability evidence, not confirmation of a current defect in the adapter, which now passes the field through. F1 is omitted because the relevant V8.2 roadmap scope identifies F8/F9.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The supplied artifact summary and ABTI follow-up do not include the full response-to-validation event payloads needed to independently establish why each of the 52 proposals failed or was accepted in offline replay. The run shows zero downstream records but cannot distinguish among invalid proposals, empty accepted proposals, missed production-path handling, or absent measurable visual changes. No benchmark after the reported adapter fix is available, so registration, reward extraction, attribution, learning influence, and end-to-end evaluator isolation remain unconfirmed.

**Proposed change**

Keep the progress_indicators pass-through and regression coverage. Before treating the fix as confirmed, trace one valid indicator proposal through adapter normalization, objective and source-observation validation, registry insertion, asynchronous measurement, reward classification, physical-execution attribution, and exactly-once CPU estimate update. Add clear rejection/empty-result reasons where the trace currently cannot distinguish invalid proposals from missing downstream processing. Preserve evaluator isolation: evaluator values may appear only in offline ABTI analysis.

**Regression test**

The existing follow-up reports regression coverage for ProgressIndicator parsing and the production proposal-to-registry path, but that coverage is not a benchmark confirmation. Run the standard four-game benchmark with V82-01 through V82-10 evidence enabled; inspect the exact proposal-to-reward trace chain and retained screenshots. This investigation did not run tests or gameplay.

**Acceptance criteria**

For each benchmark episode with a valid discovered indicator, trace at least one registration and valid measurement from an identified source observation; demonstrate a measured change event, and where an eligible physical execution supports it, an attribution referencing that dispatch and one applicable CPU estimate update. Show zero duplicate updates and zero evaluator-side score leakage into gameplay inputs or reward events. Provide ABTI evidence for all V82-01–V82-10, including runtime p95 at or below 0.020 seconds and at least three offline progress/reward pairs where available. If a game presents no measurable indicator or no attributable change, record that explicitly rather than treating empty evidence as a pass.

### V883-02 — Stale lifecycle OCR rejection remains unverified in a live run

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The supplied register records the stale OCR correction as implemented but pending benchmark verification. In this run lifecycle confirmation remains absent for Off Line, which was recovery-exhausted for 98.6% of the episode. The evidence does not identify stale OCR as the cause or demonstrate rejection of cross-episode evidence.

**Source**

Read-only inspection of the relevant Off Line trace records in `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_off_line/trace.jsonl`, retained `evidence/frame_00000005.jpg`, `harnesses/lifecycle.py` (OCR provenance and freshness checks), `harnesses/hybrid.py` (lifecycle evidence recording), observation construction in `gca/gga_benchmark.py`, and the V8.8.5 section of `docs/roadmap.md`. No files were changed and no gameplay was run.

**Roadmap milestone**

V8.8.3 — Gameplay capability corrections and ABTI reliability

**Candidate future roadmap associations**

V8.1 — Visual lifecycle and rejection feedback

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, observation 20261203_2048_r01_off_line:0 records frame 5, the current episode ID, a certain CDP capture source, and capture completion at 214868.806958836. The lifecycle decision for that observation records `capture=None`; the next sampled lifecycle evidence also says `capture=None`. The retained screenshot is the title frame. I found no trace evidence that OCR from a prior episode was accepted, or that current-episode OCR confirmed active play.

**Cause assessment**

The run does not confirm the stale/cross-episode OCR defect. It does reveal an evidence-provenance mismatch: capture metadata is present on recorded observations, but absent from the lifecycle evidence string. Lifecycle implementation checks OCR age, episode, scene, timestamp certainty, and whether capture occurred after the latest dispatch; the trace does not show those checks’ inputs or outcomes. The exact point where lifecycle evidence lost the capture timestamp is unresolved.

**Confidence**

High that this run’s lifecycle evidence omitted capture timestamps despite their presence in observation records. Low on whether OCR rejection works end-to-end in a live run or whether any stale/cross-episode OCR influenced state.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The investigation confirms a lifecycle evidence-provenance mismatch in the V8.8.5 run but cannot resolve the requested live OCR behavior. V8.8.5 explicitly covers lifecycle evidence capture timestamps and delayed OCR; target version remains Unresolved because the evidence establishes no corrective implementation target. This is a proposal only and does not change the persistent register.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace does not expose OCR text, OCR source metadata, or the freshness and episode rejection outcomes for the relevant interval. The retained screenshot is only the initial title frame; no suitable post-dispatch frame confirms current-episode active state. This prevents determining whether stale or cross-episode OCR was rejected in the live run.

**Proposed change**

Preserve and emit the authoritative OCR source observation ID, episode ID, frame ID, capture time, timestamp certainty, age/freshness decision, and dispatch-time comparison in each lifecycle evidence record. Trace the recorder’s `capture=None` path and correct the specific metadata handoff so a decision’s logged provenance matches its `HarnessObservation` and `visual_frame`. Keep OCR acceptance gated on current-episode identity and certain capture time at or after the latest physical lifecycle dispatch.

**Regression test**

On a later authorized live recovery run, inspect the targeted title-to-play/recovery interval. Require each lifecycle decision to expose non-null capture provenance matching the current observation’s episode and frame. Verify a delayed result captured before dispatch and a result from a prior episode are rejected; verify only certain current-episode post-dispatch evidence can confirm active state. Record the confirming frame and finite dispatch-to-confirmation latency.

**Acceptance criteria**

At least one live Off Line recovery has traceable current-episode capture provenance for every lifecycle decision; active state is confirmed from retained, certain post-dispatch evidence with finite recovery latency; and injected or naturally delayed pre-dispatch and cross-episode OCR results are shown rejected. Until then, keep live rejection and confirmation unverified.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision-boundary overruns; phase attribution is available but the dominant cause remains unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The V8.8.5 run recorded 79 missed boundaries in Cavebots: 46 overlapped recognition, 31 CPU assessment/selection, and 2 both. The run had zero execution errors and decision timeouts. Prior register entry V883-04 concerns the same Cavebots missed-boundary investigation and is consolidated here. The evidence does not establish which phase caused the score loss or whether the recorded code optimization improves runtime.

**Source**

Run 20261203_2048 checks R-04 and R-05; supplied ABTI issue register and V8.8.5 follow-up

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.6 — Real-time event-driven visual processing, V8.8.5 — Lifecycle correctness and ABTI evidence reliability

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. Phase overlaps are measured, but the contribution of recognition versus CPU work and their relation to gameplay performance remain undetermined.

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

### V81-03 — Score regression against the compatible V8.8.4 benchmark

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots; aggregate comparison also includes Asteroid Capitalist, Blarglike, and Off Line

**Evidence**

The complete V8.8.5 run scored 0.0638227595 versus 0.0709691546 for compatible V8.8.4, a decrease of 0.0071463950. Cavebots fell from 0.225 to 0.1533333; Asteroid Capitalist and Off Line improved, and Blarglike increased from 0. The supplied evidence describes a single-run comparison and does not establish cause or significance.

**Source**

Run 20261203_2048 reference comparison and regressions; supplied ABTI issue register

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5 — Lifecycle correctness and ABTI evidence reliability

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The Cavebots score decline is observed, but the trace evidence does not attribute it to a specific behavior or runtime factor.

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

### V883-05 — Persistent rejection cue deduplication and penalty behavior remain unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

The supplied register records cue/physical-dispatch deduplication as implemented but awaiting benchmark verification. In this run all 3 rejection cues were unattributed, so the evidence cannot verify duplicate prevention for a persistent cue or confirm the expected penalty behavior.

**Source**

Run 20261203_2048 check E-03; supplied ABTI issue register

**Roadmap milestone**

V8.3 — Contextual learning and active mechanics discovery

**Candidate future roadmap associations**

V8.1 — Visual lifecycle and rejection feedback

**Target version**

V8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established in this run because no cue had confirmed action attribution.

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
