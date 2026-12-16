# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

low (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

### V889-04 — Action accounting discrepancy in ABTI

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

Asteroid Capitalist

**Trace evidence**

R-12 reports 297 effective actions versus 148 traced completed actions and 149 selected action decisions; it also reports 136 physical inputs and 12 completed executions without physical dispatch. The supplied package gives no exact events for these counts. The earlier register associates V889-04 with ABTI action-accounting gaps, but the supplied evidence does not establish whether this run has the same root cause.

**Source functions**

`gca/gga_official_benchmark.py`, `_read_official_run`, lines 770–790; `tools/abti/runtime_evidence.py`, `episode_runtime`; `tools/abti/checks.py`, `run_checks`, lines 1340–1362. Existing nearby regression coverage: `tests/test_gga_official_runtime.py` checks official-run metric derivation; `tests/test_abti.py::test_action_accounting_does_not_compare_macro_programs_to_all_actions` covers ABTI accounting comparisons.

**Root cause**

Confirmed metric accounting defect in `gca.gga_official_benchmark._read_official_run`: it adds the count of completed execution IDs to the count of successful non-skip/non-sequence steps. The step count can represent the same executions, and the calculation has no identity reconciliation. `tools.abti.runtime_evidence.episode_runtime` independently derives completed executions and selected decisions from trace events; `tools.abti.checks.run_checks` compares these with the reported metric and correctly flags the mismatch. The 12 completions lacking physical dispatch are a distinct reconciliation issue, not the cause of 297.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The official runtime result reader double-counts correlated step and execution records, making action throughput inaccurate. This is a confirmed reporting defect in the official runtime integration; the investigation proposes a correction but does not modify the persistent issue register.", "roadmap_milestone": "V9 — Official Kaggle GGA runtime integration (F1–F9 execution foundation)", "severity": "medium", "target_version": "V10.2.87-lumine2-cpu-shared-candidate-pool"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Use one non-overlapping action identity set when calculating `effective_actions`: count each completed execution once, and count an accepted step only if it cannot be correlated with an already-counted execution. Keep physical dispatch as a separate metric so completed-without-dispatch executions remain visible without inflating action throughput.

**Regression test**

Add an `_read_official_run` regression fixture with one successful atomic step and one completed trace event for the same execution ID; assert `effective_actions == 1`. Add a second accepted step with no corresponding execution event and assert it contributes exactly one. Retain coverage for multiple physical input events belonging to one execution and for completed programs, ensuring each execution is counted once. Read-only investigation only; tests were not run.

**Measurable acceptance criteria**

For an official-run fixture where all accepted steps correspond to completed trace executions, `effective_actions` equals the number of distinct completed execution IDs (148 in this artifact), rather than 297. For uncorrelated accepted steps, each contributes once. ABTI R-12 must report no effective-total mismatch and must continue reporting the 12 completed-without-physical-dispatch executions separately. Across the target benchmark, effective actions must not exceed selected non-skip decisions unless trace evidence establishes multiple independently completed commands for a selected decision.

**Remaining uncertainties**

The compact evidence establishes the aggregate step and execution counts and demonstrates the additive calculation in source. It does not identify all 149 individual step-to-execution correlations, so the exact identities of every duplicated pair are not asserted. This does not affect the confirmed double-counting mechanism. Semantic action quality and gameplay causality are not assessed; no exact pre/post screenshot comparison is needed for this accounting issue.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### asteroid_capitalist:visual_quality_not_assessed — Selected behavior visual quality not assessed

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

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

Asteroid Capitalist

**Trace evidence**

The supplied finding reports 139 behavior transitions and zero sampled visual assessments. However, the run configuration explicitly disables reusable behaviors, and the G3 diagnostics report zero behavior candidates and zero CPU-selected candidates. The listed evidence references are not linked to supplied decision windows or screenshot pairs, so they cannot establish a behavior outcome.

**Source functions**

`tools/abti/analysis.py`: behavior/action transition assembly in `_analyze` around lines 2286–2392 and finding creation around 3163–3167. `tools/abti/runtime_evidence.py`: lifecycle transition metric around lines 83–93. `agents/lumine2_cpu.py`: lifecycle transition emission around lines 880–884 and CPU proposal arbitration around lines 1260–1268.

**Root cause**

The 139 count represents ABTI G3 behavior/action transitions built from changes in selected action fields, not confirmed reusable-behavior decisions. The issue evidence conflates generic selected-action transitions with use of the reusable-behaviors capability. The capability is disabled in this run, and no reusable-behavior candidate or lifecycle record is supplied.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7"], "justification": "The question is resolved for this artifact: the 139 transitions do not demonstrate reusable-behavior decisions. The available evidence points to generic action/lifecycle transitions and an unrelated CPU visual-target candidate. A reporting clarification is concrete, but the artifact does not establish a runtime defect or support a roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Clarify the finding and report wording so generic selected-action transitions are not presented as reusable-behavior selections. Gate reusable-behavior claims and counts on explicit reusable-behavior candidate/selection evidence (for example, candidate IDs and behavior lifecycle events); retain a separate generic action-visual-assessment finding when those decisions lack independent screenshot assessment.

**Regression test**

Add a synthetic ABTI regression with reusable behaviors disabled, multiple agent decisions whose selected actions change, lifecycle transitions, and no reusable-behavior events. Assert that generic action transitions may be counted for G3 visual coverage but reusable-behavior counts/selections remain zero and the finding text does not imply that reusable behaviors were selected. Add a positive case with explicit reusable-behavior candidate selection and lifecycle evidence.

**Measurable acceptance criteria**

On the synthetic disabled-capability case, report zero reusable-behavior selections regardless of the number of generic action transitions; any generic visual-assessment finding must identify selected actions rather than reusable behaviors. On a positive synthetic case, count only explicitly evidenced reusable-behavior selections. For visual appropriateness, require a trace-linked exact pre-action and post-action screenshot before returning a non-unclear assessment.

**Remaining uncertainties**

The supplied indexed evidence does not expose all 139 transition rows or establish whether the G3 finding’s generic action-visual-assessment gap warrants a separate issue. No semantic appropriateness assessment or causal outcome is supported without exact linked pre/post screenshots. No persistent register change is proposed.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 139 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=139.
