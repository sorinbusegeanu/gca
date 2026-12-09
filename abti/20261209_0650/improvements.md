# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

high (2)

**Counts by target version**

V10.2.44 (2)

## Current-version corrections

### BLARGLIKE-REUSABLE-BEHAVIOR-01 — Selected target behaviors sometimes dispatch no movement or show no verified progress

**Consolidated issue IDs**

BLARGLIKE-REUSABLE-BEHAVIOR-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F2, F3, F6, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

At observation gga-1:blarglike:776, CPU selected follow_target for flower_patch:102 (event b4cb18caf6d44be7ae07120c8adff171), but the available behavior action was wait. At observation gga-1:blarglike:740, CPU selected avoid_threat with action wait (event 13395975ecc04648a898adf7a33b7f11), while flower-target behaviors were also available. At observation gga-1:blarglike:624, follow_target was selected (event 1537c8dafde64c659998d4c6c38896ef) and physically dispatched (event a3ce962ffd034be0b0a4080ef0f59905); the pre/post frames show no clear player displacement or objective change. The image pairs for observations 744, 784, and 836 also show no clear short-window progress, but cannot establish that the selected action caused the outcome.

**Source functions**

harnesses/cpu/behaviors.py: _movement_toward, follow_target, avoid_threat, plan_spatial_action, reusable_behavior_step. harnesses/cpu/spatial.py: plan_short_horizon. harnesses/cpu/adaptive_explorer.py: reusable behavior candidate generation around reusable_behavior_step. harnesses/hybrid.py: CPU action-selection trace emission around cpu.action_selection. Trace: episodes/20261209_0650_r01_01_blarglike_blarglike/trace.jsonl; cited events and observations are listed above.

**Root cause**

The behavior candidates are not inherently converted to wait by hybrid dispatch: the selected action itself is already wait in the CPU selection events. In harnesses/cpu/behaviors.py, _movement_toward returns wait when both target-axis deltas are within 4 pixels or when no corresponding control key is available. avoid_threat delegates to plan_short_horizon, which can choose a no-op when its modeled threat risk outweighs movement cost. The trace excerpts establish these candidate-generation paths but do not include sufficient player/target coordinates, control availability and planner scores to identify which condition produced each cited wait. For the dispatched follow_target, the short paired screenshots do not show clear movement; later nutrient increase is temporally associated only, so target approach and objective attribution remain unresolved.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.44

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F3", "F6", "F8", "F9"], "justification": "The trace confirms selected reusable behavior candidates can carry wait as their selected action, and the source contains paths that intentionally yield wait. The precise triggering input for each cited event and causal effect on gameplay remain unproven. V10 is the authoritative spatial/world-modelling milestone; the evidence does not support reclassifying this as V11 scope.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.44"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Preserve the selected target and behavior intent, but reject or explicitly explain a wait candidate when a fresh target remains outside the behavior's completion/proximity tolerance and a documented movement control is available. For avoid_threat, retain wait only when the planner's modeled alternatives do not improve safety; emit bounded evidence containing player/target separation, available controls, planner's chosen direction, predicted progress and risk comparison. Add execution-to-follow-up correlation so later target distance and objective changes can be evaluated without treating temporal co-occurrence as causal attribution.

**Regression test**

Add deterministic unit tests for follow_target at (a) a target within the 4-pixel per-axis tolerance, (b) a fresh target outside tolerance with usable controls, and (c) missing direction controls; assert wait only in documented no-movement cases. Add avoid_threat planner cases where waiting is safest and where a movement option improves separation; assert the selected first action and recorded reason. Add a trace-level regression fixture for candidate selection and dispatch, verifying the selected behavior action is the action actually dispatched and that follow-up progress remains unattributed absent a valid execution link.

**Measurable acceptance criteria**

For every eligible follow_target candidate with a fresh target outside the configured tolerance and at least one applicable allowed movement control, zero selected wait actions in deterministic regression cases; unavailable controls or in-tolerance targets must emit a specific wait reason. For avoid_threat fixtures, selected wait must have modeled safety no worse than every available movement option, otherwise select a safer movement action. In a controlled gameplay validation, report candidate-to-dispatch linkage and paired player-target distances over at least 2 seconds; require a positive approach trend for follow_target trials or explicitly record failure/uncertainty. Attribute objective progress only when trace evidence links it to the physical dispatch.

