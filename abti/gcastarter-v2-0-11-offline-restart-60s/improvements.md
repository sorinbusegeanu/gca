# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

high (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### off_line:long_inter_dispatch_gap — Cause of repeated 16.4-second dispatch gaps is unresolved

**Consolidated issue IDs**

off_line:long_inter_dispatch_gap

**Related findings / functional areas / groups**

off_line:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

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

off_line

**Trace evidence**

Two gaps span 0.4–16.8 seconds and 16.8–33.2 seconds. Boundaries are events 5f5e62f603824d039421b925bcf2cfff → 7190075b454947f78135d68e6432cc58 and 52c792b0a11a44ff8e4507aa2dc57137 → 9d36b63076544f998d15921b6b92a224. The evidence labels them inter-dispatch gaps and notes held input may have continued; it does not establish whether gameplay was idle or an action remained held. The run records 48 confirmed physical actions and 149 completed programs, but these totals do not identify the cause of the gaps.

**Source functions**

Artifact: data/experiments/GCA-Starter/V2.0.11/gcastarter-v2-0-11-offline-restart-60s. Trace: episodes/gcastarter-v2-0-11-offline-restart-60s_r01_01_off_line_off_line/trace.jsonl, referenced event IDs 5f5e62f603824d039421b925bcf2cfff, 7190075b454947f78135d68e6432cc58, 52c792b0a11a44ff8e4507aa2dc57137, and 9d36b63076544f998d15921b6b92a224. Source functions: agents/gcastarter.py::_script_action_chunk and _decide_script_v2; gca/gga_benchmark.py::_record_macro_input_dispatch. Screenshots: none supplied; observation IDs gga-1:off_line:4, :332, and :660.

**Root cause**

The evidence does not establish that a confirmed held action continued across both gaps, nor that the controller failed to dispatch an available action. The first interval is consistent with sustained Space input followed by release at the endpoint. The second has no held key confirmed at either boundary. Since the trace records repeated CPU decisions and completed programs, absence of a physical keydown dispatch alone does not demonstrate a suppressed action. The gap finding may conflate time between physical input events with time without controller execution; whether the second interval included sustained input or idle gameplay remains unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace supports a likely held-input explanation for the first gap but does not settle whether input persisted throughout it, and does not determine held state or controller suppression for the second. No roadmap association or defect is demonstrated.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Keep the investigation open. Improve gap interpretation to correlate physical input transitions with execution start/completion, program duration, and confirmed held-state transitions; classify a controller dispatch failure only when an available executable action has no corresponding execution. Preserve raw inter-dispatch timing as a separate measurement.

**Regression test**

Add a trace-fixture regression covering (1) a long execution with Space confirmed held at the start and released at completion, which must not be classified as idle or a missed controller dispatch; (2) repeated completed programs with no held key at either gap boundary, which must remain inconclusive absent execution evidence; and (3) an available action with no corresponding execution, which must be classified as a dispatch failure. Verify interval boundaries and event correlations without requiring gameplay.

**Measurable acceptance criteria**

For each fixture, the report must match the expected classification and cite the associated event and execution IDs. A dispatch-failure classification requires an available action and no execution; a held-input classification requires confirmed held-state evidence spanning the interval. The retained artifact remains inconclusive for the second gap unless stronger evidence is available.

**Remaining uncertainties**

Trace events do not establish held-state continuity between boundary records; screenshots are unavailable. Consequently, whether gameplay was idle and whether the controller suppressed an executable action cannot be resolved from this artifact. No semantic decision assessment is supported by exact pre/post screenshot evidence.

### B-01 — Run configuration differs from its registered benchmark profile

**Consolidated issue IDs**

B-01

**Related findings / functional areas / groups**

off_line:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**



**Functional groups**



**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

off_line

**Trace evidence**

ABTI B-01 fails because the run used model `gamescaling` while the registered V2.0.11-GCA-Starter profile expects `gpt-6-luna`. The run is marked invalid for reference comparison, so its score cannot establish a compatible version comparison.

**Source functions**

Artifact files: `config.json`, `official_agent_config.json`, `abti/benchmark.log`, and `episodes/gcastarter-v2-0-11-offline-restart-60s_r01_01_off_line_off_line/trace.jsonl` line 8. Current runner backend selection is in `tools/gcastarter.py` (`main`, especially backend selection around lines 211–228), but this is not evidence of which runner code or invocation produced the historical run. The roadmap contains no authoritative milestone that resolves this intent question.

**Root cause**

Unresolved whether choosing GameScaling was an intentional model experiment or an unintended configuration override. The artifacts show a consistent GameScaling runtime selection in both benchmark and official-agent configuration, alongside a GPT-6-Luna profile path, but provide no recorded invocation or intent explaining that combination.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": [], "justification": "Evidence confirms an effective GameScaling selection for a custom one-game subset, but cannot determine whether it was intentional or an unintended override. No defect or roadmap association is established.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Record the effective model/backend selection and the requested profile/override in the run manifest, including the runner invocation or an explicit experiment label. For custom subsets, mark the run as a model experiment when its effective model differs from the registered profile; retain the invalid-for-reference-comparison status unless the registered configuration is actually used.

**Regression test**

Add a runner/configuration regression that supplies a registered profile plus a model override and verifies the artifact records both the expected and effective model, the override source, and custom-experiment status. Also verify a run without an override records the registered model as effective.

**Measurable acceptance criteria**

For each run, machine-readable artifacts must identify the registered model, effective model, and whether a model override was supplied. A mismatch must remain invalid for registered-profile comparison and be clearly labeled as a custom model experiment only when the override is explicitly recorded. The historical run’s intent remains unresolved without invocation or owner intent evidence.

**Remaining uncertainties**

The historical runner invocation and an explicit record of the selection’s intent are absent from the supplied compact evidence and inspected run metadata. No semantic decision classification is warranted: the cited trace decision and screenshot do not support a conclusion about model-selection intent.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 299 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=299.
