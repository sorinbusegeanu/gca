# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (3), INVESTIGATION (2)

**Counts by severity**

high (4), medium (2)

**Counts by target version**

Unresolved (1), V8.2 (1), V8.8.5 (4)

## Current-version corrections

### V81-05 — Lifecycle confirmation and recovery exhaustion (includes V883-02)

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike, Cavebots, Off Line; lifecycle behavior was previously observed across all four games

**Evidence**

The run reports 99.5% uncertain lifecycle time in Blarglike and 100% in Cavebots. Off Line was recovery-exhausted for 98.6% of the episode. No active confirmation is reported for Blarglike, Cavebots, or Off Line. Prior issue V883-02 records stale lifecycle OCR across episodes; the supplied run does not show whether that specific defect recurred or was corrected.

**Source**

Read-only review of V8.8.5 run 20261203_2048 lifecycle metrics and selected trace intervals/screenshots; harnesses/lifecycle.py freshness arbitration, retry and ownership logic; docs/roadmap.md V8.1, V8.6.2 and V8.8.5 criteria; docs/abti-issues.md entries V81-05 and V883-02. No files changed and no gameplay run.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.6.2, V8.8.3

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The run did not demonstrate active confirmation in Blarglike, Cavebots, or Off Line: each reports 0 active_gameplay_s. In the sampled Blarglike startup interval, the trace records a lifecycle key dispatch, then moves from title to uncertain and repeatedly selects CPU actions without positive gameplay evidence. Cavebots starts on a visible PLAY menu; its lifecycle remains uncertain while CPU actions continue. Off Line starts on a visible “press space to start” screen; the trace records lifecycle recovery exhaustion by about 4.4 seconds, followed by CPU play. Its aggregate records three start attempts, zero successful transitions, one exhaustion, and 98.6% of the episode in recovery_exhausted. The lifecycle code caps retries at three, uses a one-second retry backoff and transition grace, and has a five-second ownership limit. The retained OCR result metadata and source checks in lifecycle.py include episode identity and capture freshness, but this run’s evidence does not establish whether V883-02’s stale cross-episode OCR defect recurred: there is no sequential episode reuse in the supplied run, and the sampled trace does not expose an OCR-source confirmation event.

**Cause assessment**

The run confirms a capability gap in positive lifecycle recognition/confirmation: current evidence did not establish active state, including where screenshots visibly showed a menu or start prompt. Recovery is bounded, and CPU fallback works under uncertainty/exhaustion, but that fallback does not satisfy lifecycle confirmation. The cross-episode OCR defect’s contribution remains unconfirmed.

**Confidence**

High for absent active confirmation and CPU fallback in the supplied episodes; high that Off Line recovery retries were bounded; low/undetermined for whether stale cross-episode OCR recurred or was fixed in this run.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The V8.1 roadmap explicitly requires lifecycle states to be distinguished, lifecycle actions verified, and uncertainty to permit safe CPU play; V81-05 remains a progression blocker until benchmark validation demonstrates the criteria. V8.8.5 implements evidence-freshness safeguards but its stated scope excludes gameplay validation, which this run does not supply.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The supplied run cannot establish whether V883-02’s stale cross-episode OCR defect recurred, because it provides no sequential episode reuse and the sampled lifecycle trace does not expose the OCR source record. The investigation is complete for the question’s confirmation, bounded-recovery, and CPU-fallback findings; the OCR recurrence question remains unconfirmed. This classification is a proposal only and does not update the persistent register.

**Proposed change**

Improve lifecycle evidence extraction/arbitration so fresh, episode-scoped screenshot or OCR signals identify menus/loading and confirm active gameplay only from current post-dispatch evidence. Preserve the existing retry bounds and CPU fallback. Add traceable OCR source episode, frame, capture timestamp, selected lifecycle evidence and confirmation/rejection reason so cross-episode leakage can be ruled in or out.

**Regression test**

