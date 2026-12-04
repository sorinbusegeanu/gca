# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (4), medium (1)

**Counts by target version**

Unresolved (4), V8.2 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion, including V883-02

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line; prior register evidence also includes Asteroid Capitalist

**Evidence**

The run reports lifecycle uncertainty for 99.5% of Blarglike and 100% of Cavebots, and recovery exhaustion for 98.6% of Off Line. Off Line had three confirmed lifecycle dispatches but no confirmed active transition; a retained final frame shows active play and score 39 but cannot establish when the transition occurred. Prior stale cross-episode OCR and missing capture-time provenance were addressed in code, but this run does not validate the fixes live.

**Source**

Read-only review of the three named episode traces and retained startup screenshot, plus `harnesses/lifecycle.py` lines 615–630, 720–745, 841–865, 951–984 and 1025–1101; `harnesses/hybrid.py` line 2116; and `docs/roadmap.md` lines 250–255. No gameplay was run and no files were modified.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5 — lifecycle correctness and ABTI evidence reliability

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The trace and implementation do not confirm the behavior asked about. In Off Line, observation 1 records a certain CDP capture timestamp, but lifecycle decisions report `capture=None`; the first Space dispatch is not followed by a confirmed active transition. The run records three confirmed lifecycle dispatches, zero successful transitions, and 295.4 seconds in `recovery_exhausted`. Blarglike remains uncertain for 99.5% of the episode; Cavebots remains uncertain throughout. CPU decisions do continue under uncertainty, including after Off Line enters recovery_exhausted. Thus CPU fallback is evidenced, while fresh timestamps producing active confirmation or bounded recovery are not.

**Cause assessment**

The lifecycle classifier is not receiving usable capture provenance for its evidence in these decisions, despite trace-level capture metadata being present. Its active confirmation requires fresh, episode-matched evidence; the positive gameplay path also requires a current, certain frame timestamp. Without that evidence, startup attempts cannot be verified and Off Line exhausts its retry budget. The artifacts do not establish why lifecycle evidence has `capture=None`, nor whether delayed OCR was accepted or rejected in these episodes.

**Confidence**

High that this run did not demonstrate active confirmation or successful bounded recovery, and that CPU decisions continued under uncertainty. Medium on the timestamp handoff as the cause: trace-level capture timestamps and lifecycle `capture=None` are directly observed, but the precise point where provenance is lost is not confirmed. Low on any claim that stale cross-episode OCR recurred.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap assigns visual lifecycle management to V8.1 and explicitly requires verified lifecycle actions, safe CPU play under uncertainty, and closure of blocking V81-05. The investigation does not support reassociation to V8.8.5; this is a proposed classification only and does not change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The artifacts do not locate where the capture timestamp is lost between observation capture and lifecycle evidence evaluation. They do not establish whether OCR failed recognition, lacked provenance, or was rejected, and do not provide enough later visual evidence to confirm when gameplay became active. The run confirms CPU decisions under uncertainty but not that the recovery bound safely recovered control before Off Line remained exhausted.

**Proposed change**

Trace the visual frame’s capture timestamp, uncertainty flag, frame ID, and episode ID into the lifecycle observation decision; record an explicit reason when provenance is absent or rejected. Preserve episode, freshness, and post-dispatch checks. Ensure a failed bounded startup sequence returns control to CPU play without latching out later valid active evidence. Keep OCR/signature provenance and retry outcomes visible in the trace so transition confirmation can be audited.

**Regression test**

Not run, per the read-only request. For offline regression, provide a fresh, certain, episode-matched post-dispatch active frame and verify transition to active; verify stale, pre-dispatch, uncertain, or cross-episode evidence cannot confirm it; and verify the retry limit yields to CPU play while allowing later valid evidence. For live acceptance, use an approved benchmark and require trace-linked active confirmation and bounded recovery in Blarglike, Cavebots, and Off Line, with CPU decisions available under uncertainty.

**Acceptance criteria**

Keep V81-05 open until a valid benchmark shows fresh agent-visible evidence confirming active state, lifecycle recovery ending within its configured retry bound, and CPU fallback under uncertainty. The current run supports only the CPU-fallback criterion; it does not establish the timestamp handoff or successful transition criteria.

### V81-06 — Rejection cues do not produce verified target-specific penalties, including V883-05

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The run observed three rejection cues; all were unattributed. It therefore provides no runtime evidence of a cue-to-dispatch penalty or changed next CPU selection. Earlier evidence found persistent cues could be re-credited; deduplication was implemented, but no fresh runtime onset validated it in this run.

**Source**

