# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (2), medium (3)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### V10-R12-01 — Action accounting disagrees across benchmark and trace totals

**Consolidated issue IDs**

V10-R12-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

R-12 fails: effective actions exceed selected non-skip decisions in Asteroid (2,991 vs 1,496), Blarglike (2,927 vs 1,469), Cavebots (739 vs 724), and Off Line (2,342 vs 1,280). It also reports effective-minus-traced-completed deltas of 1,496, 1,460, 16, and 1,062 respectively. Its sampled execution-ID sets show many completed IDs without physical dispatch, while the metric definition counts completed high-level commands. These totals indicate incompatible accounting populations, but the supplied evidence does not establish which counter is wrong. R-12 provides no event IDs for its nine faults.

**Source functions**

`gca/gga_official_benchmark.py`, `_read_official_run`, especially lines 768–778. `tools/abti/checks.py` lines 1353–1383 compares benchmark effective actions with traced completed actions and selected decisions; it detects the discrepancy but does not produce the effective-action metric.

**Root cause**

Confirmed metric aggregation defect: completed execution IDs and accepted atomic steps are added as if they were disjoint, although both can count the same selected high-level command. The effective-action total therefore overcounts. The supplied evidence does not establish the exact accepted-step count per game, so the per-game deltas identify the extra contribution but do not independently prove each step-to-execution match.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The metric producer demonstrably adds completed execution IDs to a separately counted accepted-step population, causing effective-action totals to exceed both trace completions and selected decisions. This is an accounting defect in the current benchmark version. V10 is the authoritative active roadmap association; this proposal does not modify the persistent register.", "roadmap_milestone": "V10 — Spatial understanding and world modelling", "severity": "medium", "target_version": "V10.2.94-lumine2-cpu-restartable-attempt-lifecycle"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Count each logical high-level command once. Prefer one authoritative completed-command population keyed by execution ID; if successful atomic steps must also contribute, join them to execution IDs and deduplicate before counting. Keep physical input dispatch as a separate measure.

**Regression test**

Add a focused `_read_official_run` regression fixture where one successful atomic step and one completed feedback event share an execution ID; assert one effective action. Also cover distinct successful atomic commands, skipped/sequence steps, duplicate completion events for one execution ID, and a completion without physical dispatch. Assert selected decisions, completed executions, physical dispatches, and effective actions remain separate in the emitted row.

**Measurable acceptance criteria**

On the regression fixture, effective actions equal the number of unique completed high-level execution IDs, with overlapping step and trace records counted once. On a retained benchmark artifact, per-game effective totals reconcile to those unique IDs, and ABTI R-12 passes without treating physical input count as the command count. Benchmark score impact remains unvalidated.

**Remaining uncertainties**

Previously established: No accepted-step records or event-to-step joins are present in the supplied compact index, so the exact per-game overlap and which individual increments came from each source cannot be enumerated. R-12 supplies no fault event IDs for Blarglike, Cavebots, or Off Line. The two provided Asteroid Capitalist event triplets establish selected, dispatched, and completed evidence for execution `35bdbf9b534b436eb25764750d20758e` (observation `gga-1:asteroid_capitalist:1372`; events `96ce74c90ba54a719b1701246347b224`, `45e1ba23c7c94ebe938b0ecece8b76e2`, `9a460d071d47457ab2848e49816ff4ca`) and execution `220dec67af5c45cc8e0c7224e1e06de2` (observation `gga-1:asteroid_capitalist:5908`; events `6185bb06459b4709ab7b2810dc13dda5`, `76427f252af8416796b5b460fdbfaef9`, `f581474564dc4254b943415921c71fdb`). These are examples, not an enumeration of all effective-action increments.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10-IDENTITY-01 — Spatial player identity and position grounding remain unresolved

**Consolidated issue IDs**

V10-IDENTITY-01

**Related findings / functional areas / groups**

asteroid_capitalist:player_identity_unresolved, cavebots:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, cavebots; blarglike and off_line have provisional motion-correlated identities

**Trace evidence**

ABTI findings report identity unresolved at 326 Asteroid and 1,416 Cavebots spatial snapshots; their identities have no position. The same run's S-02 passes based on input-motion correlation, but explicitly says accuracy requires annotated fixtures. This establishes identity evidence exists in some games, not that its visual grounding is accurate or that spatial candidates use it correctly. Exact finding event references: Asteroid 2ee135b895ef40edb4ff81453edb8700, cb8c8bf76df548068bc5de444e9f44c7, a1a52887922e4c51a7466b7268ad6dd3, 4244ea614a2f451bb9f2997792493e3f; Cavebots f7d4b001748c424683b5b682a35a31be, b795b4e0498a45e6b4a4f862721d8c38, 27303bf650e7411b981f9fc5885b1c16, b202d73b566b4b27bbbbd78c916faed9.

