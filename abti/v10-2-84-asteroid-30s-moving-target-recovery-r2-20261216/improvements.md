# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (1), low (1), medium (3)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### R-12 — Action accounting reports more completed actions than selected action decisions

**Consolidated issue IDs**

R-12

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

Asteroid Capitalist

**Trace evidence**

Check R-12 reports 39 selected action decisions, 106 completed action feedback records, and 119 effective actions; it flags both counts as exceeding selected decisions. The same check reports 24 completed programs and 27 physical inputs. The supplied evidence does not establish whether these counters measure comparable units or represent an accounting defect.

**Source functions**

tools/abti/checks.py:1293-1310 (R-12 comparison); tools/abti/runtime_evidence.py:40-44, 162-184 (decision and feedback counts); agents/gga_adapter.py:_action_outcome and _trace_observation (feedback construction and emission); gga/gga_official_benchmark.py:_read_official_run:768-778 (effective-action aggregation). Trace: episodes/v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl.

**Root cause**

R-12 contains an invalid cross-unit comparison: tools.abti.checks.run_checks compares effective action totals and raw completed feedback record counts against selected non-skip decision count. tools.abti.runtime_evidence.episode_runtime defines completed_actions as the number of completed feedback records, while the benchmark's effective_actions uses a different aggregation. The evidence supports a defect in the R-12 comparison logic. It does not establish that executions were duplicated in the runtime or attributed to unselected decisions; the aggregate totals alone cannot prove either.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The R-12 invariant compares distinct counters without reconciling their units, causing a false defect classification. The issue is an ABTI accounting-check defect; no authoritative roadmap milestone association is established by the supplied evidence.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.84-lumine2-gameplay-recovery"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Change R-12 to compare like units with explicit provenance. Count completed executions by unique execution_id and terminal state, treating running updates as nonterminal and repeated updates as one execution. Keep effective action commands, selected decisions, physical dispatches, and program completions as separate measures; do not fail merely because one measure exceeds another unless the trace establishes an invalid correlation or duplicate terminal completion. Label unavailable reconciliation evidence as insufficient rather than faulty.

**Regression test**

Add a regression test for tools.abti.checks.run_checks using a synthetic trace with fewer selected decisions than feedback records, including repeated running updates, terminal feedback, multiple physical input events, and a multi-step program. Assert that raw record-count differences do not trigger R-12; assert that a duplicated terminal completion for the same execution_id or a completion with no valid execution provenance is detected. Also verify effective-action aggregation against the same synthetic run's unique completed executions and accepted atomic actions.

**Measurable acceptance criteria**

On the synthetic regression, R-12 does not fail solely because feedback-record or effective-action totals exceed selected-decision count. Every counted completed execution is attributable to one unique execution_id and a valid selected or CPU execution source; repeated running updates do not add completions. Any duplicate terminal completion is reported, and genuinely missing provenance is reported as insufficient evidence. No gameplay run is required for this accounting fix.

**Remaining uncertainties**

The trace demonstrates differing counter semantics and recurring feedback records. It does not prove whether any of the 106 completion records represent duplicate terminal outcomes or whether each of the 119 effective actions has correct execution provenance. Exact causal reconciliation would require correlation-level aggregation across the complete trace; no such per-execution audit was performed here. No screenshot-based semantic decision assessment was made.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### asteroid_capitalist:lifecycle_uncertainty — Lifecycle remains uncertain during the opening transition

**Consolidated issue IDs**

asteroid_capitalist:lifecycle_uncertainty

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

Asteroid Capitalist

**Trace evidence**

The supplied finding reports 2.0 seconds in uncertain lifecycle state and 0.6 seconds in title state, with lifecycle gate diagnostics missing. CPU-to-Lumine ownership began at observation gga-1:asteroid_capitalist:56; later recovery handoffs were recorded at observations 260 and 460. The episode scored 0.0, but this run does not establish that lifecycle uncertainty caused the score.

**Source functions**

Trace: fd0d1952d98946dabda350eff1398ec3 (line 4); observation 56 evidence: 9741cb64508e4411a910290c422e8e43, 15aa28b887064bd19dd193d54c6e030a, b2faaa24cc5d430484763084fe0ddf89 (lines 98–100); opening screenshot: episodes/v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg. Source references were not supplied, so source function names cannot be confirmed under the requested evidence boundary.

**Root cause**

