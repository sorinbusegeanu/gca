# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (1), low (1), medium (2)

**Counts by target version**

Unresolved (2), V4.5.106-GCA-Starter (2)

## Current-version corrections

### V889-01 — Stagnation cancels CPU execution

**Consolidated issue IDs**

V889-01

**Related findings / functional areas / groups**

asteroid_capitalist:physical_execution_failures, blarglike:physical_execution_failures, cavebots:physical_execution_failures

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F4, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, blarglike, cavebots

**Trace evidence**

Run R-05 and functional diagnostics G4 report 662, 692 and 630 cancelled executions respectively; the cancellation evidence includes events c6bb00a980834d9193ad3d53ddb79eda, c6d58a4190254a69b002d45375b6dec5 and e5e0543a2ff64dca93f4899311e4a700. The run also records 2,040 decision timeouts, while inference requests completed without timeout. This is an enabled execution-path failure, not evidence that the capability is absent.

**Source functions**

agents/gga_adapter.py: `GGAAgentAdapter.step` (lines 2681, 2832-2860, 2887-2954) and `_attach_discarded_decision_feedback` (lines 1533-1559). Trace references: `episodes/20261231T130010Z_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl` lines 94-103; `episodes/20261231T130010Z_r01_02_blarglike_blarglike/trace.jsonl` lines 1-25; `episodes/20261231T130010Z_r01_03_cavebots_cavebots/trace.jsonl` lines 364-373.

**Root cause**

In `GGAAgentAdapter.step`, synchronous decision work is submitted and awaited with `future.result(timeout=self.decision_timeout_s)`. When work exceeds the 150 ms budget, it is kept pending; once its result arrives late, the adapter discards it. `_attach_discarded_decision_feedback` records that proposal as cancelled with `actual_input=false` and `decision_deadline_expired`. The reported cancellation path is therefore deadline arbitration before dispatch, not a stagnation-triggered cancellation. The 2,040 decision timeouts correspond to the adapter’s decision budget being exceeded; the evidence does not show intentional waits. It also does not establish that inference requests themselves timed out.

**Roadmap milestone**

V8.8.9

**Recommended target version**

V4.5.106-GCA-Starter

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F4", "F7"], "justification": "The enabled runtime path repeatedly discards selected decisions after the 150 ms decision budget, before physical dispatch. This confirms an execution-path defect, while the evidence does not support the issue title’s stagnation trigger.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V4.5.106-GCA-Starter"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep deadline accounting distinct from execution cancellation. When a selected proposal is late, do not emit it as a selected physical execution; retain an explicit late/discarded decision outcome, and let the current observation’s valid CPU decision proceed when available. Add bounded trace fields linking the original decision, deadline, discard reason, and any replacement action so late decision latency cannot be mistaken for stagnation-driven execution cancellation.

**Regression test**

Add a deterministic adapter regression test with a decision future that completes just after the 150 ms deadline. Assert the late proposal receives no tool dispatch, its outcome is recorded as deadline-expired/discarded, and a current-observation fallback can dispatch. Add a control case where the future completes within budget and the selected action dispatches normally. Assert neither case attributes cancellation to stagnation.

**Measurable acceptance criteria**

In the deterministic late-future test, the late proposal produces zero physical inputs and exactly one deadline-expired discard record; any fallback dispatch is correlated to the current observation. In the within-budget control, the selected action dispatches and reaches terminal feedback without a discard. For a future live validation, require zero stagnation-attributed cancellations and report deadline-expired discards separately; gameplay impact remains unvalidated until that run is performed.

**Remaining uncertainties**

Previously established: No screenshot was needed to establish these pre-dispatch cancellations, and the supplied screenshot paths do not provide paired post-action evidence for them. The evidence does not establish why every decision exceeded budget or whether changing the budget/fallback behavior would improve gameplay. No score-based causal claim is made.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V889-04 — ABTI action opportunity and cancellation accounting

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**

asteroid_capitalist:physical_execution_failures, cavebots:physical_execution_failures

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, cavebots

**Trace evidence**

