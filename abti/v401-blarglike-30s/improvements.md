# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

high (2)

**Counts by target version**

Unresolved (2)

## Current-version corrections

### V401-01 — Action executions have no terminal outcome evidence

**Consolidated issue IDs**

V401-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-12 records 149 selected decisions, 148 physical dispatches and 207 physical inputs, but zero completed actions. R-13 reports 149 executions started and zero terminal executions, leaving cancellation fraction unavailable. No execution errors were recorded. These totals show a missing terminal record, but do not establish whether actions were cancelled, still running at episode end, or missing feedback in the trace.

**Source functions**

`agents/gga_adapter.py::_action_outcome`, `_trace_observation`, `_tool_action`, and `close`; trace `episodes/v401-blarglike-30s_r01_01_blarglike_blarglike/trace.jsonl` (lines 10–13, 1446–1455, 1486); authoritative roadmap label `V4 — Compact action language and macros (F6, F7)`.

**Root cause**

Confirmed terminal telemetry gap: feedback events are emitted only when an action outcome arrives with a later observation. The 148 observed feedback records remain `running`; when the episode ends, the final started execution has no later observation-driven feedback and adapter cleanup closes the trace without terminalizing pending executions. Trace evidence does not establish whether the 148 running executions later completed, were replaced/cancelled, or remained active; cleanup is not correlated to those execution IDs.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace and source confirm a defect in action lifecycle telemetry on the V4 action execution path. Corrective scope fits the current patch version and authoritative V4 milestone. Ultimate action outcomes remain unresolved, so no gameplay impact or runtime cancellation rate is asserted.", "roadmap_milestone": "V4 — Compact action language and macros (F6, F7)", "severity": "high", "target_version": "V4.0.1-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Keep a pending execution registry keyed by execution_id. Emit terminal feedback when runtime evidence establishes completion, replacement/interruption, failure, or cancellation; at episode shutdown, terminalize unresolved entries as explicitly indeterminate or episode-ended rather than silently closing the trace. Preserve `running` as nonterminal and correlate cleanup evidence to affected execution IDs.

**Regression test**

Add focused unit/regression coverage for an action that remains running across observations, a later completion, replacement/cancellation, and episode shutdown with a final pending action. Assert the emitted states and execution_id correlations, including that cleanup never fabricates completion.

**Measurable acceptance criteria**

For a fixture with 149 started executions, every execution has exactly one terminal record by trace close, or an explicit `indeterminate_at_episode_end` terminal classification when the runtime cannot distinguish completion from cancellation. No execution is counted as completed from `running` feedback or uncorrelated input cleanup; R-13 cancellation/unknown fractions are computable rather than null.

**Remaining uncertainties**

Previously established: The trace proves 148 executions were reported running and one final execution lacked feedback. It does not prove whether the running executions later completed, were cancelled/replaced, or were still active at episode end. No semantic decision assessment is supported by exact pre/post screenshot evidence; no causal gameplay outcome is inferred.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-05 — Blarglike lifecycle remains unconfirmed during the episode

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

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

The 30-second run reports unknown lifecycle state for 100% of the episode and zero active gameplay seconds. All 149 CPU opportunities were suppressed by lifecycle. The functional diagnostics report missing runtime gate diagnostics, so the trace does not establish whether the lifecycle gate behaved incorrectly or whether useful gameplay actions were thereby prevented. The score was 4 (normalized 0.003329633740288568).

**Source functions**

No source references were supplied in the evidence package, so no implementation function can be confirmed from this constrained inspection. Trace references: `trace.jsonl` sequences 10–12 and 1446, 1454–1457; event IDs `53c46ee0192f4d598c76aae967ba5e18`, `e69db145bc934562adb0b7f8cc226917`, `539c2143ca3d47b4946ce4d7dfdfa88a`, `8b4bdcbaa57a4f4daf7e02a324ae2a30`, `333078fa83ce42a880a45a23ad2dae92`. Screenshot paths: `episodes/v401-blarglike-30s_r01_01_blarglike_blarglike/screenshots/frame-000000004.jpg`, `frame-000000008.jpg`, `frame-000000012.jpg`, and `frame-000000596.jpg`. Source function: unresolved; source files were not referenced in the package.

**Root cause**

Unresolved. The referenced trace records unknown lifecycle state but does not record the lifecycle classifier’s input, result rationale, or gate arbitration. That leaves the cause of persistent uncertainty undetermined. The compact evidence’s claim that all 149 CPU opportunities were suppressed is not reconciled with trace records showing 149 agent decisions and dispatched actions; the available snippets do not establish whether those are the same opportunities or prove that suppression prevented useful CPU decisions.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The trace confirms persistent unknown lifecycle state but neither explains its cause nor reconciles the reported lifecycle suppression with actions dispatched under unknown state. No roadmap association or defect mechanism is supported by the constrained evidence.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Add bounded lifecycle-decision trace evidence at the lifecycle classifier and gate boundary: lifecycle evidence source and observation ID, classifier outcome and reason, gate decision, CPU opportunity ID, whether an action was suppressed or dispatched, and the selected fallback. Keep ordinary CPU decisions available while lifecycle is uncertain unless the existing contract explicitly requires suppression; record that contract and its reason where the gate acts. This is a diagnostic and behavior correction proposal, not an implemented change.

**Regression test**

Add a deterministic regression that replays the Blarglike title screenshot and an active-play screenshot through lifecycle classification and CPU arbitration. Assert title evidence yields a bounded start/unknown result, active evidence yields active state, and unknown state produces the documented fallback rather than silently suppressing all opportunities. Assert every CPU opportunity has a traceable gate outcome and that a dispatched action is linked to its source observation. Use saved inputs; do not run gameplay as part of this investigation.

**Measurable acceptance criteria**

On a retained or new successful Blarglike episode, every lifecycle opportunity has a classifier result and gate outcome with source observation ID; title-screen and active-play evidence produce their expected lifecycle states; uncertain state has an explicit bounded fallback; and CPU opportunity counts reconcile exactly with suppressed and dispatched opportunities. Demonstrate at least one CPU decision permitted under uncertainty when the policy specifies fallback. Semantic effectiveness requires exact pre/post screenshots and linked action traces; aggregate score change alone is not acceptance evidence.

**Remaining uncertainties**

Previously established: The evidence does not identify which lifecycle signal was missing or misread, how the 149 CPU opportunities relate to the 149 recorded agent decisions, whether the dispatched decisions came from the CPU capability counted by ABTI, or whether any particular action caused the score outcome. The referenced evidence contains no source-file references, so implementation functions remain unverified.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 142 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_returned_unclear=1; not_sampled_within_assessment_budget=141.
