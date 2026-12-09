# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (3)

**Counts by target version**

Unresolved (2), V10.2.41 (1)

## Current-version corrections

### V10.2.41-BL-01 — Reusable behavior follows a stale start-screen objective during active play

**Consolidated issue IDs**

V10.2.41-BL-01

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F1, F3, F5, F9

**Functional groups**

G1, G2, G3, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

At observation gga-1:blarglike:732, the screenshot shows active play, but the selected follow_path behavior describes the game as being at its start screen and sends ArrowRight+ArrowDown. Event 10a3fba4d0494234996a9b0225e91877 records CPU selection; dispatch execution 8a963e8996654325a35c5ef73c123a06 is linked to pre/post observations 732/736. The player appears stationary in both frames while battery falls from 30 to 29. The issue recurs at observation gga-1:blarglike:736 with selection event a698c88287a34c7da4928f8c5ca84fed. Screenshots: data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000732.jpg and frame-000000736.jpg.

**Source functions**

Trace events `2a336351d6b541eca5c6642c35506a0a`, `10a3fba4d0494234996a9b0225e91877`, `0efe831858174b96bc368f103a8ce3a0`, `a698c88287a34c7da4928f8c5ca84fed`, `4878129e770b4229ab810799431cb49c`, and `79a028f5f161417386dc4c3f6cb11fa5`; the two cited screenshots. No source references were provided, so source function attribution is unresolved.

**Root cause**

Candidate generation/selection is using a reusable behavior record keyed to the `begin_run` objective. That stale objective remains eligible and selected during visible active play. The supplied evidence does not expose the objective initialization payload, the lifecycle transition that should retire `begin_run`, or the implementation function that generated the candidate. At observation 736, `cpu.visual_assessment` event `79a028f5f161417386dc4c3f6cb11fa5` reports assessment unavailable while pending in a background worker; this is consistent with missing or delayed lifecycle refresh, but does not prove why the stale state persisted.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.41

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F1", "F3", "F5", "F9"], "justification": "Repeated selection of a start-screen behavior during screenshot-confirmed active play is a runtime defect. The exact corrective source function is unsupported by the supplied artifact references, but the issue is scoped to the existing V10 capability; the classification is a proposal and does not update the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.41"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

In reusable-behavior candidate generation, bind candidates to the current objective/lifecycle state and invalidate or suppress `begin_run` behaviors once active gameplay is established. If the current phase assessment is pending or unavailable, do not keep selecting a behavior whose objective conflicts with the visible/current lifecycle evidence; defer or choose a phase-compatible candidate. Locate the responsible function before implementation.

**Regression test**

Add a deterministic regression fixture that supplies a reusable `begin_run` behavior followed by an active-play observation. Assert candidate generation excludes the stale behavior and CPU selection cannot choose it. Also cover a pending/unavailable visual assessment and verify the stale behavior is not repeatedly selected while phase state is unresolved. No test was run for this read-only investigation.

**Measurable acceptance criteria**

In the regression fixture, zero `begin_run` candidates and selections are emitted after active gameplay is established, including when the visual assessment worker is pending. The trace records the lifecycle/objective state used for candidate generation and the reason any candidate is suppressed. Gameplay score impact remains unvalidated until a separately authorized benchmark runs.

**Remaining uncertainties**

Previously established: The artifact evidence establishes the stale objective attached to the reusable candidate and its repeated selection. It does not establish whether objective initialization, lifecycle transition handling, candidate admission, or asynchronous assessment caused the stale state. Player immobility and battery loss are observed alongside the selection, but their causal relationship to it is unresolved. Source function remains Unresolved.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-01 — Objective progress rewards remain unattributed to actions

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The reward pipeline recorded 180 objective events and 334 measurements, but zero attributed rewards and zero objective-learning updates. ABTI check V82-05 reports 0 attributed and 0 unmatched; G5 records stop reason reward_has_no_action_execution_or_trial_link. Example progress event e88daceab8cc4d39a8a8dbe7a8a9a8ee and objective event aa3b00199f8b4cbb8cb81b2eaca1c157 (observation gga-1:blarglike:1016) carry no candidate_id. Finding blarglike:objective_reward_unattributed cites additional examples cfa19a852c0546dfac7efe72df23a335, 623e81b3980d4ceca658bb5e28523766, 13acbb9ce4fb46bf9cd204cab036a4e0, 05a1149695fa45d7a84229951edc7090, 6643a20d4a1c4fe7bdf785533951d5c9, 0cf184ae7e1043ce83aa37d75be4eaf2, and 33155255f1d342b1bb7ccd2e2decede2.

