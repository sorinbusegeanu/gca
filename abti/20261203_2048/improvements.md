# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (3), INVESTIGATION (3)

**Counts by severity**

high (4), medium (3)

**Counts by target version**

Unresolved (4), V8.1 (1), V8.2 (1), V8.8.3 (1)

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

All four games; especially Off Line

**Evidence**

Previously observed in V8.1 and V8.8.3. In this run, lifecycle state was uncertain for all of Blarglike and Cavebots; Off Line spent 98.6% of sampled time in recovery_exhausted, with three start attempts and no successful transition. Asteroid Capitalist was uncertain 33.12% of the time. The run reports 0 active gameplay seconds for Blarglike, Cavebots, and Off Line.

**Source**

Read-only inspection of `harnesses/lifecycle.py` (active evidence arbitration, retry cap and exhausted-state handling), `harnesses/hybrid.py` (active signature evidence construction), Off Line `trace.jsonl`, `trace_metrics.json`, and retained `frame_00000005.jpg`; roadmap V8.1 acceptance and issue register entries in `docs/abti-issues.md`. No gameplay was run and no files were modified.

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

In the Off Line trace, the initial retained screenshot (frame_00000005.jpg) shows the title screen, “press space to start,” and a visible Score/Highscore HUD. Lifecycle decisions dispatched Space at about 0.2s, 1.6s, and 3.0s; by 4.4s the state was recovery_exhausted. Later CPU actions continued and evaluator-only score samples changed, but those scores are unavailable to the agent and cannot confirm active play. The run records zero recognized signatures for Off Line and no positive active transition. `harnesses/hybrid.py` derives positive gameplay evidence only from a matched lifecycle signature labelled active; `harnesses/lifecycle.py` also supports fresh numeric HUD OCR. After three attempts, the lifecycle manager caps retries and preserves the unresolved state as recovery_exhausted absent positive evidence.

**Cause assessment**

Off Line’s active-play confirmation depended on agent-visible evidence that this run did not produce: no active lifecycle signature was recognized, and the trace does not establish fresh numeric HUD OCR. The visible title HUD itself is insufficient because active-HUD confirmation requires OCR. Meanwhile, the startup screen remained unchanged through three confirmed Space dispatches, consuming the retry allowance; the state machine then latched recovery_exhausted. Gameplay apparently proceeded afterward (evaluator scores changed and CPU actions ran), but that evaluator-only evidence cannot legitimately clear the lifecycle state. This explains this run’s Off Line behavior. The supplied Off Line trace and retained screenshot do not establish why Blarglike and Cavebots lacked active confirmation.

**Confidence**

Medium-high for the Off Line mechanism: directly supported by implementation, trace decisions and the initial retained screenshot. The specific missing signal (OCR versus an active signature that was never learned/matched) and the later visual state are not confirmed because the supplied evidence does not include OCR provenance or retained screenshots for those intervals.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The evidence supports the existing V8.1 lifecycle confirmation and bounded recovery scope, whose roadmap acceptance remains open and blocks progression. No roadmap reassociation is justified by this investigation; this is a proposed classification only and does not alter the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The question is only partly resolved. Off Line’s retry exhaustion path and missing active confirmation signal are supported, but available artifacts do not identify whether fresh numeric HUD OCR failed to run, failed to recognize the text, or was rejected as stale; nor do they show the later gameplay screenshots needed to establish the visual basis for the evaluator score changes. The same causal explanation is not established for Blarglike or Cavebots.

**Proposed change**

For a future approved correction, ensure an agent-visible fresh active signal can confirm play when the frame contains a numeric HUD or clear gameplay scene, while retaining the existing freshness, episode-identity and terminal/overlay precedence checks. Also avoid spending the entire retry budget on repeated unchanged startup inputs: verify dispatch and observed transition, then yield to ordinary CPU play or use a bounded alternate public start action when retries fail. Preserve provenance for OCR and active-signature evidence in the trace so the signal path can be diagnosed.

**Regression test**

No tests or gameplay were run, per the read-only investigation request. Offline regression coverage should feed a captured Off Line active frame with fresh numeric HUD OCR and verify transition to active, verify stale or pre-dispatch OCR cannot confirm it, and verify three ineffective startup attempts do not leave the controller permanently unable to accept later valid active evidence. Benchmark acceptance requires the approved standard run to record an agent-visible active transition and bounded recovery for Off Line, plus positive active evidence for Blarglike and Cavebots; retain screenshots and OCR/signature provenance around each transition.

**Acceptance criteria**

