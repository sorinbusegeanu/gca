# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

medium (3)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V889-04 — Action accounting disagrees with traced completions and physical dispatches

**Consolidated issue IDs**

V889-04, blarglike:long_inter_dispatch_gap

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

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

R-12 reports 583 effective actions, 291 traced completed actions, 292 selected action decisions, and 208 physical inputs. It reports a 292-action discrepancy and 83 completed execution IDs without physical dispatch. R-12 evidence event IDs are null; supplied evidence does not identify the exact accounting producer or establish whether the discrepancy is runtime behavior or metric aggregation.

Three inter-dispatch gaps over 1 s were reported. The finding references events 4dcd36d1240345d2a76e7e7b33cccffb, 0b1258b5e2744cffa5752bb8d72efa92, 8440013aa5774439a12429e74960e121, de84df7c5e4d4096a1670be1d800c978, 6f7004af10044fff901158c6e65b6114, and d3163a78eeb747c38fdf9bfa6b9106d2. Evidence does not establish whether a confirmed held action spanned the gaps or whether the decision path suppressed an executable action.

**Source functions**

`gca/gga_benchmark.py::_execute_program` (successful executor completion and effective-action increment, around line 2521); `tools/abti/runtime_evidence.py::episode_runtime` (selected-decision and feedback-event counts); `tools/abti/checks.py` (R-12 comparison). Trace events: `1c1ae1f41a3d44dca9daab91d65b9c03`, `4dcd36d1240345d2a76e7e7b33cccffb`, `07b463ac10ae43cdb0b5a8d1d8b150cb`, `24fe76e4bbd445f3ade6b0298d855af0`, `0b1258b5e2744cffa5752bb8d72efa92`, `4fe893126c254e7fbe37b77060b6da83`, `822e05be3b1449b3b72c9c97eaec1297`, `8440013aa5774439a12429e74960e121`, `7c17206018464d5aa5b6e2de7a845c79`.

agents/lumine2_cpu.py:1235-1266 (`Lumine2CPUPolicy._monitor`, lifecycle wait selection); agents/lumine2_cpu.py:1452-1470 and 1640-1673 (`Lumine2CPUPolicy.decide`, proposal selection and idle wait).

**Root cause**

The compared values count different things. `effective_actions` counts successful low-level executor commands, while `selected_action_decisions` counts decisions and `completed_actions` counts feedback trace events. Thus 583 is not expected to equal either 292 or 291. The source establishes the metric producer and its counting rule. The supplied evidence does not identify which 292 of the 583 command completions lack a corresponding feedback event, or whether feedback is intentionally emitted at a different granularity; the detailed mismatch remains unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The producer and differing count units are identified, but the supplied compact evidence does not reconcile the additional 292 command completions to trace events. The investigation does not establish a runtime defect or an authoritative roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Use an explicit shared counting unit and execution identity for accounting: either report effective actions as completed executor commands and compare it to command-completion records, or derive a separately named decision-level count from feedback. Ensure every successful executor command has one authoritative completion event carrying its command ID and parent decision/execution ID, including wait and multi-command programs; preserve physical dispatch as a separate measure.

For each wait, retain bounded trace evidence of lifecycle state, candidate availability, grounding result, arbitration outcomes, and the reason no executable action was selected. If a grounded executable candidate exists, select it rather than emitting the idle wait; keep waits when no candidate is executable or the lifecycle state requires waiting.

**Regression test**

Add a synthetic trace/accounting regression covering one decision with multiple executor commands, a wait command with no physical dispatch, a failed command, and a successful command. Assert that completed-command metrics equal unique successful completion IDs, selected-decision metrics equal non-skip decisions, and physical dispatch metrics equal dispatched input IDs; assert no false equality between these distinct units.

Add focused `Lumine2CPUPolicy` tests for both branches: a grounded executable candidate must be selected instead of idle wait; with no grounded candidate, an intentional wait must be selected and its reason traced. Add a trace regression fixture covering a short key press followed by waits and verify that the analyzer does not count the later interval as a held action.

**Measurable acceptance criteria**

On synthetic cases, every successful executor command has exactly one trace completion ID and the reported completed-command count matches unique successful completion IDs. Selected decisions and physical dispatches remain separately and correctly counted. On a retained benchmark artifact, R-12 must reconcile each measure to its own trace-derived unit and report no unexplained count discrepancy.

On the three reported windows, trace reconciliation must show no held key or button after the 50 ms press, every intervening decision must have a recorded wait or suppression reason, and any grounded executable candidate must be dispatched within 1.0 second. Across a retained regression fixture, unexplained gaps over 1.0 second must be zero.

**Remaining uncertainties**

The compact index does not include per-command completion event IDs or prove whether `action.execution_feedback` represents each command or a parent execution. No exact 583-to-291 reconciliation is asserted. No decision-quality or causal outcome assessment is supported or included.

### Unresolved — Three decision timeouts during the episode

**Consolidated issue IDs**

Unresolved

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

blarglike

**Trace evidence**

R-05 reports decision timeout/error events 8955d263d1f6439aa5e5d7ff5a659654 at 18.2 s, 79a279ca34cf4ed1bf2210bd62ab078a at 34.8 s, and 91f01c8272c744cf8cfa4b02edcc9da3 at 51.4 s. Aggregate metrics report three decision timeouts and zero execution errors; the supplied evidence does not give timeout-stage details or a cause.

**Source functions**

`agents/gga_adapter.py`: `GGABenchmarkAgent.decide`, specifically the pending Lumine/CPU handling around lines 1880–1940 and the decision future timeout/fallback path around lines 1994–2030. `_decide` is invoked at the timed future boundary; available trace evidence does not isolate its internal slow operation.

