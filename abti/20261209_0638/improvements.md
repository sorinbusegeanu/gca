# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (2), medium (3)

**Counts by target version**

Unresolved (3), V10.2.43 (2)

## Current-version corrections

### V10243-02 — Objective reward temporal consistency check failed

**Consolidated issue IDs**

V10243-02

**Related findings / functional areas / groups**



**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8, F9

**Functional groups**

G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Check V82-03 reports 1 invalid event among 15 reward events; the cited event is 7631c78c04774a21880747226ffd231e at observation time 56.2 seconds. The check covers reward change IDs and source-observation order.

**Source functions**

Trace event 7631c78c04774a21880747226ffd231e; source file and function are not identified in the supplied evidence.

**Root cause**

The recorded reward event violates the temporal-consistency check. The supplied evidence does not identify which field or ordering relation is invalid.

**Roadmap milestone**

V8.2

**Recommended target version**

V10.2.43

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

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10243-01 — CPU-selected reusable behaviors can be displaced during final arbitration

**Consolidated issue IDs**

V10243-01

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour, blarglike:reusable_behavior_not_arbitrated

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F6, F7, F9

**Functional groups**

G3, G4, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The retained ABTI finding reports two cases where a CPU-selected reusable behavior was not retained by final arbitration. The candidate pipeline recorded 33 CPU selections, 31 final arbitrations, 23 physical dispatches, and no progress/completion outcomes. Trace references include 8e688d78129e4b198873a148e69bac90 and 8ba6c720d092410bcf7508b27f1d3a01 (finding references; event details are not included in the supplied material).

**Source functions**

Read-only trace: `episodes/20261209_0638_r01_01_blarglike_blarglike/trace.jsonl`, sequences 2400–2411, 2431–2444. Relevant source: `harnesses.hybrid._tactical_selection_event` (around line 146) defines final tactical selection by final owner/candidate; arbitration and `tactical.recommendation_selection` emission occur in the hybrid decision path around lines 5928–5964. CPU selection and behavior lifecycle events are emitted in `harnesses/hybrid.py` around lines 4693–4720. No arbitration event replacing either cited candidate was found.

**Root cause**

The supplied references do not show a final-arbitration replacement or an owner/eligibility condition that caused one. They show candidate retention and CPU dispatch at observation 536, followed by same-candidate selection while that execution remained active at observation 540. The finding appears to confuse an ongoing action / skipped decision with candidate displacement. The terminal banner visible in both screenshots raises a separate eligibility question, but does not establish arbitration replacement.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.43

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F6", "F7", "F9"], "justification": "The cited events contradict the reported displacement, so a corrective DEFECT classification and V10 patch target are unsupported. The remaining reported instances lack event references needed to resolve the issue across all cases.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Correct the finding evidence matcher so it reports displacement only when the same observation and trial have a CPU-selected candidate and a distinct final candidate or non-CPU final owner, with the arbitration outcome recorded. Do not count a same-candidate `skip` decision while an execution is active as displacement. Separately investigate terminal-state action eligibility only if that issue is requested.

**Regression test**

Add a trace-fixture regression test using the cited event pattern: selected candidate equals final decision candidate, CPU dispatch starts, and a later same-trial observation emits `skip`; expected result is no displacement finding. Add a positive fixture where the same-observation final candidate differs and the final owner/reason is present; expected result is displacement with that owner/reason. Use retained trace lines only; no gameplay run required for the matcher test.

**Measurable acceptance criteria**

The two supplied references are not classified as displaced. A displacement finding must include matching observation/trial IDs, distinct selected and final candidate identities or a non-CPU final owner, and the recorded arbitration owner or eligibility reason. Missing arbitration evidence must produce an inconclusive finding rather than inferred displacement.

**Remaining uncertainties**