No lifecycle gate rejected confirmation in the retained evidence: the lifecycle transitioned to active at observation 56. The earlier uncertain state has no recorded rejecting gate or gate diagnostics. Although observation 56 was newly delivered after the opening click (input dispatched at observation 44), the trace marks its capture timestamp uncertain and retains no exact screenshot for that observation. Therefore the evidence does not establish whether source-valid post-input visual evidence was available to the confirmation logic.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The episode confirms eventual activation but lacks the gate diagnostics and exact post-input visual evidence needed to establish a defect or assign a roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Instrument the lifecycle confirmation boundary to emit the gate name, evaluated predicates and outcomes, input/source observation IDs, capture timestamp provenance and uncertainty, and the exact evidence observation ID used for confirmation. Keep confirmation gated on valid fresh evidence; do not bypass it.

**Regression test**

Add a deterministic lifecycle transition regression using retained opening-transition frames: provide a title observation, a post-click observation with uncertain capture timestamp, then a source-valid fresh active observation. Assert that the trace identifies each evaluated gate and evidence source, does not confirm from uncertain/stale evidence, and transitions only when valid fresh evidence satisfies the gate.

**Measurable acceptance criteria**

In replay, every uncertain-to-active or title-to-active decision has a gate diagnostic linked to its input and evidence observation IDs. Uncertain or stale evidence never confirms active; fresh source-valid active evidence confirms within one subsequent observation. Test must assert the gate outcome and trace linkage; gameplay score is not an acceptance proxy.

**Remaining uncertainties**

Previously established: The trace does not identify the confirmation gate implementation or record a screenshot at observation 56. It cannot establish whether uncertainty came from a gate rejection, timestamp provenance, or missing visual evidence. No semantic decision quality or causal score claim is supported.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### R-05 — Decision timeouts recorded during the episode

**Consolidated issue IDs**

R-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist

**Trace evidence**

The run reports 16 decision timeouts and R-05 cites timeout/error events, including 540a6f2ebe114bc18531178348f05c84 at 2.8 seconds and c2e941d700664b43ad31cecf83debc22 at 4.8 seconds. Supplied inference records show completed requests and valid empty actions, while R-06 reports no failed requests or parse failures. The evidence does not establish how these records map to decision deadlines or lost gameplay actions.

**Source functions**

agents/gga_adapter.py: GGAAgentAdapter._wait_future, _pending_lumine_fallback, and the timeout/late-result branches in the decision method (around lines 1015–1027, 1507–1550, and 1888–1945). The timeout branch emits runtime.decision_timeout with observation_id and decision_budget_s; the later pending-result branch emits completed_late and may discard stale/over-window proposals. The trace does not emit a shared request ID linking timeout, inference terminal, fallback, and dispatch.

**Root cause**

Confirmed deadline overruns, not inference failures: both model requests completed successfully but exceeded the adapter’s 200 ms wait. The late-result policy then discarded them because their completion latency exceeded the 400 ms acceptance window. One non-empty action was consequently not dispatched; the other result was empty. Neutral fallback chunks continued, but their trace correlation does not reliably identify the timed-out decision. Evidence does not establish additional gameplay delay or its effect on outcome.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The evidence resolves what happened in these two cases but identifies a trace-correlation gap and does not establish a broader runtime defect or authorize a behavior change. Retain as investigation until decision-to-dispatch attribution is reliable.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Add a stable decision/request ID and monotonic start/deadline/completion timestamps to timeout, inference terminal, fallback, and action-dispatch events. Ensure fallback and feedback carry the same source observation ID as the timed-out decision. Keep the current stale-result policy unless separate evidence supports changing action behavior; the present evidence supports fixing attribution, not changing gameplay policy.

**Regression test**

Add deterministic adapter tests near tests/test_gga_adapter.py:730 and tests/test_lumine2.py:1067 using controllable futures. Cover a non-empty result completing after 0.2 s and beyond the 0.4 s late window, and a valid-empty result with the same timing. Assert one timeout per missed deadline, matching decision IDs and observation IDs across timeout/terminal/fallback/feedback, late non-empty result discard, empty result classification, and no attribution of fallback input to observation 0. This was a read-only investigation; tests were not run.

**Measurable acceptance criteria**

For both deterministic cases, the trace links exactly one timeout to its inference completion and records actual elapsed latency greater than the 0.2 s budget. Fallback and execution records identify that same decision’s observation. The non-empty late result is explicitly recorded as discarded with no dispatch of its proposed input; the empty result is recorded as empty with no proposed input lost. ABTI timeout counts equal the number of linked deadline misses, with no unmatched timeout or fallback attribution.

**Remaining uncertainties**

