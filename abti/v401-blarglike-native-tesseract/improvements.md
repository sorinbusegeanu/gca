# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

critical (1), high (1)

**Counts by target version**

Unresolved (1), V4.0.1-GCA-Starter (1)

## Current-version corrections

### V401-01 — All strategic inference requests fail, leaving no strategic guidance

**Consolidated issue IDs**

V401-01

**Related findings / functional areas / groups**



**Category**

DEFECT

**Severity**

critical

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-06 records 30 submitted requests, 30 inference failures, zero successful responses, and zero parse failures. Failures recur at 10-second intervals, including event 7547f820ed2343599cff0f725398105e at 0.4 s and 0ec3eb93ad8243ef9231c55ca5ccb119 at 10.4 s. Benchmark metrics also report zero effective actions and normalized score 0.0; these outcomes are associated, not proof of the inference failure’s specific gameplay effect.

**Source functions**

Supplied benchmark evidence: R-06 and event IDs above. Supplied source status lists agents/_gcav4/agent.py and agents/_gcav4/gameplay.py as modified, but provides no function or line identifying the failure cause.

**Root cause**

The configured Gamescaling backend failed every request. Evidence does not identify whether the cause is endpoint, transport, service, or another backend failure, so the request-failure cause needs tracing before selecting a specific code correction.

**Roadmap milestone**

V4

**Recommended target version**

V4.0.1-GCA-Starter

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

failed

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V401-02 — Strategic response failure is followed by repeated left-input dispatches

**Consolidated issue IDs**

V401-02, blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The supplied decision windows repeatedly pair strategic-response-failure classifications with agent.decision actions that dispatch ArrowLeft for 200 ms. Examples: event e761cc7c20aa4ee9915281087f6a4fcf, observation gga-1:blarglike:4, then dispatch event 1a7c9e2c59754eb78fac10322bdb276e; event ffb4b368fc19499c94c0209938f40440, observation gga-1:blarglike:204, then dispatch event cb4c1ad12ed04dafb49d11fd85d41092. Trace summary reports 1,499 selected decisions, 1,498 dispatches, and zero terminal execution feedback. It does not establish whether the repeated input is fallback behavior, native CPU selection, or an appropriate action for the observed game state.

The supplied functional diagnostics report 1,499 candidate observations and behavior transitions but zero reusable-behavior candidate observations, zero candidate records, and zero CPU-selected behavior observations. The supplied finding references events e761cc7c20aa4ee9915281087f6a4fcf, 527f3852287541e8bf7f7774374e2d35, 08f37c689c344d6887acbfa664d22289, and d5870459e2894104af407739da342bb5. No exact pre/post screenshot pair is linked to the decisions.

**Source functions**

`agents/_gcav4/gameplay.py`: `_decide_native` (around lines 140–165) submits/harvests strategy separately, selects via `_ucb_scores` and `behaviour_choice`, and emits `gcav4.action_selection`; `_decision` (around line 261) converts the selected native action. `agents/_gcav4/agent.py`: `decide`, `_harvest_strategic_response`, and `_publish_strategic_scheduler_snapshot` (around lines 140–152). Trace `episodes/v401-blarglike-native-tesseract_r01_01_blarglike_blarglike/trace.jsonl`, lines 6, 10–16, 494–499; observations `gga-1:blarglike:4` and `gga-1:blarglike:204`. Screenshots: `episodes/v401-blarglike-native-tesseract_r01_01_blarglike_blarglike/screenshots/frame-000000004.jpg` and `frame-000000008.jpg`.

Trace: episodes/v401-blarglike-native-tesseract_r01_01_blarglike_blarglike/trace.jsonl, lines 10-12 and 21-23; decision event IDs e761cc7c20aa4ee9915281087f6a4fcf and 527f3852287541e8bf7f7774374e2d35; physical dispatch IDs 1a7c9e2c59754eb78fac10322bdb276e and 1f2b3b6d759244c788888351dfe75b1b. Observations: gga-1:blarglike:4 and gga-1:blarglike:8. Screenshots: episodes/v401-blarglike-native-tesseract_r01_01_blarglike_blarglike/screenshots/frame-000000004.jpg and frame-000000008.jpg. Source functions: nested refresh_entity_candidates callback in harnesses/hybrid.py (candidate-pool emission gate); _update_visual_entity_candidates in harnesses/hybrid.py; _trace_behavior_dispatches in harnesses/hybrid.py; reusable_behavior_step in harnesses/cpu/behaviors.py.

