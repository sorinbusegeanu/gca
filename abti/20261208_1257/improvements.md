# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2), OPTIMIZATION (2)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Objective and actionable guidance initialize late

**Consolidated issue IDs**

V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

E-05 reports the first validated objective at 19.0879 s and actionable guidance at 19.0893 s, beyond the 15 s objective target. Event 65c51c4a1acf48a093833150c07f3a6b records the late initialization; the first decision observation is gga-1:blarglike:8. Most measured delay is inference (18.9621 s).

**Source functions**

Inspected the cited episode trace around sequences 1–19, the objective request lifecycle and initialization event, the first screenshot, and objective scheduling/prompt/response-processing code in `harnesses/hybrid.py` (including objective prompt setup near line 539, strategic scheduler around line 5731, and response processing around lines 10817–11053). Inspected roadmap V12 acceptance. No gameplay was run and no files were changed.

**Root cause**

The evidenced bottleneck is strategic-model inference latency, not request scheduling or response validation. The available trace shows one slow objective inference and does not establish that competing requests caused it. A current provisional objective was available immediately, but it was low-confidence and did not supply validated objective structure or actionable guidance.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F1", "F5"], "justification": "The trace demonstrates an episode-level inference bottleneck and immediate scheduling, but does not demonstrate a scheduler defect, competition-induced delay, or a causal score effect. V12 is the authoritative roadmap milestone for adaptive reasoning budgets and strategic-intervention optimization. This is a proposed classification only; the persistent register was not changed.", "roadmap_milestone": "V12", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep CPU control asynchronous and add a bounded fast path for initial objective/guidance: first validate a compact provisional objective from public instructions (with explicit provenance and confidence), then refine it asynchronously with the first informative screenshot. For the model-backed path, reduce objective prompt/output budget or route this small structured task to a lower-latency configured inference profile, with a hard deadline and usable provisional fallback. Give initialization priority over optional strategic requests, but preserve fairness with bounded priority/aging or separate capacity so other required request classes cannot starve. The trace does not justify cancelling or globally demoting tactical/lifecycle work as the fix.

**Regression test**

Acceptance measurement should record, per episode, objective eligibility-to-inference-start, inference duration, validation/commit duration, first validated objective time, first actionable guidance time, request type and queue wait for competing required work, plus timeout/fallback counts. On repeated matched blarglike runs, meet the existing E-05 limits: request within 2 s, validated objective within 15 s, actionable guidance within 20 s of the first informative observation; demonstrate that required tactical/lifecycle requests still complete within their configured deadlines. Compare latency distributions and missed/late required requests against the current profile. Do not claim gameplay score improvement until benchmarked.

**Measurable acceptance criteria**

Existing E-05 timing targets remain the measurable acceptance: objective request ≤2 s, validated objective ≤15 s, actionable guidance ≤20 s from first informative observation. Also show no increase in missed or deadline-late required requests under mixed request load. The supplied episode missed the validated-objective target but met the guidance target; a corrective implementation and benchmark have not been performed.

**Remaining uncertainties**

Previously established: The supplied evidence provides stage timings for one objective request, but no model service queue telemetry, controlled comparison of inference profiles, or paired run isolating contention. The late initialization is demonstrated; its relationship to downstream gameplay outcomes is unresolved. The supplied decision windows concern later tactical recommendations, not the strategic objective request, and therefore do not establish that either caused the initialization delay.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V10-02 — Tactical recommendations arrive late and rarely complete

**Consolidated issue IDs**

V10-02, V10-03

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F5, F7, F8, F4, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

T-04 records 31 submitted tactical requests and 4 successful requests; successful capture-to-arbitration latency has mean 1.5098 s and p95 1.6486 s. Event 273798c154694da38a1d4ba502ff72af records an inference failure. T-05 reports 4 recommendations, 2 selected and dispatched, no changed CPU decisions, and no attributed outcomes.