Previously established: The evidence index reports additional cases but does not provide their exact event IDs or observation/trial correlations. This investigation resolves only the two supplied references. No visual appropriateness or action-quality judgment is made; the screenshots establish terminal state, not arbitration causality.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-01 — Objective changes remain unattributed to action executions

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run recorded 15 objective rewards, 103 valid indicator measurements, zero attributed rewards, and zero objective-learning updates. Check V82-05 found no attribution records; the pipeline reports a reward stop reason of reward_has_no_action_execution_or_trial_link. The run also reports 15 reward events and one temporal-consistency failure at event 7631c78c04774a21880747226ffd231e.

**Source functions**

Trace: `episodes/20261209_0638_r01_01_blarglike_blarglike/trace.jsonl`, including objective event `7631c78c04774a21880747226ffd231e` at line 5889, sample battery event `b6e225ee613841d38319e82317ea452a` at line 5590, trial evidence `b836a08dc7164504b8ee18cd1bb8060e` at line 5114, and dispatch evidence `3f632609f5064505a94eb6c47f489b5c` at line 5576. Source functions: `ObjectiveRewardEngine.record_executions` and `ObjectiveRewardEngine.observe` in `harnesses/rewards.py`; observation integration and attribution/learning gating in `Hybrid`’s objective-reward processing in `harnesses/hybrid.py`. Screenshot paths supplied by the evidence index: `episodes/20261209_0638_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg` and `frame-000000164.jpg`; neither is the exact frame for the cited reward transitions, so no semantic visual judgment is made.

**Root cause**

Unresolved. The reward records stop at the attribution stage: their candidate, trial, and dispatch links are absent even though the trace contains candidate/trial and confirmed-dispatch evidence elsewhere. `ObjectiveRewardEngine.observe` only attributes executions within its temporal window after scene, timing, and declared-action checks; the available evidence does not prove which check rejected the candidate executions for each of the 15 changes. The mission-success first-appearance event has no measured previous observation, adding uncertainty to its temporal correlation.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The trace confirms a high-priority attribution gap but does not localize a confirmed implementation defect or justify assigning a corrective patch version. V8.2 is the supplied authoritative association; retain investigation status until per-event rejection evidence resolves the correlation failure.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Instrument the attribution boundary to retain a bounded per-reward eligibility result: candidate dispatch IDs considered, temporal window and clock basis, scene/action-kind/timestamp rejection reasons, selected trial/candidate, and whether source timing is uncertain. Then correct the specific failed link once the rejected stage is identified. Preserve rewards as unattributed unless one uniquely supported candidate, trial, and confirmed physical dispatch passes those checks.

**Regression test**

Add a deterministic regression fixture from the retained trace records that exercises reward-to-execution correlation for a uniquely eligible dispatch, and companion cases for ambiguous multiple trials, scene mismatch, unmatched expected action, and uncertain timing. Assert exact candidate/trial/dispatch IDs for the eligible case and assert no attribution or learning update for each unsupported case. Include the mission-success first-appearance condition with no compatible observed baseline.

**Measurable acceptance criteria**

For each objective change in a retained replay, emit a trace-backed attribution outcome identifying the correlation stage and reason. Attribute a reward only when exactly one supported candidate/trial and confirmed physical dispatch pass scene, timing, action-semantics, and confidence gates; otherwise preserve it as unattributed. Regression fixture must show correct links for uniquely supported evidence, zero links for ambiguous/uncertain evidence, and no duplicate or unsupported learning updates. Validate against all 15 retained events; gameplay-score impact remains unvalidated without a benchmark run.

**Remaining uncertainties**

The compact evidence does not provide every objective event ID or its full considered-execution window, nor the temporal-consistency failure’s detailed diagnostics. Exact per-event unique-match availability therefore remains unresolved. Semantic appropriateness and causal outcome are not assessed from score movement or nonmatching screenshots.

### V10243-03 — Blarglike score remains at zero in the current and compatible reference runs

**Consolidated issue IDs**

