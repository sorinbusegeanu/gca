# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (1), low (2), medium (1)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V889-02 — Asteroid Capitalist lifecycle confirmation is unavailable in the standalone Lumine profile

**Consolidated issue IDs**

V889-02

**Related findings / functional areas / groups**

asteroid_capitalist:lifecycle_uncertainty

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

Run 20261216_1428 reports lifecycle disabled, 0 lifecycle samples across 12 decisions, and 0.75 uncertain-state time fraction. Functional diagnostic records one lifecycle-uncertainty finding for 1.8 seconds. Roadmap revision 2.76 attributes the V10.2.80 screenshot issue to lifecycle being disabled in standalone Lumine and says a visible Play control lacked Settings/Credits context; V10.2.82 adds lifecycle ownership and Play-control OCR, with validation pending. This run does not establish whether those later changes are present or effective.

**Source functions**

Artifact `config.json` and `official_agent_config.json` (V10.2.80, source revision above); trace event `4b84b27e8cf64f438bfaf59c0e0a9a2a`, observation `gga-1:asteroid_capitalist:4`; initial screenshot path above. Source functions: `agents/gga_adapter.py` profile option construction; `agents/lumine2_cpu.py:make_lumine2_cpu_policy` and `_build_lifecycle_decision`; `harnesses/lifecycle.py:_ocr_screenshot` menu crop and Play-region/context recognition. Roadmap `docs/roadmap.md` revisions 2.76 and 2.74 describe the subsequent proposed correction and pending validation.

**Root cause**

Confirmed for the exact V10.2.80 run: lifecycle was disabled in the profile. Independently, the exact committed OCR crop omitted the visible Play control and nearby instructions, so Play localization could not use the generic control-instruction context. The visible Play control and instruction text are confirmed by the retained initial screenshot. No exact post-transition screenshot evidence establishes that the later active transition was visually correct.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The V10.2.80 standalone profile disabled lifecycle and its committed OCR crop excluded the visible Play control/context, directly preventing startup confirmation in this episode. A current corrective patch may use the supplied version, but later correction effectiveness and active-transition visual validity remain unverified. V10 is an authoritative roadmap milestone.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.80"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

For standalone Lumine, route decisions through lifecycle ownership and enable visual lifecycle assessment. Extend the OCR crop to include the complete Play control and its nearby instructions, then require a fresh, source-valid post-input observation to confirm the active transition before handing gameplay to Lumine. Keep bounded retries and input release behavior. The current working tree appears to contain changes in this direction, but this investigation did not execute or validate them.

**Regression test**

Add or retain a regression using the exact V10.2.80 Asteroid title screenshot and standalone profile. Assert that OCR localizes the Play control from the instruction context, lifecycle owns the initial uncertain state, emits a grounded click at the localized region, and does not hand control to Lumine until a fresh post-dispatch observation confirms active gameplay. Include a negative case where the frame lacks sufficient context and remains uncertain.

**Measurable acceptance criteria**

Focused regression passes on the retained screenshot and standalone profile; trace shows lifecycle enabled, a grounded Play action tied to its source observation, and active ownership only after fresh post-dispatch confirmation. In a subsequent Asteroid validation run, lifecycle samples are present and the active transition has a retained, visually matching screenshot. Gameplay score improvement remains unvalidated until measured; do not infer causal impact from score alone.

**Remaining uncertainties**

The artifact records `source_tree_dirty: true`, so current working-tree changes cannot be attributed to the executed revision. The V10.2.82 experiment document describes the correction but says the 60-second validation is pending. No post-transition screenshot was inspected, so the trace’s later `active` transition is not visually confirmed.

### V889-04 — Action accounting reports more effective actions than selected decisions

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

Check R-12 fails: 12 selected non-skip decisions, 12 completed actions, 1 dispatched action, 1 confirmed physical input, but 24 effective actions. The check identifies the inconsistency as effective actions exceeding selected action decisions. Trace integrity and persistence checks pass, with 534 trace events written and no drops. The supplied evidence does not identify the source function or explain how the effective-action count was computed.

**Source functions**

