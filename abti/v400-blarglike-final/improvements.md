# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V4-B01 — Run model does not match the declared V4 benchmark profile

**Consolidated issue IDs**

V4-B01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**



**Functional groups**



**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Check B-01 fails: actual model qwen4-35b-a3b-compact, expected gpt-6-luna. The run is a custom single-game subset, so its score is not a standard V4 profile comparison. The supplied run configuration records source revision bf4e1ea516a9e19d10249fe28c2a62ccb0a1f3f6 and a dirty source tree.

**Source functions**

`docs/experiments/GCA-Starter-V4.0.0-independent-target-oriented.md` (Validation); `data/experiments/V4.0.0-GCA-Starter/v400-blarglike-final/config.json`; `data/experiments/V4.0.0-GCA-Starter/v400-blarglike-final/results.json`; `tools/abti/checks.py::_profile_mismatches`, `tools/abti/checks.py::run_checks`.

**Root cause**

The ABTI profile validator applies the standard `gpt-6-luna` expectation to this documented custom V4 selected-game protocol. In `tools/abti/checks.py`, `_profile_mismatches` initializes that expected model and has no V4 custom-experiment exception; `run_checks` reports B-01 from those mismatches. The model difference is intentional for the selected-game experiment, while the reported profile mismatch is a validator/profile-metadata defect.

**Roadmap milestone**

V4

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": [], "justification": "The implemented ABTI profile check misclassifies a documented custom V4 experiment as a standard-profile model mismatch. Correct the check/profile metadata without changing the historical run or claiming gameplay impact.", "roadmap_milestone": "V4", "severity": "medium", "target_version": "V4.0.0-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Give the documented V4 selected-game experiment an explicit profile identity or recorded model-override field, and have `_profile_mismatches` validate against that profile. Keep `gpt-6-luna` as the expected model for the standard V4 profile. For interpreting this run, use the custom V4 selected-game Qwen protocol; treat its score as custom selected-game evidence and its model-dependent behavior as Qwen behavior, not as a controlled standard-profile V4 result.

**Regression test**

Add regression coverage for `tools/abti/checks.py`: the documented V4 custom Blarglike profile with Qwen passes B-01; the standard V4 profile with `gpt-6-luna` passes; an unrecorded model override still fails. Assert the resulting configuration classification labels the Qwen run as custom and not standard-profile comparable.

**Measurable acceptance criteria**

On synthetic configs, B-01 accepts the explicitly identified V4 custom Qwen profile and standard V4 gpt-6-luna profile, while rejecting an unregistered model override. Re-analysis of this artifact identifies its score as custom selected-game evidence and does not mark it as a standard V4 comparison. This acceptance concerns configuration classification only; no gameplay-score or model-causality claim is supported.

**Remaining uncertainties**

Previously established: The artifact does not contain a separate explicit `model_override_intent` field. Intent is supported by the V4 experiment record’s selected-game protocol, which specifies the exact Qwen model and inference settings present in this artifact. The trace’s invalid V8 responses and associated observations do not establish that Qwen caused those failures or establish a comparative model effect. No exact pre/post screenshot pair is available or needed to assess this configuration issue.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:long_inter_dispatch_gap — Long gaps between physical input dispatches

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

ABTI reports 40 inter-dispatch gaps over 1 s and a maximum gap of 6.0 s; its finding frequency is 69 and recommends checking whether a held action spans those gaps. Trace examples include 466e790dfccb43318769bb067ab21c79, 96102c23203042e395517c3abff945c6, 1a63f9b9c76a46b5815e36ca2a304463, and aac3dd9de0614a88b3ece0ce5bd11ac1. Run: data/experiments/V4.0.0-GCA-Starter/v400-blarglike-final/abti/staged-investigation/evidence-package.json.

**Source functions**

Evidence package and episode trace: data/experiments/V4.0.0-GCA-Starter/v400-blarglike-final/abti/staged-investigation/evidence-package.json; episodes/v400-blarglike-final_r01_01_blarglike_blarglike/trace.jsonl. Supplied evidence does not identify a source function or line responsible.

**Root cause**

Unresolved: the supplied summary does not show whether input remained held across the gaps or whether the agent returned wait or suppressed an executable action.

**Roadmap milestone**

Unresolved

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

### V81-02 — Decision timeouts and long decision latency

**Consolidated issue IDs**

V81-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The episode reports 113 decision timeouts. R-02 records 152 decision-latency samples, mean 2.778 s and p95 10.399 s; 53 samples are invalid or exceed 2 s. R-05 confirms 113 timeouts and zero execution errors. Example timeout event IDs include b0e1481578594513bc80183e2e1a7edf and 299f3f8f25fc45de8f897e3f0cfdb621. Run: data/experiments/V4.0.0-GCA-Starter/v400-blarglike-final/abti/staged-investigation/evidence-package.json.

**Source functions**

