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

Previously established: Trace source functions: `SpatialTracker` identity correlation/confidence and provenance calculation in `harnesses/cpu/spatial.py` (around lines 820–915); spatial snapshot emission and semantic player validation in `harnesses/hybrid.py` (around lines 8320–8430). The active-state confirmation gate function was not identified in the inspected source excerpts. Roadmap milestone V8.8.9 is listed in `docs/roadmap.md` as corrective lifecycle confirmation work.

Latest investigation: `VisualLifecycleManager.observe` in `harnesses/lifecycle.py` (around lines 1375 onward) consumes observation, feature, and visual-match evidence; lifecycle arbitration is in the same class around lines 1535–1620. Spatial identity correlation and confidence/provenance are in `harnesses/cpu/spatial.py` (around lines 820–915); spatial snapshot emission and semantic player validation are in `harnesses/hybrid.py` (around lines 8320–8430). Roadmap association: V8.8.9, `docs/roadmap.md`.

**Root cause**

Previously established: A lifecycle false negative is confirmed at observation 5300: visible active-game HUD and dungeon state coexist with an uncertain lifecycle decision. Player identity remains unconfirmed; the detector’s semantic player label is not corroborated by the spatial identity tracker, so the reacquisition event alone cannot establish the player’s identity. Evidence does not establish whether this mismatch explains every uncertain interval.

Latest investigation: A lifecycle false negative is demonstrated for observation 5300: a visibly active game was classified uncertain. The evidence does not prove whether fresh HUD evidence was absent from the lifecycle classifier’s inputs or was considered and rejected. Player identity remains unresolved: the visual semantic label conflicts with the spatial tracker’s explicit lack of identity confirmation. The retained evidence does not establish the cause or frequency across all uncertain intervals.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The exact screenshot and decision trace establish an active-state confirmation failure at observation 5300 within V8.8.9 lifecycle-confirmation scope. Identity accuracy and the cause of other uncertain intervals remain unresolved and are not treated as confirmed defects.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V10.2.24"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Previously established: Correct lifecycle confirmation so fresh, readable active-game HUD evidence can confirm active state even when the spatial player identity is unresolved. Keep player identity separately unconfirmed until visual-template validation or cross-frame input-motion correlation supports it; do not promote the orange-token reacquisition label alone to confirmed identity.

Latest investigation: Ensure fresh, readable active-game HUD evidence available to the lifecycle classifier can confirm `active`, even when player identity is unresolved. Keep identity confirmation separate from lifecycle state, and require validated visual-template or cross-frame input-motion evidence before promoting a semantic `player` label to confirmed identity. First trace the evidence passed to `VisualLifecycleManager.observe` for observation 5300 to determine whether the HUD cue was omitted or rejected.

**Regression test**

Previously established: Add a trace-backed regression using the retained frame-5300 screenshot and corresponding decision/spatial events: verify active lifecycle confirmation from fresh active HUD evidence while `player_track_id` remains null and identity confidence remains 0.0. Add a companion case showing that a semantic `player` reacquisition without validating identity evidence does not confirm player identity.

Latest investigation: Add a trace-backed regression using the retained observation-5300 screenshot and decision/spatial events. Verify active lifecycle state when fresh active-HUD evidence is supplied while `player_track_id` stays null and identity confidence stays 0.0. Add a companion case where semantic `player` reacquisition without validating identity evidence does not confirm identity. Include a diagnostic assertion that records whether active-HUD evidence reached lifecycle classification.

**Measurable acceptance criteria**

Previously established: On the regression fixture, lifecycle state is `active` for observation `gga-1:blarglike:5300`; player identity remains unconfirmed. Across a retained uncertain-interval fixture set, report counts of uncertain decisions with visible active-HUD evidence and verify none are left uncertain when that evidence is fresh and valid. Benchmark gameplay acceptance remains unvalidated until a benchmark is run.

Latest investigation: For the observation-5300 regression, lifecycle state is `active` and player identity remains unconfirmed. On a curated retained uncertain-interval fixture set with exact screenshots, count intervals with fresh, readable active-HUD evidence and verify none remain uncertain when that evidence is supplied. Report intervals lacking paired screenshots separately. Gameplay-score acceptance remains unvalidated until a benchmark runs.