V8.1’s documented acceptance requires lifecycle states distinguished from evidence, dispatched and verified lifecycle actions, and safe CPU play under uncertainty. Close this issue only after a valid benchmark shows positive active evidence yielding active state, bounded recovery yielding to gameplay, and the behavior is traceable to fresh agent-visible evidence. The current run does not satisfy that acceptance.

### V883-01 — Objective and indicator discovery starvation or validation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F8, F9

**Affected games**

All four games

**Evidence**

Previously observed and still open pending benchmark verification. Current V82-01 reports 0 valid objective-linked indicator discoveries out of 0; V82-02 through V82-10 have insufficient evidence. The run therefore does not establish indicator registration, reward attribution, learning influence, or objective/reward alignment.

**Source**

Read-only inspection of `data/experiments/V8.8.5/20261203_2048/episodes/*/trace.jsonl`, `results.json`, objective/indicator routing and validation in `harnesses/hybrid.py`, registration and attribution in `harnesses/rewards.py`, and V8.2 scope and acceptance in `docs/roadmap.md`. No gameplay was run and no files were changed.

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

In run `20261203_2048`, the trace records objective models for Asteroid Capitalist, Blarglike, and Off Line; their objective claims include public-instruction or screenshot provenance. Indicator discovery was routed repeatedly in all four episodes, but the results contain zero registered indicators and zero reward or learning-update records. Each of the 21 discovery attempts recorded a generic validation failure. No provenance-backed indicator or attributed reward affecting learning is demonstrated.

**Cause assessment**

Request starvation is not supported: discovery requests ran repeatedly. The confirmed failure is that none produced an accepted indicator. The artifacts do not preserve enough response detail to distinguish empty model proposals from proposals rejected by validation, so the underlying discovery failure is unresolved. Without registered indicators, the reward extraction, physical-dispatch attribution, and objective-reward learning path had no eligible input in this run.

**Confidence**

High that this run did not produce accepted indicators or demonstrate attributed reward learning. Medium that the issue is discovery-output/validation failure rather than starvation. Low on the specific cause because raw response contents and per-attempt proposed/rejected counts are unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The run confirms the V8.2 objective-indicator-to-reward-to-learning path produced no accepted indicator or learning evidence despite repeated discovery requests. V8.2 is the authoritative roadmap association. The specific discovery failure mechanism remains unconfirmed; this proposed classification does not modify the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

Raw model responses and per-attempt proposed/rejected counts are not available in the inspected artifacts, preventing confirmation of whether discovery responses were empty or invalid. Objective initialization is confirmed only in the episodes with persisted strategy.objectives records; the available evidence does not establish valid initialization across all four games.

**Proposed change**

Preserve per-request proposed count, each rejected indicator and its validation reason, accepted IDs, and objective/source-observation provenance in the trace. Use those records to determine whether the empty outcome comes from the model response or validation. Then correct the confirmed branch and ensure discovery can yield usable indicators for visible, measurable HUD or playfield progress; do not relax provenance or objective-ID validation. This is a proposed correction, not a register update.

**Regression test**

No tests or gameplay were run. Read-only evidence shows 21 discovery validation failures, zero accepted registrations, and no reward or objective-reward learning events in the supplied run artifacts.

**Acceptance criteria**

On a subsequent standard four-game run, record at least one valid objective model and one accepted, provenance-backed indicator in each game where a visible measurable indicator is available; report explicit empty-versus-rejected outcomes for every discovery request. For any attributed reward, verify its source measurement and objective, its link to a physical dispatch, and a corresponding applicable learning update; show zero duplicate updates. Preserve cases with no suitable visible indicator as explicit empty outcomes. Do not claim learning influence without the full provenance-to-update chain.

### V883-02 — Stale lifecycle OCR accepted across episodes

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

Previously observed in V8.8.3 and remains listed open in the supplied register. This run continues to show lifecycle problems, including Off Line recovery exhaustion, but supplies no direct evidence that stale OCR crossed episode boundaries or that the specific prior defect recurred.

**Source**

