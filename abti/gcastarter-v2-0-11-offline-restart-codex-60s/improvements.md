# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

medium (2)

**Counts by target version**

Unresolved (2)

## Current-version corrections

### V889-04 — Action accounting does not reconcile selected decisions, completions, and effective actions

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

off_line

**Trace evidence**

R-12 fails: 149 completed actions exceed 143 selected action decisions, and the reported 142 effective actions differ from traced completions by 7. The evidence reports 134 completions without physical dispatch and 8 dispatched execution IDs. The package provides no event IDs for these accounting faults, so the trace-level cause cannot be established from the supplied evidence.

**Source functions**

Read-only inspection of `tools/abti/runtime_evidence.py::episode_runtime` and the R-12 accounting logic in `tools/abti/checks.py`. `episode_runtime` counts all completed feedback rows if feedback is present, while completed programs are counted separately. The R-12 comparison uses that feedback-event count against `effective_actions`.

**Root cause**

Confirmed ABTI accounting/reporting defect: `episode_runtime` uses every completed feedback event when any feedback exists, counting 149 feedback updates as 149 completed actions. That mixes lifecycle feedback events with action completions and duplicates completed executions. The 7-count difference from `effective_actions` is therefore a reporting mismatch: 149 feedback events versus 142 completed programs. Feedback contains 143 unique completed execution IDs, so the trace also shows a 1-ID difference from completed programs that this compact evidence does not explain. The 134 completed programs without physical dispatch are not by themselves evidence of failed input: a completed program may contain no physical input. The supplied evidence does not establish that the runtime gave incorrect feedback.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The trace and source establish a defect in ABTI’s accounting comparison: feedback lifecycle events are counted as completed actions, inflating the compared value. The current evidence does not support assigning a specific roadmap milestone or attributing the no-dispatch programs to runtime failure. This is an investigation proposal and does not change the persistent issue register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V2.0.11-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Count completed actions by distinct `execution_id`, using terminal completion state once per execution. Keep feedback-event totals and state transitions as separate lifecycle metrics. Compare completed execution IDs with selected and dispatched execution IDs using documented identity/alias rules; do not treat absence of physical dispatch as failure without evidence that the program required physical input. Reconcile the 1-ID feedback/program set difference before assigning it a runtime cause.

**Regression test**

Add focused synthetic regression cases for repeated `running` and `completed` feedback on one execution, distinct completed executions, completed programs with no physical input, and feedback/program ID mismatch. Assert that repeated lifecycle updates count once per execution, the reporting output distinguishes event counts from execution counts, and the no-dispatch count does not alone trigger a runtime-failure classification.

**Measurable acceptance criteria**

For this retained trace, R-12 reports 142 completed programs and 142 effective actions as reconciled counts; reports 149 completed feedback events separately from 143 distinct completed-feedback execution IDs; and surfaces the one-ID feedback/program discrepancy as unresolved identity coverage. The 134 no-dispatch programs are reported separately without being labeled failed. Synthetic regressions verify all cases above; no gameplay run is needed to validate the accounting correction.

**Remaining uncertainties**

The 143 distinct completed-feedback execution IDs versus 142 completed-program execution IDs differ by one; resolving that identity requires targeted inspection of the specific unmatched records. The compact evidence does not provide those IDs or screenshots. It also does not establish whether any no-dispatch program was expected to produce physical input.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### OFFLINE-01 — Long gaps between physical action dispatches

**Consolidated issue IDs**

OFFLINE-01

**Related findings / functional areas / groups**

off_line:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

off_line

**Trace evidence**

The G4 finding reports two inter-dispatch gaps over 1 second, with a maximum gap of 32.4 seconds. Its cited evidence references are ed7f753cf57c430782a8c366e2dda044, f6c21c042b484c35b8db2f64c7747bd2, d49302599f4248d0a84b6638a8260335, and 07e465a673d7448aaa4126cab7e79a4d. The supplied package does not include the corresponding event contents or screenshots, so it cannot establish whether a held action spanned the gaps or whether an executable action was suppressed.

**Source functions**

Trace: episodes/gcastarter-v2-0-11-offline-restart-codex-60s_r01_01_off_line_off_line/trace.jsonl, especially sequences 31–39, 37, 45, 1160, 1166–1168 and 1188; source function `_lifecycle_decision` at agents/gcastarter.py:889 and caller in `_decide_script_v2` around agents/gcastarter.py:1327. Screenshot references are embedded in the decision events; no screenshots were opened.

**Root cause**

For the 32.35-second gap, the trace and source identify a lifecycle path: `_lifecycle_decision` in agents/gcastarter.py treats the remembered title screen as active, preempts gameplay, and returns either skip/wait or an empty-key release chunk while lifecycle recovery proceeds. This left the game without physical input; it was not a held action. For the 1.21-second gap, the source/trace establish actions on either side but do not establish whether input was held throughout or whether a portion was idle. These findings identify the long gap’s immediate decision path, but do not establish whether the title-screen classification was visually correct.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The long gap is explained by lifecycle wait/recovery and empty-key actions, but the supplied evidence does not establish whether the lifecycle screen classification was correct, and the shorter gap’s held-input continuity is unresolved. Keep the issue investigative pending screenshot-backed assessment and regression evidence.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Add lifecycle observability that records the matched lifecycle state and why input-free waiting is allowed. Bound input-free lifecycle recovery to a short interval with renewed visual classification and a safe, control-grounded recovery action when the screen is not confirmed terminal or paused. For the 1.21-second case, retain explicit physical held-state or release evidence across dispatches so future traces can distinguish a continuous hold from starvation.

**Regression test**

Add deterministic tests around `_lifecycle_decision`: a confirmed title/start state may wait only within the configured bound; an unconfirmed or changing gameplay state must leave lifecycle handling and permit an executable gameplay decision; trace events must expose held-key state or explicit release at interval boundaries. Add a trace-fixture regression for both cited intervals asserting that continuous hold is only reported when dispatch/release evidence proves it.

**Measurable acceptance criteria**

In deterministic lifecycle fixtures, every nonterminal interval longer than 1.0 second must either have authoritative held-input evidence covering the interval or a traceable lifecycle decision/recovery action within 1.0 second. Confirmed title/terminal waiting remains explicitly labeled and bounded. No gameplay score claim is made without a benchmark.

**Remaining uncertainties**

Previously established: No screenshot was opened, so lifecycle classification appropriateness is not assessed. The trace does not provide confirmed held-state coverage throughout either entire gap. The first gap’s lifecycle path is established from decision notes and source behavior; whether that path incorrectly suppressed necessary gameplay input remains unproven.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 285 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=285.
