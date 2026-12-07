# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (3), INVESTIGATION (3)

**Counts by severity**

high (6), medium (4)

**Counts by target version**

Unresolved (4), V10 (1), V8.1 (1), V8.2 (1), V8.8.7 (1), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V10-02 — Spatial model has no confirmed player identity evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F8

**Affected games**

Off Line

**Evidence**

S-01 confirms 297 spatial updates and public-observation provenance but explicitly does not establish visual accuracy. S-02 reports zero confirmed identity observations across 264 physical input events. This is one custom 60-second game subset and cannot establish cross-game transfer.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0641/episodes/20261207_0641_r01_01_off_line_off_line/trace.jsonl and retained screenshots frame-000000208.jpg and frame-000000512.jpg; harnesses/cpu/spatial.py identity-correlation and navigation gates; harnesses/hybrid.py spatial input/entity wiring and trace emission; docs/roadmap.md V10 acceptance and remaining gate.

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10

**Target version**

V10

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the retained Off Line trace, 297 spatial.world_state updates were emitted and 264 physical input events were recorded. Spatial outputs repeatedly report player_track_id=null, player_identity_confidence=0.0, player_identity_provenance=insufficient_input_motion_evidence, and navigation_suggestion_available=false. Early updates include title-screen observations; later retained screenshots show active play, including a black square on the green line and blue and orange squares. The trace records entity counts, but no confirmed player identity, kinematic entities, or navigation path. These screenshots are sparse and are not annotated accuracy fixtures.

**Cause assessment**

Not established. The implementation correlates tracked entity motion with recent confirmed inputs and only exposes a player identity after accumulating input-motion evidence. The run shows that this evidence threshold was not reached, but without annotated detections and synchronized input-to-frame labels it cannot establish whether the cause is missed/poor entity detections, ambiguous or weak motion responses, input timing/association, or correlation logic. Screenshot appearance alone cannot validate identity accuracy.

**Confidence**

High that this run produced no confirmed player identity or navigation path; low on the underlying technical cause. Cross-game transfer is not established.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F3", "F8"], "justification": "The evidence confirms the requested spatial capability produced no confirmed player identity or navigation path in this run, while the authoritative roadmap assigns spatial understanding and world modelling to V10 and explicitly leaves gameplay effectiveness open. No defect root cause is established, so retain the capability-gap classification and V10 association; this proposal does not modify the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10"}

**Remaining uncertainties**

The retained screenshots are sparse, unannotated frames. No synchronized annotated fixture was available to verify that the apparent player was detected or that its movement followed confirmed input. The single custom 60-second game subset cannot establish cross-game generalization. Investigation is therefore incomplete on visual accuracy and causal root cause; no gameplay was run and no files were modified.

**Proposed change**

Before changing the correlation algorithm, create annotated, timestamp-aligned Off Line fixtures that label the player and other visible entities, their tracks across frames, camera motion, and confirmed input dispatches. Use them to separate detector/association errors from input-response correlation failures; then correct the failing stage and retain source observation and dispatch provenance in the evaluated outputs. Extend validation to a held-out game before claiming transfer.

**Regression test**

Against annotated multi-game fixtures, measure player-identification precision/recall and ID stability, input-motion correlation accuracy and delay, entity tracking precision/recall, and navigation path validity/cost. Require a confirmed player track with confidence at or above the runtime 0.6 navigation gate, and validate that generated paths use observed traversable cells and visible targets. Confirm at least one retained benchmark artifact provides matching trace-backed identity/path evidence; do not use evaluator-only state.

**Acceptance criteria**

V10 acceptance remains open. A measurable pass requires annotated multi-game fixture results for player identity and tracking, a trace-backed source-grounded player track and validated navigation output in a retained gameplay artifact, controller replay safety/effectiveness checks, and held-out transfer evidence, as specified by the roadmap. This run does not meet those criteria.

### V81-05 — Lifecycle confirmation and recovery remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; historical register scope: all four games

**Evidence**

Current S-02 found zero confirmed player identity observations despite 264 physical input events; R-11 has no lifecycle samples across 298 decisions. Historical register evidence reports unresolved lifecycle confirmation and recovery exhaustion. This one-game run does not establish the broader historical issue's resolution.

**Source**

