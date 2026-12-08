# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

high (3), medium (3)

**Counts by target version**

Unresolved (5), V10.2.24 (1)

## Current-version corrections

### V81-05 — Lifecycle remains uncertain during active gameplay

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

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

Lifecycle spent 72.0 seconds (24.05%) uncertain and 201.8 seconds active. However, the supplied identity evidence conflicts: S-02 reports 12 confirmed identity observations while G2 reports identity confidence 0.0 and provenance `insufficient_input_motion_evidence`. Spatial snapshot event `f11495250f6d4da592acb88cd8977af9` is reported, but annotated visual fixtures are required to establish identity accuracy.

**Source functions**

Trace source functions: `SpatialTracker` identity correlation/confidence and provenance calculation in `harnesses/cpu/spatial.py` (around lines 820–915); spatial snapshot emission and semantic player validation in `harnesses/hybrid.py` (around lines 8320–8430). The active-state confirmation gate function was not identified in the inspected source excerpts. Roadmap milestone V8.8.9 is listed in `docs/roadmap.md` as corrective lifecycle confirmation work.

**Root cause**

A lifecycle false negative is confirmed at observation 5300: visible active-game HUD and dungeon state coexist with an uncertain lifecycle decision. Player identity remains unconfirmed; the detector’s semantic player label is not corroborated by the spatial identity tracker, so the reacquisition event alone cannot establish the player’s identity. Evidence does not establish whether this mismatch explains every uncertain interval.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The trace and exact screenshot demonstrate an active-state confirmation failure within the lifecycle scope of V8.8.9. Identity uncertainty is a separate unresolved part of the original question and must not be treated as confirmed identity.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V10.2.24"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Correct lifecycle confirmation so fresh, readable active-game HUD evidence can confirm active state even when the spatial player identity is unresolved. Keep player identity separately unconfirmed until visual-template validation or cross-frame input-motion correlation supports it; do not promote the orange-token reacquisition label alone to confirmed identity.

**Regression test**

Add a trace-backed regression using the retained frame-5300 screenshot and corresponding decision/spatial events: verify active lifecycle confirmation from fresh active HUD evidence while `player_track_id` remains null and identity confidence remains 0.0. Add a companion case showing that a semantic `player` reacquisition without validating identity evidence does not confirm player identity.

**Measurable acceptance criteria**

On the regression fixture, lifecycle state is `active` for observation `gga-1:blarglike:5300`; player identity remains unconfirmed. Across a retained uncertain-interval fixture set, report counts of uncertain decisions with visible active-HUD evidence and verify none are left uncertain when that evidence is fresh and valid. Benchmark gameplay acceptance remains unvalidated until a benchmark is run.

**Remaining uncertainties**

Previously established: The screenshot at observation 5300 is direct evidence for that observation only; the supplied evidence does not pair exact screenshots with every uncertain interval. Thus the conclusion does not establish the frequency or full cause of uncertain lifecycle decisions. No gameplay or files were modified. Memory was consulted for prior GCA lifecycle context; this response does not rely on unverified memory-derived claims.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Validated objective and actionable guidance initialize late

**Consolidated issue IDs**

V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:visual_quality_not_assessed

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The strategic initialization event `bb517e28e7a644ec80cc96ae0bb25d6e` records a validated objective after 20.239 seconds and actionable guidance after 20.245 seconds; the first observation was `gga-1:blarglike:8`. E-05 marks initialization late against 15-second objective and 20-second guidance targets. The objective was eventually committed, so this is an effectiveness opportunity rather than an unimplemented capability.

**Source functions**

Exact repository source function/line references were not supplied; trace event `bb517e28e7a644ec80cc96ae0bb25d6e`.

**Root cause**

The first strategic inference took 20.101 seconds. The supplied evidence identifies inference as the dominant initialization delay but does not establish a source-level defect.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

not_required

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Required investigations

### V889-03 — Objective progress is not attributed to actions or learning

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:objective_reward_unattributed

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