**Source functions**

Trace source function: `Lumine2CPUAgent._update_spatial_state` in `agents/lumine2_cpu.py` emits the identity and position evidence. Downstream gating: `Lumine2CPUAgent._refresh_exploration_candidates` supplies a player position only when the snapshot has a sufficiently confident player track present among its fresh entities. `_apply_spatial_effect` also requires a confirmed track and matching current source observation. In the hybrid path, `HybridHarness._update_visual_entity_candidates` requires spatial identity confidence >= 0.6 before using or merging a player entity. The cited trace payloads do not pass those gates.

**Root cause**

The cited evidence does not establish a tracker defect or a downstream handoff defect. In these sampled windows there is no confirmed motion-correlated identity to hand off: the retained frames show non-active screens, and the trace records `insufficient_input_motion_evidence` / `no_validated_semantic_or_motion_evidence`. The identity and position question therefore remains unresolved for active gameplay.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F7"], "justification": "The frames and trace establish absent identity/position in the cited windows, but do not test active gameplay identity accuracy. They therefore cannot support classifying this as a code defect or assigning a corrective patch version.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Collect active-gameplay annotated frame pairs with timestamped, known directional input dispatches, then verify the motion-correlation identity against the visible player. Preserve identity confidence and source observation through the fresh-snapshot checks and candidate update; do not promote provisional tracks when evidence is absent. No specific code defect is confirmed by this investigation.

**Regression test**

Add a deterministic regression fixture with annotated active-play frames and repeated dispatched directional inputs: verify that the visually matching track becomes confirmed, its position carries the current source observation, and the downstream candidate updater receives that position. Add negative cases for title/defeat frames, stale snapshots, and ambiguous motion; these must leave player identity and position unavailable.

**Measurable acceptance criteria**

On a labeled set of at least 30 eligible active-play frame pairs per affected game, motion-correlated player identity reaches at least 95% precision. For every accepted identity, the spatial position must reference the latest eligible observation and be no more than 0.6 seconds old when candidate generation runs. Title, defeat, ambiguous-motion, and stale-snapshot cases must produce no confirmed position. These criteria validate grounding and handoff; gameplay-score effects require a separate benchmark.

**Remaining uncertainties**

Previously established: The referenced screenshots cannot establish whether a motion-correlated track is the player during active gameplay. They also cannot establish whether fresh confirmed positions reach downstream candidates in an active scene; the cited snapshots contain no confirmed position to propagate. No semantic decision assessment is supported by these artifacts.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V81-02 — Long inter-dispatch gaps have no established cause

**Consolidated issue IDs**

V81-02

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap, blarglike:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, blarglike, off_line

**Trace evidence**

The current diagnostics report a 226.8-second maximum gap in Asteroid, seven Blarglike gaps over one second with a six-second maximum, and 40 Off Line interruptions with a 1.2-second maximum. The supplied Asteroid evidence references are 45e1ba23c7c94ebe938b0ecece8b76e2 and 76427f252af8416796b5b460fdbfaef9. Blarglike references are 0ca09d3163844355a6dd6da80b1fc296, bdd1b12bd24f4d1995dfc2ebd9a64027, 590cd4c9715b4a019d83c49a9efba0a5, 43e19f6d5ad84443b0c75d89b6e2f14c, e31b2bbe45bc486eb98a3028f1479ecc, f992d996e64d48f8b494f6cb502392ad, 4580c948f81b4d5fa073fb7da9c6fd66, e4ce383e47b64b0dbdcec50f065542a2. Off Line's 40 gaps have no exact event IDs in the supplied findings. Screenshots and held-input evidence for the gaps are not supplied.

**Source functions**

Supplied functional_diagnostics G4 and long_inter_dispatch_gap findings; exact source locations and function references were not supplied. Existing register entry V81-02 remains investigating.

**Root cause**

The aggregate gap metrics do not establish whether a confirmed held action spanned the gaps or whether an executable action was suppressed or omitted.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V10-G3-01 — Behavior quality cannot be judged from the supplied evidence

**Consolidated issue IDs**

V10-G3-01

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed, blarglike:visual_quality_not_assessed, cavebots:visual_quality_not_assessed, off_line:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The supplied component_decision_windows and attached_visual_evidence are empty. G3 reports zero reusable-behavior candidates and zero sampled assessments; its behavior-transition counts alone do not identify candidate availability, CPU selection, arbitration, physical dispatch, or progress. Finding references: Asteroid 3fa7cbe509f1446dbbf7dec84ebedaf1, ef48180725914c93ad007fa23f6c3ed7, 627629648e59464185230fdb9e35b6f2, 8e34c77a06d741f3b41f774051d65cf3; Blarglike 539ce095a7ec4a0aad1575639dc94ceb, 00906f4faef249f8b2f1b2d8275770f4, 9b0917137ed54c86b628ac1284e43af4, a46bf54499364b1e8ea85560288da523; Cavebots 9d130c7b7ad243d2ba5791871d300d39, e40355ffcc6d4bb3877acb14059957ab, ac6dbd8b130f48d28000d1164d2ed717, fa0a203a5aa54f48864d5e0da67f524b; Off Line 2f52771c80b34177931d88479bb6fe77, f961bc62456e4fb2beacb0d2514392ae, 87ef40d7007d49f09629593483cbf087, fc4cf59fd74043e5b2824eb419f64132.

