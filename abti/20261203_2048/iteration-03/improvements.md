# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (5), INVESTIGATION (2)

**Counts by severity**

high (5), low (1), medium (2)

**Counts by target version**

Unresolved (1), V8.1 (2), V8.2 (1), V8.8.3 (3), V8.8.5 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and exhausted recovery remain unresolved

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line; lifecycle behavior also varies in Asteroid Capitalist

**Evidence**

V8.8.5 recorded no active confirmation for Blarglike, Cavebots, or Off Line. Blarglike was uncertain for 99.5% of lifecycle time, Cavebots for 100%, and Off Line was recovery-exhausted for 98.6%. The run provides no proof the current uncommitted lifecycle changes fix this behavior. E-01 and E-02 warn on uncertainty and recovery exhaustion. The register identifies lifecycle confirmation and uncertainty fallback as open.

**Source**

Read-only review of V8.8.5 episode traces and the three retained screenshots named in the issue evidence, plus the directly relevant lifecycle logic. No gameplay or file changes. The authoritative roadmap explicitly retains V81-05 under V8.1 (docs/roadmap.md); this investigation proposes no register change.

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

No: the trace does not establish all three acceptance conditions. In Blarglike, the retained screenshot at frame 4 visibly says “Loading,” while the trace reports lifecycle `title`/`uncertain` with `capture=None`; 99.53% of lifecycle time is uncertain and no active time is confirmed. In Cavebots, the retained frame shows the title menu with a PLAY button, but lifecycle stays uncertain for 100% of the episode; CPU actions are nevertheless issued during uncertainty. In Off Line, the retained screenshot clearly says “press space to start.” The trace dispatches Space three times, but confirms no active transition and then records `recovery_exhausted` for 98.6% of lifecycle time. It continues ordinary CPU actions during that exhausted state. Thus CPU fallback is evidenced for Cavebots uncertainty and Off Line exhaustion, but fresh active confirmation and bounded recovery are not. The associated traces and screenshots are under `data/experiments/V8.8.5/20261203_2048/episodes/`; lifecycle arbitration and recovery logic are in `harnesses/lifecycle.py:915-1009` and `harnesses/lifecycle.py:1020-1140`.

**Cause assessment**

The strongest directly supported cause is missing capture-time provenance: lifecycle decisions cite observations as `capture=None` despite screenshots being available. Freshness checks therefore cannot verify active evidence or confirm post-dispatch transitions. In Off Line, the visible start prompt and three Space dispatches establish that the recovery action was attempted, but without reliable subsequent capture evidence the lifecycle controller cannot establish success and eventually exhausts retries. This does not prove whether the game actually transitioned after those actions; the retained screenshot is initial-state evidence, not a post-action frame.

**Confidence**

High that the run fails to demonstrate fresh active confirmation and bounded recovery; medium that missing capture timestamps are the cause, since trace records and implementation logic support it but the available screenshots do not show post-action visual state. CPU fallback during Cavebots uncertainty and Off Line exhaustion is directly evidenced.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "V81-05 remains a documented V8.1 progression blocker in the authoritative roadmap. This trace does not meet its lifecycle confirmation or bounded recovery acceptance; the CPU fallback condition is only partially evidenced.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The retained screenshots are sparse and do not include post-dispatch states for the Blarglike or Cavebots episodes, nor a later Off Line frame proving whether start succeeded. Missing capture timestamps prevent verifying evidence freshness from the trace. The reason those timestamps are absent, and whether gameplay became active between retained screenshots, remain unconfirmed.

**Proposed change**

Preserve a trustworthy monotonic capture timestamp and source observation identity when screenshots are produced, and pass them into lifecycle evidence so that active-state confirmation can be checked against the latest physical dispatch. Ensure recovery verification uses a fresh post-action screenshot and visible applicable instructions, while leaving normal CPU decisions available during uncertainty. Diagnose the current Off Line retry outcome from post-action visual evidence before altering its retry policy; the saved initial screenshot alone cannot show whether Space started the game.

**Regression test**

No tests or gameplay were run, as requested. For measurable acceptance, use a successful standard benchmark trace with retained post-action evidence: each confirmed active transition must reference a certain screenshot captured after the last lifecycle dispatch; recovery must either reach confirmed active state or return control within the configured bounded recovery window; and uncertainty must continue to produce ordinary CPU decisions. Report per-game active-confirmation time, recovery attempts/outcome and CPU decisions during uncertainty.

**Acceptance criteria**

Incomplete until a valid runtime trace demonstrates fresh, applicable visual evidence confirming active play, bounded recovery where needed, and ordinary CPU decisions during uncertainty. Current evidence confirms only the CPU fallback portion, not active confirmation or bounded recovery.