data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_off_line/trace.jsonl; harnesses/lifecycle.py (`_consume_ocr` and `observe`, especially episode, timestamp, and scene checks); supplied issue register. Read-only inspection; no gameplay run.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.5

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the current Off Line trace, lifecycle evidence repeatedly has `capture=None` and the scene id remains `20261203_2048_r01_off_line:0`. The startup decision at 0.2002 s treats the state as `title` with confidence 0.2 and dispatches Space. The next decisions record “waiting for physical lifecycle dispatch confirmation” and “bounded transition verification”; the episode summary records three start attempts, zero successful transitions, and 295.4021 s in `recovery_exhausted`. The trace’s proposal events are episode-local, but they do not directly prove how OCR from a different episode would be handled. In `harnesses/lifecycle.py`, `_consume_ocr` rejects a source whose non-null episode id differs from the current observation; `observe` also requires a certain capture timestamp and matching scene id before OCR can verify a transition. Thus the current source code contains cross-episode guards, while the run itself provides no direct stale-OCR acceptance/rejection event. The supplied prior register identifies the historical defect but does not supply its underlying evidence here.

**Cause assessment**

Current Off Line exhaustion is consistent with a separate lifecycle startup/transition failure: the run has no usable capture timestamp for lifecycle evidence, keeps classifying the fixed scene as title, and fails to confirm the start dispatch. It is not evidence of stale OCR crossing episode boundaries. Whether the runtime is rejecting actual cross-episode OCR in this run remains unconfirmed because no such source/decision pair is recorded.

**Confidence**

Medium for the separate cause being distinct from demonstrated stale OCR recurrence; high that the current trace does not establish a cross-episode OCR acceptance or rejection.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "V8.8.5 is the authoritative roadmap milestone for lifecycle correctness and evidence freshness, with F2/F7 explicitly listed. Source inspection supports guards against cross-episode OCR, but the current artifact cannot confirm their runtime behavior; the Off Line exhaustion is independently consistent with missing timestamped lifecycle evidence and failed start confirmation. This read-only proposal does not update the persistent issue register.", "roadmap_milestone": "V8.8.5", "severity": "high", "target_version": "V8.8.5"}

**Remaining uncertainties**

The issue supplied no source excerpt or prior investigation artifact, and the current run lacks a trace event showing OCR from another episode being presented and rejected. Therefore cross-episode behavior is not fully confirmed in live runtime evidence. Also, the exact reason Off Line startup evidence has `capture=None` cannot be isolated from these excerpts alone.

**Proposed change**

Keep the existing episode, capture-time, and scene identity checks as required acceptance gates. Instrument lifecycle evidence decisions with source episode id, observation id, capture timestamp validity, current episode id, and an explicit accept/reject reason so a cross-episode OCR result can be verified in a trace. Separately investigate Off Line startup confirmation: establish why lifecycle evidence has no capture timestamp and why only three start attempts yield no successful transition; use current-episode visual evidence to drive bounded retries and record the terminal reason without letting OCR decide across episode boundaries.

**Regression test**

Add a deterministic lifecycle regression that submits OCR tagged with episode A while observing episode B and asserts it cannot change state or confirm a dispatch; include matching-episode and stale-capture cases. For Off Line, validate from a saved or future controlled trace that lifecycle evidence carries a current-episode capture timestamp, that start dispatch confirmation is explicit, and that the agent either reaches active state or records a specific bounded failure reason.

**Acceptance criteria**

For the OCR defect: zero cross-episode OCR items accepted as lifecycle transition or dispatch-confirmation evidence across the regression cases, with each rejection reason recorded. For Off Line recovery: no unbounded retrying; every start attempt must link to current-episode evidence and a dispatch result, and the trace must show either a confirmed active transition or an explicit terminal failure reason. The supplied current trace does not satisfy the confirmation requirement for either behavior.

### V8.8.5-F2-01 — Lean-run screenshot references fail integrity checks

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F2, F8

**Affected games**

Asteroid Capitalist

**Evidence**

F2-01 fails screenshot availability and integrity. Supplied evidence lists distinct observations from the first 3.33 seconds of Asteroid Capitalist; the check explanation says screenshot references were decoded, but provides no count of invalid references or specific failure mode. F2-02 screenshot freshness passes for all 5,917 eligible samples.

**Source**

Supplied ABTI check F2-01 for run 20261203_2048

**Roadmap milestone**

V8.8

**Candidate future roadmap associations**

V8.8, V8.8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established by the supplied evidence; missing or undecodable screenshot references are implicated, but the failure mechanism is unspecified.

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

### V883-04 — Cavebots missed decision-boundary cause remains unmeasured

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

Previously observed in V8.8.3 with 73 missed boundaries. This run reports 79 missed decision boundaries in Cavebots; the supplied evidence does not include the phase spans or timing attribution needed to identify the dominant cause. Aggregate decision latency is 0.011543 seconds mean and 0.013914 seconds p95, while Cavebots decision latency is 0.025330 seconds mean and 0.145271 seconds p95.

**Source**