**Remaining uncertainties**

Previously established: Previously established: The screenshot at observation 5300 is direct evidence for that observation only; the supplied evidence does not pair exact screenshots with every uncertain interval. Thus the conclusion does not establish the frequency or full cause of uncertain lifecycle decisions. No gameplay or files were modified. Memory was consulted for prior GCA lifecycle context; this response does not rely on unverified memory-derived claims.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

Latest investigation: Previously established: Only observation 5300 has been paired here with its exact screenshot and lifecycle decision. This does not establish the state of every uncertain interval or whether HUD evidence reached lifecycle classification. The orange-token semantic label alone does not establish player identity. No files were modified and no gameplay was run.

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

Previously established: `harnesses/rewards.py`: `ObjectiveRewardEngine.record_executions` (around line 892) records executions and their trial/candidate metadata; reward extraction around lines 1204–1301 selects eligible executions and constructs attributed execution/trial IDs. `harnesses/hybrid.py`: objective reward trace emission around line 4158 includes observation and reward IDs and includes execution ID only when attribution exists. `tools/abti/analysis.py`: around line 1413 derives the stop reason from aggregate attribution counts; this classifier is not itself the reward producer.

Latest investigation: `harnesses/rewards.py`: `ObjectiveRewardEngine.observe`, invalid measurement handling around lines 1078–1105; execution correlation construction in `record_executions` around lines 892–948; confirmed-change matching and attribution around lines 1180–1301. `harnesses/hybrid.py`: `Hybrid` records executions around lines 3921–3926 and emits reward events around lines 4043–4057 and 4157–4166. `tools/abti/analysis.py`: `_objective_reward_pipeline` counts event records around lines 1343–1351 and selects the attribution stop stage around lines 1411–1416. Trace: `episodes/20261208_1323_r01_01_blarglike_blarglike/trace.jsonl`, cited events above; observations `gga-1:blarglike:548`, `gga-1:blarglike:5988`, and dispatch source observation `gga-1:blarglike:548`. Screenshot paths in the evidence index: `episodes/20261208_1323_r01_01_blarglike_blarglike/screenshots/frame-000000548.jpg`, `frame-000005984.jpg`, and `frame-000005988.jpg`; not needed to establish trace correlation.

**Root cause**

Previously established: The supplied trace evidence does not establish which producer or correlation path drops references from the reported objective reward records. The inspected source shows a plausible path: `ObjectiveRewardEngine.record_executions` builds physical execution history from action outcomes; reward extraction associates a change with eligible executions and derives trial IDs from those rows; `Hybrid` emits reward events with observation, reward, indicator, and optionally execution correlations. The trace samples show indicator discovery produced no definitions initially, but do not prove that this explains the 3,205 reported rewards or locate a dropped reference. Root cause remains unresolved.

Latest investigation: The cited cases are produced as unattributed uncertain reward events when measurement extraction is invalid, not as confirmed objective progress whose references were lost. `ObjectiveRewardEngine.observe` creates this event in the invalid-measurement branch without execution links; the trace emission preserves those empty fields. Separately, `tools/abti/analysis.py` counts every `reward.objective_event` or `learning.objective_reward` record as an objective reward, regardless of classification or reward value, then derives the attribution stop reason from that count. Thus the aggregate finding does not establish the reported producer/correlation failure. The available evidence does not prove that all 3,205 events are invalid-measurement events.

**Roadmap milestone**

V8.2

**Recommended target version**

V10.2.24

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The supplied aggregate finding conflates event records with confirmed objective progress. The cited producer examples intentionally emit uncertain zero-reward events without links, and the ABTI counter counts those records. Evidence does not identify a dropped reference on a confirmed change or establish that all 3,205 records share the sampled pattern; retain investigation status pending a filtered replay or corrected aggregation.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Previously established: Retrieve a small set of the 3,205 underlying `reward.objective_event` or `learning.objective_reward` records and their immediately relevant `input.dispatch`/execution events. Compare their observation, scene, execution, candidate, and trial IDs through `record_executions` and reward extraction. If an eligible execution is present but links are lost, preserve its IDs through event construction and emission; if no eligible execution exists, retain the reward as unattributed and report the specific missing-link reason. Do not synthesize attribution from temporal proximity alone.

