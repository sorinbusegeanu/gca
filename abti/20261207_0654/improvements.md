# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (13), INVESTIGATION (4)

**Counts by severity**

critical (3), high (14), medium (5)

**Counts by target version**

Unresolved (2), V8.1 (4), V8.8.3 (4), V8.8.6 (3), V8.8.7 (4), V8.8.9 (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games historically; Off Line in this run

**Evidence**

Off Line spent 54.2 of 59.4 lifecycle seconds uncertain (91.2%); E-01 warns. The run has no active gameplay time and reports no recovery state. Historical register evidence includes absent active confirmation and recovery exhaustion.

**Source**

Read-only inspection: `data/experiments/V10.2/20261207_0654/episodes/20261207_0654_r01_01_off_line_off_line/trace.jsonl` (startup evidence at sequence 8; first Space dispatch at 16; subsequent uncertainty and CPU decisions); `harnesses/lifecycle.py` (post-dispatch confirmation, timestamp checks, and recovery-state selection around lines 1685–1873). Roadmap association checked in `docs/roadmap.md` V8.1 acceptance and blocker notes (lines 271 and 512).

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

In Off Line episode `gga-1:off_line`, the first lifecycle evaluation at 0.4 s identifies `title` using the public Space-start instruction. It dispatches Space at 0.6 s. The next sampled decision at 0.6 s still says `title` and explicitly records “waiting for physical lifecycle dispatch confirmation”; that decision skips input. By 11.4 s, the lifecycle is `uncertain`, with evidence “no positive gameplay or lifecycle evidence.” Thereafter saved decisions continue reporting uncertainty and CPU actions execute despite it. The trace has no active state, no recovery state, and no recognized visual signatures. The lifecycle evaluator requires a certain post-dispatch capture or positive source-grounded gameplay evidence to confirm active; this trace marks observation capture timestamps uncertain. The episode's score resets and increments are evaluator-only and cannot establish agent-visible gameplay. I could not confirm whether post-input confirmation works in a compatible saved run: the supplied V9 Off Line reference records lifecycle recovery evidence, but the inspected trace did not establish a post-input active transition. The supplied prior register says historical post-dispatch verification tests exist, but their test outcomes do not establish behavior in a compatible gameplay run.

**Cause assessment**

The immediate trace-level cause is that agent observations carry uncertain capture timestamps. The evaluator therefore cannot establish that current visual or activity evidence occurred after the dispatched Space input, so it withholds active confirmation. The sparse diagnostic evidence available does not establish why capture timestamps are uncertain in this run, nor whether missing active evidence is due to capture timing, lack of a recognized visual signature/HUD, or both. Recovery was not entered because lifecycle evaluation stayed uncertain without a recognized applicable recovery cue; CPU fallback was permitted and continued.

**Confidence**

High for the observed lifecycle gating and dispatch/uncertain-capture sequence; low for the upstream cause of timestamp uncertainty. Confirmation in a compatible run remains unavailable.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap explicitly retains V81-05 lifecycle progression as a V8.1 blocker until benchmark validation demonstrates lifecycle acceptance. No supported later milestone association was found.", "roadmap_milestone": "V8.1", "severity": "critical", "target_version": "V8.1"}

**Remaining uncertainties**

The compatible-reference artifact did not provide sufficient trace evidence to verify active confirmation after input. Cause of uncertain capture timestamps and whether agent-visible playfield evidence was otherwise sufficient remain unresolved. This proposal does not change the persistent issue register.

**Proposed change**

Instrument and repair the official runtime observation timestamp path so lifecycle decisions can determine whether each capture followed a physical dispatch; preserve conservative rejection of stale/pre-dispatch evidence. In an offline trace replay or targeted compatible benchmark, verify that fresh, certain post-Space evidence advances title to active; verify explicit applicable recovery evidence reaches bounded recovery; retain ordinary CPU action when evidence stays uncertain. No files were changed and no gameplay was run.

**Regression test**

No tests or gameplay were run, as requested. Measurable acceptance: in a compatible saved or authorized benchmark trace, at least one fresh, certain post-dispatch Off Line observation produces an active transition; applicable visible recovery instructions produce bounded recovery; absent positive evidence leaves state uncertain while CPU decisions remain enabled. Record dispatch-to-confirmation latency and lifecycle state duration. This issue's acceptance is not confirmed by the inspected artifacts.

**Acceptance criteria**

Incomplete: the trace supports the lifecycle failure mechanism but does not identify why timestamps are uncertain or prove post-input confirmation in a compatible run. Preserve these partial findings; do not close the issue.

### V889-01 — Stagnation ends CPU action trials and repeatedly cancels execution

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games historically

**Evidence**

The register records 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations in historical run A, with code correction and live confirmation pending. This run reports zero action execution cancellations among terminal executions and 29 completed programs, but does not provide trial-end evidence to confirm the specific correction.

**Source**

Current trace: `data/experiments/V10.2/20261207_0654/episodes/20261207_0654_r01_01_off_line_off_line/trace.jsonl` (sequences 349–357). Implementation: `harnesses/cpu/adaptive_explorer.py` around lines 1192–1255. Roadmap scope: `docs/roadmap.md`, V8.8.9 section. Historical comparison: V9 traces under `data/experiments/V9/20261206_local-score-validation2/episodes/`.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The current V10.2 off_line trace still records dispatched CPU trials ending with `sustained_stagnation`: 10 such ends among 132 trial ends, including sequence 356 at 6.8 s (0.809 s actual duration, dispatch confirmed). The same episode has no terminal action.execution events marked cancelled/canceled/interrupted/terminated. The V9 reference traces also contain stagnation-driven trial ends; they are not evidence that the correction is complete. The 0.8-second episode screenshots were not needed to establish the recorded termination reason.

**Cause assessment**

The implementation still maps sustained stagnation to a trial interruption once recovery is active and elapsed time reaches 0.8 seconds (`harnesses/cpu/adaptive_explorer.py`, around lines 1192–1193), then ends the trial and requests input release around lines 1252–1255. This conflicts with V8.8.9’s stated scope to defer stagnation-driven termination to unified action arbitration. Current evidence does not show that this trial termination cancels an execution; no canceled terminal execution was recorded in the inspected episode.

**Confidence**

High that stagnation still prematurely ends CPU trials; moderate that execution cancellation is absent in the inspected current episode only. The single current episode cannot establish behavior across all games.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "Current trace evidence contradicts the claimed correction: dispatched trials continue to end due to sustained stagnation. The authoritative roadmap explicitly associates the correction with V8.8.9 and F7/F9.", "roadmap_milestone": "V8.8.9", "severity": "critical", "target_version": "V8.8.9"}