The enabled objective reward pipeline recorded 3,205 objective rewards, zero attributed rewards, and zero objective learning updates. One stop reason was `reward_has_no_action_execution_or_trial_link`. Finding `blarglike:objective_reward_unattributed` identifies the shared root-cause key `objective-progress:action_trial_or_execution_attribution`; evidence event IDs include `df115bc7eeb04b95b6755716076aa515`, `5385f85370a843e39339eceb11d031a4`, and `5987a83f13a1460c965626ce287711f4`.

**Source functions**

`harnesses/rewards.py`: `ObjectiveRewardEngine.record_executions` (around line 892) records executions and their trial/candidate metadata; reward extraction around lines 1204–1301 selects eligible executions and constructs attributed execution/trial IDs. `harnesses/hybrid.py`: objective reward trace emission around line 4158 includes observation and reward IDs and includes execution ID only when attribution exists. `tools/abti/analysis.py`: around line 1413 derives the stop reason from aggregate attribution counts; this classifier is not itself the reward producer.

**Root cause**

The supplied trace evidence does not establish which producer or correlation path drops references from the reported objective reward records. The inspected source shows a plausible path: `ObjectiveRewardEngine.record_executions` builds physical execution history from action outcomes; reward extraction associates a change with eligible executions and derives trial IDs from those rows; `Hybrid` emits reward events with observation, reward, indicator, and optionally execution correlations. The trace samples show indicator discovery produced no definitions initially, but do not prove that this explains the 3,205 reported rewards or locate a dropped reference. Root cause remains unresolved.

**Roadmap milestone**

V8.2

**Recommended target version**

V10.2.24

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The issue’s aggregate evidence establishes an attribution failure, but the supplied event samples do not include an affected objective reward record or its execution candidates. Source inspection identifies the correlation path but does not prove where these records lose references. Keep the specific root cause unresolved; no correction or roadmap assignment is validated.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Retrieve a small set of the 3,205 underlying `reward.objective_event` or `learning.objective_reward` records and their immediately relevant `input.dispatch`/execution events. Compare their observation, scene, execution, candidate, and trial IDs through `record_executions` and reward extraction. If an eligible execution is present but links are lost, preserve its IDs through event construction and emission; if no eligible execution exists, retain the reward as unattributed and report the specific missing-link reason. Do not synthesize attribution from temporal proximity alone.

**Regression test**

Add a focused regression test for the confirmed failure point after the source records are retrieved: feed an objective measurement change and a matching action outcome with known execution, candidate, and trial IDs through the reward engine; assert those IDs survive into the emitted reward event. Include a no-matching-execution case and assert it remains unattributed. The current compact evidence is insufficient to determine which producer-specific test fixture should be authoritative.

**Measurable acceptance criteria**

For a retained trace replay containing at least one confirmed matching action and reward, the emitted reward preserves the matching execution ID and trial ID through extraction and trace serialization, and the attribution counters agree with those records. A no-match replay remains explicitly unattributed. Do not count a temporal association as causal attribution.

**Remaining uncertainties**

Previously established: The compact index provides discovery and request events but no sample of the reported objective reward records or corresponding action execution events. The root cause key and stop reason are aggregate analysis results, not proof of a particular producer defect. No screenshots were retrieved because the investigation concerns trace correlation and the provided screenshots are not needed to establish it.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V8.8.8 — Tactical recommendation influence and outcomes are unestablished

**Consolidated issue IDs**

V8.8.8

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, blarglike:objective_reward_unattributed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8, F9

**Functional groups**

G3, G4, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

T-05 reports 1,427 recommendations but zero selected, changed CPU decisions, dispatched tactical actions, or attributed outcomes. The supplied decision windows are inconclusive; some lack a confirmed-execution screenshot pair, and the others do not provide enough same-decision tactical linkage to judge recommendation appropriateness. This does not establish that tactical decisions were wrong.

**Source functions**