Read-only inspection of data/experiments/V8.8.5/20261203_2048/episodes/20261203_2048_r01_cavebots/trace.jsonl (missed-boundary records and decisions 1330–1395); tools/abti/scheduling.py (boundary-to-phase overlap method); docs/roadmap.md (V8.8.3 and V8.8.5 scope). No gameplay was run and no files were changed.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.5

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the Cavebots trace, the 79 missed boundaries overlap recognition on 46 ticks and CPU selection on 33 (79/79 attributed; no other phase). Across decisions 1330–1395, CPU selection averaged 0.1557 s (p95 0.2061 s; 11 above 0.2 s), visual recognition averaged 0.1442 s (p95 0.1910 s; one above 0.2 s), and total hybrid processing averaged 0.3009 s (p95 0.3964 s; maximum 0.4094 s). Thus the 0.2 s decision cadence is regularly exceeded by the combined sequential phases. The flagged event at step 1340 records a preceding hybrid total of 0.20404 s, with 0.184732 s in visual recognition and 0.018626 s in CPU selection. The provided screenshot reference is an initial-state frame, so it does not document the flagged interval.

**Cause assessment**

The repeated misses arise from hybrid decision processing routinely exceeding the 0.2 s cadence. Recognition accounts for the largest number of boundary overlaps (46 versus CPU's 33), but the evidence does not support attributing the repeated misses to recognition alone: both CPU selection and recognition take substantial sequential time, and their combined duration is above cadence for most inspected decisions.

**Confidence**

High that cumulative CPU-selection plus visual-recognition time explains the repeated misses; moderate that recognition is the single leading phase because it overlaps the largest number of missed ticks. This is overlap attribution, not an isolated phase-removal experiment.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The question is answered from persisted phase spans, but the repeated misses remain unresolved as a performance issue requiring corrective work and matched validation. V8.8.3 explicitly leaves Cavebots measured latency awaiting benchmark evidence. V8.8.5's authoritative scope covers lifecycle correctness and ABTI evidence reliability; it does not support assigning this performance issue to that milestone.", "roadmap_milestone": "V8.8.3", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace establishes overlap and phase duration association, not a counterfactual causal contribution for each phase. The supplied screenshot does not cover the flagged interval. No persistent issue register was changed.

**Proposed change**

Treat the measured bottleneck as combined CPU selection and visual-signature recognition. Profile and reduce both phases, prioritizing the larger recognition boundary-overlap share; preserve separate per-phase spans and report phase duration versus the 0.2 s tick so future results distinguish overlap from duration contribution. V8.8.5's supported scope is lifecycle correctness and ABTI evidence reliability, not a performance correction.

**Regression test**

For a subsequent authorized benchmark, report all Cavebots missed ticks by phase overlap and per-phase duration distributions. Validate the suspected cause by comparing a same-configuration Cavebots run with phase timings before and after targeted CPU/recognition optimization; no missed boundaries is the expected acceptance criterion.

**Acceptance criteria**

A subsequent matched Cavebots benchmark records phase spans for every decision and reports missed-boundary counts and per-phase duration mean/p95/max. The performance correction is accepted when the episode has zero missed boundaries at the 0.2 s cadence; otherwise the remaining overlaps are quantitatively attributed.

### V8.8.5-R06-01 — Inference or response parsing failures occur during episodes

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

R-06 warns that inference failure, unexpected cancellation, or response parsing failure occurred. Evidence includes one event in Asteroid Capitalist, one in Blarglike, and multiple events at approximately 301.61 seconds in Cavebots. The check does not distinguish failure type; the aggregate records 93 model calls, 0 execution errors, and 0 decision timeouts.

**Source**

Supplied ABTI check R-06 and benchmark metrics for run 20261203_2048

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

Unknown from the supplied evidence; inference failure, cancellation, and parsing failure remain unseparated.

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

### V81-03 — Per-game score regressions against compatible reference

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots

**Evidence**

The compatible V8.8.4 comparison shows Cavebots falling from 0.225 to 0.153333 (delta -0.071667); other games improved or remained above their V8.8.4 scores. The overall aggregate fell from 0.070969 to 0.063823. A separate historical-context comparison shows larger drops on Cavebots and Asteroid Capitalist, but is not capability-compatible. The single-run evidence does not establish cause.

**Source**

Supplied reference comparisons, regressions, and issue register entry V81-03

**Roadmap milestone**

V8.1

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

Not established. The compatible comparison isolates a Cavebots regression, but does not identify a behavioral cause; the V8.1b comparison is contextual only.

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
