# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (1), low (1), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### blarglike:reusable_behavior_effect_unverified — Reusable behavior outcomes are not established

**Consolidated issue IDs**

blarglike:reusable_behavior_effect_unverified, blarglike:score_regression

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F3, F6, F8, F9, F5

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run reports 17 reusable-behavior candidates, 4 CPU selections and 4 physical dispatches, but zero progress or completion outcomes. At observation gga-1:blarglike:1040, CPU selected a follow_target behavior (event 0bf3a6bccaf34d5a91e5e7e7124a9b0f), which passed final arbitration and was dispatched (event 780df11dba084b089c670de4e3a18c67). The paired frames show the player remains far from the selected battery; the HUD then shows Battery 0 and mission success by observation gga-1:blarglike:1044. This supports an ineffective instance, but does not establish the general cause of missing outcome attribution.

V10.2.56 scored raw 4 and normalized 0.0033296 in one 60-second episode. Its compatible V10.2.54 reference scored 0.0011099, while the contextual V10.2 result scored 0.1120977. The run records a regression of 0.1087680 against V10.2. A single episode and incompatible historical profile do not establish a cause.

**Source functions**

`HybridHarness._evaluate_active_reusable_behavior` and its terminal lifecycle emission: harnesses/hybrid.py:8440-8492. Reward-driven CPU behavior lifecycle emission: harnesses/hybrid.py:4235-4268. ABTI candidate/outcome matching and counting: tools/abti/analysis.py:2590-2630 and 2635-2675. Evidence trace: episodes/20261209_0826_r01_01_blarglike_blarglike/trace.jsonl, especially events fc4f869549414cfe9a08271330c6363f, 484f555a625c4f6989ae62a87c97d4f1, and reward events at observation gga-1:blarglike:1044.

Trace: episodes/20261209_0826_r01_01_blarglike_blarglike/trace.jsonl, lines 2243–2247, 2268–2272, 3466–3469, 6325–6328, and 6361–6364. Screenshots: episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000000460.jpg, frame-000000464.jpg, frame-000000648.jpg, frame-000001040.jpg, and frame-000001044.jpg. No source-file references were supplied, so the implementing source function cannot be confirmed.

**Root cause**

The outcome monitor does not consistently monitor CPU-opportunity behavior dispatches. `_evaluate_active_reusable_behavior` evaluates only `_active_reusable_behavior`, which is set by the strategic reusable-behavior path. CPU-opportunity candidates instead get progress/regression lifecycle events in the objective-reward handling path only when a reward event already carries that candidate ID. In this trace, subsequent battery and score events were unattributed, so that path emitted no behavior outcome. The ABTI pipeline then counts progress/completion only from candidate-linked `behavior.lifecycle` records. Thus missing attribution masks possible outcomes; the monitor does not independently associate later visual progress with this CPU dispatch. The observed battery depletion and unchanged score suggest this instance was ineffective, but do not establish that the ArrowLeft dispatch caused the outcome.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F3", "F6", "F8", "F9"], "justification": "The runtime has behavior dispatch evidence but its visual outcome monitor only independently evaluates strategic active behaviors; CPU-opportunity outcomes depend on reward events already attributed to those candidates. This is a current traceability and monitoring defect within V10's spatial/world evidence path. The proposed classification does not update the persistent register or authorize roadmap scope changes.", "roadmap_milestone": "V10 Spatial understanding and world modelling", "severity": "medium", "target_version": "V10.2.56"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Add bounded observation-based monitoring for every dispatched CPU behavior, keyed by candidate, trial, execution, and source observation. Compare its declared expected effect and target against later fresh visual/entity and objective-indicator evidence; emit candidate-linked progress, regression, completion, failure, or explicit unresolved/expired lifecycle records. Keep reward learning attribution separate and require its existing unambiguous evidence; do not infer causal reward attribution from temporal proximity alone.

