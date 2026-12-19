# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (2)

**Counts by severity**

low (2), medium (2)

**Counts by target version**

Unresolved (3), V1.2.6-GCA-Starter (1)

## Current-version corrections

### GCA-ABTI-ACCOUNTING-01 — Action accounting compares macro feedback with selected-decision counts

**Consolidated issue IDs**

GCA-ABTI-ACCOUNTING-01

**Related findings / functional areas / groups**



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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

R-12 reports completed_actions exceeding selected_action_decisions in all four games (1,158/377; 1,175/551; 1,155/570; 963/596). Each game also has a large negative effective_minus_traced_completed delta. The trace shows nested action execution, so these counters do not appear to share the same counting unit. One cited example is Blarglike execution 3099793d147f4a0cb51dbec8046a10a6, listed as completed without physical dispatch.

**Source functions**

`tools/abti/runtime_evidence.py::episode_runtime` counts completed feedback rows and non-skip decisions; `tools/abti/checks.py` R-12 compares those unlike totals; `gca/gga_official_benchmark.py` derives effective actions from distinct completed execution IDs. The reviewed source did not identify a runtime feedback emitter function.

**Root cause**

ABTI treats completion feedback updates as completed actions, while decisions count selected top-level outputs and effective actions count distinct completed execution IDs. Feedback may describe a completion without physical input or a usable execution ID, so the aggregate comparison is not one-to-one and R-12 reports a false accounting failure. In the supplied example, completion without physical dispatch is explicitly visible; whether each such record is a nested step or a feedback update cannot be determined from these excerpts.

**Roadmap milestone**

Unresolved

**Recommended target version**

V1.2.6-GCA-Starter

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "Confirmed ABTI accounting defect in the current version. The evidence does not support assigning the correction to a specific authoritative roadmap milestone, so it remains Unresolved; the proposal does not modify the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V1.2.6-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Define effective high-level actions as distinct completed top-level execution IDs, deduplicating execution records and feedback updates by execution ID and excluding empty IDs. Keep selected top-level decisions, completion feedback events, completed program records, physical dispatches, and nested steps as separate metrics. Change R-12 to validate compatible boundaries: selected top-level execution IDs against completed top-level execution IDs, and completion records against unique execution IDs; report feedback rows without IDs and completions without physical dispatch separately instead of treating either as a one-for-one count violation.

**Regression test**

Add focused `episode_runtime` and R-12 regression tests with (1) one selected decision and multiple completion feedback updates for the same execution ID, (2) feedback with empty ID and `actual_input:false`, (3) a nested child execution with a parent ID, and (4) a completed action with physical dispatch. Verify unique top-level completion accounting is deduplicated, diagnostic event counts remain visible, and R-12 does not fail solely because feedback updates exceed selected decisions. Use the retained four-game artifact as a read-only fixture for expected boundary comparisons.

**Measurable acceptance criteria**

For each of the four supplied episodes, report selected top-level decision count, unique selected execution IDs, unique completed top-level execution IDs, feedback event count, feedback records lacking IDs, and dispatch evidence separately. R-12 passes when counts reconcile on the same unique top-level execution-ID boundary; unmatched selected/completed IDs remain actionable failures. Regression tests cover duplicate, empty-ID, nested, and dispatched cases. Gameplay performance remains unvalidated by this investigation.

**Remaining uncertainties**

The compact evidence and focused trace excerpts do not establish whether all excess completion records arise from feedback updates, nested steps, or both. I did not retrieve every affected episode’s matching execution records. No visual decision-quality assessment was made: the supplied screenshot path is unrelated to the accounting boundary, and no exact screenshot pair demonstrates a semantic decision. No gameplay or file modifications were performed.

### GCA-ABTI-VISUAL-01 — Selected behavior visual outcomes were not assessed

**Consolidated issue IDs**

GCA-ABTI-VISUAL-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

Each game's G3 finding reports zero sampled assessment windows and zero windows with pre/post screenshots; visual assessment coverage is 0. The reported transition frequencies are 741, 1,041, 1,108 and 1,148. However, the supplied G3 candidate pipeline reports zero candidate and selected behavior records, so the transition counts alone do not establish reusable-behavior selections or their outcomes.

