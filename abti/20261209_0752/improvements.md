# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (2)

**Counts by severity**

high (1), medium (3)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V10-PLAYER-GROUNDING — Spatial model did not establish player identity or position

**Consolidated issue IDs**

V10-PLAYER-GROUNDING

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The run reports 296 spatial updates but identity confidence 0 and position null. S-02 has only two motion-based identity observations; neither establishes a current position. Relevant trace events: 686eaed469ec428382f6c16dd7b5b417, 9eeaa975d55149bc90b8e6391e2768e1, 165104cfddff4ed3898292d23bd43e3d, 6ad059f0886b4acbbbc6a882541f72d4. The supplied screenshots show the player and other entities, but the evidence does not establish why tracking failed.

**Source functions**

harnesses/cpu/spatial.py:update_frame (semantic evidence ingestion and identity candidate scoring, around lines 810–824 and 883–907; confirmation and candidate diagnostics around lines 1010–1110); harnesses/hybrid.py:_spatial_semantic_player_claims (around lines 9799–9835) accepts only fresh detections matching validated player templates. The harness emits the resulting spatial state in harnesses/hybrid.py around lines 8855–8874.

**Root cause**

The confirmed blocking stage is spatial identity validation: it receives tracked entities but cannot promote an unknown candidate without fresh semantic evidence or sufficient input-correlated motion. At these observations, semantic claims are absent and candidate motion evidence is stationary or lacks causal dispatches, so no fresh player identity or position is published. Why visual discovery/tracking did not supply a validated player-template claim remains unresolved; the evidence does not establish whether discovery omitted the player definition or its detector failed to match it.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F3"], "justification": "The V10 spatial model demonstrably cannot establish player identity or position in this visible, stationary-player case. The failed publication gate is confirmed, but the evidence does not isolate a specific defect in discovery or tracking; retain the upstream cause as unresolved.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Ensure a fresh, screenshot-grounded player-template detection is produced for the visible controlled sprite and passed as a semantic claim to the spatial model. Preserve the conservative identity gate; diagnose and correct the discovery or template-matching stage so stationary or temporarily blocked players can still be grounded from fresh visual evidence.

**Regression test**

Add a deterministic regression using the cited Blarglike screenshot frames and a player template grounded in the visible sprite. Verify the current-frame detection generates a fresh semantic claim, `update_frame` confirms that track, and the emitted spatial state includes its current position and source observation. Also assert that resource tracks are not promoted as the player. This investigation did not run tests.

**Measurable acceptance criteria**

On the deterministic fixture, the visible player is identified with confidence >= 0.6 and a non-null position sourced from the current observation, with position freshness <= 0.6 seconds. Resource tracks remain unconfirmed. In a bounded follow-up episode, spatial output must show fresh player identity and position on repeated visible frames; gameplay-score impact remains unvalidated until benchmarked.

**Remaining uncertainties**

Previously established: The screenshots establish visual visibility, and the trace establishes failure to validate identity. They do not show the player-template definitions or detector results for the player, so they cannot distinguish omitted discovery from failed template matching. No causal gameplay or score impact is inferred. The supplied decision windows lack exact pre/post screenshot pairs for this issue, so no semantic decision assessment is made.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V887-01 — Objective reward temporal consistency failed for one event

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

V82-03 reports one invalid event among 147 objective reward events: 3019ea436e934dd3b7ec1269106f0183 at observation time 50.0s. Attribution and learning were otherwise observed (38 attributed rewards; 37 learning updates), so the prior broad failure description is not supported for this run. The evidence does not include the invalid event payload or the violated field.

**Source functions**

`tools/abti/checks.py`, V82-03 validation around lines 351–360 (the temporal rule); `harnesses/rewards.py`, `ObjectiveRewardEngine` (reward measurement and attribution implementation; exact event-construction function not identified from this limited source inspection). Trace line 5785 is authoritative for event fields.

**Root cause**