**Source functions**

Supplied component_decision_windows, attached_visual_evidence, and functional_diagnostics G3; no repository function/line references supplied.

**Root cause**

The evidence package has no behavior windows or paired screenshots. A selected-behavior summary with null event IDs is insufficient to establish whether any behavior was available, dispatched, or effective.

**Roadmap milestone**

V11

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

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

### V10-R05-01 — Decision deadline timeouts occurred during gameplay

**Consolidated issue IDs**

V10-R05-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike, cavebots

**Trace evidence**

R-05 records 12 decision timeouts: nine in Blarglike and three in Cavebots. Exact event IDs supplied include Blarglike bdeb74f6587143deae25b1e460e34ab0, 8d8601d2854146d4a57687c100e88245, 8b5a59d1449d450191475a1f99c9fc20, 409420193f02478f9eca12569ea72bec, 026ed8413df0496cab8fcc18e02bd305, 53a4493b71864e5b92cf2afaf590812a, 150ddd0e906b43c0a302ae5557499d80, 3b2b01aa69ff4426ad450d9846ace639, f72d837d7ea54e54a73b6df35cb25d8b, df378616e1404179a13c9eb348062c08, b141ea5652984d7eb1919e16249169dc, 2b036c8387464bd685910b479a383047. R-06 reports no actual inference timeouts and no failed requests, so the timeout phase/cause is unresolved.

**Source functions**

`agents/gga_adapter.py`: `GGAAgentAdapter.__init__` (deadline constrained to at most 0.2 seconds) and the `step` decision wait/timeout handling around lines 2096–2110. Evidence: the 12 `runtime.decision_timeout` IDs and associated late `runtime.decision_timing` records in the referenced artifact’s Blarglike and Cavebots traces. Inspected screenshots: Blarglike frames 000000380 and 000000448; Cavebots frames 000004668 and 000005220.

**Root cause**

The confirmed timeout mechanism is the synchronous adapter waiting for the whole asynchronous `_decide` future up to `decision_timeout_s`, then emitting `runtime.decision_timeout` when that wait expires. The late timing records cluster just above the 0.2-second limit. Evidence does not identify which internal phase consumed the time: phase timings are empty, and concurrent Lumine HTTP latency does not prove that inference blocked or caused the timed-out decision. Thus the internal phase for each timeout remains unresolved. The Cavebots timeouts occurred when the available matched screenshots already showed defeat; the Blarglike evidence shows gameplay continuing and a score increase across two inspected timeout observations. Neither establishes a causal relationship between timeouts and final score.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The adapter-level deadline overrun is demonstrated, but trace evidence does not isolate the internal phase or establish that timeouts caused the low Blarglike score or affected Cavebots outcomes. Retain investigation classification pending phase attribution.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Add bounded per-phase timing around `_decide` and its CPU/lifecycle/model-selection work, carrying phase start/end timestamps into both timeout and late-completion records. Preserve the existing deadline behavior until those measurements identify an actionable phase; do not infer that changing the budget or inference settings will fix the timeouts.

**Regression test**

Add a deterministic adapter regression test using a controllable future: make the whole decision exceed the configured budget, assert exactly one timeout event for the observation, then resolve it late and assert a `completed_late` record with bounded phase timings and the same observation ID. Include a within-budget control case and verify that timeout and late completion are not double-counted as separate decisions.

**Measurable acceptance criteria**

On the deterministic tests, every decision has either one within-budget terminal timing record or one timeout followed by one late terminal timing record, keyed to the same observation; timing fields identify measured phases or explicitly mark them unavailable. On a later matched four-game run using the same protocol, report timeout count and per-phase latency for each timeout. Treat any score effect as unvalidated until benchmarked; the acceptance target for this investigation is phase attribution, not an assumed score increase.

**Remaining uncertainties**

Previously established: The trace does not record the internal phase timings needed to distinguish CPU selection, lifecycle assessment, model-related work, or other `_decide` work for any of the 12 timeouts. The available screenshots are not exact pre/post pairs for the actions, so semantic decision effectiveness cannot be assessed. The final-score causal relationship is unresolved.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 333 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 81 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1418 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 676 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=333.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=81.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1418.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=676.
