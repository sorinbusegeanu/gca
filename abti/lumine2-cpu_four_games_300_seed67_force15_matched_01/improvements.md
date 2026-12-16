# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (2), low (1), medium (1)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V889-02 — Lifecycle uncertainty despite apparent gameplay activity

**Consolidated issue IDs**

V889-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist; lifecycle telemetry is incomplete in all four games

**Trace evidence**

The Asteroid Capitalist G2 finding asteroid_capitalist:lifecycle_uncertainty cites event d030250523ec4dc5bbd39afae522df69 and reports 26.8s in uncertain lifecycle state. The diagnostics state lifecycle gate details are missing. R-11 reports zero lifecycle samples for all four games, so this run cannot establish whether the previously implemented V8.8.9 confirmation behavior violated its contract. Lifecycle transitions are also reported in the run summary, but they do not supply the missing gate timeline.

**Source functions**

Trace: episodes/lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl, especially lines 4, 49, 158, 242, 315, 467, 526 and 801–817. Screenshot: episodes/lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg. Source: agents/lumine2_cpu.py::_monitor (lines 202–211) and harnesses/lifecycle.py::VisualLifecycleManager.observe (confirmation_gates construction around lines 2255–2285).

**Root cause**

The interval’s behavioral cause remains unresolved because the trace does not record the freshness/confirmation gate outcomes for the CPU lifecycle decision. A telemetry omission is confirmed: agents/lumine2_cpu.py::_monitor emits lifecycle.transition with only transition, state and observation_id, although harnesses/lifecycle.py::VisualLifecycleManager.observe constructs confirmation_gates. Thus the trace cannot establish which gate rejected earlier evidence or whether active-state and recovery rules were applied as implemented. The stale, timestamp-uncertain OCR recognition evidence is consistent with rejection, but does not establish the deciding gate.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "A source-confirmed runtime observability defect prevents answering the lifecycle investigation question: the manager creates gate diagnostics but the CPU agent omits them from lifecycle transition events. This classification covers the telemetry defect only; whether the active-state or recovery behavior was faulty remains unresolved.", "roadmap_milestone": "V10 Spatial understanding and world modelling", "severity": "medium", "target_version": "V10.2.74-lumine2-cpu-force15"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Instrument the CPU lifecycle decision boundary to emit bounded, authoritative gate diagnostics correlated to the current observation and relevant evidence source IDs. Include the confirmation_gates, rejection_gates, selected state, control_required, and recovery/ownership decision in the trace. Preserve the existing freshness and confirmation checks; do not bypass lifecycle confirmation.

**Regression test**

Add a deterministic regression fixture for a title observation followed by stale timestamp-uncertain OCR, input dispatch, and distinct fresh post-dispatch observations. Assert that each lifecycle decision records its gate outcomes, stale evidence is not accepted as current confirmation, active state is withheld until the implemented confirmation rules pass, and active-state entry clears lifecycle ownership/watchdog state as specified. No tests were run during this read-only investigation.

**Measurable acceptance criteria**

On the regression fixture, every lifecycle decision has observation-correlated gate diagnostics and explicit rejection reasons; stale or out-of-order evidence cannot satisfy active confirmation; active transition occurs only when the existing confirmation criteria pass, with ownership/watchdog state reset. In the next retained benchmark artifact, lifecycle samples are nonzero for each attempted game and R-11 can derive state and gate timelines from trace evidence. Gameplay impact remains unvalidated until a benchmark runs.

**Remaining uncertainties**

The trace does not preserve confirmation_gates for the interval. It therefore cannot identify the rejecting gate, determine whether active-state and recovery rules followed their implementation, or attribute the transition at 27.0s to the immediately preceding input. Only the initial title screenshot is retained for this issue; no exact post-transition screenshot is available.

### V889-04 — Action accounting exceeds selected action decisions

**Consolidated issue IDs**

V889-04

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

Asteroid Capitalist, Blarglike; All four games

**Trace evidence**