Read-only review of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl`, especially observations 1082 and 1383 and their rejection events; retained screenshot `frame_00003240.jpg`; rejection handling and penalty application in `harnesses/hybrid.py`; and the V8.1 issue entry and roadmap dependencies in `docs/abti-issues.md` and `docs/roadmap.md`. No files were modified and no gameplay was run.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.3 — Contextual learning and active mechanics discovery

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.5 Cavebots trace, a fresh “can’t dig here” cue at observation 1383 is visibly supported by the retained screenshot: the error and “Unreachable block” label appear together. The cue timestamp is marked uncertain, and `learning.rejection_unattributed` lists 18 eligible physical dispatches. No penalty event is evidenced for that cue, so the trace cannot confirm a target-specific penalty or a resulting change in CPU selection. The defeat-screen cue at observation 1082 also has no specific rejected action and was correctly left unattributed. Persistent signature matches after observation 1383 are repeats, not additional fresh onsets.

**Cause assessment**

The implementation only penalizes when cue onset can be uniquely linked to a physical dispatch. Here capture-time uncertainty and numerous eligible dispatches prevent unique attribution, so the system conservatively emits an unattributed event and does not penalize. The fresh cue names a targeted unreachable tile, but the current trace does not resolve that target to one dispatch; the penalty-to-next-selection chain therefore remains unverified.

**Confidence**

High that the requested runtime acceptance was not demonstrated in this run; moderate-to-high that ambiguous dispatch attribution is the proximate cause for the targeted dig cue. The evidence does not establish whether a uniquely supported dispatch would receive exactly one penalty or alter the next eligible selection.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative issue register and roadmap associate rejection attribution with V8.1 and keep V81-06 open as a progression blocker. V8.3 contextual learning depends on V8.1 rejection evidence, but this finding does not justify changing the roadmap association or target.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

This run does not verify the exact penalty magnitude, duplicate suppression on a fresh runtime onset, or changed next CPU selection. The targeted cue’s capture timestamp is explicitly uncertain and many dispatches are eligible; no claim of successful target-specific attribution can be made from it.

**Proposed change**

Preserve the conservative no-penalty behavior for ambiguous evidence. For a fresh, timestamp-valid cue that explicitly identifies a target, correlate the cue to the uniquely supported completed physical dispatch and stable target identity; apply one penalty to that action-target pair, deduplicate persistent observations by cue/dispatch pair, and expose the resulting candidate score and next eligible selection in trace evidence. If the available evidence cannot uniquely resolve the dispatch or target, retain the unattributed result.

**Regression test**

Use a deterministic trace replay with a fresh cue and one eligible dispatch plus unrelated candidate actions: assert exactly one penalty on the supported target, zero on unrelated actions, and that the next eligible CPU selection changes. Replay the same cue persistently and assert no duplicate penalty. Add an ambiguous multi-dispatch case and assert it stays unattributed with no penalty. Then capture a fresh runtime onset with reliable capture timing and verify the same event chain without running unrelated benchmark analysis.

**Acceptance criteria**

For at least one fresh runtime cue onset with reliable timing and a uniquely supported dispatch: exactly one 0.8 target-specific penalty is recorded; unrelated actions receive no penalty; persistent matches do not add penalties; and the next eligible CPU choice changes consistently with the penalty. Keep an ambiguous-control case unattributed and unpenalized. Until that evidence exists, the issue remains open and blocks progression.

### V883-01 — Objective indicator discovery and reward pipeline not validated

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

The run registered zero indicators; there were no reward events, learning updates, or alignment pairs, and indicator discovery ran 21 times. Supplied follow-up evidence identifies a response-adapter omission of progress_indicators; the field was restored and focused replay accepts 33 of 52 saved proposals, but the historical run cannot show that production registration, measurement, attribution, and learning occurred.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/*/trace.jsonl`, the indicator response adapter and validation/staging path in `harnesses/hybrid.py`, registration and reward handling in `harnesses/rewards.py` and `harnesses/hybrid.py`, and the V8.2 roadmap acceptance in `docs/roadmap.md`. No gameplay was run and no files were changed.

**Roadmap milestone**

V8.2 — Objective-aligned reward extraction

**Candidate future roadmap associations**

V8.2 — Objective-aligned reward extraction

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The V8.8.5 traces contain completed indicator-discovery model responses with nonempty `progress_indicators` proposals, followed by `capability.validation_failed` events. No `reward.indicators_discovered`, objective reward measurements/events, learning applications, or alignment pairs were found. One CaveBots proposal has an out-of-bounds region (`y=0.92`, `height=0.98`); traces do not persist the per-item rejection reasons needed to explain all failures. Current `harnesses/hybrid.py` carries `progress_indicators` through the adapter and stages parsed indicators, so this run does not confirm the earlier adapter omission as its failure mechanism.

**Cause assessment**

Indicator proposals were rejected before registration in this benchmark, but the exact cause is not confirmed: the trace records only a generic validation failure despite retaining the raw proposals. The earlier adapter omission appears corrected in the inspected source; production registration and downstream reward, attribution, learning, and isolation remain unverified.

**Confidence**

High that the benchmark did not validate the end-to-end pipeline; low on the remaining rejection mechanism.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The authoritative roadmap associates objective reward extraction with V8.2. This run confirms proposals failed before registration and supplies no end-to-end evidence for V8.2 acceptance; the specific remaining failure mechanism is unconfirmed. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The benchmark does not establish why every proposal failed validation or whether an accepted registration, measurement, attribution, learning update, or evaluator-isolation check can succeed in production. The trace's generic failure records prevent a definitive diagnosis.

**Proposed change**