**Remaining uncertainties**

Cancellation absence is confirmed only for the inspected current off_line episode, not all games. This read-only investigation does not alter the persistent issue register. Memory used for project context: MEMORY.md:128-136.

**Proposed change**

Keep the active dispatched trial and held input through stagnation assessment; route stagnation to candidate reassessment/arbitration without ending the trial or releasing execution unless another explicit interruption condition applies. Preserve cancellation reason and trial/execution correlation in trace evidence.

**Regression test**

For retained compatible traces, count dispatched trials ended with `sustained_stagnation` and terminal execution cancellations separately. In the inspected current episode the counts are 10 stagnation trial ends and 0 canceled terminal executions. After correction, use a compatible benchmark trace to verify stagnation alone causes zero trial ends and zero execution cancellations, while explicit rejection, regression, threat, objective change, or maximum-duration conditions still terminate as designed.

**Acceptance criteria**

A compatible multi-game trace demonstrates that stagnation-only observations do not prematurely end dispatched CPU trials or cancel their execution; trial identity and held input persist through arbitration. Report stagnation-only trial-end and cancellation counts as zero, with all explicit interruption cases separately attributable. Current evidence does not meet this acceptance.

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games historically; Off Line in this run

**Evidence**

This run spent 91.2% of lifecycle time uncertain and reported zero active gameplay seconds. Historical register evidence records the same unresolved lifecycle problem despite interactive inputs.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0654/episodes/20261207_0654_r01_01_off_line_off_line/trace.jsonl and screenshots/frame-000000108.jpg; harnesses/lifecycle.py (official_frame_order/feature_valid logic and positive_is_current confirmation gate); retained trace samples under data/experiments/V9/20261206_local-score-validation2 and data/experiments/F02-20261205-startup-repaired-r2. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.1

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