V10243-03

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F6, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The current V10.2.43 episode scored raw 1 and normalized 0.0. The compatible V10.2.42 reference also scored normalized 0.0; the historical, incompatible V10.2 reference scored 0.1120976693. The current objective was to gather nutrients and batteries and descend before battery depletion. This single episode does not establish a cause for the score result.

**Source functions**

Benchmark evidence for run 20261209_0638 and reference V10.2.42; decision traces include events 19869de634534261be507ae67ee7fafd, c7e534cd251a4c2c88965d5af87c796c, 693163a2e1874f58a2671dd2282780b1, and dfef775c306c4c619b7c6b570450a634.

**Root cause**

Unresolved. The run provides evidence of zero normalized score and several decisions in terminal or active states, but not enough matched episodes to attribute the score to a particular component.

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

### V889-05 — Tactical recommendations have little demonstrated decision influence or outcome evidence

**Consolidated issue IDs**

V889-05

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

Check T-05 reports 264 recommendations, CPU agreement of 1, two selected recommendations, one changed CPU decision, three dispatches, and zero attributed outcomes. Check T-04 reports 293 successful requests and a 0.569-second p95 capture-to-arbitration time. No paired tactical decision windows were supplied for visual review.

**Source functions**

Trace `episodes/20261209_0638_r01_01_blarglike_blarglike/trace.jsonl`: dispatches at sequences 1547, 4626 and 4653; changed selection at sequence 4617; correlated physical dispatch and completed execution feedback at the following sequences. Source functions: `harnesses/hybrid.py:6774` `record_tactical_dispatch`, `harnesses/hybrid.py:6824` `_record_tactical_reward`, `harnesses/rewards.py:1347` reward execution attribution, and module helper `_tactical_selection_event` at `harnesses/hybrid.py:146`.

**Root cause**

Confirmed: recommendations reached physical execution, including the changed decision, but no outcome was attributed to those executions in the retained trace. In `harnesses/hybrid.py`, `_record_tactical_reward` only matches reward events against `attributed_execution_ids`; the observed objective events carry none, so no tactical outcome record is emitted. Why reward attribution omitted these execution IDs is unresolved. This establishes an outcome-evidence gap, not a recommendation-quality or causal-effect finding.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7", "F8", "F9"], "justification": "Dispatch and decision-change evidence is present, but the root cause of missing reward execution attribution is not established. The trace supports an outcome-evidence gap, not a specific corrective defect or roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Trace the missing attribution upstream: for a reward observation following a tactical dispatch, retain candidate execution/trial provenance when the reward detector confirms a change; emit an explicit unmatched/ambiguous reason when provenance cannot be established. Keep reward-to-execution attribution conservative; do not infer it from temporal proximity alone.

**Regression test**

Add a focused regression test covering a changed tactical selection, its physical dispatch, and a subsequent reward event. Assert that a reward with an explicit matching execution ID emits exactly one `tactical.outcome`; a reward with no attributable execution emits no outcome and retains an explicit unmatched/ambiguous attribution reason. Include duplicate-event coverage to ensure one outcome per reward event.

**Measurable acceptance criteria**

In a retained trace, each tactical recommendation dispatch is linkable to its execution and physical input. Each subsequent confirmed reward either emits exactly one outcome linked by execution ID, or records why attribution is unresolved. For the three dispatches in this artifact, preserve the two changed-decision dispatches separately; do not count the unchanged dispatch as changed-decision influence. Do not claim causal benefit from linkage alone.

**Remaining uncertainties**

No exact pre/post screenshot review was used to judge the tactical choice. The trace does not establish whether an objective change followed each dispatched action because reward events lacked execution attribution; timing alone cannot establish that connection. No persistent register was changed.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 170 | 33 | 31 | 96 | 0 | 5 / 106 | 19 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=18; confirmed_execution_not_linked_to_decision=10; not_sampled_within_assessment_budget=83.