Exact repository source function/line references were not supplied; T-05 and component decision windows in the evidence package.

**Root cause**

Unresolved. Tactical recommendations did not produce trace-linked outcomes in this run, leaving effectiveness and decision quality unassessed.

**Roadmap milestone**

V8.8.8

**Recommended target version**

Unresolved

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

### V887-03 — Strategic guidance has no observed association with objective progress

**Consolidated issue IDs**

V887-03

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

E-06 observed 351 applicable guidance events and zero followed by attributed objective progress within 20 seconds. Example guidance events include `a0c54317cc004efcbf7be62836f095e6` and `961a265737a84b1cbba801a2bfb2ea49`. The check explicitly interprets these as temporal associations, not causal evidence; objective reward attribution was also zero.

**Source functions**

Artifact trace: episodes/20261208_1323_r01_01_blarglike_blarglike/trace.jsonl, cited event IDs above. Source functions: tools/abti/analysis.py::_objective_reward_pipeline summarizes discovery, measurement, objective reward, and attribution counts; harnesses/hybrid.py objective reward processing emits learning.objective_reward or reward.objective_event with observation and execution correlations; harnesses/hybrid.py guidance influence recording emits strategy.guidance_influence. The compact evidence points to stop_stage=action_trial_or_execution_attribution.

**Root cause**

The investigation is blocked at reward attribution: objective events are recorded but none link to a physical action execution or trial. This is consistent with the observed G5 finding, but the inspected evidence does not establish whether the missing links originate in measurement extraction, action/trial linkage, or trace attribution. The strategic guidance itself was associated with no attributable progress; that does not establish that the guidance was ineffective.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The investigation question is conditional on functioning objective reward attribution, but this artifact records zero attributed rewards and identifies action/trial/execution attribution as the pipeline stop stage. The evidence supports retaining the investigation without concluding whether applicable guidance leads to progress.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Restore and verify the objective-progress-to-action attribution chain before evaluating strategic guidance: for each confirmed indicator change, retain its source observation and link it to the candidate, trial, and physical dispatch/execution when supported; leave unsupported links explicitly uncertain. Then rerun the same guidance association analysis using the existing 20-second horizon, separating applicable guidance that changed a decision from guidance that only modified candidate scores.

**Regression test**

Add a focused regression test for the reward attribution pipeline using a confirmed indicator change with linked candidate, trial, and physical dispatch/execution, asserting that the reward event preserves those references and is counted as attributed. Include an otherwise identical unlinked case asserting it remains unattributed and does not create a learning update. Add a guidance association fixture asserting that only attributable objective progress within 20 seconds is counted, with temporal association explicitly not treated as causality.

**Measurable acceptance criteria**

On a retained trace containing a confirmed objective change and supported execution links, ABTI reports at least one attributed reward with its observation, candidate/trial, and execution references intact; the unlinked control remains unattributed; and the guidance association result is computed from attributable progress within 20 seconds. Until such evidence exists, report this issue as unresolved and do not infer guidance effectiveness or ineffectiveness.

**Remaining uncertainties**

No semantic decision assessment is supported: the supplied guidance observations have no exact pre/post action screenshot pair, and the issue evidence does not provide an attributable outcome. The artifact’s referenced screenshots are frame-000000316.jpg and frame-000000320.jpg, but they do not establish action-caused progress. A proposal does not update the persistent register.

### V889-04 — Two decision or action timeouts occurred

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-05 reports two errors/timeouts, with events `9fb1fdb3dc6146efb82d4acfbf84d9c2` at 249.2 seconds and `079f00819cf348feb11d7946ccd27d25` at 283.4 seconds. Run totals record two decision timeouts and zero execution errors.

**Source functions**

Exact repository source function/line references were not supplied; trace events `9fb1fdb3dc6146efb82d4acfbf84d9c2`, `079f00819cf348feb11d7946ccd27d25`.

**Root cause**

Unresolved. The provided evidence identifies timeout events but does not include their detailed phase attribution.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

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
