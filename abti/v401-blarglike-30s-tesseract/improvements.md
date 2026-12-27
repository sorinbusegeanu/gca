# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (4)

**Counts by severity**

high (1), low (1), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:lifecycle_uncertainty — Lifecycle state remains unknown throughout the episode

**Consolidated issue IDs**

blarglike:lifecycle_uncertainty

**Related findings / functional areas / groups**



**Category**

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

E-01 reports 29.6/29.6 seconds (100%) in uncertain or unknown lifecycle state. Functional diagnostics report 142 decisions without lifecycle-state counts or runtime gate diagnostics. The supplied evidence does not show whether this reflects missing telemetry, a failed enabled lifecycle capability, or the game actually remaining unclassified.

**Source functions**

Supplied ABTI E-01 and functional diagnostics; no repository source location or function reference supplied.

**Root cause**

Unresolved: lifecycle evidence or its diagnostic representation is insufficient to establish the cause.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

failed

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### blarglike:action_accounting_mismatch — Effective action total disagrees with traced completions

**Consolidated issue IDs**

blarglike:action_accounting_mismatch

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

blarglike

**Trace evidence**

ABTI R-12 reports 14 completed actions in execution feedback but 2 effective actions, a delta of -12. It also reports 128 selected action decisions, 127 dispatched actions, and 2 terminal executions. The supplied evidence does not establish which counter or event interpretation is wrong, or whether the mismatch affects gameplay behavior.

**Source functions**

Source functions: `tools/abti/runtime_evidence.py::episode_runtime` (completed feedback and program counts, execution-ID reconciliation); `gca/gga_benchmark.py::execute_actions` (increments `execution_metrics['effective_actions']` after `executor.execute(action)` returns successfully); `tools/abti/checks.py` R-12 accounting comparison. Trace references: lines 10–13 and 19–22, plus line 1323–1324. Result reference: `results.json` effective-action value 2. No screenshot was necessary for this accounting question; supplied screenshot references include `episodes/v401-blarglike-30s-tesseract_r01_01_blarglike_blarglike/screenshots/frame-000000004.jpg`, `frame-000000008.jpg`, `frame-000000012.jpg`, and `frame-000000596.jpg`.

**Root cause**

The mismatch is an accounting-unit mismatch, not evidence that 12 benchmark actions were lost. ABTI `episode_runtime` counts every feedback record whose state is `completed` or `complete` as a completed action (`completed_feedback`), while the benchmark effective-action counter is incremented once per successful high-level action passed through `execute_actions`. The benchmark result's 2 matches the supplied 2 completed programs/terminal executions. The supplied evidence does not establish whether the 14 feedback records are lower-level completions, repeated status updates, or another feedback granularity, so their precise relationship to the two high-level commands remains unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "Evidence identifies distinct counting rules and a likely R-12 false mismatch, but the exact execution hierarchy for all 14 feedback records has not been verified. The issue remains an investigation proposal; no persistent register change is made.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Update R-12 so it does not require equality between benchmark effective high-level action commands and raw completed feedback records. Report both counts with explicit units, and compare only after deduplicating/aggregating feedback by the corresponding high-level execution or parent execution ID. Preserve a fault when a completed high-level execution lacks a matching selected command or when the benchmark counter disagrees with high-level terminal executions. Keep child feedback totals as a separate diagnostic. First confirm the 14 feedback records' execution-ID hierarchy from the referenced trace lines before applying this correction.

**Regression test**

Add a regression fixture with two successful high-level executions, each producing multiple completed feedback records, plus selected decisions and physical dispatches. Assert that effective high-level actions remain 2, raw completed feedback remains 14, R-12 does not report a mismatch solely from the unit difference, and a missing or unmatched high-level terminal execution still fails. Also run the fixture against this retained artifact through ABTI analysis without gameplay.

**Measurable acceptance criteria**

For the retained Blarglike artifact, the report labels 2 effective actions as completed high-level action commands and 14 as completed feedback records, and R-12 no longer flags their raw numerical difference as an accounting fault. Execution-ID reconciliation identifies the two terminal high-level executions and reports any unmatched selected or dispatched command separately. The synthetic regression passes for both the valid multi-feedback case and a genuinely unmatched high-level execution. No gameplay score or causal gameplay effect is claimed.