Inspect the CPU action-selection and outcome-update path for whether visible collision/no-progress evidence is attributed to the active action trial and penalizes repeating that action. Ensure a tactical recommendation that is rejected as ineffective does not mask the CPU’s unchanged choice. Source function and exact implementation change remain unresolved pending source inspection.

**Regression test**

Add a deterministic regression fixture with a CPU-opportunity behavior that is selected and physically dispatched, followed by an objective-indicator change without candidate attribution. Assert that the monitor emits an outcome linked to that exact candidate, trial, execution, and later observation; assert unrelated candidate changes do not link, ambiguous visual evidence remains unresolved, and strategic behavior monitoring continues to pass.

Add a trace-backed regression fixture using the :460/:464 screenshots and corresponding action-trial, selection, and feedback events. Assert that after confirmed ArrowRight wall collision with no positional or objective progress, the next equivalent decision does not select ArrowRight absent new evidence of applicability; assert that a rejected tactical recommendation is not recorded as having changed CPU selection.

**Measurable acceptance criteria**

In deterministic fixtures, every dispatched CPU behavior receives either a candidate-linked outcome or an explicit unresolved/expired record by the configured monitoring horizon; at least 95% of outcome records have exact candidate, execution, and source/later observation correlations, with zero cross-candidate links. Confirm the assessment against one retained trace. Treat gameplay-score impact as unvalidated until a benchmark runs.

In the replay fixture, collision feedback must be correlated to the active trial, and the immediately following decision must avoid the same wall-blocked action unless new evidence supports it. For gameplay acceptance, run at least three matched 60-second Blarglike episodes for the current and corrected profiles with identical seed, model, runtime, and scoring protocol; report per-run normalized scores and require the corrected profile’s mean to exceed the current profile’s mean without any run scoring below the current profile’s minimum. Do not claim acceptance until those runs complete.

**Remaining uncertainties**

The 1040 and 1044 screenshots show the player still separated from the selected battery; at 1044 the HUD shows battery 0, unchanged score 4, and mission success text. This supports an ineffective instance, but the interval includes other gameplay dynamics and the reward records have no action attribution, so causal status remains unresolved. The finding establishes the CPU behavior monitor gap in this case, not that all 17 candidates or all 4 dispatches share one outcome.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### run-20261209_0826-T05 — Tactical recommendation influence is sparse and outcome coverage is zero

**Consolidated issue IDs**

run-20261209_0826-T05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

T-05 reports 293 recommendations, one selected and dispatched, zero CPU-decision changes, and zero attributed outcomes. T-04 reports 295 successful tactical requests. This establishes low observed influence in this episode, but not whether recommendations were inappropriate or arbitration suppressed useful advice. The supplied tactical decision windows do not identify a recommendation event or candidate for visual review.

**Source functions**

Trace: `episodes/20261209_0826_r01_01_blarglike_blarglike/trace.jsonl`, lines 2241 and 2246–2247 for observation 460, and lines 2271–2273 for observation 464. Source functions: `Hybrid._tactical_authority_for` at `harnesses/hybrid.py:6780` (authority based on freshness and outcome evidence, including periodic bounded exploration), and the tactical-selection event emission in the hybrid decision path around `harnesses/hybrid.py:5996`. Screenshots: `episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000000460.jpg` and `frame-000000464.jpg`.

**Root cause**

Unresolved as to recommendation quality and outcome. The trace establishes non-selection: the CPU chose ArrowRight while the tactical candidate proposed ArrowDown. Source `Hybrid` authority policy in `harnesses/hybrid.py` grants only advisory authority under `limited_outcome_evidence`, except bounded periodic exploration; the selected events are consistent with that policy. No recommendation-to-dispatch-to-outcome causal chain is evidenced for these samples.

**Roadmap milestone**

V8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7", "F8", "F9"], "justification": "The requested evidence confirms low influence for the inspected recommendations but cannot establish whether the advice was appropriate or what dispatching it would have caused. Retain the investigation classification; a defect or corrective patch is not supported.", "roadmap_milestone": "V8.7", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