**Source functions**

tools/abti/analysis.py::_component_trace_windows; tools/abti/analysis.py::_functional_diagnostics (G3 behavior transition extraction and visual_assessment_coverage).

**Root cause**

The assessment-window sampler in tools/abti/analysis.py::_component_trace_windows seeds behavior review from cpu.action_selection events and component decision records. The G3 transition extractor in _functional_diagnostics also builds transitions from agent.decision events, but those transitions are not supplied as sampling targets. In these traces, that event-type mismatch leaves transitions without assessment windows. The traces also lack candidate IDs and explicit progress events, so they cannot establish a complete candidate-to-arbitration-to-dispatch-to-progress chain.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F3", "F4", "F7"], "justification": "The ABTI sampler omits transitions present in its own G3 extraction, preventing the requested visual assessment. No authoritative roadmap milestone association is established by the supplied evidence.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V1.2.6-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Generate bounded assessment targets from extracted G3 behavior transitions as well as cpu.action_selection records. Correlate each target by episode and observation ID to arbitration, execution feedback, dispatch, and the next paired observation. Preserve null candidate linkage explicitly; do not infer candidate selection or progress when those events are absent.

**Regression test**

Add a regression using a synthetic trace with an agent.decision transition, null candidate_id, arbitration event, confirmed dispatch and completion, plus retained pre/post screenshots linked by paired_execution_id. Assert that _component_trace_windows emits an assessment window with the exact screenshot paths and linked event IDs, reports the missing candidate/progress links, and does not claim causal outcome. Include a case without a retained post frame and assert it remains unassessed.

**Measurable acceptance criteria**

For a synthetic eligible transition with an exact retained pair, the sampler emits one window with the correct pre/post paths and correlated execution evidence. In a future retained run, assess at least one eligible transition in each of the four affected games; all sampled windows with retained pairs must resolve to exact pre/post frames, and absent candidate or progress links must remain explicitly unavailable.

**Remaining uncertainties**

No full window links candidate selection, arbitration, physical dispatch, and progress because candidate and progress events are absent. The Asteroid Capitalist screenshots support an inappropriate click judgment, but they do not prove the click caused the unchanged screen. Other games have no similarly established exact pre/post decision pair in the inspected evidence.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### GCA-STARTER-INFERENCE-01 — One Blarglike inference request failed

**Consolidated issue IDs**

GCA-STARTER-INFERENCE-01

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

R-06 cites failed request event 4da5e41a2a3148f193a81739c6c8df1d at 0.852 gameplay seconds. Run metrics record one inference failure and zero parsing failures; the supplied evidence does not establish whether the failure affected a decision or score.

**Source functions**

`agents/gamescaling.py`: `GameScalingProposalClient._infer` parse/translation exception handling and failure event emission (around lines 430–465). `agents/gcastarter.py`: `_request_finished` (585–610) drops failed proposals; `_submit` (612–619) schedules inference; `_decide_adaptive` (around 793–840) selects a CPU action when no usable model proposal is available.

**Root cause**

The provider response for the gamescaling request could not be parsed as an action: JSONDecodeError at line 8, column 228. Source `GameScalingProposalClient._infer` catches the parse/translation exception, emits a failed response with proposal disposition `invalid`, then raises. `_request_finished` records the failure without publishing a proposal. At observation 4, `_decide_adaptive` selected the CPU explorer action. This confirms a parsing failure and CPU fallback for that decision; it does not establish why the provider produced malformed JSON or whether the selected action was visually appropriate.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The failure is localized to parsing an invalid provider response, and the trace confirms a CPU action was selected for the affected observation. The evidence does not establish a software defect in request handling, provider-side cause, or score impact; retain as a low-priority investigation.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Consider a bounded single retry or response-format repair when action parsing fails, while retaining the current per-observation CPU fallback. Preserve request and observation correlation in the retry trace so a retry cannot be mistaken for a later observation's proposal. No correction was applied during this read-only investigation.

**Regression test**