R-12 reports 1,266 effective actions versus 890 selected action decisions in Asteroid Capitalist, and 923 versus 703 in Blarglike. The same report distinguishes completed high-level actions, physical inputs, and effective actions, but does not provide the event-level accounting needed to determine whether these counters use different units or whether a count is wrong.; Check B-01 fails configuration correctness because the run's actual model is Lumine2-EN while the check expects gpt-6-luna. The run configuration explicitly declares agent lumine2-cpu, model Lumine2-EN, and benchmark version V10.2.74-lumine2-cpu-force15. References are marked invalid_current_configuration, so the reported score deltas are not valid matched comparisons.

**Source functions**

tools/abti/runtime_evidence.py: selected_action_decisions computation; tools/abti/checks.py: R-12 accounting comparison; gca/gga_benchmark.py::_execute_program: increments effective_actions once per completed executor action. Trace IDs and observation/screenshot references are listed in confirmed_evidence.

**Root cause**

R-12 assumes effective action commands cannot outnumber selected decisions. That assumption is unsupported because a decision may result in multiple executor action commands, while each selected decision is counted only once. The failure therefore establishes a metric-comparison defect, not an effective-action counter error. Evidence does not establish the per-command provenance for all 2,189 effective actions across the two affected games.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The R-12 assertion compares decision counts with completed executor-command counts, which are demonstrably different units. V8.8.9 is the authoritative roadmap milestone for evidence accounting; this is a corrective change to the current version's ABTI check, not a gameplay-score or causal-outcome finding.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V10.2.74-lumine2-cpu-force15"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Correct R-12 to compare compatible units. Either reconstruct selected atomic action commands from trace decision-to-execution mappings and compare effective actions against those, or report the two counters independently and remove the inequality assertion until such mapping is available. Preserve selected decision count as a decision-level metric and effective_actions as completed executor action commands.

**Regression test**

Add focused synthetic ABTI cases: (1) one non-skip decision mapped to two completed executor action commands must not fail accounting; (2) decision-to-execution mapping with an effective count exceeding mapped completed commands must fail; (3) a skip decision contributes zero selected decisions. Assert the check preserves separate decision, execution-command, and physical-input counts.

**Measurable acceptance criteria**

On a synthetic trace with a one-to-many decision-to-command mapping, R-12 does not report a mismatch solely because effective_actions exceeds selected_action_decisions. On traces with explicit mappings, every effective action is reconcilable to a completed executor command and R-12 detects any excess over those mapped completed commands. Run the corrected check on this retained artifact; Asteroid Capitalist and Blarglike must no longer fail solely on the unlike-unit comparison, with any unreconciled counts reported as inconclusive.

**Remaining uncertainties**

The referenced trace excerpt proves a selected sequence decision can map to an execution record and multiple low-level input steps, but that example's executor action contains one command and does not itself explain the aggregate excess. Full per-command provenance was not enumerated. No screenshot semantic assessment or gameplay causal claim is warranted for this accounting issue.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V889-01 — Long inter-dispatch gaps and action starvation

**Consolidated issue IDs**

V889-01

**Related findings / functional areas / groups**



**Category**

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

Blarglike, Cavebots; long inter-dispatch gaps also observed in Asteroid Capitalist and Off Line; All four games, especially Asteroid Capitalist

**Trace evidence**

R-09 reports four starvation windows: Blarglike observations gga-1:blarglike:4484–5996 (224.2–299.8s; 75.6s); Cavebots gga-1:cavebots:3404–3720 (170.2–186.2s), 3752–4204 (187.6–210.6s), and 4228–4424 (211.4–221.6s). Each window had a preceding execution ID, but the supplied evidence does not establish whether a held action spanned the gap or which decision path suppressed dispatch. G4 also reports 25, 34, 43, and 40 inter-dispatch gaps over 1s for Asteroid Capitalist, Blarglike, Cavebots, and Off Line respectively.; R-05 reports 380 decision timeouts and zero execution errors; per-game counts are Asteroid Capitalist 183, Blarglike 47, Cavebots 112, and Off Line 38. R-06 reports all 1,566 inference requests completed with no failed requests or parse failures. The supplied sample timeout events do not identify the specific timed-out decisions or establish whether inference latency, scheduling, or another stage caused them.