Previously established: No semantic decision assessment is supported: the supplied screenshots are frame 4, 44, and 48, not exact pre/post evidence for observations 56 or 96. Relevant screenshot paths supplied in the compact index: episodes/v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg, frame-000000044.jpg, and frame-000000048.jpg. No screenshot was used to judge action quality. The feedback event ID for observation 96 is 8e836aad1b684c60af1d5bbc4620d407. Causal gameplay impact beyond the non-dispatch of observation 56’s late proposal is not established.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### asteroid_capitalist:long_inter_dispatch_gap — Long gaps between physical action dispatches

**Consolidated issue IDs**

asteroid_capitalist:long_inter_dispatch_gap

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

Asteroid Capitalist

**Trace evidence**

The supplied finding reports two inter-dispatch gaps over one second and two gameplay interruptions. The cited trace events are 21d3bc57a2194c019a9eb1e77bfbd709, 856eb58fc0ac4d98bcdfab08b251999a, 31d4b417f5744074b0e4083daa3b9e6d, and cc596446dedf4899b3c9c9eb670fe867. The run recorded 27 physical actions and 119 effective actions; the evidence does not show whether held input covered the gaps.

**Source functions**

Trace: `episodes/v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`, lines 82, 364–366, 365–366, 598–600, 731–733. Source functions: `agents/gga_adapter.py::_sequence_step` and `harnesses/lifecycle.py::_dispatch_events`; action contract semantics are in `harnesses/actions.py` around the `set_keys` description. These support intended dispatch/action interpretation but do not confirm physical hold continuity.

**Root cause**

Unresolved. The evidence does not confirm continuous held input across either long interval. The 200ms key sequence plus empty-key release step indicates the intended action is brief, but the trace lacks an authoritative per-input held/released timeline. Decision/dispatch responsibility also cannot be assigned: there are long stretches with no recorded `agent.decision` events, and supplied lifecycle telemetry is absent (R-07 and R-11 insufficient evidence).

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The cited trace shows long dispatch gaps but cannot confirm continuous input or attribute the interval to a decision or dispatch stage. Lifecycle evidence and screenshots are unavailable, so a DEFECT classification or roadmap association is unsupported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Add authoritative bounded input-state evidence at the runtime boundary: record confirmed key/button down and up transitions with execution ID, observation ID, monotonic time, and held-state snapshot. Record decision scheduling/selection and dispatch suppression or rejection reasons over the same interval. Once evidence identifies a stage, correct that stage to preserve an intended action only for its declared duration and promptly dispatch an eligible replacement action; do not infer a need to extend holds from dispatch gaps alone.

**Regression test**

Add deterministic trace-replay tests with (1) a 200ms `set_keys` sequence followed by its empty-key release, (2) an intentionally continuous hold spanning multiple decision intervals, and (3) a no-dispatch interval caused by suppressed or missing decisions. Assert reconstructed held intervals match confirmed down/up events, and that decision, selection, suppression, and dispatch attribution identifies the responsible stage without counting a dispatch snapshot as proof of continuous input.

**Measurable acceptance criteria**

For both cited intervals, trace analysis must report confirmed held duration or explicitly mark it unknown; no `held` classification may rely only on a dispatch-time snapshot. Every interval over 1s without physical dispatch must have correlated decision/dispatch-stage evidence or be explicitly classified as unresolved. Validate using synthetic trace cases and a retained artifact; gameplay score impact remains unvalidated until a corresponding benchmark is run.

**Remaining uncertainties**

No exact pre/post screenshots are available, so semantic decision quality was not assessed. Existing dispatch records expose held-state snapshots but not confirmed releases or continuous hold intervals; sparse decision events and missing lifecycle telemetry prevent locating the cause. No gameplay was run and no files were changed.

### asteroid_capitalist:visual_quality_not_assessed — Selected behavior quality is not visually assessed

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist

**Trace evidence**

The supplied ABTI finding reports 52 behavior transitions but zero sampled reusable-behavior candidate observations and zero assessment windows with pre- and post-action screenshots. No component decision windows or attached visual evidence were supplied, so behavior effectiveness cannot be judged.

**Source functions**

Supplied ABTI finding asteroid_capitalist:visual_quality_not_assessed; trace events e305fdd8f5c946289d52e1172a21c615, ffc5c19ce9954826b0e355b2e54e21b5, 57d0c8e1a4c84cd49234b44736ea0904, and ccd5993a2c794d74941f90055921f1d9. Repository function or line references are not present in the supplied evidence.

**Root cause**

The behavior transitions lack paired visual evidence and sampled decision windows in this evidence package.

**Roadmap milestone**

Unresolved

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

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 52 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=52.