**Remaining uncertainties**

The compact index does not include the 14 feedback event IDs/states or all parent and child execution IDs. No screenshot-based semantic decision assessment is supported or needed for this metric question. The mismatch alone does not establish gameplay impact or causality.

### blarglike:reusable_behavior_visual_quality_unassessed — Reusable behavior outcomes lack visual assessment

**Consolidated issue IDs**

blarglike:reusable_behavior_visual_quality_unassessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7, F8

**Functional groups**

G2, G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The supplied finding blarglike:visual_quality_not_assessed reports 130 behavior transitions but zero reusable-behavior candidate observations, zero CPU-selected observations, and no sampled assessment windows with paired screenshots. The supplied component window has no linked confirmed execution and neither pre-action nor post-action screenshot. Behavior effectiveness cannot be judged from selection or transition counts.

**Source functions**

Inspected source functions: tools.abti.analysis._visual_decision_assessment_report, which assembles observation-to-screenshot pairs and links confirmed execution feedback; harnesses.lifecycle.causal_dispatched_actions, which reconstructs actions from physical dispatch events. The artifact index supplies no source references for the candidate behavior path.

**Root cause**

Unresolved from the indexed evidence. It demonstrates a candidate identity/linkage gap for the sampled events, not that screenshots for actual CPU-selected or arbitration-rejected behavior candidates were dropped. The supplied diagnostics report zero CPU-selected candidate observations and zero paired sampled windows; they do not provide a representative candidate event to trace.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7", "F8"], "justification": "The referenced trace slice contains lifecycle exploration actions with null candidate IDs, not representative CPU-selected or arbitration-rejected reusable behavior candidates. The issue remains an evidence sufficiency investigation; the requested behavior cannot be classified from these records.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Record a bounded candidate-decision event for CPU-selected and arbitration-rejected behavior candidates with candidate_id, source observation/screenshot reference, arbitration result, and final owner. For a selected candidate, link confirmed execution and dispatch IDs plus the exact post-action observation/screenshot. For a rejected candidate, explicitly record that the candidate was not dispatched and link the winning candidate’s execution evidence separately; retain the rejected candidate’s pre-arbitration screenshot and decision result. Make the ABTI assessment report missing links as insufficient evidence rather than treating unrelated lifecycle actions as behavior samples.

**Regression test**

Add synthetic trace regression cases for (1) selected candidate with confirmed dispatch and exact retained pre/post screenshots, (2) rejected candidate with no candidate dispatch but retained pre screenshot, rejection result, and separate winning-action execution pair, and (3) absent screenshot or execution link yielding insufficient evidence. Verify candidate IDs and observation IDs remain correctly associated and no nearest-frame substitution occurs.

**Measurable acceptance criteria**

On synthetic cases, selected candidate windows resolve the exact candidate, confirmed execution/dispatch, and both exact screenshots; rejected windows resolve the candidate, rejection event, and pre screenshot, report no candidate dispatch, and keep any winning-action pair distinct. Missing links produce insufficient evidence. On a retained artifact, at least one representative selected and one rejected candidate window must be inspectable before behavior visual quality is classified; do not claim gameplay score impact from these checks.

**Remaining uncertainties**

Previously established: The investigation question remains unresolved because the compact index provides no trace IDs for representative CPU-selected or arbitration-rejected candidates. The listed screenshot paths establish screenshots for the cited observations, but not candidate-specific paired screenshots. No semantic decision assessment is made without exact candidate-linked pre/post evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### blarglike:strategic_response_validation_failure — Strategic response validation failure reported without request evidence

**Consolidated issue IDs**

blarglike:strategic_response_validation_failure

**Related findings / functional areas / groups**



**Category**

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

blarglike

**Trace evidence**

One supplied component decision window is classified erroneous because a strategic response failed parsing or validation, but the window has no request ID, no linked execution, no observation ID at window level, and no associated screenshots. The aggregate inference checks report no parse failures, so the evidence does not resolve the apparent discrepancy or establish gameplay impact.

**Source functions**

Supplied component_decision_windows and ABTI R-06; no repository source location or function reference supplied.

**Root cause**

Unresolved discrepancy between the component-window classification and aggregate inference lifecycle evidence.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

failed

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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 130 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=130.
