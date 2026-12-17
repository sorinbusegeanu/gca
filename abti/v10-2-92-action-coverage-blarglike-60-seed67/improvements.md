# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1)

**Counts by severity**

medium (1)

**Counts by target version**

Unresolved (1)

## Current-version corrections

### V10-R12-01 — Effective action totals exceed traced completed actions

**Consolidated issue IDs**

V10-R12-01, blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7, F3

**Functional groups**

G4, G2

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Blarglike

**Trace evidence**

ABTI R-12 fails: 580 reported effective actions versus 292 traced completed actions and 293 selected action decisions. It reports two accounting faults, including a 288-action difference. Physical dispatches total 67; completed executions without physical dispatch total 225. Trace integrity and persistence checks pass, with no dropped events. The supplied evidence does not establish which counter or event mapping causes the discrepancy.

The supplied finding records 25 behavior transitions and 25 selected behaviors, but no reusable-behavior candidates, CPU-selected observations, sampled visual assessments, or assessment windows. The run supplies no component decision windows or attached visual evidence. Selection therefore cannot establish candidate availability, final arbitration, dispatch, or observed progress, and no behavior effectiveness judgment is supported.

**Source functions**

`gca/gga_official_benchmark.py::_read_official_run` lines 768–778; `tools/abti/runtime_evidence.py::episode_runtime` lines 140–173 and 241–253; existing regression coverage in `tests/test_gga_official_runtime.py` around line 202. Trace references are the event IDs and lines stated in confirmed_evidence.

Artifact: /home/zodrak/gca/data/experiments/V10.2.92-lumine2-cpu-preserved-action-coverage/v10-2-92-action-coverage-blarglike-60-seed67/episodes/v10-2-92-action-coverage-blarglike-60-seed67_r01_01_blarglike_blarglike/trace.jsonl lines 8–10, 15–17, and 23–25 as referenced in the compact index. Screenshots: episodes/v10-2-92-action-coverage-blarglike-60-seed67_r01_01_blarglike_blarglike/screenshots/frame-000000004.jpg, frame-000000008.jpg, frame-000000012.jpg, and frame-000000024.jpg. Source functions cannot be identified from the supplied index or event payloads; no source references were supplied, so no source file was retrieved.

**Root cause**

Confirmed metric defect: `_read_official_run` adds accepted atomic step records to completed execution IDs, so overlapping commands are counted twice. The 288-action excess matches that added component. The 225 completed executions without physical dispatch are consistent with no-input actions such as `wait`; the indexed wait trace explicitly records `actual_input: false`. The evidence does not establish that every one of the 225 was a wait.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The report-producing runtime aggregation double-counts overlapping action representations, making effective-action throughput unreliable. This is an F7 execution/accounting defect in the official GGA runtime integration; a corrective patch can be registered against the current profile without changing roadmap scope.", "roadmap_milestone": "V9 — Official Kaggle GGA runtime integration", "severity": "medium", "target_version": "V10.2.92-lumine2-cpu-preserved-action-coverage"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Count effective actions once per successfully completed high-level execution ID, using the authoritative completion feedback. Do not add accepted API step records to that total; if useful, report successful atomic steps as a separate metric. Preserve no-input completions as completed actions while reporting physical dispatch separately.

For each sampled selected behavior transition, retain one bounded evidence window linking the source observation and pre-action screenshot to candidate availability, arbitration outcomes and surviving choice, selected candidate/execution ID, physical dispatch or explicit no-dispatch feedback, and the first post-action observation with its screenshot. Preserve exact observation IDs and event IDs in the window so visual change can be assessed without inferring causal outcome from scores.

**Regression test**

Add a focused `_read_official_run` regression fixture with one execution ID present in completion feedback and a successful corresponding atomic step record; assert effective_actions is 1, not 2. Add a wait case with completed feedback and no physical-dispatch event; assert it remains a completed action and contributes zero physical dispatches. Do not run tests or gameplay as part of this read-only investigation.

Regression test for trace-window extraction: given a fixture containing competing behavior candidates, arbitration, dispatch, feedback, and paired observations, assert the exported window links the surviving candidate and execution to the exact pre/post observation IDs and screenshot paths. Include fixtures for no candidate, candidate rejected by arbitration, and selected-but-not-dispatched behavior; ensure these remain explicitly distinguishable and do not receive a visual effectiveness label.

**Measurable acceptance criteria**

For a fixture with 292 unique completed execution IDs and 288 overlapping successful step records, effective_actions must be 292, with atomic steps reported separately if retained. For the Blarglike artifact, recomputed effective_actions should be 292, equal traced completions and no greater than the 293 selected action decisions; R-12 should pass. Physical dispatch counts must remain independent of completed wait/no-input commands.

On a retained Blarglike artifact or a new authorized benchmark artifact, provide at least 10 representative selected behavior windows across at least 3 distinct behavior transitions. For every window, candidate availability, final arbitration, dispatch/no-dispatch, and exact pre/post screenshot references must be traceable; at least 9/10 windows must have both valid paired screenshots. Independently assess visible change for all valid pairs and mark unsupported windows inconclusive. This investigation itself establishes no score target or causal gameplay improvement.

**Remaining uncertainties**

The index does not identify the individual 288 accepted step records or establish the action type for each of the 225 completed executions without physical dispatch. No semantic decision-quality or causal gameplay-outcome assessment is supported by the supplied exact pre/post screenshot evidence; decision_assessments is therefore empty.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

No issues recorded.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 25 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=25.