The retained Off Line screenshot at 5.4 s (frame 108) shows a score HUD, green playfield line, player marker and hazards. A Space keydown was physically dispatched at 0.6 s. At 5.6 s, lifecycle.evidence changed title→uncertain and recorded “no positive gameplay or lifecycle evidence.” That evidence and the later source recognitions retain capture_timestamp_uncertain=true. The lifecycle trace contains no transition to active. In the current implementation, feature_valid can accept ordered official GGA frames despite uncertain wall-clock timestamps, but the final positive_is_current gate independently requires not capture_uncertain. OCR confirmation also requires a certain timestamp. Thus ordered post-input visual evidence cannot pass the final gate for these frames. The retained V9 and F02 traces likewise show no active confirmation in the inspected samples; they do not establish a successful retained-evidence case.

**Cause assessment**

A provenance-policy mismatch: VisualLifecycleManager recognizes authoritative official frame ordering as sufficient for feature_valid, but the final active-state confirmation still rejects the same observation whenever capture_timestamp_uncertain is true. OCR and visual lifecycle labels are also filtered on timestamp certainty. Consequently, post-input evidence can be available and frame-ordered yet remain unusable to confirm active gameplay.

**Confidence**

High for the code-path mismatch and the observed Off Line failure. Retained artifacts do not establish whether other evidence combinations can confirm active gameplay successfully; no confirmation was found in the inspected reference samples.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "V8.1 explicitly covers visual lifecycle and its roadmap record says lifecycle confirmation remains an ABTI issue, supporting the functional association. The authoritative roadmap does not assign this correction to a target version, so target_version remains Unresolved. The confirmed gate mismatch can prevent lifecycle from recognizing gameplay despite visible post-input play, which supports a high-severity progression block; the evidence does not support retaining critical severity.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace does not preserve lifecycle feature metrics for every frame, so it cannot establish which visual activity thresholds were met or prove that the two-frame confirmation branch would otherwise have fired. The supplied 5.4-second screenshot is direct visual evidence of gameplay, but the investigation cannot establish whether every visually active frame met the runtime's internal activity thresholds. Retained reference samples inspected here do not provide a successful active-confirmation case; broader confirmation behavior remains unverified.

**Proposed change**

Use one explicit trusted-ordering predicate for official GGA observations—validated episode identity, frame number/order and finite capture receipt time—and apply it consistently to post-dispatch confirmation eligibility, including the final positive_is_current gate. Preserve the uncertainty flag as provenance; do not treat it as a trustworthy wall-clock timestamp. Require evidence to be newer than the dispatched input and keep the existing distinct-frame/gameplay-evidence safeguards.

**Regression test**

No tests or gameplay were run, per the read-only investigation scope. Validate the correction with deterministic retained-frame cases: uncertain wall-clock timestamps plus valid ordered official frames and two distinct post-input gameplay frames should confirm active; stale/pre-dispatch frames, wrong episode/scene, duplicate frames, and explicit title/terminal overlays should not. Also evaluate one retained benchmark artifact with the corrected logic without rerunning gameplay.

**Acceptance criteria**

