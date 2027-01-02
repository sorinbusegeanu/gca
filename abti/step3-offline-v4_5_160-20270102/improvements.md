# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (1)

**Counts by severity**

medium (1)

**Counts by target version**

Unresolved (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### off_line:visual_quality_not_assessed — Reusable behavior quality lacks assessed visual evidence

**Consolidated issue IDs**

off_line:visual_quality_not_assessed

**Related findings / functional areas / groups**

off_line:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F4

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

off_line

**Trace evidence**

The run reports 599 behavior transitions, but the trace-backed diagnostics report zero reusable-behavior candidate opportunities, zero CPU-selected behaviors, zero final arbitrations, zero dispatched candidates, and zero progress/completion outcomes. No component decision windows or visual assessment attachments were supplied. The four cited agent.decision events (b4501ef8c3e64bb3abde585e3cde1a78, e02ad61a3f504d028f2c045ea0d2428f, 87537edf2aa74ff9a861a913de4d57c1) do not establish reusable-behavior selection or action quality.

**Source functions**

tools/abti/analysis.py::_functional_diagnostics: builds reusable behavior records from behavior.lifecycle, cpu.dynamic_candidate_evaluation, cpu.dynamic_candidate_pool, and CPU selection events; the resulting pipeline has candidate_count 0. Finding generation at lines 3226-3234 labels effect as unverified and visual quality as not assessed.

**Root cause**

Unresolved whether reusable behaviors were absent or their availability was not instrumented. The trace and diagnostics establish that no reusable behavior was observed as available, selected, arbitrated, or dispatched. They do not establish that none was actually available. The 599 transitions are primitive Gamescaling decisions and do not demonstrate reusable-behavior quality.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4"], "justification": "The trace supports a finding of no observed reusable-behavior records, but cannot distinguish genuinely absent candidates from missing availability instrumentation. No behavior decision or causal outcome is supported for defect classification.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

No policy correction is supported by this evidence. For a future investigation, emit a candidate-pool record for every observation, including explicit zero-candidate results, and correlate any available candidate through CPU selection, final arbitration, physical dispatch, and the following observation. Retain exact pre/post screenshots for dispatched candidates.

**Regression test**

Regression test the ABTI extraction with two synthetic traces: one with explicit empty candidate pools across observations, and one with a candidate that is selected, arbitrated, dispatched, and followed by progress evidence. Assert that empty pools count as observed zero availability, missing pool records remain distinguishable from zero, and candidate IDs and observation IDs stay correlated through each lifecycle stage.

**Measurable acceptance criteria**

For each investigated observation, the trace must either contain an explicit candidate-pool count (including zero) or be marked unavailable due to missing instrumentation. For every nonzero pool, report candidate availability, selection, arbitration, dispatch, and outcome counts with linked IDs. Any visual-effect judgment must cite exact retained pre/post screenshots and the corresponding observation and execution IDs. This episode does not meet those criteria for judging reusable-behavior effectiveness.

**Remaining uncertainties**

The trace lacks candidate-pool events, so the zero opportunity count means no candidates were observed by ABTI, not conclusively that the runtime had none. The screenshots confirm the game remained on its start screen through the cited observations, but do not establish why or connect that state to any reusable behavior.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 599 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=599.
