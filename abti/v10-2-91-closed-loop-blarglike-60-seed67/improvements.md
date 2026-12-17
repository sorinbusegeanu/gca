# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (1), medium (2)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### V10291-02 — Effective action total disagrees with traced completed actions

**Consolidated issue IDs**

V10291-02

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

blarglike

**Trace evidence**

ABTI reports 583 effective actions versus 291 traced completed actions, a difference of 292; effective actions also exceed 292 selected action decisions. It reports 241 physical dispatches and 50 completed executions without physical dispatch. R-12 has no event IDs for these discrepancies.

**Source functions**

`gca/gga_benchmark.py`: `_execute_program` successful completion and `effective_actions` increment (near line 2537), episode metric serialization (near lines 4483–4485). `tools/abti/runtime_evidence.py`: `episode_runtime` counts completed feedback records and selected action decisions. `tools/abti/checks.py`: R-12 compares these values. Artifact: `results.json` reports 583; deterministic evidence reports 292 selected decisions and 291 completed feedback records.

**Root cause**

The concrete source of 583 is the per-command success increment in `_execute_program`. R-12 compares that command count with parent-level completed feedback records and selected decisions, which are different units. Available evidence supports a metric-definition mismatch in the check; it does not establish the exact command-to-parent grouping behind all 583 or indicate that the executor counter itself is double-counting.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "Evidence identifies a defect in R-12's cross-unit accounting comparison. The relevant authoritative roadmap milestone is not established by the supplied evidence, so it remains unresolved. This proposal does not update the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.91-lumine2-cpu-closed-loop-feedback"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Revise R-12 to compare like units. Either emit and count one trace completion per successful executor command, keyed by the command execution ID and parent execution ID, then reconcile that count with `effective_actions`; or rename/document the metric as completed executor commands and stop asserting equality with parent feedback or decision counts. Keep separate checks for unmatched parent executions and physical dispatch.

**Regression test**

Add focused tests using synthetic traces with one parent decision that executes multiple commands, including a command without physical input, plus a failed command. Assert that command completions reconcile with the executor-command metric, parent feedback reconciles only with parent executions, and R-12 does not flag expected multi-command executions as an accounting fault. Include a genuine missing-command-completion case that R-12 flags.

**Measurable acceptance criteria**

On the saved artifact, report the number of successful executor commands and reconcile it exactly to 583 using command-level trace IDs, or mark command-level trace coverage insufficient. R-12 must not compare 583 directly to 291 feedback records or 292 decisions. In synthetic tests, valid multi-command executions produce zero accounting faults, while a deliberately missing completion is detected with the relevant execution ID.

**Remaining uncertainties**

Previously established: The retained evidence does not provide child executor-command trace IDs or an exact command-to-parent mapping for all 583 increments. The arithmetic is consistent with 291 parent executions having two successful commands each and one additional command, but that attribution is unconfirmed. No semantic gameplay decision is assessed because exact pre/post screenshot evidence linked to a decision is not supplied.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10291-01 — Long gaps between physical dispatches have unresolved cause

**Consolidated issue IDs**

V10291-01

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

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

blarglike

**Trace evidence**

Five inter-dispatch gaps exceeded 1 second; maximum gap was 5.8 seconds. The supplied finding cites trace events bfd6467232314283aed7c05ee020e816, 112b0843909e4944ab93d2296f0ef4f3, d0af7410bd9943e586a6ff4999a220ce, 95498e8386b84d659037af93f715794b, dd779df0dc6e4f108758f1b13227184c, 5855376638a444409096559a25e68c42, ae0c088538eb401d86ba301ff2c8f6ad, and bc95223bf42f4ed1a19b986426642b99. The evidence does not establish whether confirmed held input spanned the gaps or an executable action was suppressed.

**Source functions**

Read-only source inspected: agents/gga_adapter.py::_sequence_step (maps a press_key to a key sequence step with its duration), agents/gga_adapter.py::_trace_observation (emits physical dispatch and execution feedback events), agents/lumine2_cpu.py::_record_arbitration and _arbitration_proposal (record arbitration outcomes), and the CPU lifecycle decision branch near agents/lumine2_cpu.py:1280–1335. These functions describe available instrumentation and routing, but the cited evidence does not include the arbitration records needed to attribute the gaps.

**Root cause**

Unresolved. Evidence establishes that the cited physical actions were short taps and does not establish held input across the gaps. It does not identify which intervening decision, lifecycle state, or arbitration outcome left no executable action dispatched.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The available referenced records do not identify a faulty decision or arbitration outcome, so a DEFECT classification and corrective target version are unsupported. Retain the investigation until the missing per-gap decision and held-state evidence is available.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For a future trace-backed correction, record each gap’s start/end held-input state and correlate every intervening decision with lifecycle state, arbitration result, selected action, and dispatch or explicit suppression reason. Then fix the specific path only if that evidence shows an executable action was incorrectly dropped. This is a proposal, not an implemented change.