The specific defect is missing temporal predecessor provenance for a classified reward change. The event records a transition and links it to an attributed CPU execution, but omits the observation that established the prior `false` value. The supplied trace does not establish why the predecessor was absent or whether the reward engine lacked a prior confirmed measurement versus failed to propagate it.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F8", "F9"], "justification": "V82-03 deterministically identifies this event as invalid because its non-uncertain change has no previous observation ID. Trace evidence also confirms that it was attributed but not eligible for or applied to learning. The correction is a provenance/eligibility guard within the objective reward capability; no roadmap scope change is implied.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "V10.2.53"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

At reward-event construction, require a distinct prior observation ID for every non-uncertain change. Populate it from the prior confirmed measurement for the same indicator and lifecycle/scene. If no valid predecessor exists, preserve the measurement as uncertain or suppress the classified change and learning eligibility; emit bounded trace evidence for the rejection reason. Do not infer a predecessor from the action’s pre-action observation unless it actually supplied the previous indicator value.

**Regression test**

Add a focused `ObjectiveRewardEngine` regression test for a terminal `false → true` measurement with no confirmed predecessor: assert it cannot emit a classified reward with a null predecessor or become learning-eligible. Add the paired case with a confirmed prior measurement: assert distinct, ordered observation IDs are emitted and attribution/learning follows the existing eligibility rules.

**Measurable acceptance criteria**

Synthetic tests cover absent, valid, identical, and cross-lifecycle predecessor IDs. No non-uncertain objective reward event may have a missing or identical source/predecessor ID; invalid provenance must not be learning-eligible. In a retained trace, verify that the emitted event includes the predecessor ID or is explicitly uncertain/suppressed, while attribution and learning flags agree with the actual pipeline outcome.

**Remaining uncertainties**

The supplied evidence does not reveal the engine’s exact event-construction function or why no predecessor was attached. Only screenshots at observations 8 and 164 were indexed; no exact pre/post screenshot pair for observation 996 was supplied, so no visual semantic-decision assessment is warranted. The event’s attribution fields demonstrate a link in the attribution record, not that the CPU action caused mission success.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10.2.53-SCORE-REGRESSION — Blarglike score fell below the matched V10.2.50 result

**Consolidated issue IDs**

V10.2.53-SCORE-REGRESSION

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

This run scored raw 1 and normalized 0.0, versus V10.2.50's normalized 0.0011098779 under the same 60-second duration. It also scored below historical V10.2 (0.1120976693), which is not a compatible comparison. The current episode reached mission success but ended at score 1; the available evidence does not attribute the regression to a particular decision or capability.

**Source functions**

Current trace: data/experiments/V10.2.53/20261209_0752/episodes/20261209_0752_r01_01_blarglike_blarglike/trace.jsonl; early decision event 9a66a868513a479281885d92015160d8 at observation gga-1:blarglike:8 and retained screenshots frame-000000008.jpg, frame-000000012.jpg, frame-000000032.jpg. Reference trace: data/experiments/V10.2.50/20261209_0743/episodes/20261209_0743_r01_01_blarglike_blarglike/trace.jsonl; matching early decisions and screenshots at the same observation IDs. No gameplay source function is established as causal. The roadmap associates policy optimization with V12, but evidence does not support assigning this issue to that milestone yet.

**Root cause**

Unresolved. No trace-linked difference has been shown to explain why the reference gained one additional point, and recurrence is untested. The objective-learning and strategic-guidance findings remain candidates for follow-up, not demonstrated causes.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The matched single-episode comparison confirms a score gap but does not establish its cause or recurrence. V12 is a candidate association only; no roadmap assignment or corrective patch is supported yet.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Do not make a policy or runtime change from this comparison alone. Run repeated matched V10.2.53 and V10.2.50 Blarglike episodes under the same seeds and conditions, then trace the first point where actions, attributed rewards, or objective progress diverge. If the objective-learning signal recurs, investigate the reward-to-learning-update-to-later-selection chain before proposing a targeted correction.

**Regression test**