The supplied decision windows report repeated_stagnation for CPU actions. At observation gga-1:blarglike:316, events 0d2f08b6ca6a4d00b32f0efc22e62c6e, 82c86437b48541eb9075bdbdeff44a7a, 4178aa6711b54382adfa6dafba3ff9f3, and 9f728318b30f4ce9b5db94e1443c64b7 show an ArrowLeft decision, dispatch, completion, and next observation. At observation gga-1:blarglike:464, events 0fe1af9f83ab4a829d9283e80ef87e3d and 2b40b823e9464f71b24c625eab34be82 show an ArrowDown decision and dispatch. Supplied action screenshot pairs are absent with missing reason confirmed_execution_not_linked_to_decision.

**Source functions**

Read-only inspection of data/experiments/V10.2.22/20261208_1257/episodes/20261208_1257_r01_01_blarglike_blarglike/trace.jsonl and its paired screenshots. Relevant implementation: harnesses/tactical.py:630-655 (truncation retry), :963-984 (latest-frame replacement), :1165-1189 (recommendation creation); harnesses/hybrid.py:3863-3909 and :5571-5609 (recommendation arbitration and selection evidence). Authoritative roadmap label: V8.7, docs/roadmap.md.

Supplied V10.2.22 issue evidence and trace excerpts; inspected the four referenced screenshot files under data/experiments/V10.2.22/20261208_1257/episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/. Inspected pairing logic in tools/abti/analysis.py, which attempts to link confirmed executions and subsequent observations to retained screenshots. Roadmap label checked in docs/roadmap.md.

**Root cause**

Among submitted requests, repeated response truncation after the single compact retry accounts for most failures (26/27); the trace does not establish why the model responses were truncated. The latest-frame queue also supersedes older pending observations, but these skips are not the main cause among submitted requests. Completed recommendations were slow and did not change CPU choices in this episode. The inspected screenshots show a terminal success overlay, making the “begin game” ArrowDown recommendation inappropriate at those decision windows; neither recommendation was shown to have caused an executed action or an outcome.

**Roadmap milestone**

V8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F5", "F7", "F8"], "justification": "The trace supports a tactical reliability and latency optimization within the authoritative V8.7 tactical arbitration scope. It does not establish a contract defect, explain the truncation source, or support association with planned V12 policy optimization. This proposal does not update the persistent register.", "roadmap_milestone": "V8.7", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For a corrective V8.7 follow-up, make tactical output reliably bounded: use a concise candidate-alias response contract with a bounded completion budget, and treat a second truncated response as a terminal request failure with explicit finish-reason telemetry rather than repeating the same recovery pattern. Preserve latest-frame replacement and CPU fallback. Keep recommendations advisory and reject or abstain when current visual evidence indicates a terminal screen; do not claim causal benefit without a controlled comparison.

For the next read-only confirmation, make the decision window expose the retained pre-action screenshot and the post-action screenshot linked to the confirmed execution for each CPU decision. Preserve execution and observation IDs in the pair so that the visual judgment is traceable. This investigation does not establish that a gameplay-policy correction is warranted.

**Regression test**

No tests or gameplay were run, per the read-only investigation request. Existing trace evidence shows truncation is raised after a second length-limited response in harnesses/tactical.py:650-655. A future focused validation should exercise first-response truncation, retry success, repeated truncation, timeout, and terminal-screen recommendation rejection with mocked responses and screenshots.

No tests or gameplay were run. Inspect the generated decision windows for these exact observations and verify that each pair names the decision observation as pre_action and the execution-linked following observation as post_action, with both referenced images present and decodable.

**Measurable acceptance criteria**

In a matched tactical-enabled run, at least 90% of submitted requests should complete with a valid response, truncated-after-recovery failures should be at most 5%, and capture-to-arbitration p95 should be below 1.0 s. Report selections, dispatches, changed CPU decisions, and attributed outcomes separately. For visual decision validation, no action recommendation to begin or continue gameplay should be accepted when the current screenshot visibly carries a terminal success/failure overlay. Demonstrate any score benefit with a controlled enabled/disabled comparison.

For every sampled CPU decision with confirmed physical input in this issue window, the artifact contains a non-null pre/post pair linked to that execution; both images decode; and any appropriateness judgment cites those paths separately from outcome causality. Until that evidence exists, mark appropriateness unclear and retain the issue as unresolved.

**Remaining uncertainties**

Previously established: The trace does not reveal the model-side reason for repeated truncation. Screenshots establish that these two decisions occurred on a terminal success screen, but no execution/outcome evidence attributes any score or gameplay result to the tactical recommendations. The request-stage counts are based on submitted request and response events; superseded-frame events are queued observations and are not included as submitted requests.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Required investigations