R-12 reports accounting faults: Asteroid Capitalist has 53 completed actions against 39 selected action decisions and 33 effective actions; Cavebots has 47 completed actions against 36 selected decisions and 8 effective actions. The supplied diagnostics include events c6bb00a980834d9193ad3d53ddb79eda and e5e0543a2ff64dca93f4899311e4a700 for cancellation records, but do not provide the specific R-12 event IDs.

**Source functions**

`tools/abti/runtime_evidence.py::episode_runtime` counts `completed_feedback` by event; `tools/abti/checks.py::run_checks` reports R-12 comparisons; `gca/gga_official_benchmark.py` derives effective actions from unique non-empty completed execution IDs across `action.execution` and `action.execution_feedback`. Runtime cancellation feedback is emitted by `agents/_gcav4/gameplay.py::_attach_discarded_decision_feedback`.

**Root cause**

`tools/abti/runtime_evidence.py::episode_runtime` counts every feedback event whose state is `completed` as a completed action, including empty-ID, `actual_input: false` records, and does not deduplicate paired completion records by execution ID. That makes its `completed_actions` count incompatible with the execution-level effective-action count. The supplied cancellation examples are separate terminal records: `c6bb00a980834d9193ad3d53ddb79eda` for Asteroid Capitalist and `e5e0543a2ff64dca93f4899311e4a700` for Cavebots are `cancelled`, `actual_input: false`, and `decision_deadline_expired`; they do not account for the completed-feedback deltas.

**Roadmap milestone**

V8.8.9

**Recommended target version**

V4.5.106-GCA-Starter

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace evidence demonstrates that raw feedback-event counting treats ID-less, no-input telemetry as completed actions. The mismatch is corrected by counting unique completed execution IDs under the established official benchmark contract.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V4.5.106-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

In `episode_runtime`, calculate completed executions from completed `action.execution` and `action.execution_feedback` records using the same non-empty execution-ID extraction and deduplication contract as the official benchmark. Do not count ID-less feedback with `actual_input: false` as completed commands. Keep cancellation totals separate and retain legacy action-record fallback only when execution-ID evidence is unavailable.

**Regression test**

Add a focused R-12 regression fixture containing selected decisions, paired `action.execution`/feedback records sharing IDs, multiple low-level `input.dispatched` events for one execution, ID-less completed feedback with `actual_input: false`, and cancelled feedback. Assert paired records count once, ID-less snapshots count zero, dispatch events do not inflate command counts, and cancellations remain separate. Include both observed game-shaped cases: 39 selected / 33 completed IDs / 20 ID-less records and 36 selected / 8 completed IDs / 39 ID-less records.

**Measurable acceptance criteria**

For the supplied traces, normalized completed-action totals equal the effective-action totals: Asteroid Capitalist 33 and Cavebots 8. Their raw ID-less completed-feedback records (20 and 39) contribute zero; paired records count once per execution ID; cancellation records do not increment completions. R-12 reports no effective-versus-completed mismatch and no completed count above selected decisions. This is an accounting acceptance criterion, not gameplay validation.

**Remaining uncertainties**

Previously established: No screenshot was needed: this is execution accounting, and the evidence does not support semantic decision-quality or gameplay-causal claims. The supplied screenshot path is `episodes/20261231T130010Z_r01_03_cavebots_cavebots/screenshots/frame-000000108.jpg`; it was not inspected. Selected-versus-completed gaps (6 for Asteroid Capitalist and 28 for Cavebots) are observed, but their cause is not established here. Trace IDs and representative observations: Asteroid Capitalist episode `20261231T130010Z_r01_01_asteroid_capitalist_asteroid_capitalist`; selected decision event `1b6347f15e994878af12e3364a3cea84` at observation `gga-1:asteroid_capitalist:4`; correlated completion `f7c62877c5494ae5b084c7c49b92d1cb`; ID-less completion `6bec0c8fce3340038952f72d6ad6b4a1`; cancellation at observation `gga-1:asteroid_capitalist:28`. Cavebots episode `20261231T130010Z_r01_03_cavebots_cavebots`; selected decision event `69464d0ab37f4805909d7c6806cd6e01` at observation `gga-1:cavebots:4`; correlated completion `3c5a519ac78f488397b380ae34f000c7`; ID-less completion `ab18d2cb5e2e4d75b26e678f3739c536`; cancellation at observation `gga-1:cavebots:108`. No files were modified and no gameplay was run. Memory reference: action metrics are distinct quantities, consistent with the trace-derived separation used here.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V889-01-gap — Long gaps between physical dispatches