For an episode with valid ordered official frames, post-input gameplay confirmation transitions lifecycle to active within two distinct qualifying frames after physical dispatch, and records the source frame IDs and dispatch relation. For stale, duplicate, cross-episode, pre-dispatch, or terminal/title evidence, active confirmation remains blocked. Report the resulting lifecycle transition from a retained-artifact replay; do not infer acceptance from configuration alone.

### V81-06 — Recognized rejection cues do not yield verified penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots historically; no rejection cues in this run

**Evidence**

The register records historical recognized rejection matches without penalties. This run recorded zero action rejections, so it provides no new onset-to-penalty evidence.

**Source**

Supplied issue register; run 20261207_0654 per_game.action_rejections and E-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical attribution/penalty chain was absent; current behavior remains unverified because no qualifying cue occurred.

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

### V883-01 — Objective and indicator discovery does not reach validated measurement and reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games historically; Off Line in this run

**Evidence**

This run has zero objective reward events, indicator measurements, attributed rewards, or learning updates (V82-01–V82-10); it records 61 evaluator score samples. The register records prior discovery/validation failures and pending live verification.

**Source**

data/experiments/V10.2/20261207_0654/episodes/20261207_0654_r01_01_off_line_off_line/trace.jsonl, events 592–1703 (objective request/response/commit and following scheduler); data/experiments/V9/20261206_local-score-validation2/episodes/20261206_local-score-validation2_r01_off_line/trace.jsonl (lifecycle-based measurement skips); harnesses/hybrid.py (strategic request and indicator handling); docs/roadmap.md, V8.2.

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the supplied V10.2 Off Line trace, an objective_understanding request was routed at 10.4 s and returned at 26.9 s. It produced a model and two component-validation failures (sequences 1678–1679), then an objective model was initialized and strategic guidance influenced a decision (1683–1700). The model proposed zero indicator definitions (1677). No indicator_discovery request or capability.indicator_discovery, reward measurement, attributed reward, or objective-reward learning event occurs in this episode. A separate entity_discovery request completed at 27 s; the run therefore has live model responses, contrary to interpreting the supplied blank inference_lifecycle summary as no inference. The V9 Off Line reference contains reward.measurement_skipped events citing lifecycle_state_not_applicable:title, but this does not confirm reward learning in the current run.

**Cause assessment**

The current run stops before indicator discovery: validated objective handling did not result in any indicator definitions, and the scheduler routed entity_discovery next. Without registered indicators, measurement, reward attribution, and the associated learning update had no input. The trace does not establish why indicator discovery was skipped, nor whether a compatible run produces learning updates. Objective initialization also took 26.6 s after the first informative observation, and lifecycle remained uncertain; those conditions may affect measurement eligibility but do not prove a later-stage failure here.

**Confidence**

High that the supplied live episode stopped before indicator discovery and therefore had no downstream reward/learning evidence. Low on the reason discovery was skipped and on whether learning works in a compatible run.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The evidence confirms a current objective-to-indicator handoff gap before measurement and reward learning, which falls within V8.2 objective-aligned reward extraction. The current correction target remains V8.8.3; the live trace does not support classifying a later attribution or learning-stage defect.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.3"}

**Remaining uncertainties**

The investigation question's compatible-run clause remains unresolved: neither this V10.2 trace nor the inspected Off Line reference establishes a complete learning update. The specific reason indicator_discovery was not routed after objective commit is also not established. Persistent issue-register state is unchanged.

**Proposed change**

Trace and diagnose why, after objective_model commit, the scheduler does not route indicator_discovery; preserve the objective-linked indicator proposal and its source provenance through validation and registration. Then verify the existing extraction-to-attribution-to-learning path with a compatible trace. The current evidence does not support prescribing a specific code change beyond restoring and exposing that missing transition.

**Regression test**

No tests or gameplay were run, per the read-only investigation constraints. Confirmation requires an authorized compatible run whose trace shows, in order, an objective-linked indicator discovery and registration, a valid measurement, an attributed reward referencing physical dispatch, and a corresponding learning update. Inspect scheduler eligibility/outcome events at each transition.

**Acceptance criteria**