### V81-06 — Rejection cues lack confirmed attribution and learning effect

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The register leaves V81-06 open pending a fresh runtime cue onset that confirms a target-specific penalty, no penalty to unrelated candidates, no duplicate for a persistent cue, and a changed next eligible CPU choice. In V8.8.5, all three cue outcomes were unattributed (E-03); the run says uncertain capture timestamps and multiple eligible actions correctly remain unattributed. No penalty-effect chain was demonstrated.

**Source**

Read-only inspection of data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl, sequences 13340–13341 and 17727–17730; retained frame 3240; harnesses/hybrid.py cue-boundary and uniqueness logic; harnesses/lifecycle.py collect_eligible_dispatches, select_causal_dispatch, and RejectionFeedback; harnesses/cpu/adaptive_explorer.py penalty selection; docs/abti-issues.md V81-06 and docs/roadmap.md V8.1 acceptance. No files changed and no gameplay run.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.5 Cavebots trace, the cue at observation 1082 (216.601 s) says defeat stats showed zero bots and tiles but identified no rejected action; it was left unattributed with 50 candidate physical dispatches. At observation 1383 (289.001 s), the cue explicitly described “Error: can't dig here,” an “Unreachable block,” and a matching click_hold at (800, 562.5), but its capture timestamp was marked uncertain. Attribution was left unset with 18 candidate dispatches. The retained screenshot for frame 3240 exists locally, but the cue event points to a volatile /dev/shm path; frame 2525 is absent. The trace shows no penalty or selection-change event for these cues. The supplied E-03 summary reports three cue outcomes, while the episode trace contains two cue/unattributed pairs; that count discrepancy is unresolved.

**Cause assessment**

The observed abstentions are consistent with the implemented attribution safeguards: hybrid.py rejects uncertain cue ordering and otherwise requires a unique physical dispatch after combining applicable action hints. In the target-specific cue, the timestamp uncertainty alone invalidates the causal boundary; the recorded 18 candidates also do not establish a unique dispatch. The defeat cue itself names no target and has 50 candidates. Evidence therefore explains why these samples did not produce penalties, but does not establish a defect in the safeguards or show that a uniquely attributable fresh onset changes CPU selection.

**Confidence**

High that the two inspected trace samples were correctly left unattributed under the recorded uncertainty and ambiguity; low on the broader question of whether the runtime chain works for a fresh uniquely attributable onset. The required penalty, duplicate suppression, unrelated-candidate exclusion, and changed-next-selection chain was not observed.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap assigns rejection attribution and matching-action selection changes to V8.1 and explicitly retains V81-06 as a progression blocker. The inspected cues were appropriately abstained due to weak or uncertain attribution evidence; the runtime penalty-and-learning effect remains unconfirmed. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The provided E-03 summary says three cues, but the inspected episode trace yielded two cue/unattributed pairs. The frame for the target-specific cue was retained locally, but the event’s original screenshot path is volatile; the other cue screenshot is absent. These limits prevent visual confirmation of both cue cases and reconciliation of the third reported cue. The memory-based workspace note also cautions against inferring causal attribution from recognition matches alone.

**Proposed change**

No code correction is justified by these observations. For confirmation, capture a fresh cue with a trustworthy capture timestamp and a unique matching physical dispatch. Preserve trace links from cue to dispatch, execution, target-specific 0.8 penalty, and the next eligible CPU selection; verify unrelated candidates receive no penalty and persistent observations of the same cue do not add another penalty. If reliable timestamps cannot be obtained for this capture path, correct timestamp provenance before allowing attribution.

**Regression test**

No tests or gameplay were run, as requested. Existing code inspection shows an explicit guard against uncertain cue timestamps and a uniqueness requirement across eligible dispatches. A future read-only trace audit can confirm acceptance only when one fresh runtime onset records one uniquely supported dispatch, one target-specific 0.8 penalty, zero unrelated penalties, no duplicate penalty while the cue persists, and a changed next eligible CPU choice.

**Acceptance criteria**

Keep V81-06 open until a fresh runtime trace demonstrates that complete chain. Require exactly one attributed dispatch and one 0.8 penalty for the matching target; zero penalties for unrelated candidates; no additional penalty for repeated observations of the same persistent cue; and a recorded next eligible CPU choice different from the unpenalized baseline. Missing or uncertain timestamps, multiple eligible dispatches, absent penalty links, or no selection-change record means acceptance is not met.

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

V8.8.5 recorded 21 indicator discoveries with zero registrations. Follow-up source inspection found the V8.1 minimal-response adapter omitted progress_indicators, dropping focused indicator responses before validation or staging. Offline replay accepts 33 of 52 saved proposals and rejects the remainder for contract issues, but cannot show that accepted proposals would have produced measured rewards. The pass-through field and regression coverage are now implemented; V82-01 warns at 0/0 valid objective-linked discoveries, while V82-02 through V82-10 have insufficient evidence and zero reward events/pairs.