Use deterministic saved-observation tests for fresh positive active evidence, pre-dispatch/delayed OCR, stale OCR from another episode, and no-positive-evidence fallback. Then use a successful standard benchmark to verify positive active time in the affected episodes; recovery attempts remain capped at three with the configured backoff; CPU decisions occur during uncertainty/exhaustion; no stale cross-episode OCR confirms a transition. Current run cannot satisfy the positive-active acceptance gate.

**Acceptance criteria**

For each affected episode, fresh positive evidence produces a traceable active transition with source episode/frame and capture time; pre-dispatch or cross-episode OCR never confirms it. Visible applicable recovery actions are dispatched and verified within three attempts. When evidence remains uncertain or recovery exhausts, ordinary CPU decisions continue. Benchmark evidence must show positive active gameplay time and bounded recovery; this run does not meet the active-confirmation criterion.

### V81-06 — Rejection cues do not produce verified target-specific penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The current run observed three rejection cues; all three were unattributed. The evidence notes uncertain capture timestamps and multiple eligible actions, so no penalty is supported. Earlier observations recorded recognized Cavebots rejection cues without penalties; the issue remains open pending a fresh onset with a uniquely supported dispatch and changed subsequent selection.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl`, especially events 17727–17728, plus the rejection attribution path in `harnesses/hybrid.py` around lines 3220–3360. Roadmap association checked in `docs/roadmap.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.3, V8.8.3

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The fresh Cavebots cue at observation 1383 is explicit: the game reports “Error: can't dig here,” marks the target “Unreachable block,” and the visual finding identifies the matching `click_hold` at (800, 562.5). The cue event says `capture_timestamp_uncertain: true`; `learning.rejection_unattributed` follows, with no attributed rejection or penalty. The cue text and signature are then repeated across later observations, so those matches do not establish new onsets. The earlier defeat-screen cue at observation 1082 was also unattributed and listed many candidate dispatches.

**Cause assessment**

For the strongest fresh cue, the runtime intentionally disables causal attribution when the cue capture timestamp is uncertain. This conservative gate prevents a potentially unrelated penalty, even though the visual investigation describes a specific matching target action. The evidence does not establish whether reliable capture timing would leave a unique eligible physical dispatch, or whether a penalty would change the next CPU choice.

**Confidence**

High that timestamp uncertainty caused the fresh cue to be left unattributed; low that a uniquely supported dispatch would produce the required changed selection. Overall investigation remains incomplete.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F4", "F8", "F9"], "justification": "The runtime behavior is consistent with its explicit uncertainty safeguard, but the required fresh runtime chain from onset through unique attribution and penalty to changed CPU selection is unconfirmed. V8.3 is the narrowest supported roadmap association for contextual learning; V8.8.5 remains the current correction target. This is a proposed classification only and does not change the persistent register.", "roadmap_milestone": "V8.3", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

No retained screenshot for the cited fresh onset was available under the supplied trace excerpt; the trace references a `/dev/shm` image. The exact capture-time uncertainty cause, whether the eligible dispatch set could be unique with reliable timing, and the resulting next-choice effect cannot be confirmed from this run.

**Proposed change**

Preserve the uncertainty guard. Make rejection cue capture time reliable and align it to the retained source frame, then attribute only if the eligible dispatch union is exactly one physical dispatch and its target matches the cue. Apply exactly one target-specific 0.8 penalty for that onset; keep ambiguous or persistent-cue observations from adding penalties. Emit linked cue, dispatch, execution, target, penalty, and next-selection evidence.

**Regression test**

In a future authorized Cavebots run, capture a fresh rejection onset with a reliable source-frame timestamp and exactly one eligible physical dispatch. Verify the trace links that dispatch and target to exactly one 0.8 penalty; verify an unrelated candidate receives no penalty, persistent cue matches add no duplicate penalty, and the next eligible CPU choice changes away from the rejected target. If timing remains uncertain or multiple dispatches qualify, verify the cue stays unattributed and no penalty is applied.

**Acceptance criteria**