Read-only inspection of the supplied run’s Off Line trace and retained screenshots, `harnesses/lifecycle.py`, `docs/roadmap.md` V8.8.9, and the supplied V81-05 register excerpt. Relevant artifacts: `episodes/20261207_0641_r01_01_off_line_off_line/trace.jsonl`, screenshots `frame-000000008.jpg` and `frame-000000108.jpg`.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3, V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, observation 8 classified the title and dispatched Space at 0.6 s. The next recorded decision still classified the screen as title and skipped input, citing “waiting for physical lifecycle dispatch confirmation.” Later lifecycle evidence repeatedly says “no positive gameplay or lifecycle evidence”; its source captures are marked timestamp-uncertain. Yet the retained screenshot at frame 108 shows the active playfield, and evaluator-only scores rise to 28 by 5.2 s. This supports that gameplay became active, but does not show the agent confirming it. The current run has no lifecycle samples, so recovery attempts and bounded recovery cannot be verified. In `harnesses/lifecycle.py`, confirmation requires a valid, certain post-dispatch capture; recovery is capped at three attempts with a one-second retry backoff and a five-second ownership limit.

**Cause assessment**

The strongest supported explanation is an evidence-timing gap: the runtime records captures as timestamp-uncertain, while lifecycle confirmation requires a certain capture ordered after dispatch. This prevents the lifecycle manager from accepting the visible transition as confirmation. The retained trace lacks lifecycle samples, so the cause of the missing telemetry and actual recovery behavior remain unconfirmed.

**Confidence**

Medium for the lifecycle confirmation failure mechanism; low for whether bounded recovery works at runtime. The screenshot and score progression establish active play in this Off Line episode, but not agent-visible confirmation. This one-game run cannot resolve the historical four-game issue.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The trace shows input and subsequent visual activity but no lifecycle confirmation or lifecycle telemetry, leaving bounded recovery unverified. The authoritative roadmap identifies V8.8.9 lifecycle confirmation work and says gameplay validation is pending. Evidence from one Off Line episode does not resolve the historical four-game blocker.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The retained run does not establish why observation timestamps are uncertain, whether the lifecycle retry path was exercised, or whether recovery was bounded in the other affected games. The classification is an investigation proposal only; no persistent register or roadmap was changed.

**Proposed change**

Preserve reliable capture-to-dispatch ordering in the official runtime observation metadata, or add a safe confirmation path using fresh, ordered post-input frames when monotonic capture time is unavailable. Ensure lifecycle decisions and recovery attempts are emitted to the authoritative trace so runtime recovery can be assessed.

**Regression test**

No tests or gameplay were run. The existing implementation defines bounded recovery as three attempts, one-second backoff, and a five-second ownership limit; this inspection could not confirm those bounds are observed in gameplay.

**Acceptance criteria**

On a successful four-game benchmark, capture fresh post-input observations and record lifecycle state, ownership, recovery attempts, and outcomes. Show positive active evidence produces active state; applicable visible recovery instructions produce no more than three attempts with at least one second between retries and return control within five seconds; uncertain evidence permits ordinary CPU decisions. Retain the per-game trace and screenshots as evidence.

### V887-01 — Objective indicator measurement and reward learning remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line; historical register scope: all four games

**Evidence**