### V10-01 — Player identity remains unconfirmed by spatial model

**Consolidated issue IDs**

V10-01

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

S-02 reports 297 spatial updates and zero confirmed identity observations; the identity record has no track, position, or position event and cites insufficient input-motion evidence. Events 97bd62546f5e4738ad743e15808e7789, b221ea4af56045a5963e0b700abb476f, 0b01a1ff582e41b2bbfe4ddb3e534a71, and 50cf6e5091ff46f3aabb035887a0104c are among the supplied identity evidence. Accuracy requires annotated fixtures, which were unavailable.

**Source functions**

Read-only inspection of data/experiments/V10.2.22/20261208_1257/episodes/20261208_1257_r01_01_blarglike_blarglike/trace.jsonl and screenshots frame-000000520.jpg, frame-000000524.jpg, frame-000000536.jpg, and frame-000000540.jpg. Inspected identity correlation, confidence selection, and provenance logic in harnesses/cpu/spatial.py, plus V10 scope in docs/roadmap.md. No gameplay was run and no files were changed.

**Root cause**

The episode confirms an identity-estimation coverage gap, but does not establish a defect. At least one update formed a provisional input-correlated player track, but its confidence did not meet the confirmation threshold; the later update could not retain that identity. The cited early inputs occurred during title/uncertain lifecycle states, and the inspected later screenshots show terminal success rather than an active scene suitable for further player-motion confirmation. The evidence does not establish that identity should have been confirmed in this episode.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F3"], "justification": "Identity estimation is within the authoritative V10 spatial-understanding scope, but the supplied episode does not prove a contract violation or justify a corrective patch. Retain as an investigation pending annotated active-game evidence.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Do not lower the 0.6 confidence threshold based on this episode. To resolve the gap, assess the identity estimator against annotated active-game observations containing known player positions and confirmed input intervals; retain candidate-track correlation and confidence evidence so failures can be distinguished from appropriate abstention. Change the estimator only if those fixtures show missed or misassigned identities.

**Regression test**

Use annotated active-game fixtures with player ground truth and confirmed dispatch intervals. Measure identity precision and recall, confirmation rate when evidence is sufficient, and false-confirmation rate when evidence is ambiguous. Require precision and recall of at least 0.90 on the supported fixture set, with no confirmed identity on ambiguous/no-motion controls; verify track freshness and confidence remain consistent with the 0.6 runtime confirmation gate.

**Measurable acceptance criteria**

Close the investigation when annotated fixtures establish whether the current behavior meets the identity contract. If a defect is reproduced, a correction must meet the fixture thresholds above and emit trace evidence linking the confirmed track, position, source observations, and input-motion evidence. Benchmark effectiveness remains unvalidated until an approved benchmark exercises the corrected behavior.

**Remaining uncertainties**

Previously established: The supplied component_decision_windows concern tactical recommendations and do not directly test identity estimation. Their screenshot pairs support judgments about those recommendations only. No annotated identity fixtures or source-ground-truth labels were supplied, so whether the model misses a visually/input-identifiable player remains unresolved.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-03 — Strategic guidance has no attributed progress evidence

**Consolidated issue IDs**

V887-03

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F5, F8, F9

**Functional groups**

G1, G3, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

E-06 reports 42 applicable guidance events and zero followed by attributed objective progress. Example event IDs include e9d3d5d074f24776a6d475c9cceccee2, 9101a4a772c3458aa21b50cf102fc572, and a4095b6d4d9f4bc6b79c225364c16800. The report explicitly characterizes the associations as temporal, not causal. G5 also records one cancelled discovery attempt, no proposed indicator definitions, and zero measurements or attributed rewards.

**Source functions**

Supplied ABTI E-06 and G5 evidence; existing issue V887-03 in docs/abti-issues.md concerns guidance lifecycle, which this evidence does not independently confirm. No implementation source/function reference was supplied.

**Root cause**

Unresolved: the trace lacks objective progress attribution and indicator measurements, so it cannot establish whether guidance was ineffective, progress was not measurable, or actions were not causally linked to progress.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable
