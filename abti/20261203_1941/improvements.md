# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (5), INVESTIGATION (4)

**Counts by severity**

high (5), medium (5)

**Counts by target version**

Unresolved (2), V8.1 (2), V8.2 (1), V8.8.4 (5)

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

All four games, especially Off Line

**Evidence**

Current lifecycle samples were 100% uncertain in Asteroid Capitalist and Cavebots; Blarglike was 99.53% uncertain. Off Line was recovery-exhausted for 98.6% of samples, with 3 start attempts, 1 recovery failure, and 1 exhaustion. E-02 reports 295.402/299.602 seconds exhausted. The current evidence does not demonstrate active-state confirmation or successful bounded recovery.

**Source**

Read-only inspection of V8.8.3 run 20261203_1941 lifecycle metrics and trace windows; the retained Off Line startup screenshot; lifecycle decision logic in harnesses/lifecycle.py (active HUD/positive evidence, confirmation and retry exhaustion); hybrid request routing in harnesses/hybrid.py; and V8.1 criteria in docs/roadmap.md. No files were modified and no gameplay was run.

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

The V8.8.3 run shows ordinary CPU actions continuing while lifecycle is uncertain: Asteroid Capitalist and Cavebots each had zero lifecycle-suppressed CPU decisions and 0 seconds of confirmed active state; Blarglike had one confirmed start dispatch but no transition to active. Off Line’s retained initial screenshot visibly says “press space to start” and gives arrow-key gameplay instructions. Its trace metrics show 3 start attempts, 1 recovery failure, 1 exhaustion, no successful transition, and 295.402 seconds in recovery_exhausted. These artifacts do not establish that fresh positive active-play evidence triggered active state, or that the visible instructions produced bounded, successful recovery.

**Cause assessment**

The lifecycle manager accepts a bounded set of visual/OCR evidence and requires post-dispatch confirmation, but this run provides no positive active-evidence transition. The Off Line startup prompt is visible and applicable, yet recovery exhausted without a successful transition. The trace does not isolate whether evidence recognition, action selection/dispatch, or post-dispatch verification caused the failure. CPU decisions do continue under uncertainty, so that part of the question is supported for this run.

**Confidence**

High that this run did not demonstrate active confirmation or successful bounded recovery; moderate that uncertain lifecycle state preserves ordinary CPU execution. The specific failure mechanism remains unconfirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative V8.1 milestone explicitly includes lifecycle recognition, verified public lifecycle actions, and safe CPU play under uncertainty; its acceptance criteria name these behaviors and progression remains blocked pending ABTI and benchmark evidence.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The initial Off Line screenshot confirms visible applicable startup instructions, but the focused trace evidence available here does not establish the exact action-to-observation recovery sequence or why active confirmation failed. A successful benchmark is still needed to resolve whether fresh positive active evidence activates the state and to verify recovery behavior end to end.

**Proposed change**

Keep the existing distinction between uncertainty and non-gameplay states, but ensure fresh, source-linked positive active-play evidence can override stale broad title matches when no competing current terminal/menu evidence exists. For visible public recovery instructions, ensure the selected allowed action is physically dispatched and that a fresh post-dispatch observation can confirm the transition; retain the bounded retry limit. Preserve ordinary CPU decision selection during uncertainty and record explicit evidence for each of these branches.

**Regression test**

Use deterministic saved-observation regressions to cover: (1) fresh positive active evidence plus a stale broad title match yields active; (2) competing fresh terminal/menu evidence prevents false active; (3) a visible applicable start/recovery instruction selects an allowed action, dispatches it, and confirms active only from a post-dispatch observation; (4) failed attempts exhaust at the configured bound; and (5) uncertainty continues selecting and dispatching ordinary CPU actions. Then require a successful standard benchmark trace to show positive active evidence, bounded recovery, and CPU fallback under uncertainty.

**Acceptance criteria**

All five deterministic cases pass. In benchmark evidence, at least one fresh positive active-play observation must produce an active lifecycle transition; applicable visible recovery instructions must lead to a dispatched action and either confirmed active state within the configured bound or explicit bounded exhaustion; uncertain samples must retain ordinary CPU decisions. Report these from source-linked trace events and retained screenshots. The current run does not meet acceptance.

### V81-06 — Rejection cues do not yet demonstrate target-specific penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The register records that prior rejection signatures and matches did not produce penalties and that fresh runtime onset evidence is required. This run recorded one Cavebots action rejection, but F9-04 was not applicable because no qualifying failure opportunities were observed; E-03 remains a warning. The run therefore does not verify target-specific attribution, penalty application, duplicate suppression, or changed CPU selection.

**Source**

