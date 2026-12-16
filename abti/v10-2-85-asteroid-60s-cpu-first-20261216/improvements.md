# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

low (1), medium (2)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-05 — Lifecycle uncertainty cause remains unconfirmed in Asteroid Capitalist

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist; previously recorded across all four games, especially Off Line

**Trace evidence**

This run records 2.0 seconds in `uncertain` state and reports missing lifecycle gate diagnostics. Trace event `ea6a628314844988bba51d551ee5dbf3` records `unknown->uncertain` at observation `gga-1:asteroid_capitalist:4`; later events `f5839612bf6d4f27ba8eb1453f477559` and `85881463af424041812c5a2d700c8440` record transitions to title and active. This evidence does not identify a rejecting confirmation gate or establish that lifecycle uncertainty caused the score. The 60-second custom run is not a valid standard-profile comparison.

**Source functions**

`agents/lumine2_cpu.py:571-584,745-763,773-797`; lifecycle uncertainty finding logic: `tools/abti/analysis.py:3103-3109`

**Root cause**

Unresolved. The run reports missing confirmation-gate diagnostics, so the evidence does not identify which lifecycle gate or source-validity condition caused uncertainty.

**Roadmap milestone**

V10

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

### V889-04 — Action accounting compares non-equivalent counts

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist

**Trace evidence**

ABTI check R-12 reports 531 effective actions against 276 selected non-skip action decisions and flags the mismatch. The same report records 368 physical inputs, 263 dispatched actions and 271 completed actions. The trace contains 368 `input.dispatched` events and 288 `agent.decision` events, but the supplied evidence does not include a correlated event set establishing whether the effective-action total and selected-decision total count the same unit. The run has no execution errors; its aggregate score and 60-second duration do not establish an accounting defect in gameplay behavior.

**Source functions**

`tools/abti/runtime_evidence.py:41-60,164-190`; `tools/abti/checks.py:1290-1315`

**Root cause**

Unresolved whether the evaluator's effective-action metric counts action slices or commands while ABTI's selected count counts decisions. The comparison may mix different units; the supplied report has no event-level reconciliation.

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

### asteroid_capitalist:visual_quality_not_assessed — Selected behavior visual outcomes were not assessed

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F6, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist

**Trace evidence**

The report records 278 behavior transitions, zero sampled visual assessments, zero assessment windows with paired screenshots, and no reusable-behavior candidates. It names event references `0abe49dcd66744c4a1697b8367482a71`, `09af8ec27b3d433089b4102e15db95cf`, `e338b81cbe1c4ac0a1e86be53c1e3a4e`, and `461bff8091284dfa828ff9b67fb43957`; supplied `component_decision_windows` and `attached_visual_evidence` are empty. Candidate availability, CPU selection, final arbitration, dispatch and progress therefore cannot be reconciled for representative behavior windows, and behavior quality cannot be judged from selection counts or score.

**Source functions**

`tools/abti/analysis.py:3120-3159`

**Root cause**

The supplied evidence package contains no sampled behavior decision windows or paired screenshot evidence. This establishes an assessment gap, not an ineffective behavior cause.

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 278 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=278.