**Source**

Read-only inspection of `docs/abti-issues.md`, `docs/roadmap.md`, `harnesses/hybrid.py`, the V8.8.5 per-episode traces and ABTI check results supplied for `data/experiments/V8.8.5/20261203_2048`. No gameplay or files were changed.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.5 ABTI checks report 0 indicator-discovery events, 0 measurements, 0 reward events, 0 attributed rewards, and 0 objective-reward learning updates. The trace does contain objective proposal commits (`strategy.objectives`), but no reward-pipeline events that confirm registration through learning. The implementation’s learning branch requires attributed physical executions and learning eligibility; it emits `learning.objective_reward` only when an update is applied. The supplied follow-up evidence says 33 of 52 saved indicator proposals passed offline validation, but that replay does not establish production registration or measured reward. Evaluator isolation therefore was not exercised end to end in this benchmark.

**Cause assessment**

The identified adapter omission of `progress_indicators` explains why indicator responses were previously discarded before validation and staging. The pass-through correction and focused regression coverage are reported as implemented. The benchmark provides no evidence that the corrected path completed registration, extraction, dispatch attribution, or learning; no further runtime root cause is confirmed.

**Confidence**

High that the benchmark does not confirm the requested end-to-end behavior; moderate to high that the adapter omission caused the earlier indicator-response loss, based on the supplied source inspection and follow-up. Low confidence about why the corrected run produced no reward events, because its trace has no successful registration/extraction chain to diagnose.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "V8.2 is the roadmap milestone for objective-aligned reward extraction, physical-execution attribution, contextual learning, and evaluator-isolated offline diagnostics. The adapter loss is a confirmed defect and the requested end-to-end acceptance remains unproven, so retain the existing high severity and progression block. This is a proposed classification only; it does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The saved benchmark does not establish whether corrected indicator responses were accepted by the production proposal path or whether later extraction stages ran; the supplied ABTI checks show no discovery or reward records. Evaluator isolation is supported by the stated architecture boundary, but was not demonstrated with end-to-end benchmark reward records. No additional cause is asserted.

**Proposed change**

Retain the `progress_indicators` adapter pass-through and its regression coverage. For acceptance, produce a complete benchmark trace that records objective and indicator proposal validation and commits, registered indicators, measurements tied to source observations, reward events attributed to physical dispatches, and applied learning updates. Add explicit evidence that gameplay reward inputs exclude evaluator-only fields; use evaluator scores only in offline ABTI analysis.

**Regression test**

No tests were run during this read-only investigation. Existing focused adapter and production proposal-to-registry tests are reported in the supplied evidence; they do not verify benchmark extraction, attribution, learning, or evaluator isolation.

**Acceptance criteria**

In a complete benchmark, show at least one valid objective-linked indicator commit, a subsequent valid measurement and objective reward, attribution to an eligible recorded physical dispatch, and exactly one applied learning update for that reward event. Demonstrate the relevant records contain no evaluator-only score data, while any score/reward alignment is computed only offline. ABTI must report evidence for V82-01 through V82-09, and V82-10 must have at least 3 aligned pairs with directional agreement of at least 0.5, or clearly explain why alignment is unavailable. Until then, keep the issue open and blocking.

### V883-02 — Lifecycle OCR and transition fixes lack complete benchmark confirmation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The register records fresh numeric HUD OCR and episode/source checks as implemented, but keeps V883-02 open pending live transition and CPU-fallback evidence. V8.8.5 still reports Off Line recovery exhaustion for 98.6% of the episode and no active confirmation for Off Line. The provided evidence does not independently isolate whether the OCR fix failed or whether another lifecycle path caused this outcome.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_off_line/trace.jsonl`, the issue evidence supplied in the request, `harnesses/lifecycle.py` (`_consume_ocr` and `observe`), and `docs/roadmap.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, lifecycle observations have `capture=None`; the first lifecycle decision remains `title` and sends Space, and later decisions stay in bounded transition verification. The summary records three start attempts and zero successful transitions. At 4.4004 s the trace records `recovery_exhausted`. Source inspection confirms `_consume_ocr` discards OCR when its non-null episode ID differs from the current episode, or when it is too old or from another scene. `observe` requires a certain capture timestamp and matching episode/scene before OCR can verify a transition. However, the run does not record a cross-episode OCR result being accepted or rejected, nor does it establish fresh OCR causing active transition and uncertainty fallback across sequential episodes.

**Cause assessment**

The demonstrated Off Line failure is missing usable timestamped lifecycle evidence: `capture=None` prevents transition confirmation, leaving the run in title/recovery handling until retries are exhausted. This does not establish recurrence of the cross-episode OCR defect. The source contains guards, but their runtime behavior across sequential episodes remains unconfirmed.

**Confidence**