`data/experiments/V8.8.3/20261203_1941/episodes/20261203_1941_r01_cavebots/trace.jsonl` sequences 16710–16718 and 16732–16733; `harnesses/lifecycle.py` (`collect_eligible_dispatches`, `RejectionFeedback.observe`, `RejectionFeedback.penalties`); `harnesses/hybrid.py` rejection attribution and selection-change paths; `docs/roadmap.md` V8.1 acceptance criteria.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In Cavebots episode `20261203_1941_r01_cavebots`, the fresh cue onset at 247.003s was matched to signature `8fbda20d6b3620de` and uniquely attributed to the preceding physical click dispatch (`click_hold`, left button, x=800, y=450; dispatch ID `9edcdedb95074b84a004a12551f77d70:20261203_1941_r01_cavebots:1232:action:1207`). The trace records one attributed rejection with certainty 0.95 and count 1. At observation 1235, two candidates with the matching click identity and target region each received penalty 0.8; the same record lists the cue and dispatch IDs. The CPU selector recorded `selection_changed` and emitted a rejection-selection record. Later repeated cue observations were recorded as unattributed, with no second attributed event for this onset. The retained screenshot referenced by the cue is not present in the artifact directory, so visual verification is limited to the signature-match trace.

**Cause assessment**

The previously unverified attribution-to-learning chain operated in this runtime onset. Attribution used a unique eligible physical dispatch; candidate penalties are applied only when action identity, target region, and scene match. Selection-change telemetry confirms the penalty affected CPU selection. The evidence supports the requested behavior for this onset, though the cue image itself could not be independently inspected.

**Confidence**

High for dispatch attribution, 0.8 penalty application and a changed CPU choice; moderate for visual cue interpretation because the referenced screenshot is unavailable.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The targeted runtime acceptance behavior was observed for one fresh Cavebots cue onset. The V8.1 roadmap associates rejection attribution and contextual penalties with this milestone. Progression blocking is cleared for this investigated criterion; persistent register status remains owner-controlled.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The cue screenshot path points to a temporary `/dev/shm` file and the corresponding retained image is absent from the artifact directory. The trace establishes signature matching and learning behavior but cannot independently establish the image contents. This is one runtime onset, not broad gameplay-effect validation.

**Proposed change**

No code correction is indicated by this onset. Preserve the action-identity and target-region matching, unique-dispatch attribution, persistent-cue onset handling, and selection-change trace evidence. Retain the cue screenshot in future runs so the signature match can be visually confirmed.

**Regression test**

Read-only trace review only; no gameplay or tests were run. For future runtime confirmation, retain the cue image and trace the onset through dispatch attribution, one 0.8 target penalty, absence of penalties on candidates with different action identity/region, duplicate suppression while the cue persists, and the next eligible CPU selection.

**Acceptance criteria**

This onset meets the runtime criteria: one uniquely attributed dispatch, target-matched 0.8 penalty, no trace evidence of a penalty to a different action/target, subsequent repeated cue observations unattributed, and recorded CPU selection change. Screenshot-level confirmation remains unavailable. This proposal does not alter the persistent issue register or roadmap.

### V883-01 — Objective and indicator discovery validation remains unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

The register records omitted screenshot provenance causing objective responses to be discarded in the prior run and an offline correction. In this run, V82-01 reports 0/0 valid objective-linked indicator discoveries, while V82-02 through V82-10 have insufficient evidence. No current evidence demonstrates valid objective commit, tracked indicators, reward attribution, or learning.

**Source**

Read-only inspection of `data/experiments/V8.8.3/20261203_1941/episodes/*/trace.jsonl`, relevant indicator validation/registration and reward application paths in `harnesses/hybrid.py` and `harnesses/rewards.py`, and V8.2 in `docs/roadmap.md`. The ABTI evidence reports 0 discoveries and insufficient evidence for V82-02 through V82-10. Screenshot references could not be opened because the referenced file was absent.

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

The 2026-12-03 run contains a committed `strategy.objectives` event in each of the four episode traces (at 22.3–35.9 s), with structured objective models. Indicator discovery was attempted and returned model responses, but the trace contains no `reward.indicators_discovered`, reward measurement/event, or objective-reward learning-application evidence. Each visible validation failure is recorded only with the generic reason “indicator discovery returned no valid visible indicators.” A concrete invalid response in CaveBots used region [0.01, 0.92, 0.29, 0.99], which exceeds the normalized screenshot bounds; another associated its indicator with `maximize_core_survival`, which is not an accepted primary/intermediate objective ID in that committed model. The corresponding screenshot asset was unavailable at its expected path, so visual corroboration and full attribution/learning confirmation are unavailable.

**Cause assessment**

