# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (4), low (1), medium (4)

**Counts by target version**

Unresolved (3), V10 (1), V8.1 (1), V8.2 (2), V8.7 (1), V8.8.9 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### E-01 — Lifecycle state remains uncertain through nearly the entire episode

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Off Line

**Evidence**

E-01 reports uncertain/unknown lifecycle state for 58.2 of 59.4 seconds (98%). The per-game summary reports 97.98% uncertain and only two lifecycle transitions. Prior register entries V81-05, V889-02, and V889-04 cover lifecycle confirmation and evidence accounting; V889-04 is the closest existing issue for the telemetry/evidence concern, while the run's uncertainty is a newly observed symptom of the previously open lifecycle-confirmation issue.

**Source**

Read-only inspection of `data/experiments/V10.2/20261207_0728/episodes/20261207_0728_r01_01_off_line_off_line/trace.jsonl`, episode screenshots/video inventory, `harnesses/lifecycle.py` confirmation and freshness logic, `harnesses/hybrid.py` lifecycle routing, and the V889-02 entry in `docs/abti-issues.md`. No gameplay or file modifications performed.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the episode trace, lifecycle decisions repeatedly report confidence 0.2 and `no positive gameplay or lifecycle evidence`; physical inputs are nevertheless dispatched. At startup, the `Space` press is recorded as dispatched and completed, and V889-02’s verification route is selected. The lifecycle then remains `title` during bounded verification and becomes `uncertain`; subsequent CPU input is allowed while state remains uncertain. The run has 298 lifecycle samples, 97.98% uncertain time, and no confirmed active gameplay. In `harnesses/lifecycle.py`, visual activity can confirm a transition only when the evidence is considered current. This run’s observation evidence is repeatedly marked `uncertain=True`; absent official frame ordering, `positive_is_current` rejects it. V889-02’s post-input activity confirmation code is present and its route operates, but the trace does not show it successfully confirming gameplay. The artifact contains selected screenshots and a runtime video, but the supplied trace evidence does not establish whether those visuals contain an independently recognizable active-gameplay cue.

**Cause assessment**

The deployed V889-02 confirmation path is gated on current, ordered visual evidence. The episode provides repeated observations and physically dispatched inputs, but lifecycle capture metadata marks the observations uncertain, so visual activity cannot pass the freshness/order gate and confirm the transition. Inputs alone are not treated as proof of active gameplay. Thus confirmation behavior operates as an attempted path, but successful live confirmation is not demonstrated.

**Confidence**

High for the timestamp/order gate as the blocking mechanism in the traced path; medium for it being the sole cause. The retained trace does not establish whether an explicit gameplay cue was visible in the episode screenshots or whether capture uncertainty reflects an upstream metadata problem.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The evidence identifies a live confirmation gap in the existing V889-02 scope. The issue register associates that lifecycle-confirmation work with V8.8.9 and retains it as a progression blocker. V81-05 is also an open lifecycle blocker, but this episode specifically exercises the V889-02 post-input confirmation path; no new roadmap association is inferred.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace confirms repeated uncertain capture metadata and failed confirmation, but does not establish why capture timestamps are marked uncertain or whether retained frames visibly contain gameplay cues that should independently trigger confirmation. Further read-only inspection of those exact frames and the upstream capture metadata source would distinguish an upstream timestamp/provenance defect from an inadequate visual activity signal.

**Proposed change**

Ensure lifecycle confirmation receives reliable capture ordering for each observation, or explicitly distinguish a valid current post-dispatch activity observation from uncertain capture metadata when the runtime can establish that ordering. Keep explicit terminal/overlay evidence precedence and require gameplay-specific confirmation before changing a confirmed title state to active. Trace the evidence timestamp, ordering decision, activity streak and gate outcome so a rejected confirmation is diagnosable.

**Regression test**

On retained Off Line startup and post-input frames, replay the lifecycle decision path with uncertain capture metadata and with reliable ordered metadata. Verify that unordered evidence cannot falsely confirm active; ordered, distinct post-dispatch activity across the required confirmation streak does confirm active; title/terminal evidence retains precedence. Then validate in a compatible live benchmark without changing the benchmark protocol, and inspect per-observation lifecycle evidence.

**Acceptance criteria**

For the affected startup transition, trace evidence shows at least one successful active confirmation based on current, ordered, agent-visible post-dispatch evidence; the lifecycle uncertainty fraction is below the configured 50% limit; and title/terminal precedence plus safe CPU decisions under unresolved uncertainty remain intact. Confirm the same behavior in a live benchmark before closing the existing blocker.

### V887-01 — Objective indicator measurement and reward learning remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line; prior register records all games

**Evidence**

The run recorded no indicator discoveries, measurements, reward events, attribution, or learning updates (V82-01–V82-10 show warnings or insufficient evidence). T-05 reports zero attributable outcomes after 114 applicable guidance events. Prior register entry V887-01 records this as unresolved pending live verification.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0728/config.json, the Off Line episode trace and retained frame-000000512.jpg; ABTI checks B-01 and V82-01–V82-10; narrow reward-event counts from the four episode traces in data/experiments/V9/20261206_local-score-validation2; implementation paths in harnesses/hybrid.py and harnesses/rewards.py. No gameplay was run and no files were modified.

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