For the next authorized corrective initiative, preserve advisory arbitration while outcome evidence is limited, and ensure every fresh tactical recommendation can be joined by request/candidate/observation ID to arbitration, any physical dispatch, and subsequent visual/objective outcome assessment. Record an explicit terminal state when a recommendation is rejected or expires so outcome coverage gaps can be distinguished from missing telemetry. Do not raise tactical authority based on these observations alone.

**Regression test**

Add a deterministic regression test that feeds a fresh tactical ArrowDown recommendation alongside a CPU ArrowRight selection under limited outcome evidence and asserts: the recommendation-selection event records `selected=false`, `changed_cpu_decision=false`, and `final_owner=cpu`; no tactical dispatch is recorded; and the record remains explicitly outcome-unattributed. Add a companion case for a recommendation selected during bounded exploration and verify request/candidate/observation identity carries through dispatch and terminal outcome attribution.

**Measurable acceptance criteria**

On synthetic cases, all recommendation-selection records reconcile to exactly one arbitration terminal state; selected recommendations reconcile to dispatch or an explicit dispatch failure, and unselected recommendations produce no tactical dispatch. On a retained benchmark artifact, report denominators for fresh recommendations, selected, physically dispatched, and outcomes attributed, with no inferred outcomes. Any future gameplay-quality claim requires paired pre/post screenshots and trace-linked outcome evidence.

**Remaining uncertainties**

The inspected observations do not include a tactical dispatch or a linked outcome. The indexed screenshots show scene changes but do not identify the acting component or provide a counterfactual. No recommendation can be semantically judged or causally attributed from this evidence.

### run-20261209_0826-R07 — One strategic inference request has no recorded terminal event

**Consolidated issue IDs**

run-20261209_0826-R07

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

R-07 reports 5 requests and 4 responses, with one request lacking a response or inference terminal. The unmatched request is 957073ac81484edba61ff2a9a66134ee; the run completed with no execution errors or decision timeouts. The evidence does not establish whether this request was still pending at episode end or was lost.

**Source functions**

data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/trace.jsonl lines 6475–6476; harnesses/hybrid.py request scheduling and propose lifecycle emission; tools/abti/checks.py R-07 reconciliation around lines 1103–1153.

**Root cause**

Confirmed trace omission: the request has no recorded terminal state in the full trace. Whether inference remained pending at episode end or its terminal was lost cannot be established from this artifact. The 90-second deadline and absence of a terminal do not establish that the inference actually completed or failed.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The trace omission is confirmed, but available evidence cannot distinguish a still-pending request at episode shutdown from a missing terminal emission. Keep classification as investigation until shutdown state or reproduction identifies the mechanism.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Ensure strategic tasks that are still active when an episode stops are awaited or explicitly cancelled, and emit a terminal lifecycle event before closing the trace. Preserve request ID correlation across task shutdown so the final state is attributable to the original request.

**Regression test**

Add a deterministic async lifecycle test that starts a strategic request, ends the episode while inference is pending, and verifies that the same request ID receives exactly one terminal state (completed, timed out, failed, or cancelled) in the trace. Also cover each existing propose exit path and verify R-07 reconciles the request.

**Measurable acceptance criteria**

In the pending-at-episode-end test and each terminal-path test, every model.request.created strategic request has exactly one correlated terminal model.response or model.inference_lifecycle event before trace closure; R-07 reports zero unmatched requests. Keep the deadline and shutdown bounded, and do not claim gameplay score improvement absent a benchmark.

**Remaining uncertainties**

Previously established: No terminal record or screenshot is needed to resolve the trace-level question. The evidence does not show whether the request task remained active, was cancelled during shutdown, or completed without its terminal event being persisted. No semantic gameplay decision assessment is supported for this lifecycle issue.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 17 | 4 | 4 | 10 | 0 | 3 / 65 | 11 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=7; assessment_returned_unclear=1; not_sampled_within_assessment_budget=54.