At least one compatible retained run must show the ordered objective → indicator registration → valid measurement → physically attributed reward → applied learning update chain with correlated request, observation, indicator, execution and candidate identities. All stages must use agent-visible evidence and exclude evaluator-side score data. Report any lifecycle-based skips with their reasons. This is a proposed measurable gate, not an acceptance achieved by the current run.

### V883-02 — Lifecycle evidence may be stale across episodes

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line; cross-game runtime

**Evidence**

The register records the stale cross-episode OCR defect and its code-level correction, with benchmark verification pending. This run's lifecycle uncertainty is consistent with unresolved lifecycle validation but does not specifically demonstrate stale OCR reuse.

**Source**

Supplied issue register; run 20261207_0654 E-01

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical cause was cross-episode lifecycle OCR acceptance; whether it persists is not established in this run.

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

### V886-01 — Objective regression can be masked by visual novelty or controllability

**Category**

DEFECT

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All games

**Evidence**

This run recorded no objective reward events or learning updates, so objective-reward influence remains unverified. Its 0.0589 score is from one custom Off Line episode and is not a compatible version comparison.

**Source**

Supplied issue register; run 20261207_0654 V82-04–V82-10 and references

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Objective reward was historically not given independent influence; this run supplies no positive learning-path evidence.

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

### V886-02 — Candidate scoring may bypass rejection eligibility

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games

**Evidence**

The register records a correction with live rejection effect unverified. This run recorded zero action rejections and no rejection attribution opportunities.

**Source**

Supplied issue register; run 20261207_0654 per_game.action_rejections and E-03

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**



**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical candidate-scoring paths applied inconsistent rejection filtering; current selection behavior under a qualifying cue was not exercised.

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

### V886-03 — Visual difference is not confirmed action-effect evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All games

**Evidence**

The register records no confirmed entity/action relationships in live traces. This run's spatial checks establish observation provenance and input-grounded identity evidence, but explicitly do not establish visual accuracy or causal action/entity relationships.

**Source**

Supplied issue register; run 20261207_0654 S-01 and S-02

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Generic visual change and runtime identity evidence do not establish that an action caused an entity change.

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

### V887-01 — Objective indicator discovery does not yield healthy measurement and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All games historically; Off Line in this run

**Evidence**

This run reports zero indicator discoveries, measurements, reward events, attributed rewards, and CPU learning updates. The register records prior emitted records but zero valid measurements and pending live verification.

**Source**

Supplied issue register; run 20261207_0654 V82-01–V82-10

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No valid indicator measurement or downstream reward learning was evidenced; the failing stage is undetermined.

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

### V887-02 — Focused strategic requests may dominate routine coaching

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All games

**Evidence**

The register records routine coaching as only 4 of 87 historical requests despite fairness slots. This run made five model calls, but supplied evidence does not include request-type counts sufficient to establish whether the imbalance persists.

**Source**

Supplied issue register; run 20261207_0654 metrics.model_calls and T-01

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

Historical request scheduling favored focused investigations; persistence in this run is unknown.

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

### V887-03 — Diagnostic responses may replace or expire persistent gameplay guidance

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All games

**Evidence**

Historical register evidence reports candidate-score and selection changes but unverified objective-progress effectiveness. This run found no attributed reward progress after applicable guidance (0/128 associations), while explicitly cautioning that the association is temporal and not causal.

**Source**

Supplied issue register; run 20261207_0654 E-06

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Persistent guidance influence on objective progress is not demonstrated; response replacement or expiry is not directly evidenced in this run.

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

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All games historically; Off Line in this run

**Evidence**

This run's first recorded decision was at 26.81 s; objective request delay was 10.03 s, validated objective delay 26.61 s, and actionable guidance delay 26.61 s, exceeding the supplied 2 s, 15 s, and 20 s targets. E-04's separate 60 s objective threshold passes.

**Source**

Supplied issue register; run 20261207_0654 E-04 and E-05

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