In V10.2 run 20261207_0728, the only episode is Off Line for 60 seconds; config.json records a custom one-game subset, not a complete benchmark. Its trace has no reward.indicators_discovered, reward.indicator_measurement, reward.objective_event, or learning.objective_reward events. The supplied ABTI checks report zero discoveries, measurements, rewards, attribution, and learning updates. The trace and retained screenshot support that the agent remained in lifecycle state uncertain for 97.98% of sampled time, with no active-gameplay time; the sampled screenshot shows the playfield and score but does not itself establish a reliably measurable objective indicator. In the complete V9 reference run, all four games recorded indicator discovery; Off Line also recorded two measurement-skipped events. This shows discovery can occur in a complete run, but does not confirm fresh measurements, dispatch-linked attribution, or applied learning.

**Cause assessment**

The current artifact does not establish a single implementation defect. In this Off Line episode, the immediate evidence gap is that gameplay never became positively confirmed as active, and no indicator registration or measurement event was recorded. The reward path is enabled in coach mode, but requires a registered indicator and a valid attributed reward event before applying learning. Whether the remaining pipeline works end to end in a complete benchmark is unresolved.

**Confidence**

High that the supplied run contains no end-to-end reward-learning evidence; low that lifecycle uncertainty is the sole root cause across a complete benchmark.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap assigns objective indicators, reward attribution and optional CPU learning to V8.2. Current evidence lacks the requested end-to-end confirmation, and the supplied artifact is not a complete benchmark. This is a proposed classification only; it does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.2"}

**Remaining uncertainties**

The complete-benchmark end-to-end chain remains unverified. The current artifact cannot determine whether uncertainty-gated measurement, missing objective/indicator state, attribution eligibility, or another runtime condition prevented progression beyond discovery. Memory context used: prior ABTI guidance says capability PASS requires traced successful output and game-scoped evidence should not be merged across games.


**Proposed change**

No correction is confirmed from this investigation. For a targeted follow-up, use a complete benchmark artifact and inspect whether objective-associated indicators register from current observations even when lifecycle state is uncertain, then trace a valid measurement through a physical dispatch ID to an applied CPU learning update. If that chain breaks, correct the specific stage shown by its trace evidence; do not infer the cause from the current zero-event counts.

**Regression test**

Read-only artifact verification only. The complete-benchmark question remains untested: the current run is 60 seconds on one game, while its config identifies the expected standard four-game set. No gameplay or test command was run.

**Acceptance criteria**

On a complete benchmark, retain trace evidence of at least one valid, fresh objective-linked measurement; at least one reward event attributed to an eligible physical dispatch; and at least one applied learning update tied to that reward event and candidate. Verify the reward and update identifiers correlate, the update is applied at most once, and evaluator-only score data is absent from gameplay reward inputs. Record explicit per-stage counts and reasons for any skipped attribution or update.

### V887-04 — Strategic objective and actionable guidance initialize too slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line; prior register records all games

**Evidence**

E-05 records a 10.03-second delay to the objective request, 29.01 seconds to a validated objective, and 29.01 seconds to actionable guidance, exceeding the stated 2-, 15-, and 20-second targets. E-04 confirms objective initialization within 60 seconds. Prior register V887-04 tracks the initialization timing issue.

**Source**

Checks E-04 and E-05; issue register V887-04

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Objective request scheduling and validation delay actionable strategic initialization; this run does not isolate the precise cause.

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

### V889-05 — Tactical recommendations have no attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line; prior register records all four games

**Evidence**

T-05 reports 135 recommendations, 40 changed CPU decisions, 94 dispatches, and zero outcomes. This is consistent with the previously observed open V889-05, which tracks missing attributed outcomes and pending live effectiveness validation.

**Source**

Read-only inspection of data/experiments/V10.2/20261207_0728/episodes/20261207_0728_r01_01_off_line_off_line/trace.jsonl and its directly relevant trace metrics; tactical dispatch/reward implementation in harnesses/hybrid.py around _tactical_authority_for, record_tactical_dispatch and _record_tactical_reward; V8.8.9 scope in docs/roadmap.md. No gameplay or file changes.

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

In the Off Line trace, 135 recommendations are present. Recommendation and dispatch records can be linked by request_id; dispatches also have unique execution_id and trial_id, plus candidate, objective, scene and changed_cpu_decision fields. Recommendations marked bounded_outcome_exploration are present, and their requests have selection and dispatch records. The trace contains 94 recommendation dispatches but zero tactical.outcome and zero objective.reward_event records. The run also has no objective indicator measurements or reward events in the supplied ABTI evidence. This confirms attribution through dispatch, including bounded exploration, but not dispatch-to-outcome attribution or effectiveness.

**Cause assessment**

The tactical provenance path reaches unique physical executions, but this run produces no eligible attributed reward event for _record_tactical_reward to link to those executions. The evidence supports a missing outcome signal in this run; it does not establish that the outcome-linking implementation itself is defective. Evaluator score changes cannot substitute for agent-visible attributed outcomes.