Add a deterministic test where a gamescaling response contains malformed JSON: assert the request is recorded as failed, no invalid proposal is published, and the next decision still selects and returns the available CPU action. If adding retry behavior, assert exactly one retry, correct request/observation correlation, and CPU fallback when that retry also fails. Do not treat a later observation's response as replacement for the failed observation's decision.

**Measurable acceptance criteria**

For a malformed response, the trace records the parse error and failed request ID; the affected observation receives a CPU fallback decision when the configured strategy permits it; no malformed model action is dispatched; any subsequent inference is correlated with its own observation. Automated tests pass these assertions. Gameplay-score impact remains unvalidated absent a benchmark.

**Remaining uncertainties**

Previously established: The malformed provider response content is not available in the supplied compact evidence, so its formatting defect cannot be diagnosed further. The later completed response belongs to a new observation and is not evidence that the failed model proposal was recovered. Screenshot pixels were not assessed; decision appropriateness and causal gameplay impact remain unresolved.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### GCA-STARTER-TIMEOUT-01 — One Off Line decision timed out

**Consolidated issue IDs**

GCA-STARTER-TIMEOUT-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Off Line

**Trace evidence**

R-05 cites timeout/error event 579b2d8be23d41de8c70f5721ba445c8 at 10.6 gameplay seconds. Run metrics report one decision timeout and zero execution errors overall. The supplied evidence does not show which decision was missed or its gameplay consequence.

**Source functions**

Trace `episodes/gcastarter-20261219_065144_r01_04_off_line_off_line/trace.jsonl`: event `579b2d8be23d41de8c70f5721ba445c8` (line 858); timing event `d419eb98bbb74c408e15029290f6d820` (line 861); prior execution and decision `b0511ee9a01f4e1787e6eb6df11287dd` (lines 814–815), its input dispatches (including line 818), and observation-220 skip decision `55ee14308ce74002b745a295030cbc8c` (line 863). Source functions: `GGAAgentAdapter.step` and `_emit_decision_timing` in `agents/gga_adapter.py`; underlying phase timing is populated in the harness decision path in `harnesses/hybrid.py`.

**Root cause**

The timeout is confirmed at the adapter’s decision wait for observation `212`; the specific internal decision subphase responsible is unknown because phase timings are empty and the total is unattributed. Available dispatch evidence shows an earlier action already in progress, but does not establish a timeout-caused dispatch delay or alteration.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The timeout is confirmed, but its internal latency source and any consequential dispatch effect are not established. The evidence supports further targeted investigation, not a confirmed defect or roadmap association.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Keep this as an investigation until phase attribution or a dispatch consequence is demonstrated. Add bounded timing attribution for adapter decision waits, including late completion, so the trace identifies the internal phase or explicitly records that attribution is unavailable. Preserve execution IDs and source observation IDs when recording whether a timeout fallback or late result caused a physical dispatch.

**Regression test**

Add adapter regression coverage with a controllable decision future that completes just beyond the configured budget while an earlier action execution is active. Assert timeout and late-completion records share the observation ID, report measured latency and phase attribution status, and any physical dispatch retains its actual source observation and execution ID. Assert no duplicate dispatch is emitted for the timed-out observation.

**Measurable acceptance criteria**

In deterministic regression cases, a decision taking 0.151–0.200 s against a 0.150 s budget is recorded as timed out and then completed late with matching observation IDs and measured latency within 5 ms of the controlled delay. Every physical dispatch is trace-linked to its originating execution and observation; the test detects any dispatch added, omitted, or reassigned because of the timeout. No gameplay-score claim is supported by this investigation.

**Remaining uncertainties**

The timing event does not identify which internal decision phase consumed the 159 ms. The trace supports that execution `b0511ee9a01f4e1787e6eb6df11287dd` was already running and had dispatched input before the timeout; it does not prove the timeout affected that execution or caused a later dispatch delay. Screenshots are retained at `episodes/gcastarter-20261219_065144_r01_04_off_line_off_line/screenshots/frame-000000208.jpg`, `frame-000000212.jpg`, and `frame-000000220.jpg`; visual decision quality was not assessed because it is not needed to resolve the dispatch question.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 741 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1041 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1108 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 1148 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=741.

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_returned_unclear=1; not_sampled_within_assessment_budget=1040.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1108.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1148.