**Source functions**

Trace: `episodes/20261209_0559_r01_01_blarglike_blarglike/trace.jsonl`, event `e88daceab8cc4d39a8a8dbe7a8a9a8ee` (observation `gga-1:blarglike:568`) and event `aa3b00199f8b4cbb8cb81b2eaca1c157` (observation `gga-1:blarglike:1016`). Source: `harnesses/rewards.py`, `ObjectiveRewardEngine.record_executions` (execution-history construction) and `ObjectiveRewardEngine.observe` (temporal/action eligibility and event construction); `harnesses/hybrid.py`, reward event emission. Roadmap labels verified in `docs/roadmap.md`: V8.2 and V8.8.7.

**Root cause**

Partially localized to the reward attribution stage, but not established as a single root cause for all 180 objective events. In `ObjectiveRewardEngine.observe`, uncertain transition timing explicitly empties the eligible execution set before reward event construction. This yields empty attribution fields by design. Other events can be unattributable earlier because extraction has no usable value, as in `aa3b00199f8b4cbb8cb81b2eaca1c157`. The provided trace lines do not establish whether timing uncertainty or another eligibility filter explains the full event set.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "The reward attribution stage is localized, but the compact evidence does not prove the cause for all reported events or identify a confirmed defect requiring a V10.2.41 patch. V8.2 and V8.8.7 are relevant authoritative milestones, but choosing one as the issue classification would exceed the evidence.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Instrument the reward attribution decision with bounded per-event stop reasons distinguishing missing execution history, time-window mismatch, uncertain measurement/dispatch timestamps, action-semantics mismatch, ambiguous candidate/trial, and extraction failure. Preserve the current rule that uncertain timing cannot support causal attribution. If reliable capture and dispatch clocks exist but are not being propagated, repair that clock/provenance handoff; do not infer links from proximity alone.

**Regression test**

Add focused `ObjectiveRewardEngine` regression tests: (1) a confirmed indicator change with reliable capture and dispatch times plus a matching action receives the execution, dispatch, candidate, context, and trial references; (2) the same case with uncertain capture timing remains unattributed and reports the uncertainty stop reason; (3) an unavailable extraction emits an uncertain event without claiming lost action attribution. Verify event serialization preserves each result.

**Measurable acceptance criteria**

For synthetic cases, reliable and uniquely matching execution evidence produces complete attribution references and learning eligibility only when all existing thresholds pass; uncertain timestamps and unusable extraction remain explicitly unattributed with the correct stop reason. On a retained benchmark artifact, every objective event is assigned a bounded attribution outcome, and counts reconcile exactly with total objective events. Do not claim a gameplay score effect from attribution counts.

**Remaining uncertainties**

The evidence does not include a confirmed positive or negative objective-change event with its corresponding measurement, dispatch, action-trial, and execution records. Therefore it cannot distinguish whether the remaining references are absent at history construction, excluded by timing/action eligibility, or unavailable because extraction did not produce a usable change. No decision-quality or causal-outcome assessment is supported. No files were modified and no gameplay was run.


### V10.2.41-BL-02 — Low gameplay score has no established cause in this single episode

**Consolidated issue IDs**

V10.2.41-BL-02

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F3, F5, F8, F9

**Functional groups**

G1, G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run scored raw 2 and normalized 0.0011098779. The matched V10.2.40 reference scored 0; the older incompatible V10.2 contextual result scored 0.1120976693. The run reports 27.27% uncertain lifecycle time, zero-confidence player identity with null position, and no objective-reward attribution. The 60-second single-episode comparison cannot establish why the score is low or whether the change from V10.2.40 is repeatable.

**Source functions**

Supplied run metrics, reference comparisons, functional diagnostics G2/G5, and lifecycle summary. No causal trace analysis or source function/line reference was supplied.

**Root cause**

Unresolved. The evidence shows multiple simultaneous gameplay limitations but does not establish which caused the low score.

**Roadmap milestone**

V10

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

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 10 | 2 | 2 | 2 | 0 | 3 / 44 | 18 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=13; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=4; not_sampled_within_assessment_budget=26.
