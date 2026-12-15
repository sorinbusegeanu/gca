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

### LUMINE2-01 — Action starvation and prolonged dispatch gaps have unresolved causes

**Consolidated issue IDs**

LUMINE2-01

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

R-09 reports a 33.8 s gap from 0.8–34.6 s (event 9ea3c3da4fd845feaaaef17e2f0c5fc2; observations gga-1:blarglike:16 through gga-1:blarglike:684). The run also reports 44 decision timeouts, 25 dispatched actions, 9 completed actions, 407 physical inputs, and zero effective actions. G4 records five inter-dispatch gaps over 1 s, with a maximum of 7.8 s. These counts establish a serious execution/progression problem, but the supplied evidence does not reconcile the individual gaps with action proposals, terminal executions, or held actions; R-13 and R-07 lack lifecycle evidence.

**Source functions**

Relevant implementation locations inspected read-only: `agents/gga_adapter.py` — `canonical_actions_to_gga` (sequence conversion), `_tool_action` (execution creation and expected duration), `_pending_lumine_fallback` (timeout fallback), and `OfficialGGAAgentAdapter.step` (timeout handling and decision tracing); `gca/gga_benchmark.py` — `_execute_program` (scheduled/running and terminal execution events). In `step`, `runtime.decision_timeout` is emitted with an observation ID and budget; fallback returns before the normal `agent.decision` event. This contract explains why timeout-to-action reconciliation is unavailable from the cited timeout events alone, but does not prove it caused the observed gap.

**Root cause**

Unresolved. The cited trace confirms a no-input action proposal followed by a long interval without a cited physical dispatch, and shows that the first execution lacked a terminal state in the supplied evidence. It does not establish whether no-input sequences stalled or completed without physical input events, whether timeouts produced fallback actions, what arbitration selected during the interval, or whether held inputs persisted through each gap. Timeout events are observation-correlated, not action-lifecycle-correlated, so the supplied samples cannot link each timeout to an execution.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "The 33.8 s gap and missing terminal lifecycle evidence remain serious, but the trace supplied here cannot distinguish a wait/no-input outcome, timeout fallback behavior, input persistence, or an execution-path defect. No defect or roadmap milestone is established.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Keep the issue classified as an investigation until lifecycle evidence identifies the failure path. For a corrective patch, correlate every decision request/timeout with its returned proposal or fallback, arbitration result, execution ID, physical dispatches, terminal state, and held-input snapshot. Ensure no-input sequences have an explicit completed terminal event and that each timed-out decision records whether a fallback was dispatched and what input state it held. Do not infer a gameplay-policy correction from this evidence.

**Regression test**

Add deterministic adapter/runtime regression tests for: (1) a six-step no-input Lumine sequence, verifying its execution reaches a terminal state within its declared duration and is distinguishable from physical dispatch; (2) decision timeout with neutral and previously-held Lumine states, verifying the fallback decision, dispatches, held-input state, and terminal outcome are correlated; and (3) a sequence of timeouts and late results, verifying every request is reconciled without orphaned executions. Validate these with synthetic traces and retained-trace analysis; no test was run for this read-only investigation.

**Measurable acceptance criteria**

For the affected trace windows, every timeout and proposal has a correlated arbitration/fallback result; every started execution has exactly one terminal state or an explicit still-running state at episode end; held inputs are evidenced at each dispatch and release; and every inter-dispatch gap over 1 s is attributable to a recorded wait, timeout/fallback, active execution, or explicit input hold. Regression tests must fail on an uncorrelated timeout or an orphaned started execution. Gameplay impact remains unvalidated until a benchmark runs.

**Remaining uncertainties**

The compact evidence does not provide per-observation CPU outputs or arbitration results across the interval, fallback events, full held-input history, terminal events for the cited executions, or exact pre/post screenshots. Only 12 of 44 timeout event IDs are supplied as samples; none of those samples carries an execution ID. The screenshot at observation 824 cannot establish decision quality or causal outcome for the earlier starvation interval. No semantic decision assessment is supported.

### LUMINE2-02 — Diagnostic artifact profile does not match the declared lean benchmark profile

**Consolidated issue IDs**

LUMINE2-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F8

**Functional groups**

G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Check B-01 fails because artifact_profile is diagnostic while the declared profile expects lean. The run nevertheless completed with trace schema, persistence, and required-artifact checks passing. This is a benchmark configuration discrepancy; supplied evidence does not show that it affected gameplay score or decisions.

**Source functions**

Source functions: gca.gga_benchmark._version_execution_profile (profile declaration); gca.gga_benchmark benchmark setup around artifact_profile resolution (uses an explicit argument before the version default); gca.benchmark parser setup (lean CLI default); tools.abti.checks._profile_mismatches (expects lean for V10.2.x-lumine2). Relevant evidence: config.json and the three-line official-runner log under the supplied artifact root.

**Root cause**

The run used a diagnostic profile despite the version profile’s lean default. Because diagnostic is not the CLI default, it was supplied by an explicit argument or wrapper override. The recorded artifacts do not establish whether that override was intentional or accidental. abti_debug does not itself select diagnostic.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F8"], "justification": "The profile mismatch is confirmed, but the absent invocation metadata prevents determining whether this was an intended diagnostic override or an accidental configuration choice. Do not classify it as a defect or assign a roadmap milestone without that evidence.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Preserve lean as the default for V10.2.64-lumine2. Record whether a non-default artifact profile was explicitly requested and why in run metadata; have B-01 distinguish an explicitly recorded diagnostic override from an accidental profile mismatch. If no diagnostic override was intended, rerun with lean before comparing artifact-sensitive results.

**Regression test**

Add focused tests showing that an omitted profile resolves to lean and passes B-01; an explicitly requested diagnostic profile is recorded and evaluated according to the override policy; and an unrecorded diagnostic mismatch fails B-01. No tests were run during this read-only investigation.

**Measurable acceptance criteria**

A standard V10.2.64-lumine2 run records lean and passes B-01. A diagnostic run records the explicit override and its reason, and B-01 reports the declared policy consistently. The current artifact remains classified as diagnostic with override intent unresolved; no gameplay or score conclusion is drawn.

**Remaining uncertainties**

Previously established: The saved run configuration omits the CLI invocation and any reason for selecting diagnostic. The profile discrepancy is not tied to a semantic gameplay decision or outcome.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 25 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=25.