Investigation is resolved only when the trace contains one fresh onset with reliable capture time, a unique eligible dispatch and matching target, exactly one target-specific 0.8 penalty, no penalty for unrelated candidates, no duplicate for persistent cue frames, and a changed next eligible CPU choice. Current artifacts do not meet that threshold.

### V883-05 — Persistent rejection cues can be re-credited

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Cavebots

**Evidence**

The issue register records an implementation that deduplicates one cue/physical-dispatch pair. The supplied run's three rejection cues were all unattributed, so it provides no runtime evidence that persistent cues are not re-credited or that the correction works.

**Source**

Issue register entry V883-05; V8.8.5 run 20261203_2048, check E-03

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.3, V8.8.3

**Target version**

V8.8.5

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Runtime deduplication of persistent cue attribution has not been verified; current cue outcomes lacked attribution.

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

### V883-01 — Objective and indicator discovery starvation/validation; reward pipeline benchmark validation pending

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

The run recorded zero valid objective-linked indicator discoveries and zero indicator measurements, reward events, or learning updates. The supplied register follow-up reports that the adapter omitted progress_indicators, that the field is now preserved, and that offline replay accepts 33 of 52 proposals. This run does not establish registration, extraction, attribution, or learning through the production path.

**Source**

Read-only inspection of the V8.8.5 issue artifact and episode traces, relevant proposal adaptation and commit code in `harnesses/hybrid.py`, registration and extraction in `harnesses/rewards.py`, learning gates in `harnesses/cpu/adaptive_explorer.py`, the focused proposal-to-registry test, and the V8.2 roadmap entry. No files were modified and no gameplay or tests were run.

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

The V8.8.5 run does not confirm the requested production path. Trace records objective commits in some episodes and repeated indicator-discovery attempts, but no accepted indicator registration, measurement, reward event, or learning update. The current code preserves `progress_indicators` in the proposal adapter and commits staged indicators to the reward registry; a focused test exercises that proposal-to-registry path. That test is not a benchmark, and the run predates or does not demonstrate the corrected path in operation.

**Cause assessment**

This benchmark cannot establish whether the earlier adapter omission was the sole cause or whether indicator proposals also failed discovery or validation. Because no indicators were registered, the run had no eligible measurement input to demonstrate reward extraction, physical-dispatch attribution, or learning. The supplied offline replay result (33 of 52 proposals accepted) does not verify those production stages.

**Confidence**

High that this run contains no end-to-end production-path evidence for registration through learning. Medium that the adapter correction and focused proposal test address the reported omission. Low on whether that correction works in a benchmark or whether other runtime failures remain.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The benchmark fails to demonstrate the V8.2 objective-indicator-to-reward-to-learning path, while the current code and focused test provide only partial, non-benchmark evidence of the adapter correction. V8.2 is the authoritative roadmap association. This is a proposed classification only; it does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The benchmark artifacts do not confirm whether discovery responses were empty or rejected, nor whether the corrected adapter was active for this run. No benchmark evidence confirms measurements, reward attribution, or learning updates through production. Objective commits are present in some episodes, but valid objective initialization in all four games is not established.

**Proposed change**

Run a benchmark with the corrected adapter and preserve per-request proposal counts, validation outcomes, accepted indicator IDs and provenance, registry commits, measurements, reward attribution to physical dispatches, and learning-update records. Diagnose and correct any failed stage while retaining objective, provenance, confidence, and dispatch validation. Treat the supplied 33/52 offline replay as partial evidence only.

**Regression test**

Not run, per the read-only and no-gameplay scope. Existing focused test evidence exercises a synthetic strategic proposal through commit into the indicator registry; it does not establish benchmark behavior, measurement, attribution, or learning.

**Acceptance criteria**

A subsequent benchmark must show, for every discovery request, explicit empty, rejected, or accepted outcome with validation reasons. For each game with a visible measurable indicator, show at least one valid objective commit and provenance-backed registered indicator and measurement. For reward-bearing physical executions, show the source measurement, objective association, eligible dispatch attribution, and exactly one applicable learning update. Report games without a suitable visible indicator as explicit empty outcomes. Confirm no evaluator-only values enter the gameplay path.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision boundary overruns (includes V81-04 and V883-04)

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