**Remaining uncertainties**

Previously established: The compact evidence does not expose the precise player and target coordinates, available controls, or planner alternatives for the 740 and 776 selections, so the specific wait branch cannot be assigned to each event. The 624 dispatch window is too short to establish movement effectiveness; later nutrient increase is not attributable to that action. No semantic decision quality classification is warranted from the available exact pre/post evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-01 — Objective rewards remain unattributed to action executions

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

The enabled reward pipeline emitted 6 objective rewards but 0 attributed rewards and 0 learning updates. V82-05 reports 0 attributed and 0 unmatched events; V82-06 reports 0 learning updates. Evidence references include 6ec8a0df686e4f0d85dba14cd7f07f92, 894ee1a663e644f0a80e9436af05db9b, and 44f2779e8df04c2c87107a5d90e76159. The run’s trace also records 270 physical inputs and 266 completed actions, so activity occurred without reward-to-action links.

**Source functions**

`harnesses/rewards.py`: `ObjectiveRewardEngine.record_executions` (lines 907–963) records dispatch metadata; the reward processing path selects the clock and rejects uncertain transitions (lines 1260–1306), then populates attribution and learning eligibility (lines 1342–1387). Relevant observation IDs: `gga-1:blarglike:1172`, `:1176`, `:1180`, `:1184`, `:1188`, `:1192`.

**Root cause**

The immediately blocking reference is trustworthy transition timing. In `ObjectiveRewardEngine`’s reward attribution path (`harnesses/rewards.py`, lines 1260–1306), the pipeline cannot use the frame clock for these events and explicitly clears eligible executions when any transition measurement has uncertain capture timing. This explains why physical activity does not become an attributed execution. It preserves the evidence threshold; the supplied trace does not establish why the screenshot capture timestamps were marked uncertain upstream, nor whether a valid game-time reference existed but was lost.

**Roadmap milestone**

V8.2

**Recommended target version**

V10.2.44

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The V8.2 reward attribution path demonstrably rejects these events because transition capture timing is uncertain. The trace does not identify why timing became uncertain upstream, so a corrective defect and current patch version are not yet established. V8.2 is the roadmap’s objective-aligned reward extraction milestone.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Trace the provenance of `capture_timestamp_uncertain` from screenshot capture through indicator measurements. Preserve and validate a trustworthy capture monotonic timestamp or game-time timestamp at that boundary. Use frame-clock attribution only when both measurement and dispatch game-time references are valid; otherwise retain the current no-attribution behavior. Do not infer a candidate, trial, or causal link from proximity alone.

**Regression test**

Add a focused regression test to `tests/test_objective_rewards.py` with confirmed indicator changes and matching dispatch/execution/candidate/trial evidence. Verify valid capture and dispatch clocks attribute only the uniquely eligible action and allow learning only when all current eligibility conditions pass. Repeat with uncertain capture timing and assert attribution remains empty and learning is disabled. Include a case where a valid frame clock permits attribution despite uncertain monotonic timing, and a case with ambiguous eligible actions that remains unattributed.

**Measurable acceptance criteria**

In the regression fixtures, valid and unambiguous clock/reference evidence yields the expected execution, dispatch, candidate, and trial references for every eligible reward; uncertain or ambiguous timing yields zero attribution and zero learning updates. For a future retained Blarglike trace, report counts for objective events with valid clocks, attributed events, and learning-eligible events; do not claim gameplay improvement without a benchmark.

**Remaining uncertainties**

The supplied exact-observation screenshots are unavailable in the evidence index; the two listed screenshots do not match the six reward observations. The precise upstream origin of the uncertain capture timestamps remains unverified. No semantic decision assessment or causal outcome is supported by this evidence.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 27 | 9 | 8 | 10 | 0 | 2 / 74 | 21 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=19; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=6; not_sampled_within_assessment_budget=51.