Latest investigation: Correct the ABTI aggregation so `objective_rewards` counts confirmed, meaningful progress events rather than every event of type `reward.objective_event`; report uncertain zero-reward events separately. Keep the engine’s invalid-measurement events unattributed. Re-evaluate the finding against confirmed measurement-change events and their matching execution history; only investigate a producer link loss if such a confirmed change has eligible execution candidates but emitted IDs are empty. Do not infer links by time proximity alone.

**Regression test**

Previously established: Add a focused regression test for the confirmed failure point after the source records are retrieved: feed an objective measurement change and a matching action outcome with known execution, candidate, and trial IDs through the reward engine; assert those IDs survive into the emitted reward event. Include a no-matching-execution case and assert it remains unattributed. The current compact evidence is insufficient to determine which producer-specific test fixture should be authoritative.

Latest investigation: Add a focused trace-analysis regression fixture with (1) an uncertain, zero-reward event from an invalid measurement and no links, which must not count as objective progress or trigger the action-attribution stop reason, and (2) a confirmed beneficial/detrimental measurement-change event with a matching execution/trial, which must count as progress and attribution. Include a confirmed change with no eligible execution and assert that it remains explicitly unattributed. This is a proposed test; no files or tests were run or changed.

**Measurable acceptance criteria**

Previously established: For a retained trace replay containing at least one confirmed matching action and reward, the emitted reward preserves the matching execution ID and trial ID through extraction and trace serialization, and the attribution counters agree with those records. A no-match replay remains explicitly unattributed. Do not count a temporal association as causal attribution.

Latest investigation: On the retained V10.2.24 artifact, ABTI reports confirmed progress, uncertain zero-reward events, and attribution counts separately; invalid-measurement events do not produce an objective-progress attribution failure. A replay containing a confirmed measurement change and eligible execution preserves the matching execution and trial IDs into the emitted event; a replay without eligible execution remains unattributed. Preserve temporal-only evidence as non-causal. No benchmark or gameplay run is part of this read-only investigation.

**Remaining uncertainties**

Previously established: Previously established: The compact index provides discovery and request events but no sample of the reported objective reward records or corresponding action execution events. The root cause key and stop reason are aggregate analysis results, not proof of a particular producer defect. No screenshots were retrieved because the investigation concerns trace correlation and the provided screenshots are not needed to establish it.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

Latest investigation: Previously established: Only the referenced sample events and compact deterministic summary were inspected; the complete trace was not loaded. The summary’s zero measurement changes supports that no confirmed progress change was recorded in this run, but the event-level composition of all 3,205 reward records was not exhaustively established. Screenshots were not opened because the question concerns trace correlation and the cited records provide the relevant measurement validity and correlation fields. No semantic decision assessment is supported.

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

Previously established: Artifact trace: episodes/20261208_1323_r01_01_blarglike_blarglike/trace.jsonl, cited event IDs above. Source functions: tools/abti/analysis.py::_objective_reward_pipeline summarizes discovery, measurement, objective reward, and attribution counts; harnesses/hybrid.py objective reward processing emits learning.objective_reward or reward.objective_event with observation and execution correlations; harnesses/hybrid.py guidance influence recording emits strategy.guidance_influence. The compact evidence points to stop_stage=action_trial_or_execution_attribution.

Latest investigation: Trace: `episodes/20261208_1323_r01_01_blarglike_blarglike/trace.jsonl`, events `df115bc7eeb04b95b6755716076aa515`, `5385f85370a843e39339eceb11d031a4`, `5987a83f13a1460c965626ce287711f4`, `a0c54317cc004efcbf7be62836f095e6`, and `961a265737a84b1cbba801a2bfb2ea49`. Source functions: `tools/abti/analysis.py::_objective_reward_pipeline` counts objective and attributed rewards and chooses the stop stage; `harnesses/hybrid.py` objective reward processing emits `learning.objective_reward` or `reward.objective_event`; `harnesses/hybrid.py` guidance influence recording emits `strategy.guidance_influence`.