Objective understanding commits, but indicator proposals do not pass runtime validation, leaving the reward pipeline without registered indicators. Available evidence shows at least two contributing contract errors: invalid normalized region bounds and an objective ID that does not match the accepted model. Validation output collapses per-indicator failures into a generic summary in the persisted trace, so the exact cause for every rejected proposal cannot be established. Without registered indicators, this run cannot produce measurements, attributed objective rewards, or demonstrate objective-reward learning.

**Confidence**

High that the end-to-end path did not complete in this run; medium on the full cause of indicator rejection because detailed per-indicator validation reasons and referenced screenshots are unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The objective-to-indicator-to-reward-to-learning path is part of V8.2 and has no end-to-end evidence in this run. V8.2 is the supported roadmap association; the current-version target is a proposed correction target, not an approved roadmap change.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.3"}

**Remaining uncertainties**

The investigation cannot establish whether any indicator could have passed validation from the unavailable screenshots, identify all individual validation errors, or confirm behavior after indicator registration. It therefore resolves that the run does not show the requested complete trace, but cannot determine whether later pipeline stages work when given valid registered indicators. No persistent register or roadmap was changed.

**Proposed change**

Preserve each indicator’s validation error and index in trace evidence; require indicator objective IDs to resolve to the accepted primary/intermediate objective IDs; reject or repair normalized regions that extend beyond the screenshot before registration. Then verify registration flows into repeated measurements, reward attribution to eligible physical executions, and a single applied learning update. Keep evaluator-only scores out of runtime inputs.

**Regression test**

On saved traces and deterministic synthetic responses, validate objective commit, valid indicator registration, rejection diagnostics for bad objective IDs and out-of-bounds regions, repeated measurements, reward attribution to a physical dispatch, and exactly-once learning application. Then run an authorized controlled gameplay validation with retained screenshots and trace evidence; no gameplay was run for this investigation.

**Acceptance criteria**

A trace demonstrates at least one valid committed objective, an indicator registered against that objective with an existing source observation/screenshot, at least two valid temporally ordered measurements, an attributed reward referencing an eligible physical execution, and exactly one applied learning update for that reward. Invalid proposals have specific persisted rejection reasons; evaluator-only score data is absent from runtime reward inputs.

### V883-02 — Lifecycle OCR and state transition behavior lacks live confirmation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The register records a prior stale lifecycle OCR issue and an offline correction. In this run Asteroid Capitalist and Cavebots remained entirely uncertain, Blarglike was nearly entirely uncertain, and Off Line was predominantly recovery-exhausted. This run does not establish whether fresh OCR evidence was present or whether stale evidence was rejected.

**Source**