**Regression test**

Add a deterministic regression fixture covering a short press_key tap followed by a long no-dispatch interval, including active and mission-success/restart lifecycle cases. Assert that held state is reported only for its confirmed interval, and that every decision ending without physical dispatch records either an explicit intentional wait/suppression reason or a dispatchable action. Test arbitration and lifecycle paths separately.

**Measurable acceptance criteria**

For the five reported gaps, trace evidence must classify each interval as continuously held, released, or unknown; unknown must not be reported as held. Every non-held interval must have a correlated decision and explicit dispatch, wait, or suppression outcome. Require zero unexplained gaps among the five reproduced cases and 100% decision-to-outcome correlation in the targeted regression fixture. Gameplay score impact remains unvalidated until benchmarked.

**Remaining uncertainties**

The compact evidence does not provide the five gap boundaries, continuous held-state transitions, or intervening decision/arbitration records. Per the requested evidence limit, I did not retrieve unreferenced trace lines. Screenshot paths inspected: episodes/v10-2-91-closed-loop-blarglike-60-seed67_r01_01_blarglike_blarglike/screenshots/frame-000000268.jpg and frame-000000648.jpg. No semantic decision assessment is made because exact pre/post screenshot and decision evidence for the questioned intervals is unavailable.

### V10291-03 — Two decision timeouts have no established cause

**Consolidated issue IDs**

V10291-03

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

blarglike

**Trace evidence**

The run recorded two decision timeouts at 18.8s and 22.4s, associated with trace event IDs d293bcd7c9034b78a6610c73a41c9908 and 60921efd808743108a60687232bac9ec. No execution errors or inference timeouts were recorded; the supplied evidence does not identify the timed-out decision phase or its cause.

**Source functions**

agents/gga_adapter.py: GGAAgentAdapter.step (future.result(timeout=self.decision_timeout_s), timeout event emission and fallback selection); GGAAgentAdapter._decide. Trace: episodes/gga-1:blarglike/trace.jsonl, lines 1192–1203 and 1450–1461. Event IDs: d293bcd7c9034b78a6610c73a41c9908, 60921efd808743108a60687232bac9ec. Observation IDs: gga-1:blarglike:376, gga-1:blarglike:448. Referenced screenshot paths: episodes/v10-2-91-closed-loop-blarglike-60-seed67_r01_01_blarglike_blarglike/screenshots/frame-000000376.jpg and frame-000000448.jpg; these were not used to assess decision quality.

**Root cause**

Unresolved at phase level. The confirmed boundary is the adapter’s overall asynchronous _decide(observation) call exceeding the 200 ms wait in GGAAgentAdapter.step. Phase-level timing is absent, so the Lumine reasoning telemetry cannot establish which specific phase caused either timeout. Both timeouts suppressed the selected CPU action in that observation’s returned action; the first candidate was dispatched on a later observation, so permanent loss is not established. Persistence or later execution of the second candidate is unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace confirms overall decision deadline overruns and immediate CPU-action suppression, but lacks phase-level attribution and does not establish whether the second selected action was eventually executed. Evidence supports the requested investigation conclusion, not a confirmed defect classification or roadmap mapping.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument _decide with bounded per-phase start/end timing and include the active phase plus elapsed time in runtime.decision_timeout and runtime.decision_timing. When a selected, validated CPU candidate exists at timeout, return that candidate if it is still valid for the current observation; otherwise record an explicit stale-candidate reason for the wait fallback.

**Regression test**

Add adapter regression tests that delay each decision phase independently past the 200 ms budget. Assert the timeout identifies the delayed phase, a current valid selected CPU action is returned and dispatched, and a stale candidate is rejected with an explicit reason. Cover both completed-late and still-pending futures.

**Measurable acceptance criteria**

For synthetic delayed-phase cases, every decision timeout names exactly one phase and reports its elapsed time; no valid selected CPU action is replaced by wait; stale candidates are never dispatched. In a subsequent comparable run, report per-phase timeout counts and verify both timeout events’ phase attribution from trace evidence. Gameplay score impact remains unvalidated until benchmarked.

**Remaining uncertainties**

The logs do not attribute time spent inside _decide to a specific phase. The Lumine reasoning telemetry values do not align with the adapter’s measured late-decision latency, so they cannot identify the deadline-crossing phase. Whether the candidate selected at observation 448 was dispatched later is not established here.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 19 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=19.
