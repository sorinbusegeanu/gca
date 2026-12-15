# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

high (2)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10.2.67-lumine2-R09 — Prolonged gaps between physical action dispatches

**Consolidated issue IDs**

V10.2.67-lumine2-R09

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

cavebots, off_line

**Trace evidence**

R-09 reports six starvation windows: Cavebots 133.2–141.8s (observation IDs gga-1:cavebots:2664 through gga-1:cavebots:2816; preceding execution 33233d3bbdbd4111a3e93d18399882b5) and five Off Line intervals, including 35.6–43.6s (gga-1:off_line:712 through gga-1:off_line:868; preceding execution 6bcccf6674664939be8522989c098c2c). The longest reported gap is 11.0s. The check says valid proposals were present, but the supplied evidence does not establish whether a held action covered each gap or why dispatch stopped.

**Source functions**

Trace-generation and dispatch-related source locations: agents/gga_adapter.py::_trace_observation (emits input.dispatched and action.execution_feedback); agents/gga_adapter.py::_dispatch_provenance and _action_keys/_action_buttons (input/action representation). tools/abti/checks.py contains the R-09 check and input ownership/held-input accounting. Source establishes event recording and accounting behavior, not a confirmed cause for these particular gaps.

**Root cause**

The reported gaps are real gaps in physical dispatch events, but the evidence does not establish that physical execution was interrupted: decisions continued, and the inspected proposals were neutral input sequences. Whether preceding inputs were still held cannot be confirmed from these excerpts, which show keydown/mousedown but no verified hold state or matching release. The issue therefore does not yet demonstrate a runtime dispatch defect; it may reflect repeated neutral decisions and/or an intentionally sustained input. Root cause for the remaining windows is also unresolved because their exact evidence was not provided.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The supplied evidence resolves that decisions continued and proposals were neutral in several windows, but does not confirm held-input coverage, identify an interrupted dispatch path, or provide exact evidence for all six windows. A DEFECT classification and corrective patch version are unsupported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Refine R-09 evidence interpretation to distinguish neutral proposals from non-neutral proposals that fail to dispatch, and evaluate sustained input only when a matching release or authoritative held-state event brackets the interval. Preserve event-level links from each decision/proposal through execution feedback to physical dispatch; classify missing linkage as insufficient evidence rather than inferring starvation from dispatch spacing alone.

**Regression test**

Add focused synthetic trace regression cases for: (1) neutral proposals between dispatches, (2) a held input with explicit confirmed hold and release spanning the gap, (3) an executable non-neutral proposal without a corresponding dispatch, and (4) missing hold/release telemetry. Assert only case (3) is reported as dispatch starvation; cases (1) and (4) remain inconclusive and case (2) is recognized as sustained input.

**Measurable acceptance criteria**

On retained traces, report each of the six R-09 windows with its start/end observation IDs, nearest prior/next physical dispatch IDs, proposal input state, execution terminal state, and confirmed hold/release status. A dispatch-starvation finding must require a non-neutral executable proposal with no corresponding physical dispatch or an equivalent confirmed execution failure. Do not count neutral proposals or unverified held state as proven starvation. Run the synthetic regression cases and confirm existing R-09 findings are preserved as unresolved where telemetry is insufficient.

**Remaining uncertainties**

The complete event-line evidence for all six intervals, confirmed input hold/release state, execution terminal events corresponding to the boundary executions, and exact pre/post screenshot pairs were not established. No semantic decision classification or causal score attribution is warranted. The proposed correction and regression test address the investigation’s evidence gap; they do not establish a production defect.

### V81-02 — Decision timeouts remain unattributed in the Lumine run

**Consolidated issue IDs**

V81-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The run reports 426 decision timeouts across 2,430 observations; per-game counts are 172, 75, 118 and 61. R-05 cites timeout events including 3337ed9fc39f40a4a71b5ab59214207f and 9bac2773086d48bf9f9021219af9a724. R-06 reports no failed inference requests or parse failures, so the supplied evidence does not establish why decisions timed out.

**Source functions**

agents/gga_adapter.py: GGAAgentAdapter.step timeout handling, _decide, and _emit_decision_timing; agents/lumine2.py: Lumine2Policy.decide, which records screenshot preparation, HTTP inference, response parsing, and action translation stages.

**Root cause**

For both cited timeouts, the Lumine HTTP inference request exceeded the adapter’s 200 ms deadline. Image preparation was 18 ms and 12 ms respectively; action translation is the recorded completion stage, so translation did not cause these timeouts. The cause of the other 424 timeouts is not established by the supplied event-level trace evidence.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The cited timeouts are attributable to slow HTTP inference, but the supplied compact evidence identifies only two of 426 reported timeouts. It does not establish that all timeout cases share this cause or demonstrate a corrective change, so retain investigation status.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Preserve and emit observation-correlated stage-start and stage-duration telemetry when the adapter deadline fires, including the in-progress stage and eventual terminal outcome. Keep late completion telemetry linked to the original timeout so timeouts can be attributed even if the request remains pending or the episode ends before completion.

**Regression test**

Add adapter/policy regression tests with controlled inference delays: a request slower than 200 ms must produce a timeout correlated to its observation and identify http_inference as the active stage; a request within budget must complete normally; late success, request failure, parse failure, and translation failure must each retain the correct terminal stage and outcome. Tests should assert event correlation and timing fields without gameplay.

**Measurable acceptance criteria**

For every decision timeout in a retained run, 100% of timeout events have an observation correlation, configured budget, in-progress decision stage, and eventual terminal status or explicit still-pending status. Report per-stage timeout counts and latency distributions; do not claim timeout reduction without a matched benchmark showing a lower timeout rate under the same protocol.

**Remaining uncertainties**

Previously established: The supplied trace index exposes two timeout events, both from Asteroid Capitalist. No event-level attribution is available here for the remaining reported timeouts or the other games. No gameplay, tests, or file modifications were performed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 260 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 177 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 290 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 136 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=260.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=177.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=290.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=136.