**Root cause**

Previously established: The investigation is blocked at reward attribution: objective events are recorded but none link to a physical action execution or trial. This is consistent with the observed G5 finding, but the inspected evidence does not establish whether the missing links originate in measurement extraction, action/trial linkage, or trace attribution. The strategic guidance itself was associated with no attributable progress; that does not establish that the guidance was ineffective.

Latest investigation: Confirmed: this artifact does not demonstrate functioning objective reward attribution, so the conditional question cannot be answered. The trace shows objective events without attributed execution or trial links. Whether that gap comes from measurement extraction, action/trial linkage, or trace attribution remains unresolved.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The investigation asks whether applicable guidance leads to progress after objective reward attribution is functioning. This artifact records zero attributed rewards and stops at action/trial/execution attribution, so it cannot resolve the guidance association question or justify reclassification.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Previously established: Restore and verify the objective-progress-to-action attribution chain before evaluating strategic guidance: for each confirmed indicator change, retain its source observation and link it to the candidate, trial, and physical dispatch/execution when supported; leave unsupported links explicitly uncertain. Then rerun the same guidance association analysis using the existing 20-second horizon, separating applicable guidance that changed a decision from guidance that only modified candidate scores.

Latest investigation: Restore and verify the objective-progress attribution chain before evaluating guidance: preserve each confirmed indicator change's source observation and link it to a candidate, trial, and physical dispatch or execution only when the trace supports those links. Keep unsupported links explicitly uncertain. Then rerun the existing 20-second guidance association analysis, separating guidance that changed action selection from guidance that only changed candidate scores.

**Regression test**

Previously established: Add a focused regression test for the reward attribution pipeline using a confirmed indicator change with linked candidate, trial, and physical dispatch/execution, asserting that the reward event preserves those references and is counted as attributed. Include an otherwise identical unlinked case asserting it remains unattributed and does not create a learning update. Add a guidance association fixture asserting that only attributable objective progress within 20 seconds is counted, with temporal association explicitly not treated as causality.

Latest investigation: Add focused regression coverage for a confirmed indicator change with linked candidate, trial, and dispatch or execution, asserting its reward event retains those references and is counted as attributed. Add an otherwise equivalent unlinked case asserting it remains unattributed and creates no learning update. Add a guidance association fixture asserting only attributable progress within 20 seconds is counted, as temporal association rather than causality.

**Measurable acceptance criteria**

Previously established: On a retained trace containing a confirmed objective change and supported execution links, ABTI reports at least one attributed reward with its observation, candidate/trial, and execution references intact; the unlinked control remains unattributed; and the guidance association result is computed from attributable progress within 20 seconds. Until such evidence exists, report this issue as unresolved and do not infer guidance effectiveness or ineffectiveness.

Latest investigation: On a retained trace with a confirmed objective change and supported execution links, ABTI reports at least one attributed reward with observation, candidate or trial, and execution references intact. The unlinked control remains unattributed. Guidance association is computed from attributable progress within 20 seconds and makes no causal claim. Until this evidence exists, keep the guidance question unresolved.

**Remaining uncertainties**

Previously established: No semantic decision assessment is supported: the supplied guidance observations have no exact pre/post action screenshot pair, and the issue evidence does not provide an attributable outcome. The artifact’s referenced screenshots are frame-000000316.jpg and frame-000000320.jpg, but they do not establish action-caused progress. A proposal does not update the persistent register.

Latest investigation: The cited screenshots `episodes/20261208_1323_r01_01_blarglike_blarglike/screenshots/frame-000000316.jpg` and `frame-000000320.jpg` are guidance observations, not exact pre/post action pairs supporting a semantic outcome assessment. No decision assessments are made. Missing attribution's underlying mechanism remains undetermined.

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