Persist per-proposal validation errors and rejection reasons, then correct the failing proposal or validation path. Preserve the already-restored `progress_indicators` field end to end. Do not treat adapter presence or focused replay acceptance as evidence of benchmark registration, reward processing, learning, or evaluator isolation.

**Regression test**

No tests or gameplay were run. Relevant benchmark evidence is 21 discovery attempts per supplied evidence, with no registration or downstream reward/learning events; sampled retained proposals include malformed region bounds.

**Acceptance criteria**

A benchmark trace shows at least one accepted objective-linked indicator with valid bounds and source observation/screenshot; at least two ordered valid measurements; a reward attributed to an eligible physical execution; exactly one applied learning update for that reward; and no evaluator-only score data in runtime reward inputs. Persist specific rejection reasons for invalid proposals. Evaluator alignment must be computed only in offline analysis.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision-boundary overruns, including V883-04

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots; earlier evidence also names Asteroid Capitalist

**Evidence**

Run 20261203_2048 recorded 79 missed decision boundaries in Cavebots: 46 overlapped visual recognition, 31 CPU assessment/selection, and 2 both. The trace supports phase attribution, but does not establish the dominant underlying cause or demonstrate that the recent recognition optimization reduced misses.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl` and its R-04 attribution; comparison with `data/experiments/V8.8.4/20261203_2006/episodes/20261203_2006_r01_cavebots/trace.jsonl`; implementation in `gca/gga_benchmark.py` boundary scheduling and `harnesses/hybrid.py` phase timing. `harnesses/cpu/adaptive_explorer.py` performs assessment and selection through distinct call paths, but the trace aggregates their duration. Roadmap text says performance claims require new measurements and no speedup is claimed without them.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.5 — lifecycle correctness and ABTI evidence reliability

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

In the V8.8.5 Cavebots trace, 79 missed boundaries are attributed to phase overlaps: 46 recognition, 31 CPU, and 2 CPU plus steady capture. The miss records retain `previous_decision_processing_phases_s`; sampled entries show CPU assessment/selection taking 0.188–0.204 s and visual recognition 0.158–0.185 s. The CPU span alone can exceed the 0.2 s decision interval. In the V8.8.4 Cavebots trace, the same recorded phase breakdown exists and totals 44 missed boundaries. Thus the V8.8.5 run does not demonstrate a reduction: it has 35 more misses. These are separate benchmark runs, so they do not isolate recognition changes as the cause of the difference.

**Cause assessment**

CPU-phase misses occur when CPU assessment/selection consumes a substantial portion of the 200 ms interval; measured instances reach or exceed the full interval. The available phase span combines assessment and selection, so it does not identify which inner operation is responsible. Recognition also takes a substantial portion of the interval and overlaps with CPU in two attributed misses. Root cause below the combined CPU phase remains unconfirmed.

**Confidence**

High that CPU-phase work is a direct timing contributor; low on which internal assessment or selection operation dominates. High that this V8.8.5 run does not show fewer total Cavebots misses than V8.8.4; low that the run-to-run difference establishes the effect of recognition changes.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace confirms CPU-phase timing contribution but does not identify its internal operation, and the compared runs cannot establish the causal effect of recognition changes. The authoritative roadmap does not assign this issue a supported milestone or target version; a candidate association is not sufficient to change that.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The saved phase attribution identifies overlap, not exclusive causality when phases overlap. CPU timing combines assessment and selection, so their individual contributions remain unknown. The V8.8.4 and V8.8.5 run comparison is observational and cannot isolate the recognition change. No gameplay was run and no files or persistent register were modified.

**Proposed change**

Instrument separate monotonic spans for CPU assessment and action selection, and retain per-decision timings for correlation with skipped boundaries. Profile the CPU subphase that exceeds the boundary before optimizing it. Evaluate recognition changes with comparable Cavebots benchmark runs and report missed boundaries alongside phase durations; do not claim a recognition speedup based on the current pair.

**Regression test**

For a subsequent comparable benchmark, record the per-phase durations for every Cavebots decision and each skipped boundary. Compare total and phase-attributed missed boundaries against the V8.8.4 reference of 44, using the same game, duration, seed, run count, model and scoring protocol. Treat a single run as evidence for that run only; use repeated matched runs to support a causal recognition-change claim.

**Acceptance criteria**

CPU assessment and selection have separately recorded durations correlated to missed boundaries; every skipped boundary has phase attribution or explicit unresolved attribution. A subsequent comparable Cavebots benchmark records fewer than 44 missed boundaries to demonstrate reduction versus V8.8.4. To claim that recognition changes caused the reduction, matched repeated runs with and without the recognition change must show a lower missed-boundary count without a CPU-phase regression.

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

Against compatible V8.8.4, aggregate score fell by 0.0071464. Cavebots fell by 0.0716667, while Asteroid Capitalist and Off Line improved. The run also remains below the incompatible V8.1b historical result; that comparison is contextual only. A single run does not establish cause or significance.

**Source**

Compatible-reference comparison and regression records; V81-03 in supplied issue register

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V11 — Performance and policy optimization

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The supplied evidence does not connect score changes to a specific runtime cause or behavior.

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