**Root cause**

The confirmed timing-out stage is the adapter’s top-level decision future wait in `GGABenchmarkAgent.decide` (the `future.result(timeout=self.decision_timeout_s)` boundary), not a demonstrated inference timeout. For each event, the 200 ms budget expired before `_decide(observation)` returned. The adapter then selected a `wait` fallback with `release_inputs: true`; that fallback completed. The CPU candidate logged by arbitration was not dispatched for that observation. Whether the top-level future was awaiting CPU selection, model inference, or other decision work at the instant it expired is unresolved by the trace, as is any downstream gameplay effect beyond the fallback dispatch.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The adapter timeout and its release-input wait fallback are evidenced, but the internal delayed operation and gameplay impact are not. The supplied roadmap association is empty; an authoritative milestone cannot be assigned from this evidence.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Improve timeout observability at the adapter boundary: include the timed-out decision kind/stage and pending operation owner in `runtime.decision_timeout`, and preserve a trace link from the timeout fallback to the CPU candidate that was selected but not dispatched. If stage evidence confirms CPU proposal computation is the delayed operation, allow an already-computed eligible CPU proposal to be dispatched within the same observation’s remaining budget instead of emitting a release-input wait. Do not change timeout or fallback policy based on these traces alone.

**Regression test**

Add a deterministic adapter test with controlled futures: (1) decision future exceeds 200 ms while CPU selection yields an eligible action; assert timeout stage/owner are recorded and assert current behavior’s fallback/dispatch linkage is accurate; (2) CPU proposal completes within budget; assert it is dispatched and no timeout is emitted; (3) delayed inference with CPU fallback; assert timeout is attributed to decision orchestration rather than mislabeled as an inference timeout. Assert no held-input release or action dispatch is misattributed to the timed-out observation.

**Measurable acceptance criteria**

For each controlled case, the trace identifies the actual timed-out decision stage/owner, records one terminal outcome for the observation, and links any fallback or candidate dispatch to that observation. For a retained replay of these three trace windows, report whether the CPU candidate was dispatched or the release-input wait was selected; do not claim gameplay score improvement absent a benchmark. Any proposed policy change requires a matched benchmark showing fewer timeout fallbacks without increased decision timeouts or execution errors.

**Remaining uncertainties**

Previously established: The timeout event payload records only observation ID and 0.2 s budget. It does not identify which `_decide` sub-operation was pending. Later `http_inference` start records do not prove inference caused these earlier decision-future expirations. The traces establish a fallback wait completed and a CPU candidate had been selected in arbitration, but do not establish that releasing inputs caused a gameplay loss. No causal outcome or score effect is inferred.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### blarglike:visual_quality_not_assessed — Selected behavior outcomes lack visual assessment

**Consolidated issue IDs**

blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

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

blarglike

**Trace evidence**

Sixteen behavior transitions were reported, but no behavior candidate observations were sampled for assessment and there were zero windows with retained pre/post screenshots. No component decision windows or attached visual evidence were supplied, so behavior effectiveness cannot be judged. Related finding evidence references events 3c3a12a442cf421b839abd4bcf96d0ef, fe101cd063a9457e9702a2485f965cd0, d5bda2abf4c347a08de5a2d6a66bf217, and edc21ddf8bf34f64ab543b5c7d0c7690.

**Source functions**

agents/gga_adapter.py::_retain_pre_action_screenshot (emits evidence.screenshot_retained with observation_id, frame_id, path and role=pre_action); agents/gga_adapter.py::_trace_observation (emits input.dispatched from physical input events); agents/gga_adapter.py::_emit_agent_decision_event (records selected action, source observation and screenshot reference).

**Root cause**

The original claim that no sampled behavior observations or retained screenshots existed is too broad for this trace. Exact retained frames and source-observation-to-dispatch correlations exist for representative decisions. However, the evidence is not a complete visual assessment package: it lacks a post-action frame for the ArrowDown dispatch and an explicit selected pre/post pair with visual assessment metadata. Thus this evidence corrects the stated evidence gap but does not demonstrate that behavior outcomes were assessed.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7"], "justification": "This read-only investigation found partial pre/post and dispatch evidence, but not complete visual assessment coverage for representative behavior transitions. It does not establish a runtime defect or support assignment to a roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Retain and explicitly pair one exact pre-action frame with the first post-action observation for each sampled CPU behavior and final-arbitration decision. Record the execution_id, candidate_id, selected action, source observation_id, physical_dispatch_id, both screenshot paths, and whether the post frame is available. Ensure the sampling path captures the post frame after dispatch, including cases where the action produces no visible change.

**Regression test**

Add a trace-fixture regression covering a CPU-selected action and a final-arbitrated action: assert that each sampled record resolves to a retained pre-action screenshot and the first retained post-action screenshot after its matching physical dispatch, with observation and execution IDs correlated. Include a no-visible-change case and a missing-post-frame case; the former must remain assessable and the latter must be reported as incomplete rather than silently counted as assessed.

**Measurable acceptance criteria**

In a representative retained benchmark trace, at least one CPU-selected behavior and one final-arbitrated behavior each have a verifiable pre-action screenshot, matching physical-dispatch evidence, and a verifiable post-action screenshot. Every pair resolves to its exact observation and execution IDs; missing post frames are explicitly counted. No gameplay score change is required to accept this evidence-capture correction.

**Remaining uncertainties**

Previously established: Only the four indexed decisions and screenshot files were inspected. No claim is made about other behavior transitions in the trace or elsewhere in the artifact. The ArrowUp pre/post images appear visually unchanged; that does not establish whether the input was ineffective or whether the game state required another action. The ArrowDown post-action frame is not among the indexed screenshots.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 16 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=16.