V82-01 reports zero valid objective-linked indicator discoveries; V82-02–V82-10 have no measurements, rewards, attribution, learning updates, or offline alignment pairs. Historical register evidence records this pipeline as unresolved.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0641/episodes/20261207_0641_r01_01_off_line_off_line/trace.jsonl` around lines 1458–1475 and 4259–4260; `docs/abti-issues.md` V887-01; `docs/roadmap.md` V8.2 and classification guidance. No gameplay run or file changes.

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

In the sole 60-second Off Line episode, the objective-understanding request completed at 23.45s, committed an objective at 23.61s, and adapted with `objective_model_present=true` but `indicator_definitions_proposed=0` (trace lines 1458–1475). An `indicator_discovery` request was routed at 54.6s, near episode end; the trace ends before a matching response or outcome. No indicator discovery, measurement, reward, attribution, or objective-reward learning events appear. The run has no retained screenshots listed in the supplied issue evidence. The historical issue register records the capability as implemented but gameplay verification pending.

**Cause assessment**

Not established. This run shows two immediate gaps: objective understanding proposed no indicator definitions, and the later indicator-discovery request has no recorded completion. It cannot distinguish whether the complete pipeline fails in discovery, visual extraction, action attribution, or learning.

**Confidence**

High confidence that the investigated run does not demonstrate the end-to-end pipeline; low confidence about the underlying failure mechanism.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The V8.2 objective-reward association is explicitly supported by the authoritative roadmap, while this run lacks end-to-end evidence and does not establish which stage causes the gap. This is a proposed classification only; it does not change the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The late indicator-discovery request may have completed outside the persisted trace, but no matching response or terminal event is present here. No screenshot evidence was available to verify visible indicator regions or extraction feasibility. The single-game, 60-second run also cannot resolve the historical all-four-games scope.

**Proposed change**

Preserve the existing V8.2 implementation and investigate with a complete authorized run that records the indicator-discovery response and its provenance, fresh-observation measurements, reward events, physical-dispatch attribution, and learning updates. If objective understanding yields no usable indicator, record an explicit discovery/validation outcome and continue to indicator discovery when eligible, rather than treating objective commitment alone as pipeline success.

**Regression test**

Run the existing V8.2 objective-reward path through a complete Off Line episode with retained screenshots for the relevant fresh observations. Reconcile each stage by objective ID, indicator ID, observation ID, reward-event ID, dispatched execution ID, and candidate ID. No gameplay was run in this investigation.

**Acceptance criteria**

At least one complete run must contain a valid objective-linked indicator discovery; at least two ordered measurements from fresh, referenced observations with finite values, confidence, timestamps, and source regions; a change/reward event linked to those measurements; attribution to an eligible physical dispatch; and exactly one applied learning update linked to the attributed reward and candidate. Confirm evidence in the trace and screenshots. If any stage is not exercised, retain the issue as unresolved.

### V887-04 — Strategic objective and actionable guidance initialize slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line; historical register scope: all four games

**Evidence**

E-05 reports a 10.03-second objective request delay, 23.41-second validated objective delay, and 23.41-second actionable guidance delay, exceeding the supplied 2-, 15-, and 20-second targets. The first recorded objective was at 23.61 seconds.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0641/episodes/20261207_0641_r01_01_off_line_off_line/trace.jsonl`, `harnesses/hybrid.py` request selection and objective-understanding prompt, `docs/roadmap.md` V8.8.7, and the supplied E-05 results. No gameplay or file changes.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.8.7, V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the retained Off Line trace, `objective.provisional` appears at 0.4 s, before the first decision. At 0.4 s the scheduler routes `lifecycle_recovery`; objective understanding is not routed until 10.4 s. The objective request is therefore delayed about 10 seconds by startup request selection. E-05 then records 23.412 s to validated objective and 23.412 s to actionable guidance, implying about 13.0 seconds between request routing and validation. The supplied trace excerpt does not include the objective request’s terminal/model lifecycle events, so the inference-side delay cannot be apportioned further. The request prompt asks for both an objective model and initial guidance. The authoritative roadmap has V8.8.7 for early objective initialization and guidance management; V12 is not supported by the inspected roadmap text for this issue.

**Cause assessment**

Two distinct delays are indicated: startup scheduling gives lifecycle recovery precedence over the first objective-understanding request, and the subsequent objective request takes roughly 13 seconds to produce validated objective and guidance. The precise cause of that latter interval is unconfirmed because the relevant request terminal and inference events were unavailable in the inspected evidence.

**Confidence**

Medium for lifecycle-priority scheduling as the cause of the request delay; low for the cause of the request-to-validation delay.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F5"], "justification": "The measured request, validated-objective and guidance delays exceed the issue’s stated thresholds. V8.8.7 explicitly covers provisional objective initialization, early validated objective scheduling and durable guidance; this is a proposed association, not a persistent register update.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

The supplied evidence does not include objective-request completion and validation events or the precise model timing path, so the roughly 13-second post-routing interval’s cause remains unresolved. The inspected detailed trace is for the current Off Line episode; the supplied per-game metrics show no corresponding E-05 timings for the run-id-named episode. Historical all-four-game scope was not independently verified.

**Proposed change**

Ensure the initial objective-understanding request is routed within 2 seconds of the first informative observation even when lifecycle recovery is also required, while retaining lifecycle recovery handling. Preserve the provisional objective before first decision. Instrument the objective request with queued, inference-started, inference-completed, validation and guidance-ready timestamps and terminal outcomes so any remaining latency can be attributed.

**Regression test**