79 boundaries were missed, all in Cavebots. Recorded phase overlaps attribute 46 to recognition, 31 to CPU selection, and 2 to both. This run supplies phase evidence, but does not establish which phase caused the score impact or whether the current optimization improves performance.

**Source**

Read-only inspection of data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl, R-04 evidence, tools/abti/scheduling.py, harnesses/hybrid.py phase instrumentation, and docs/roadmap.md V8.6–V8.6.2. The trace records CPU and recognition monotonic spans; scheduling attribution counts phase overlap at each missed tick. The supplied V8.8.4 and V8.1b references are not controlled phase-reduction comparisons.

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.6, V8.6.1, V8.6.2

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

R-04 records 79 missed boundaries in Cavebots: 46 overlapped visual recognition, 31 CPU selection, and 2 both. The attribution rule counts which recorded phase spans each missed 200 ms tick; it does not measure causal contribution. In the inspected interval around observations 1338–1396, CPU selection typically took about 0.15–0.20 s and recognition about 0.12–0.20 s per decision. Together they commonly exceeded the 200 ms cadence. The dominant recorded overlap was recognition, but the phases are close in duration and frequently both exceed the available interval.

**Cause assessment**

Partially resolved: expensive synchronous CPU assessment/selection and visual signature recognition consume most of the decision interval. Recognition has the highest missed-tick overlap count, but the trace cannot isolate its causal contribution from CPU selection or establish resulting score impact.

**Confidence**

High that recognition is the most frequent attributed phase; moderate that combined CPU selection and recognition time explains the missed cadence; low that reducing either phase alone improves score, because no matched intervention run is available.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "V8.6 is the authoritative roadmap milestone for event-driven visual processing, and its acceptance criteria explicitly require reporting missed 200 ms boundaries and observation-to-action latency. The evidence supports phase attribution but does not establish the effect of reducing phase time on matched-run performance.", "roadmap_milestone": "V8.6", "severity": "high", "target_version": "V8.6"}

**Remaining uncertainties**

The investigation question is only partly resolved: recognition dominates by overlap count, but no matched run reduces recognition or CPU-selection time, so performance impact remains unconfirmed. No changes were made to the persistent issue register.

**Proposed change**

Measure and optimize the recognition and CPU-selection work independently, beginning with the more frequently overlapping recognition phase. Keep these operations bounded or asynchronous so stale results cannot block the 200 ms action cadence; preserve frame identity and freshness. Treat the current findings as a hypothesis until a matched intervention isolates the phase change.

**Regression test**

Run matched Cavebots baseline and intervention episodes with the same agent/model, settings, duration, seed, and scoring protocol, changing only the targeted phase. Record per-decision CPU/recognition durations, missed-boundary attribution, observation-to-action latency, and evaluator score. The read-only investigation itself ran no gameplay.

**Acceptance criteria**

For a claimed speedup, the intervention must reduce the targeted phase's median and p95 duration and reduce missed boundaries versus the matched baseline. To claim gameplay improvement, evaluator score must also improve under the same matched protocol. Preserve per-boundary attribution; if a boundary cannot be assigned, record it as unresolved.

### V81-03 — Score regressions against compatible and historical benchmarks

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots; Asteroid Capitalist; Off Line

**Evidence**

Against compatible V8.8.4, aggregate score fell by 0.0071464; Cavebots fell 0.0716667 while Asteroid Capitalist and Off Line improved. Against historical V8.1b, Cavebots, Asteroid Capitalist, and Off Line are lower, but that comparison is capability-incompatible. This is a single run and does not establish cause or significance.

**Source**

V8.8.5 run 20261203_2048, references and regressions; issue register entry V81-03

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V8.5, V11

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The score differences are observed, but trace-level behavior analysis has not established their causes.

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