Read-only inspection of data/experiments/V8.8.3/20261203_1941/episodes/*/trace.jsonl, lifecycle.evidence events and episode evidence inventory; harnesses/lifecycle.py OCR consumption and observe arbitration; harnesses/hybrid.py lifecycle event emission; docs/roadmap.md V8.8.3–V8.8.4 scope; docs/abti-issues.md V883-02 history.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.4

**Target version**

V8.8.4

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Current-run lifecycle trace events are sparse and do not serialize OCR source records. Asteroid Capitalist begins uncertain with no positive evidence; Cavebots likewise remains uncertain in its recorded lifecycle evaluations; Blarglike has long uncertain intervals. Off Line records unknown→title at 0.2 s based on unchanged startup frame, then title→recovery_exhausted by 4.4 s after the retry limit. Its lifecycle metrics show no active gameplay time. The code in harnesses/lifecycle.py binds OCR results to observation/frame/capture time, scene and episode, expires results older than 2 seconds or with mismatched provenance/visual hash, and recognizes a fresh numeric HUD as active evidence unless terminal/overlay evidence blocks it. CPU is selected for Off Line’s initial lifecycle decisions. These observations confirm the provenance guards and uncertainty handling exist, but not that OCR produced fresh records or that active/title/recovery arbitration worked correctly in this benchmark.

**Cause assessment**

Not confirmed. The traces do not expose OCR task scheduling/results or source provenance, so absence of OCR evidence cannot be distinguished from OCR failure, arbitration rejection, or unsuitable screenshots. Off Line’s recorded startup state is based on an unchanged frame and then exhausts recovery; the available evidence does not establish that it had a fresh active HUD record that arbitration mishandled.

**Confidence**

High that provenance validation and a CPU path exist in implementation; low on live correctness because this run lacks the source records and relevant retained screenshots to verify the claimed transitions.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The current run lacks the OCR source records and transition screenshots needed to resolve the live correctness question. The authoritative roadmap does not establish V8.8.4 as a supported association for this issue; V8.8.4 describes arbitration safeguards but leaves gameplay claims to a later authorized benchmark.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied evidence package did not include an issue-specific OCR source record or useful retained lifecycle transition screenshots for the current run. Whether OCR ran, what text it returned, why states were selected, and whether active evidence was correctly arbitrated remain unknown.

**Proposed change**

Retain per-evaluation OCR provenance in authoritative trace events: source episode, scene, observation/frame IDs, capture timestamp, age, OCR text or matched state, freshness/rejection reason, and arbitration result. Preserve a selected screenshot at each relevant lifecycle transition. Keep uncertain states eligible for ordinary CPU decisions, while preventing stale or conflicting OCR from overriding current visual terminal/loading/overlay evidence. The implementation’s existing guards appear to provide this behavior; the missing piece evidenced here is traceable live confirmation.

**Regression test**

No tests or gameplay were run. Measurable acceptance for a future authorized run: across episodes containing active HUD, title, and recovery/terminal transitions, every OCR-backed decision has a source record tied to the current episode and frame; no result older than 2 seconds or from another episode/scene is accepted; active numeric HUD is recognized when unobstructed; fresh terminal/loading/overlay evidence wins conflicts; and uncertain decisions select CPU. Validate each transition against its retained screenshot and record zero stale-source acceptances.

**Acceptance criteria**

Incomplete pending source-level OCR records and corresponding screenshots from a live run. For confirmation, require trace-to-image agreement for active, title, and recovery transitions, explicit rejection evidence for stale/cross-episode OCR, and CPU fallback on uncertain frames. This proposal does not alter the persistent issue register.

### V883-05 — Persistent rejection cue deduplication awaits runtime verification

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

The register records an offline change to deduplicate a cue/physical-dispatch pair, with runtime verification pending. This run had one action rejection and no qualifying F9-04 failure opportunity; it does not establish whether a persistent cue was deduplicated or whether penalties were applied once.

**Source**

Issue register V883-05; current Cavebots rejection count; F9-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.4

**Target version**

V8.8.4

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The deduplication change has not been exercised by qualifying runtime evidence in the supplied benchmark.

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

### V884-01 — Observation screenshot availability or integrity failure

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F2

**Affected games**

Asteroid Capitalist

**Evidence**

F2-01 FAIL reports screenshot availability and integrity failure while decoding distinct observation screenshot references; the listed evidence events occur in the first 3.33 seconds of the Asteroid Capitalist episode. The supplied check does not specify the decoding failure details or quantify all affected references.

**Source**

Current benchmark check F2-01 and its evidence events

**Roadmap milestone**

V8.8.4

**Candidate future roadmap associations**

V8.8.4

**Target version**

V8.8.4

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

One or more referenced observation screenshots failed the check's decode/integrity criteria; the specific failure mode is not supplied.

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

### V883-04 — Cavebots decision timing attribution

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The register says prior missed-boundary causes were unmeasured because phase spans were absent. This run has no missed boundaries (R-04 PASS), zero execution errors, and zero decision timeouts, but does not provide timing evidence explaining the earlier issue.

**Source**

Issue register V883-04; current R-04 and run metrics

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.4

**Target version**

V8.8.4

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; prior decision phase attribution was unavailable, and the current run does not reproduce the missed-boundary condition.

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

### V81-02 — Decision boundary overruns

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

Previously recorded 64 missed boundaries in Cavebots and one in Asteroid Capitalist; the register says attribution remains unresolved. This run recorded no missed boundaries (R-04 PASS), so it does not establish a current recurrence or explain the earlier overruns.

**Source**

Issue register V81-02; current benchmark R-04 and run metrics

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

Unresolved; prior evidence did not attribute skipped boundaries to a specific phase.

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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Current aggregate is 0.127390. Against the V8.1b historical-context reference (0.168956), current scores are lower in all four games; against V8.8.3 reference 20261203_1844 (0.082237), Cavebots and Off Line are higher and Asteroid Capitalist is lower. Both references are marked incompatible, and the V8.8.3 reference is partial, so these deltas do not establish a causal regression.

**Source**

Issue register V81-03; current benchmark reference comparisons and regressions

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

Unresolved; the supplied evidence does not identify behavioral causes, and the comparison runs are not compatible.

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

### V884-02 — Inference failures and unreconciled request lifecycle

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

R-06 warns of inference failure, unexpected cancellation, or response parsing failure, with 7 listed events at episode end in Asteroid Capitalist and 5 in Cavebots. R-07 reports one request or proposal without a matching response or terminal state in Cavebots. The evidence does not identify failure classes or establish that the warnings share one cause.

**Source**

Current benchmark checks R-06 and R-07 and their evidence events

**Roadmap milestone**

V8.8.4

**Candidate future roadmap associations**

V8.8.4

**Target version**

V8.8.4

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Inference-related failures and a lifecycle reconciliation warning are observed, but supplied evidence is insufficient to determine whether they share a cause or where the failure occurred.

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