In deterministic scheduler tests, combine an initial lifecycle-recovery request with an uninitialized objective and assert objective routing within 2 seconds without losing lifecycle recovery. Add a delayed-response fixture that checks request-to-inference and inference-to-validation timing are separately recorded. On the next authorized benchmark, measure E-05 against request ≤2 s, validated objective ≤15 s and actionable guidance ≤20 s from first informative observation.

**Acceptance criteria**

E-05 passes on each attempted episode: provisional objective precedes the first decision; objective request is routed within 2.0 s, validated objective within 15.0 s, and actionable guidance within 20.0 s of the first informative observation. Trace timestamps reconcile each stage and identify failed, delayed or missing terminals. Validate scheduling with regression tests and runtime thresholds with an authorized benchmark.

### V889-03 — Discovered objective indicators receive no measured rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line; historical register scope: all four games

**Evidence**

The current run records zero indicator discoveries and zero measurements, rewards, or learning updates. This is consistent with the previously observed issue, but the current artifact does not identify the failure stage or establish that earlier corrections regressed.

**Source**

Current run 20261207_0641: V82-01–V82-10; supplied docs/abti-issues.md entry V889-03

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established by the supplied evidence.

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

### V889-05 — Tactical recommendations lack dispatch and outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line; historical register scope: all four games

**Evidence**

T-05 reports 129 recommendations, 29 changed CPU decisions, zero dispatched recommendations, and zero attributed outcomes. T-04 reports 130/130 successful requests and recommendation p95 age 0.81 seconds, so request success and freshness do not establish gameplay influence or effectiveness.

**Source**

Current run 20261207_0641: T-04, T-05; supplied docs/abti-issues.md entry V889-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.9, V10

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The trace provides no dispatch or attributed outcome evidence; the cause is not established.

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

### V10-03 — Benchmark profile does not meet the standard four-game configuration

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line only; standard suite also requires Asteroid Capitalist, Blarglike, and Cavebots

**Evidence**

B-01 fails because the run contains only Off Line, whereas the declared expected game set has four games. Configuration specifies a custom subset, one 60-second episode, and benchmark profile label V10.2; V10.2 is not an authoritative roadmap milestone. Scores and reference comparisons are therefore contextual, not version acceptance evidence.

**Source**

Current run 20261207_0641: B-01, B-04; supplied docs/roadmap.md standard benchmark requirements

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run was configured as a custom one-game 60-second subset rather than the standard four-game benchmark.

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

### V10-04 — Macro compilation and acceptance are not demonstrated

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Off Line

**Evidence**

Three macros were generated and validated; all three had typed compilation success, but compilation successes and accepted macros were zero. Two were rejected as scene or episode invalid and one for failed applicability conditions. No macro execution failure was recorded.

**Source**

Current run 20261207_0641: T-03 trace-writer metrics

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V10, V11

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Observed rejections cite invalid scene/episode or failed applicability; the evidence does not establish a compiler defect or a shared underlying cause.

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

### V10-05 — Strategic guidance has no observed progress association

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Off Line

**Evidence**

E-06 reports 181 applicable guidance events and zero guidance-followed-by-attributed-progress associations; 32 sampled associations contain no objective progress events. The check describes temporal association, not causal effectiveness. The 60-second custom run and absent objective measurements limit interpretation.

**Source**

Current run 20261207_0641: E-06, V82-01–V82-10

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.7, V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; progress measurement is absent, so lack of association does not distinguish ineffective guidance from missing progress evidence.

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

### V889-04 — Inference lifecycle has an unmatched request

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

Off Line; Off Line; historical register scope: all four games

**Evidence**

R-07 reports six requests and five responses, with one request missing a response or inference terminal. It was not pending beyond the episode-end grace period. R-06 has insufficient lifecycle evidence to classify this as an inference failure.; Current R-12 reports no accounting faults and reconciles 298 CPU opportunities, 247 dispatched actions, 242 completed actions, and 245 effective actions. Historical register records prior ABTI opportunity, tactical influence, and cancellation-accounting defects as corrected offline; this run does not independently validate all historical accounting paths, while T-05 still lacks tactical dispatch/outcome evidence.

**Source**

Current run 20261207_0641: R-06, R-07; supplied docs/abti-issues.md entry V889-04 is a distinct historical accounting issue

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

Unresolved: request termination or trace correlation may be missing; the evidence does not distinguish them.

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