Regression test proposal: add a deterministic trace fixture that exercises a uniquely attributed objective reward and verifies whether it produces an applied learning update and changes a later behavior selection. For gameplay recurrence, collect at least five matched episode pairs and compare trace-linked action/reward divergence alongside scores.

**Measurable acceptance criteria**

For the trace fixture, every eligible uniquely attributed reward must resolve to its action/trial/execution and produce the expected update; the later selection must reflect that update. To claim the score regression resolved, evaluate at least five matched episode pairs and report the paired normalized-score differences; the mean paired difference must be nonnegative and the trace review must show no recurring divergence associated with a lower score. Score change alone does not establish causality.

**Remaining uncertainties**

The compact evidence contains no matched later action/reward divergence or controlled repeats. No additional causal source function or screenshot pair around the reference score increase was established. The proposal does not update the persistent issue register.

### V8.8.9-T05 — Tactical recommendations did not change selected actions

**Consolidated issue IDs**

V8.8.9-T05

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

T-05 records 292 recommendations, 1 CPU agreement, 0 recommendations selected, 0 changed CPU decisions, 0 tactical dispatches, and 0 attributable outcomes. CPU decisions continued to be selected and dispatched, but this run does not show whether recommendations were unavailable, abstained, stale, or rejected by arbitration. The tactical behavior windows supplied do not link recommendations to confirmed physical execution.

**Source functions**

Trace: `data/experiments/V10.2.53/20261209_0752/episodes/20261209_0752_r01_01_blarglike_blarglike/trace.jsonl`, lines 280/282, 1871/1873, 4671/4677. Arbitration and candidate resolution: `harnesses/hybrid.py::_resolve_tactical_recommendation` (around line 6522) and tactical handoff near lines 4045–4103; selector hook: `harnesses/cpu/adaptive_explorer.py::set_tactical_recommendation` (around line 1695).

**Root cause**

Asynchronous tactical responses commonly completed after the decision for their source observation had already been made. The trace establishes this ordering for the cited examples, but does not establish why no later arbitration selected any response or whether any response remained fresh and applicable then. Overall cause remains partially unresolved.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7", "F8", "F9"], "justification": "The trace proves delayed completion relative to source decisions, but does not establish the complete reason all recommendations failed to influence arbitration. The issue remains an investigation; no corrective change or roadmap scope is authorized by this evidence.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Preserve and expose response source-observation ID, response completion time, expiry, and the arbitration observation ID. At arbitration, explicitly reject and trace a response if its source observation is no longer the current observation or if its candidate is no longer in the current candidate set; otherwise pass the still-fresh candidate into the selector. If recommendations are intended to affect a later observation, define and validate a bounded freshness policy against current scene/objective and candidate identity rather than applying stale source-frame state implicitly.

**Regression test**

Add deterministic tests with a delayed valid tactical response arriving after its source decision: assert that it is not reported as eligible for that already-completed decision, that the subsequent arbitration records an explicit stale/current-candidate rejection or accepts a still-fresh recommendation under the declared policy, and that accepted recommendations are reflected in selected candidate and dispatch traces. Include an immediate response control case and an expired or scene-mismatched case.

**Measurable acceptance criteria**

On a deterministic delayed-response fixture, every completed recommendation has exactly one traceable disposition at arbitration (selected, abstained, stale, candidate unavailable, or other named rejection); none is attributed to its already-completed source decision. In a fresh eligible control case, selection and dispatch IDs match the recommendation candidate. Aggregate counters reconcile with those dispositions without unexplained drops.

**Remaining uncertainties**

No exact pre/post screenshots are supplied for the cited recommendations; their semantic quality and visual appropriateness cannot be assessed. The supplied evidence does not prove a later arbitration checked these specific recommendation IDs, nor whether freshness, candidate mismatch, selector preference, or lifecycle arbitration caused non-selection. Decision quality and causal gameplay outcome remain unresolved; no score-based causal inference is made.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 86 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=85.