**Consolidated issue IDs**

V889-01-gap

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap, cavebots:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist, cavebots

**Trace evidence**

G4 reports 12 inter-dispatch gaps over one second in Asteroid Capitalist, with a maximum of 73 seconds, and 27 in Cavebots, with a maximum of 130 seconds. The supplied references include events 513f51e076b24f01b857062da442e913 and 3e87fef6d68f462c8a15a0fe9890d324. The evidence does not establish whether an action was held during these gaps.

**Source functions**

supplied G4 functional diagnostics; event 513f51e076b24f01b857062da442e913; event 3e87fef6d68f462c8a15a0fe9890d324

**Root cause**

The trace summary reports dispatch intervals without enough execution-window detail to distinguish expected held actions from suppressed or missing actions.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### asteroid_capitalist:visual_quality_not_assessed — Reusable behavior outcomes lack visual assessment

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F4

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The supplied G3 diagnostics report 76, 70, 58 and 1,499 behavior transitions respectively, but zero reusable-behavior candidates and zero sampled visual assessment windows. No exact pre/post screenshot pairs or component decision windows were supplied, so behavior effectiveness and tactical/CPU appropriateness cannot be judged.

**Source functions**

Artifact root: /home/zodrak/gca/data/experiments/V4.5.106-GCA-Starter/20261231T130010Z. Trace: episodes/20261231T130010Z_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl, supplied lines 19–21, 32–34, 52–54, and 66–68. Functions: no source function is identified by the supplied source_references (empty); no implementation root cause is confirmed.

**Root cause**

The supplied evidence window is not a reusable-behavior decision window: its action and execution records have null candidate/proposal IDs and the observations show the title screen. The compact index supplies no behavior candidate, selection/arbitration, progress, or exact pre/post screenshot pair tied to a reusable-behavior candidate. Whether suitable windows exist elsewhere in retained traces remains unresolved; the supplied material cannot answer that for representative behavior decisions.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4"], "justification": "The supplied sample is insufficient to confirm a reusable-behavior defect or identify an authoritative roadmap milestone. It supports retaining the issue as an evidence investigation.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For a future targeted evidence capture, select behavior decisions and retain bounded trace windows linking candidate availability, selection and arbitration, physical dispatch, execution feedback, and the next observation. Include exact pre/post screenshots keyed to the same observation and execution IDs. Keep candidate/proposal IDs populated across these events. This is an evidence proposal, not a confirmed code defect or persistent register update.

**Regression test**

Regression test proposal: construct one selected and physically dispatched reusable behavior and one rejected/unavailable candidate case. Assert that emitted bounded trace evidence links candidate ID, arbitration result, dispatch execution ID, feedback, and next observation ID, and that screenshot references resolve to the exact pre/post observations. Also assert that a non-behavior action with null candidate ID is not reported as a reusable-behavior assessment window.

**Measurable acceptance criteria**

A retained, bounded window for each sampled behavior must resolve a candidate availability state, selection/arbitration outcome, physical dispatch or explicit non-dispatch reason, execution feedback, and next-observation progress label, with resolvable exact pre/post screenshots. Report counts and coverage over sampled windows; mark unsampled or unresolvable cases inconclusive. Do not infer effectiveness or causality from benchmark scores.

**Remaining uncertainties**

No representative reusable-behavior window was established from the supplied exact trace references. The screenshots frame-000000004.jpg and frame-000000012.jpg are visibly unchanged title-screen captures, but the evidence does not establish that a reusable behavior was selected or dispatched between them. No semantic decision assessment is recorded because the action shown is not identified as a reusable-behavior decision and causal attribution is unsupported.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 76 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 70 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 58 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 1499 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=76.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=70.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=58.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1499.