`gca/gga_official_benchmark.py::_read_official_run` (effective-action aggregation); `tools/abti/runtime_evidence.py::episode_runtime` (trace-side decision/completion/dispatch counts); `tools/abti/checks.py::run_checks` (R-12 comparison). Evidence: `results.json` effective_actions=24; trace lines 9–10 and 74–75, event IDs and observation IDs stated above. Indexed screenshot paths include `episodes/20261216_1428_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg` and `frame-000000040.jpg`.

**Root cause**

Confirmed aggregation defect: `_read_official_run` adds completed execution IDs and accepted atomic steps without deduplicating the same high-level action across those sources. The indexed sample confirms both sources can describe one selected action. The indexed totals show the two 12-count terms produce 24. The one physical dispatch is a separate measure and is not the source of the doubling.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The result aggregation double-counts overlapping accepted-step and completed-execution evidence. A corrective patch can use the current version per instruction; no authoritative roadmap milestone association is supported by the supplied issue evidence.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.80"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Count each completed high-level action once. Reconcile accepted runner steps with completion events by a shared execution/decision identifier where available; otherwise use one authoritative source for the action class rather than summing overlapping counters. Keep physical dispatches, completions, and selected decisions as separate reported measures.

**Regression test**

Add a focused `_read_official_run` regression fixture containing one accepted atomic step and its matching completed execution feedback; assert effective_actions is 1, not 2. Include a completed wait with no physical dispatch and an unmatched accepted step to verify the chosen accounting rule and ensure physical input events do not inflate effective-action counts. Add an R-12 fixture asserting the resulting metric does not exceed the 12 selected action decisions for this artifact.

**Measurable acceptance criteria**

For the supplied episode, the official result reports no more than 12 effective high-level actions, matching the selected/completed action-command accounting after deduplication; the one physical dispatch remains reported as one. R-12 passes for this case. Regression tests cover matched and unmatched step/completion records and a completed wait without input dispatch.

**Remaining uncertainties**

The compact evidence does not expose the runner-step identifiers, so exact one-to-one matching for all 12 accepted steps and completions cannot be verified from the allowed indexed trace excerpts. The aggregation expression itself and the indexed totals establish the double-counting path. No gameplay causality or decision-quality conclusion is supported or assessed.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### NEW-02 — Reusable-behavior outcomes lack assessment evidence

**Consolidated issue IDs**

NEW-02

**Related findings / functional areas / groups**

asteroid_capitalist:lifecycle_uncertainty, asteroid_capitalist:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

The G3 diagnostics show 3 behavior transitions but 0 reusable-behavior candidates or CPU selections, and 0 of 3 transition windows were sampled for visual assessment. No component_decision_windows or attached_visual_evidence were supplied. Candidate availability, CPU selection, arbitration, physical dispatch and progress therefore cannot be reconciled or judged for these transitions.

**Source functions**

Artifact `/home/zodrak/gca/data/experiments/V10.2.80/20261216_1428/episodes/20261216_1428_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`, especially lines 4–10, 69–83, and 88–94. Retained screenshots: `episodes/20261216_1428_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg`, `frame-000000040.jpg`, `frame-000000044.jpg`, and `frame-000000048.jpg`. Relevant source functions: `tools/abti/analysis.py::_component_trace_windows` (transition-window sampling) and the reusable-behavior evidence aggregation in the G3 analysis block (candidate, arbitration, dispatch, and outcome correlation).

**Root cause**

The issue is an evidence-window coverage gap, not an observed reusable-behavior selection/arbitration failure: this trace has no reusable-behavior candidate or selection events to reconcile for these transitions. The transition at observation 52 is additionally obscured by a runtime failure. Exact screenshots exist for frames 4, 40, 44, and 48, but no retained screenshot is evidenced for observation 52; therefore a complete exact pre/post pair for the final transition cannot be confirmed.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7"], "justification": "The evidence resolves the transition-to-trace mapping and confirms missing reusable-behavior events, but does not establish a runtime behavior defect or an authoritative roadmap milestone. This remains an evidence investigation; no persistent register change is proposed.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