**Source functions**

Evidence identifies episodes/gga-1:<game>/trace.jsonl and event IDs f6201998bfa34339a5da330a23f5e3ac, 621cbac55ead4a0f9a10ce9d1f172733, b62e7f001c14410885f0aaf57beaa90d, and 19cbccceb2a040a38f6f8106cefef00d; no source function or line reference is supplied.

**Root cause**

Unresolved: the trace summary does not distinguish a confirmed held action from a wait/suppressed action during the gaps. Do not treat this as a confirmed defect or optimization without that distinction.

**Roadmap milestone**

V8.8.9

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

### G3-VISUAL-ASSESSMENT — Selected behavior quality cannot be assessed from retained evidence

**Consolidated issue IDs**

G3-VISUAL-ASSESSMENT

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

All four games

**Trace evidence**

The G3 summaries report 441, 199, 402, and 606 behavior transitions respectively, but zero reusable-behavior candidates, zero CPU-selected reusable behaviors, and zero assessment windows with pre/post screenshots. The findings explicitly say the transitions were not sampled within the assessment budget. This evidence does not establish whether the underlying behavior decisions were appropriate or effective.

**Source functions**

`agents/lumine2_cpu.py`, `_monitor()` and `_cpu_recovery_proposal()`; `_monitor()` emits `lumine_cpu.assessment` fields for state, owner, observation, lifecycle state and evidence, but no candidate ID or selection rationale. Target trace: Blarglike `trace.jsonl`, line 5, event `37f582f01ce74d83b41065115939f0d6`, observation `gga-1:blarglike:4`. Another lifecycle example: Off Line line 21, event `cc1e7a13c70d4dd88efdc8cd09af9025`, observation `gga-1:off_line:16`. Exact pre/post screenshot paths for these events are absent. The provided six screenshot paths do not establish these event pairings.

**Root cause**

The evidence gap is confirmed: retained assessment events do not connect a selected reusable behavior to candidate availability, arbitration, dispatch, and visually observable progress. The runtime assessment event records ownership and lifecycle details, while ABTI produced no decision windows or paired screenshot references. This establishes why representative selected behavior windows cannot be assessed from this artifact; it does not establish whether the underlying decisions were appropriate or effective.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7"], "justification": "The investigation question is answered: this artifact cannot support assessment of representative selected behavior windows because it lacks decision-to-candidate-to-dispatch linkage and paired pre/post screenshots. The evidence does not confirm a behavior defect or justify assigning a roadmap milestone or corrective patch version.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For selected reusable behavior decisions, emit bounded trace evidence linking the source observation and decision event to the available candidates, selected candidate and behavior, arbitration result and rationale, dispatched execution ID, and subsequent progress assessment. Retain exact pre/post screenshot references for those sampled windows so the decision and observed outcome can be evaluated together.

**Regression test**

Add focused tests that exercise candidate availability, selection and arbitration, dispatch, and follow-up progress. Assert emitted evidence links the same decision and observation IDs through candidate selection and execution, and that assessment windows contain valid retained pre/post screenshot references. Include cases with no candidates and no dispatch, which must remain explicitly unassessable rather than being labeled effective or ineffective.

**Measurable acceptance criteria**

On a retained benchmark artifact, sample representative selected behavior windows and produce exact decision event IDs, observation IDs, candidate availability, arbitration and dispatch evidence, plus valid pre/post screenshot paths and an observed-progress assessment. Missing links or screenshots must be reported as inconclusive. Do not claim gameplay improvement without a benchmark that measures it.

**Remaining uncertainties**

Previously established: The exact selected reusable behaviors, candidate availability and arbitration outcomes for the reported transitions remain unknown. The artifact cannot establish whether selected behavior caused observed progress or lack of progress. No behavior-quality classification is supported.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 441 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 199 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 402 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 606 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=441.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=199.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=402.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=606.