High that this trace does not demonstrate cross-episode OCR acceptance or rejection. Medium that missing capture timestamps explain the observed Off Line transition failure; the trace shows the association but not why timestamps are absent.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns lifecycle correctness and evidence freshness to V8.8.5, supporting this association. The source contains relevant freshness guards, but the requested sequential-episode runtime behavior is not demonstrated in the inspected run. This is a proposed classification only; the persistent register is unchanged.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The artifact does not show an OCR source/decision pair crossing episode boundaries, so it cannot confirm live rejection of stale OCR. It also does not explain why Off Line capture timestamps are absent. Runtime confirmation of active transition and uncertainty fallback across sequential episodes remains unavailable.

**Proposed change**

Keep the existing episode, scene, age, and timestamp checks as lifecycle evidence gates. Add trace-level accept/reject reasons with source and current episode IDs, capture-time validity, observation IDs, and scene IDs. Separately identify why Off Line observations lack capture timestamps and ensure each lifecycle attempt is linked to current-episode evidence and a dispatch outcome.

**Regression test**

Use deterministic lifecycle cases with OCR from episode A presented during episode B, matching-episode OCR, stale capture times, and uncertain capture times. For each case, assert the expected accept/reject decision and lifecycle state. Then inspect a complete sequential-episode run for source-linked evidence of active transition and uncertainty fallback, including the Off Line startup path.

**Acceptance criteria**

Across deterministic cases, zero cross-episode OCR items may confirm a transition or dispatch; every rejection must have a traceable reason. In a complete sequential-episode run, show fresh current-episode OCR causing the expected active transition and uncertainty fallback. For Off Line, lifecycle attempts must use timestamped current-episode evidence and the trace must show either confirmed active state or an explicit bounded failure reason. The supplied artifact does not meet these confirmation criteria.

### V883-05 — Persistent rejection cue deduplication lacks fresh runtime validation

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

The register says cue/physical-dispatch pair deduplication is implemented but requires a newly observed cue to validate target-specific penalty attribution and changed next CPU choice. In V8.8.5, three cue outcomes were unattributed, so the runtime penalty chain was not demonstrated.

**Source**

ABTI register V883-05; V8.8.5 run 20261203_2048 check E-03

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.3

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run lacks uniquely attributed cue outcomes needed to validate deduplication and penalty influence. The evidence does not establish a deduplication defect.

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

### V883-03 — Managed Qwen server warm-up path issue is fixed; runtime gameplay validation remains limited

**Category**

DEFECT

**Severity**

low

**Functional areas**

F7

**Affected games**

All four games

**Evidence**

The register records the missing child PATH entry that prevented ninja discovery, the launcher correction, and a successful local BF16 multimodal request. V8.8.5 tactical warm-up completed. The evidence validates backend readiness, not gameplay effectiveness; this issue is recorded as fixed in the register.

**Source**

ABTI register V883-03; V8.8.5 run 20261203_2048 tactical warm-up evidence

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The managed SGLang child PATH omitted the isolated interpreter's bin directory, so warm-up could not find ninja. The supplied evidence says the launcher prepends that directory and local smoke passed.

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

### V883-04 — Cavebots decision-boundary misses remain concentrated and cause is unresolved

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Cavebots

**Evidence**

V8.8.5 records 79 missed decision boundaries, with phase overlap attributed to visual recognition (46), CPU work (31), and both CPU plus steady capture (2). The misses cluster late in Cavebots gameplay. The supplied follow-up says signature comparison was changed from Python per-pixel loops to Pillow native operations, but benchmark-level latency improvement remains unverified. The run has zero decision timeouts and zero execution errors.

**Source**

ABTI register V883-04; V8.8.5 run 20261203_2048 check R-04 and supplied follow-up

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.6, V8.6.1, V8.6.2

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The trace localizes phase overlap but does not establish which work dominates the boundary misses or whether the visual-comparison optimization improves them.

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

### V81-03 — Cavebots score regression persists against compatible and historical references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots; Asteroid Capitalist also remains below the V8.1b historical reference

**Evidence**

Against the compatible V8.8.4 run, V8.8.5 aggregate score fell by 0.0071464; Cavebots decreased by 0.0716667 while Asteroid Capitalist, Blarglike, and Off Line improved. Against the incompatible historical V8.1b reference, Cavebots is lower by 0.34 and Asteroid Capitalist by 0.0434028. The supplied evidence identifies Cavebots as the principal score regression but says this single-run comparison does not establish cause or significance; trace-level behavior analysis and matched validation are pending.

**Source**

ABTI register V81-03; V8.8.5 run 20261203_2048 compatible V8.8.4 comparison and supplied follow-up

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. Score deltas identify an outcome, not a causal behavior or runtime defect; the V8.1b comparison is historical context and capability-incompatible.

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