For visual assessment, create a bounded window per lifecycle transition, including transitions with no reusable candidate. Link each window to candidate-pool evidence when present, otherwise record explicit `no candidate observed`; correlate CPU selection, final arbitration, physical dispatch, and outcome independently. Retain exact pre-action and post-action screenshots where available and emit an explicit missing-frame reason where not. Keep the observation-52 runtime failure visible as a failed decision rather than inferring arbitration or dispatch.

**Regression test**

Add a synthetic trace regression covering: a lifecycle transition with no candidate events; a CPU candidate that is not finally selected; a selected candidate with confirmed dispatch; and a transition whose decision fails before arbitration. Assert that each transition yields an assessment window, absent stages are reported explicitly, exact screenshot pairs are linked only by observation/execution correlation, and failure is not labeled as arbitration rejection. Include a retained-artifact regression for this episode asserting that frame 52 is reported as missing rather than fabricated or replaced by a nearest frame.

**Measurable acceptance criteria**

For a fixture with three lifecycle transitions, report 3/3 transition windows and separately reconcile candidate availability, CPU selection, final arbitration, dispatch, and outcome for each; report zero candidates when none are evidenced. Every attached screenshot must match the exact correlated observation, and missing post frames must have a specific reason. Re-analysis of this artifact must identify the observation-52 runtime failure and must not claim a retained exact post-transition frame.

**Remaining uncertainties**

The screenshot at frame 48 visibly shows gameplay, while the lifecycle transition is logged at observation 52. Without an exact retained screenshot for observation 52, the precise visual boundary and post-transition state at that observation remain unverified. The screenshots establish that the frame-40 click targeted the visible Play control and that frame 44 remained on the title screen; they do not establish whether that click caused the later active state.

### NEW-01 — Benchmark configuration does not match the standard protocol

**Consolidated issue IDs**

NEW-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**



**Functional groups**



**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

Check B-01 fails because the run uses Lumine2-EN instead of the declared gpt-6-luna reference model and a 30-second duration without a matching explicit duration override. The run is explicitly labeled custom_game_subset, so its zero aggregate score is not comparable to the standard version benchmark.

**Source functions**

Run metadata: `/home/zodrak/gca/data/experiments/V10.2.80/20261216_1428/abti/deterministic-evidence.json` (`benchmark.config`). Matching smoke metadata: `/home/zodrak/gca/data/experiments/V10.2.80-lumine2-history-recovery/v10-2-80-gca-smoke-20261216/config.json`. No source function is implicated by this configuration-only finding.

**Root cause**

No gameplay defect is established. The run is a custom smoke test whose metadata does not record the explicit 30-second override present in the matching recovery artifact. The model and duration differ from the standard reference by design for this custom run.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": [], "justification": "The investigation question is resolved: this was a custom smoke test. No gameplay implementation defect or authorized roadmap change is evidenced; the run is not comparable to the standard version benchmark.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

No code correction is supported. Preserve this run as custom smoke evidence and keep it out of standard version comparisons. For future custom runs, persist the explicit duration override and purpose in run metadata; use the declared reference model, four-game set, and standard duration when producing standard benchmark evidence.

**Regression test**

Regression test: construct a custom one-game 30-second Lumine run configuration and verify it persists `benchmark_scope=custom_game_subset`, `duration_override_s=30.0`, and a smoke-test purpose; verify B-01 does not treat it as standard benchmark evidence. Separately verify a standard profile still requires its declared model and 300/600-second duration. No test was run during this read-only investigation.

**Measurable acceptance criteria**

For a custom 30-second smoke configuration, persisted metadata contains the matching explicit override and custom scope, and standard benchmark aggregation excludes it. For standard evidence, configuration matches the declared reference model, game set, and duration. Validate by inspecting the persisted configuration and B-01 classification; do not infer gameplay improvement from scores.

**Remaining uncertainties**

Previously established: The compact index and referenced configs establish intended custom-smoke scope. They do not establish who authored the run or the original command invocation. No additional trace or screenshot inspection was needed to resolve this configuration-intent question.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 3 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=3.