**Root cause**

The strategic failures do not cause the representative ArrowLeft selections: the CPU controller selects an arm synchronously, while strategic requests are submitted and harvested asynchronously. In the first window, the action selection precedes the model failure. The native selection event exposes the selected UCB arm but not the full candidate set or its scores, and the final action has no candidate ID. Thus the immediate selection path is established, but why UCB repeatedly prefers ArrowLeft, whether arbitration changed the chosen arm, and whether the repeated actions are generally appropriate remain unresolved. R-13's zero terminal count is consistent with the inspected feedback being `running`, despite the presence of nonterminal feedback events.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7"], "justification": "The representative action source is established as native UCB and is temporally independent of the subsequent strategic failures. The complete UCB candidate pool/scores and episode-wide causal outcome evidence are absent, so the repeated selection's cause and policy correctness remain unresolved.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

For a corrective change, preserve the independent CPU path but emit bounded per-decision evidence for the eligible UCB arms and scores, selected arm, behavior-guidance contribution, and arbitration result. Record the strategic request state separately from the action's selection provenance. Ensure physical execution feedback reaches a terminal state or explicitly records why it did not, and retain the exact paired post-action observation. Then use that evidence to determine whether repeated UCB selection warrants a policy correction; current evidence does not justify changing the policy.

Emit a bounded cpu.dynamic_candidate_pool snapshot for every observation, including an explicit zero behavior_candidate_count and empty behavior_candidates when none are available. For selected candidates, retain links from candidate availability through CPU selection, final arbitration, action.execution, physical input.dispatched, and the exact pre/post screenshot references. This would distinguish absent candidates from omitted evidence and enable later effectiveness assessment.

**Regression test**

Add a deterministic regression fixture with a pending strategic request that later fails and a CPU UCB selection. Assert the selected action's source and candidate/arm provenance remain CPU-owned, the later strategic failure cannot retroactively determine or relabel it, arbitration records the final selected action, and dispatch feedback can be correlated through terminal state and paired post-action observation. Add a fixture for repeated selections that verifies all eligible-arm scores and selected-arm evidence are persisted. No tests were run for this read-only investigation.

Add a focused regression for refresh_entity_candidates that verifies an empty pool emits a zero-count snapshot and a populated reusable-behavior pool emits candidate identity and observation linkage. Add a trace-contract regression proving a selected candidate ID is preserved through arbitration, action execution, physical dispatch, and linked pre/post screenshot references. No tests were run during this read-only investigation.

**Measurable acceptance criteria**

On the deterministic fixture, 100% of selected decisions expose candidate/arm availability, selected arm, arbitration outcome, and request state with stable observation/execution correlations. Every dispatched action reaches a terminal feedback record or an explicit missing-terminal reason; paired post-action screenshots resolve for at least 95% of dispatches. On a future matched 300-second Blarglike run, report the ArrowLeft selection and dispatch counts, selection provenance, terminal-feedback coverage, and exact pre/post screenshot assessments; claim gameplay improvement only if normalized score improves under the existing benchmark protocol.

In a retained representative behavior window, trace evidence must show candidate availability for each relevant observation, CPU selection or explicit non-selection, final arbitration outcome, and linked execution and physical dispatch IDs. When a behavior is selected, its candidate ID must match across those stages and pre/post screenshot references must resolve. Empty-pool observations must be explicitly recorded with count zero. This establishes observability; behavior effectiveness still requires independently supported visual outcome assessment.

**Remaining uncertainties**

Previously established: The compact index names only two representative repeated decisions; it does not provide their complete UCB candidate pools or score breakdowns. Only the first supplied decision has an explicitly paired post-action screenshot among the evidence inspected. No episode-wide conclusion about repeated ArrowLeft effectiveness or causal effect on score is supported.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1499 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1499.