Trace: episodes/v400-blarglike-final_r01_01_blarglike_blarglike/trace.jsonl, lines 325, 327-328, 333, 340-342, 348. Relevant IDs: b0e1481578594513bc80183e2e1a7edf and 299f3f8f25fc45de8f897e3f0cfdb621. The evidence package has no source_references, so responsible implementation source functions cannot be identified within the permitted evidence.

**Root cause**

Partially established: the sampled runtime decision boundary is 150 ms and logs late completion on the CPU path after OCR starts. Inference-caused timeouts are unproven; scheduling versus OCR versus other work is unresolved. The evidence does not reconcile the two indexed runtime timeout events with the 113 R-05 count.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The records establish a 150 ms decision-boundary overrun for sampled CPU-path observations but do not identify a source function or attribute the complete 113 timeout total. Further phase-level evidence is required before a corrective defect classification or roadmap association is supported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Instrument the decision boundary with per-observation phase start/end timings for scheduling, CPU decision work, OCR wait/work, and inference wait/work; attach the phase record to every timeout and reconcile result-level timeout counts against trace events. Then use the measurements to bound or move blocking work off the 150 ms deadline, while preserving the existing decision semantics.

**Regression test**

Add a deterministic regression test with controlled delays in scheduling, OCR, CPU decision work, and inference. Verify timeout attribution identifies the delayed phase, distinguishes inference from non-inference cases, and emits one reconciled terminal timing record per timed-out observation. No test was run in this read-only investigation.

**Measurable acceptance criteria**

For the same Blarglike benchmark configuration, every timeout in the result count has a matching trace terminal with phase timings or an explicit unresolved-attribution marker; inference versus scheduling/other counts sum exactly to the timeout total. Report timeout count and decision-latency p95 against the prior run, and claim a speedup only if measured timeout count and/or latency improves. No gameplay or benchmark was run here.

**Remaining uncertainties**

Previously established: The index does not explain the mismatch between 113 R-05 errors/timeouts and the trace summary's 2 runtime.decision_timeout events. The two observed late completions are only about 0.153 s and 0.190 s by their recorded decision_latency_s values; their event timestamps occur later, so those timestamp gaps should not be treated as phase durations. Inference samples are not linked to the supplied timeout IDs.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V81-05 — Lifecycle remains unconfirmed during gameplay

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

ABTI E-01 reports 230.8/230.8 seconds of lifecycle time as uncertain or unknown (fraction 1.0); per-game diagnostics show 100% unknown state and zero lifecycle transitions. The run records 152 lifecycle samples, but does not identify the cause. Run: data/experiments/V4.0.0-GCA-Starter/v400-blarglike-final/abti/staged-investigation/evidence-package.json. Trace events: 9f6ceb0ab6034c529e53a2a9492e3da4; 564896e241264fbb88a85e0104ab32d3.

**Source functions**

harnesses/hybrid.py lifecycle observation path, which recognizes visual signatures and calls lifecycle_manager.observe; harnesses/lifecycle.py LifecycleManager.observe, which arbitrates OCR and visual evidence and applies gameplay activity confirmation gates. No responsible failing predicate can be identified from the cited trace events.

**Root cause**

Unresolved. The enabled visual/OCR lifecycle path did not confirm active play in the indexed evidence, but the available trace events omit OCR output, visual match results, and activity confirmation gates. The 3.0s decision demonstrates that unknown lifecycle state did not suppress that eligible CPU decision. These references do not establish whether other CPU decisions were suppressed.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The evidence confirms persistent lifecycle uncertainty but does not isolate a failed predicate or show that uncertainty suppressed CPU decisions. A corrective defect and patch target are therefore unsupported.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Add bounded per-observation lifecycle diagnostics at the runtime boundary: OCR classification and source observation, visual lifecycle matches, positive_gameplay_evidence, and the decisive confirmation-gate rejection reason. Then correct the predicate shown to reject fresh active-play evidence from a visibly active scene while retaining the safeguards against stale or conflicting evidence. Preserve the existing rule that unknown or uncertain state allows ordinary CPU decisions.

**Regression test**

Add a focused regression using the retained Blarglike screenshot/observation fixtures and synthetic lifecycle evidence: verify that valid active-play evidence reaches active state, that stale or conflicting evidence does not, and that unknown state still permits an otherwise eligible CPU action. Assert the emitted diagnostic identifies the decisive gate.

**Measurable acceptance criteria**

On the existing regression fixtures, valid active evidence transitions to active within the configured confirmation window; stale/conflicting evidence is rejected with a recorded reason; and an eligible CPU action is returned while state is unknown or uncertain. For a future benchmark validation, report lifecycle state and transition counts from authoritative traces and confirm at least one CPU decision executes during uncertainty. This investigation does not claim a benchmark score effect or establish causality from score.

**Remaining uncertainties**

Previously established: Only the two indexed trace events and referenced screenshot were inspected. The screenshot demonstrates active-looking gameplay but cannot show what OCR or visual recognition returned. No exact pre/post action pair supports a semantic decision assessment.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 152 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=151.