**Confidence**

High that recommendation-to-dispatch identity and bounded exploration are recorded; high that no outcomes were recorded in this run; medium on why no agent-visible reward events were produced, because the trace has no such events to diagnose.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F5", "F7", "F8", "F9"], "justification": "The authoritative V8.8.9 scope explicitly includes preserving tactical recommendation provenance and periodically allowing recommendations to influence execution for outcome collection, with full-trace tactical decision influence. This run confirms dispatch attribution and exploration activity but has no attributed outcomes, so tactical effectiveness remains unvalidated and the existing progression blocker remains supported. This is a proposed classification only; no persistent register was changed.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The trace establishes exploration recommendations, selections and dispatches, but this inspection did not determine whether their post-dispatch visual changes could have supported a reward measurement that was never emitted. The cause of absent reward events therefore remains unconfirmed. No implementation correction or gameplay validation was performed.

**Proposed change**

Preserve the existing request_id → execution_id dispatch link. Ensure the objective evidence pipeline emits agent-visible, sufficiently attributed reward outcomes for eligible dispatched executions and that each tactical outcome retains request, execution and reward-event identity. Keep evaluator-only score data out of gameplay attribution. Distinguish an exploration opportunity, selection, changed decision, physical dispatch and attributed outcome in the trace and ABTI counts.

**Regression test**

In deterministic trace fixtures, cover a bounded exploration recommendation through selection, changed and unchanged CPU decisions, one or multiple unique dispatches, an attributed positive/negative/neutral/uncertain reward, and unmatched or duplicate reward events. Assert only eligible rewards linked to the dispatched execution produce one tactical.outcome and update authority. Then inspect a retained four-game benchmark trace to confirm bounded exploration was exercised and report attribution coverage without using evaluator-only scores.

**Acceptance criteria**

For a retained benchmark with tactical inference enabled, report counts at each stage: eligible bounded exploration opportunities, selected recommendations, changed CPU decisions, unique physical dispatches and attributed outcomes by class. Every attributed outcome must reference one known request_id, execution_id and reward_event_id; duplicate rewards must not double count. Require at least one eligible attributed outcome to claim demonstrated effectiveness. If no eligible visual/reward evidence occurs, report outcomes as unavailable and effectiveness as unvalidated, not as zero-effect evidence.

### V10-01 — Spatial world-model effectiveness and identity accuracy remain unverified

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F2, F3, F8

**Affected games**

Off Line

**Evidence**

S-01 confirms timely spatial updates and public-observation provenance but explicitly does not establish visual accuracy. S-02 records 38 confirmed identity observations and says accuracy requires annotated fixtures. The run's single-game score is not a valid comparison with the V9 reference because the configuration is incompatible; no standard or held-out transfer result is supplied.

**Source**

Checks S-01, S-02; roadmap V10 acceptance and prior V10 status

**Roadmap milestone**

V10

**Candidate future roadmap associations**



**Target version**

V10

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The available trace checks establish update timing and input-grounded identity evidence, but not perception accuracy, gameplay benefit, or transfer.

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

### V82-VAL-01 — Objective reward pipeline has no runtime validation evidence

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line

**Evidence**

V82-01 through V82-10 report no discoveries, measurements, rewards, attribution, learning updates, or offline reward/progress pairs. The register explicitly says V8.2 gameplay and ABTI acceptance are pending; this remains covered by V887-01 rather than creating a duplicate cause.

**Source**

Checks V82-01–V82-10; issue register V887-01 and V8.2 implementation status

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No runtime evidence exercises the objective reward pipeline in this episode.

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

### B-01 — Benchmark configuration does not match the declared four-game profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line; expected suite also includes Asteroid Capitalist, Blarglike, and Cavebots

**Evidence**

The run contains only Off Line, while the declared profile expects four games. The run is a custom 60-second subset; its aggregate and score are not standard benchmark evidence. References were classified invalid_current_configuration.

**Source**

Check B-01; run config and reference classifications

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

Benchmark subset and duration do not satisfy the declared standard benchmark profile.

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

### F6-04 — Macro rejection evidence lacks specific reason records

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Off Line

**Evidence**

F6-04 reports zero rejection/expiry records available for reason inspection, while trace summary metrics include macro rejection reasons and lifecycle counts; the ABTI check says specific-reason evidence is insufficient. Two macros were generated, none accepted, and compilation succeeded zero times despite two typed compilation successes.

**Source**

Check F6-04; T-03 observed macro lifecycle metrics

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

The supplied evidence does not reconcile typed compilation, compilation success, acceptance, and rejection reason accounting sufficiently to identify a macro failure cause.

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

### V8.1-02 — Single-game run cannot establish standard benchmark score behavior

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F8

**Affected games**

Off Line; expected standard suite includes four games

**Evidence**

B-01 rejects the run configuration because it contains only Off Line. Reference comparisons are explicitly invalid_current_configuration, and the run is a single 60-second episode. No supported score regression can be inferred from these comparisons.

**Source**

Check B-01; B-04 and reference classifications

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

The run configuration is incompatible with the standard benchmark references, so the supplied score comparison cannot answer whether score behavior regressed.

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