Strategic objective validation and actionable guidance arrive later than their milestone targets.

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

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games historically; Off Line in this run

**Evidence**

This run reports zero measurements, objective reward events, attributed rewards, and CPU learning updates. The register records the fresh-anchor correction as unit-tested but end-to-end attribution remains unverified.

**Source**

Supplied issue register; run 20261207_0654 V82-01–V82-10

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

The live indicator-to-reward path produced no evidence of successful extraction or attribution; the precise stage is undetermined.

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

### V889-04 — ABTI opportunity, tactical influence, and action cancellation accounting is incomplete

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four games historically; Off Line in this run

**Evidence**

This run's action accounting reports zero accounting faults, 239 completed actions, and zero cancellation fraction among terminal executions. Tactical influence reports 36 changed CPU selections and 63 dispatches but zero attributed outcomes. The register separately notes historical Cavebots execution errors remain unreconciled.

**Source**

Supplied issue register; run 20261207_0654 R-12, R-13, T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical reporting gaps remain unresolved; current accounting is improved, but tactical outcome attribution and historical Cavebots errors are not reconciled by this run.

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

### V889-05 — Tactical recommendations lack initial outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games historically; Off Line in this run

**Evidence**

T-05 reports 140 recommendations, 36 changed CPU selections, 63 dispatches, and zero outcomes. Recommendation requests succeeded 141/141 and capture-to-arbitration p95 was 0.807 s, but no attributed benefit or harm was recorded.

**Source**

Supplied issue register; run 20261207_0654 T-04 and T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendation influence is visible, but the runtime outcome-attribution path produced no outcome evidence.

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

### NEW-B-01 — Benchmark configuration is not the declared standard profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

B-01 fails because this run used one game for 60 seconds, while the declared standard profile expects four games including Asteroid Capitalist, Blarglike, Cavebots, and Off Line. The run is explicitly a custom_game_subset.

**Source**

Run 20261207_0654 B-01 and run.config

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The run configuration does not match the declared benchmark profile; the supplied evidence does not establish an execution defect.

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

The register records cue/dispatch deduplication implementation with benchmark verification pending. This run has no action rejections and does not exercise deduplication.

**Source**

Supplied issue register; run 20261207_0654 per_game.action_rejections

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical duplicate cue attribution; current runtime behavior is unverified.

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

### V883-04 — Cavebots missed-boundary cause unmeasured

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

The register records historical missed boundaries without phase attribution in the cited run. This Off Line run had zero missed boundaries and cannot investigate the Cavebots cause.

**Source**

Supplied issue register; run 20261207_0654 R-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical trace lacked phase spans; no current Cavebots timing evidence was supplied.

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

### NEW-T-01 — Generated macros compile but are not accepted or executed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Off Line

**Evidence**

Three macros were generated and typed compilation succeeded three times, but compilation successes were zero, accepted/completed macros were zero, and rejection reasons included invalid scene, failed applicability, and expiry.

**Source**

Run 20261207_0654 T-03 observed agent_metrics

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.4, V8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied aggregate counters do not establish why all generated macros failed to reach acceptance; multiple rejection reasons are recorded.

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

Cavebots, Asteroid Capitalist (historical); Off Line in this run

**Evidence**

Historical runs recorded missed boundaries. This run recorded zero missed boundaries, so it neither reproduces nor resolves the prior issue.

**Source**

Supplied issue register; run 20261207_0654 checks R-04 and regressions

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

Unresolved; historical timing evidence implicated CPU selection and visual recognition in a later run, but no cause is established across runs.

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

Asteroid Capitalist, Cavebots (historical)

**Evidence**

The supplied register records prior score declines. This custom one-game run is not configuration-compatible with the cited references; its score comparisons cannot establish a regression or resolution.

**Source**

Supplied issue register; run 20261207_0654 B-04 and references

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

Unresolved; no matched trace comparison in supplied evidence establishes a cause.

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
