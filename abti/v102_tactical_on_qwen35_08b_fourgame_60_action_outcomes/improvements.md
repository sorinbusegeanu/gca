# Improvements

**Counts by category**

CAPABILITY_GAP (3), DEFECT (1), INVESTIGATION (4), OPTIMIZATION (1)

**Counts by severity**

critical (2), high (4), medium (3)

**Counts by target version**

Unresolved (8), V10.2 (1)

## Current-version corrections

### V889-01 — Stagnation repeatedly ends CPU action trials and cancels execution

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

All four games; latest run provides repeated CPU trial evidence in Asteroid Capitalist, Cavebots, and Off Line

**Evidence**

The register records this issue as corrected in code but awaiting live confirmation. In this run, CPU action trials in the supplied windows report stagnation, and trials continue or restart despite repeated stagnant observations. The run records 81 completed executions and no excessive terminal cancellation, so the historical mass-cancellation behavior is not demonstrated here.

**Source**

Previously established: Trace: `episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/trace.jsonl`; key event `ce2276ce443e4d09a4a313d19de3bc6d`, observation `gga-1:blarglike:172`, and terminal gap decision `b1fa23b7dcde46149013443addf26cb9`, observation `gga-1:blarglike:476`. Screenshot inspected: `.../screenshots/frame-000000412.jpg`. Implementation inspected: `harnesses/hybrid.py`, decision arbitration and plan-clearing branches around lines 5000–5075.

Latest investigation: Supplied V10.2 component_decision_windows and matching trace excerpts under data/experiments/V10.2/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes/episodes. Relevant implementation: harnesses/cpu/adaptive_explorer.py, trial arbitration around lines 1017 and 1160–1265. Roadmap/issue references: docs/roadmap.md V8.8.9 and docs/abti-issues.md V889-01.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V10

**Target version**

V10.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Previously established: In the supplied trace, agent decisions repeatedly return `wait` from 8.6s through 23.8s despite `cpu_action` being ArrowUp and `execution_lifecycle_owner=null`, `cpu_suppressed_by_lifecycle=false`, and lifecycle `uncertain`. For example, event `ce2276ce443e4d09a4a313d19de3bc6d` at observation `gga-1:blarglike:172` records that state. At `gga-1:blarglike:476`, event `b1fa23b7dcde46149013443addf26cb9` still returns `wait`; `gga-1:blarglike:480` then receives a press-key decision at 24.0s. The screenshot I inspected, `data/experiments/V10.2/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes/episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/screenshots/frame-000000412.jpg`, shows active dungeon gameplay, HUD battery 17/50, and a wall-collision message. The game is not visibly at a title screen in that captured frame.

Latest investigation: In the supplied V10.2 windows, stagnation is detected while CPU trials are active, but the shown trial records complete at maximum_duration with no stagnation interruption: asteroid trial 1e183442cc4e48ee9a38ef79eda18976 completed with termination_reason=maximum_duration (event 004d3f04918f4779a789e8c066d154a0, observation gga-1:asteroid_capitalist:44); the following trial 41794c69e6f74c6ca7cd62e8e87e8b6f remains selected across observations gga-1:asteroid_capitalist:44 and :48 while stagnation is assessed (events 1227f9d556ee4ad5825a20a166412d01 and 4a91c6cec1d247ac943ad6530fc2e0c4), then completes at maximum_duration (event 65bb16f850e842cea47bfdcacfbabecf). In Cavebots, trial 97b61c6ec2214dad964633b23aaf06f6 ends at maximum_duration (event cd49a2435dc04f619e75f3804eda39e2); a new trial 70d882eebf144831b79efdc87baeba3c remains selected across observations :16 and :20 despite stagnation assessment event 4403f89560194cbd84f3beb1557a4c19. These excerpts show no stagnation-triggered premature trial termination or avoidable replacement. The evidence is limited to the supplied windows and does not establish behavior across the full run or all games.

**Cause assessment**

Previously established: The CPU selected an action, but the final plan was empty before dispatch. Lifecycle ownership and explicit lifecycle suppression are absent in the decision records, so lifecycle arbitration is not evidenced as the blocker. The inspected implementation has separate gates that can clear selected_plan: lifecycle ownership, an unknown-lifecycle idle baseline, and pending discrete-control objective initialization (`harnesses/hybrid.py`, around lines 5000–5075). The evidence examined does not establish which gate cleared the plan during this gap. No relevant tactical or strategic response in the supplied interval is shown to have caused the repeated waits.

Latest investigation: No current stagnation-cancellation defect is demonstrated in the examined trial intervals. The implementation explicitly defers stagnation interruption until a CPU trial has had at least 0.8 seconds of confirmed execution time; earlier comments explain this prevents each 200 ms stagnant frame from restarting the action. Persistent stagnation beyond that horizon can still trigger recovery and replacement by design.

**Confidence**

Previously established: High that arbitration/final-plan selection prevented CPU actions from reaching dispatch; low on the precise gate responsible.

Latest investigation: Moderate for the examined intervals; insufficient for a run-wide or all-games confirmation.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7", "F9"], "justification": "The sampled trace intervals are consistent with the V8.8.9 correction, and do not demonstrate the reported premature stagnation cancellation. Full-run confirmation is unavailable from the supplied windows; keep the issue open pending broader retained evidence.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The supplied component decision windows do not include this interval’s relevant screenshot references, and the `screenshots` list is empty. I inspected the retained frame at 20.6s, but did not inspect screenshots at both gap boundaries or every intervening selected frame. The supplied excerpts do not expose a definitive plan-clearing event for the repeated waits, so the exact arbitration/dispatch state remains unconfirmed.

Latest investigation: The action_screenshot_pair pre_action and post_action images are null for the supplied CPU windows. Therefore visual appropriateness is unclear and no CPU semantic decision assessments are returned. The inspected trace excerpts support trial continuity but do not cover all stagnation events or prove absence of premature interruption elsewhere in the episode or other games.

**Proposed change**

Previously established: Trace the exact plan-clearing/arbitration reason on each decision, including whether lifecycle baseline or pending objective initialization is active, and preserve CPU action ownership when no lifecycle or controller owns the slot. Add a recovery path that resumes CPU dispatch as soon as those gates no longer apply. The supplied evidence is insufficient to select one of these gates as the confirmed fix.

Latest investigation: No code correction is supported by these excerpts. Preserve the 0.8-second minimum confirmed-execution horizon. For future confirmation, retain explicit interruption reason, confirmed-dispatch timestamp, trial ID, and replacement candidate in the same trace interval so post-horizon stagnation recovery can be distinguished from premature termination.

**Regression test**

Previously established: No gameplay or tests were run, per instruction. A later validation should confirm from trace that every CPU-selected executable action either dispatches or records a specific suppressing owner/reason, and that an active-gameplay interval does not silently produce repeated empty plans.

Latest investigation: No tests or gameplay were run, as requested. Read-only inspection only.

**Acceptance criteria**

Previously established: On a controlled replay of the same interval, no gap between valid CPU action selection and physical dispatch may exceed 1.0s unless the trace identifies a valid lifecycle/controller owner and its bounded action. Each selected action must have a matching dispatch or explicit suppression reason; the suppression must clear and dispatch resume within one decision after its condition ends.

Latest investigation: For a retained controlled gameplay interval, every stagnation signal before 0.8 seconds of confirmed execution leaves the same trial active unless an independent interruption condition is recorded. Any later stagnation-driven end must record sustained_stagnation, the elapsed confirmed-execution duration, and the replacement trial/action. Across the interval, zero unexplained trial cancellations before 0.8 seconds.

**Classification History**

```json
[
  {
    "fingerprint": "caaceb34815b0c99fd0d9df6d33ff5b4c32f540460a65b0c513956c0245ccdb2",
    "evidence": "Supplied sampled trials report stagnation while their effect records show uncertain attribution, no objective progress, and either no entity changes or missing retained action screenshot pairs. The evidence does not establish that the controller violated its trial contract or that the physical actions were inappropriate.",
    "source": "Supplied CPU component decision windows and associated action_trial/action_effect records; prior issue register entry V889-01",
    "root_cause": "Unresolved whether trials reflect ineffective actions, weak visual-effect evidence, or a defect in stagnation assessment; the supplied samples do not demonstrate repeated cancellation of executions.",
    "category": "INVESTIGATION",
    "severity": "medium"
  }
]
```

**Investigation History**

```json
[
  {
    "fingerprint": "cc785129cda5a9487a5593fbed895cf052b36147d16b4bc2aa6b1deea6b76dc0",
    "recorded_at": "2026-12-08T06:30:44Z",
    "result": {
      "status": "incomplete",
      "confirmed_evidence": "In the supplied trace, agent decisions repeatedly return `wait` from 8.6s through 23.8s despite `cpu_action` being ArrowUp and `execution_lifecycle_owner=null`, `cpu_suppressed_by_lifecycle=false`, and lifecycle `uncertain`. For example, event `ce2276ce443e4d09a4a313d19de3bc6d` at observation `gga-1:blarglike:172` records that state. At `gga-1:blarglike:476`, event `b1fa23b7dcde46149013443addf26cb9` still returns `wait`; `gga-1:blarglike:480` then receives a press-key decision at 24.0s. The screenshot I inspected, `data/experiments/V10.2/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes/episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/screenshots/frame-000000412.jpg`, shows active dungeon gameplay, HUD battery 17/50, and a wall-collision message. The game is not visibly at a title screen in that captured frame.",
      "root_cause": "The CPU selected an action, but the final plan was empty before dispatch. Lifecycle ownership and explicit lifecycle suppression are absent in the decision records, so lifecycle arbitration is not evidenced as the blocker. The inspected implementation has separate gates that can clear selected_plan: lifecycle ownership, an unknown-lifecycle idle baseline, and pending discrete-control objective initialization (`harnesses/hybrid.py`, around lines 5000–5075). The evidence examined does not establish which gate cleared the plan during this gap. No relevant tactical or strategic response in the supplied interval is shown to have caused the repeated waits.",
      "confidence": "High that arbitration/final-plan selection prevented CPU actions from reaching dispatch; low on the precise gate responsible.",
      "source": "Trace: `episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/trace.jsonl`; key event `ce2276ce443e4d09a4a313d19de3bc6d`, observation `gga-1:blarglike:172`, and terminal gap decision `b1fa23b7dcde46149013443addf26cb9`, observation `gga-1:blarglike:476`. Screenshot inspected: `.../screenshots/frame-000000412.jpg`. Implementation inspected: `harnesses/hybrid.py`, decision arbitration and plan-clearing branches around lines 5000–5075.",
      "correction": "Trace the exact plan-clearing/arbitration reason on each decision, including whether lifecycle baseline or pending objective initialization is active, and preserve CPU action ownership when no lifecycle or controller owns the slot. Add a recovery path that resumes CPU dispatch as soon as those gates no longer apply. The supplied evidence is insufficient to select one of these gates as the confirmed fix.",
      "test": "No gameplay or tests were run, per instruction. A later validation should confirm from trace that every CPU-selected executable action either dispatches or records a specific suppressing owner/reason, and that an active-gameplay interval does not silently produce repeated empty plans.",
      "acceptance": "On a controlled replay of the same interval, no gap between valid CPU action selection and physical dispatch may exceed 1.0s unless the trace identifies a valid lifecycle/controller owner and its bounded action. Each selected action must have a matching dispatch or explicit suppression reason; the suppression must clear and dispatch resume within one decision after its condition ends.",
      "updated_classification": {
        "category": "DEFECT",
        "severity": "high",
        "functions": [
          "F7",
          "F9"
        ],
        "roadmap_milestone": "Unresolved",
        "target_version": "Unresolved",
        "blocks_progression": true,
        "justification": "The trace demonstrates a runtime action-delivery defect during the reported interval. The precise gate is unconfirmed, and no authoritative roadmap association was established from the inspected evidence; the candidate V12 association is therefore not adopted."
      },
      "uncertainties": "The supplied component decision windows do not include this interval’s relevant screenshot references, and the `screenshots` list is empty. I inspected the retained frame at 20.6s, but did not inspect screenshots at both gap boundaries or every intervening selected frame. The supplied excerpts do not expose a definitive plan-clearing event for the repeated waits, so the exact arbitration/dispatch state remains unconfirmed.",
      "decision_assessments": []
    }
  }
]
```

## Future roadmap capabilities

### V889-02 — Lifecycle remains uncertain despite ongoing interaction

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

All four games; especially Blarglike

**Evidence**

Lifecycle was uncertain for 97.98% of Blarglike gameplay, with zero active seconds. Asteroid Capitalist was uncertain for 28.96%; Cavebots for 4.71%. Off Line had active state for 75.76%. The package describes source-grounded visual activity elsewhere but this run does not establish lifecycle accuracy from inspected action screenshot pairs.

**Source**

Previously established: Read-only inspection: trace.jsonl lifecycle evidence events c31b7130e6b5454bb37d4bc0fc1beaf4 (observation gga-1:blarglike:8) and 915faa30813342b5a0b64e750f258d40 (observation gga-1:blarglike:32); screenshots episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/screenshots/frame-000000108.jpg and frame-000000208.jpg; harnesses/lifecycle.py lifecycle evidence arbitration and activity-confirmation gates. Context screenshots inspected; exact CPU pre_action/post_action images were absent in supplied windows.

Latest investigation: Read-only inspection of the Blarglike trace events `c31b7130e6b5454bb37d4bc0fc1beaf4` and `915faa30813342b5a0b64e750f258d40`, the three cited retained screenshots, the activity and numeric-HUD confirmation logic in `harnesses/lifecycle.py`, and V8.1 scope/acceptance in `docs/roadmap.md`. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Previously established: In the Blarglike episode, lifecycle evidence at event c31b7130e6b5454bb37d4bc0fc1beaf4 classified observation gga-1:blarglike:8 as title based on public start instructions, then dispatched ArrowUp. At observation gga-1:blarglike:32, lifecycle event 915faa30813342b5a0b64e750f258d40 reported uncertain with “no positive gameplay or lifecycle evidence.” The inspected contextual screenshots frame-000000108.jpg and frame-000000208.jpg show an active dungeon: battery/nutrient/floor HUD, player and dungeon objects, and a wall-collision message. They are not the exact pre/post action pair for the supplied windows. The objective-understanding response for observation gga-1:blarglike:164 also describes the HUD and dungeon, but lifecycle evidence for that observation was not supplied.

Latest investigation: In the Blarglike episode, `lifecycle.evidence` event `c31b7130e6b5454bb37d4bc0fc1beaf4` classifies observation `gga-1:blarglike:8` as `title` using the public start instruction, then dispatches ArrowUp. Event `915faa30813342b5a0b64e750f258d40` classifies `gga-1:blarglike:32` as `uncertain`, with no positive gameplay or lifecycle evidence. I inspected the retained screenshots: `episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/screenshots/frame-000000008.jpg` shows the “Press Any Key to Begin!” title prompt; `.../frame-000000108.jpg` and `.../frame-000000208.jpg` show active dungeon play, including a battery/nutrients/floor/score HUD, player and dungeon objects, and a wall-collision message. The supplied records do not provide exact pre/post action pairs for lifecycle decisions.

**Cause assessment**

Previously established: The episode had visually available gameplay evidence, but the supplied records do not establish why lifecycle confirmation failed. The implementation in harnesses/lifecycle.py accepts explicit OCR/visual lifecycle evidence or a repeated, source-valid post-input activity signal; its generic path compares activity to an input-free baseline. The trace evidence shows the fallback remained uncertain, but does not include enough of the relevant feature/baseline calculations or lifecycle evidence events to identify which gate rejected confirmation. The inspected screenshots establish the screen was gameplay, not that the lifecycle detector had usable active-state evidence at those exact decision times.

Latest investigation: The implementation has a confirmation-gate mismatch with static, turn-based gameplay. In `harnesses/lifecycle.py`, numeric HUD OCR can confirm active gameplay only when it is source-current, fresh, full-frame scanned, post-input, and accompanied either by a qualifying visual change or an active visual signature; repeated numeric progress is a separate route. Generic activity also requires two qualifying frames, and post-start confirmation compares frames against the input-free title reference. The inspected Blarglike screenshots contain clear HUD evidence, while the trace repeatedly leaves lifecycle uncertain. This supports the hypothesis that the static scene/HUD evidence did not meet a gate, but the trace does not record the runtime gate values for the relevant observations, so the exact rejected condition is unconfirmed.

**Confidence**

Previously established: Medium that lifecycle confirmation failed despite a gameplay screen being visible; low on the specific failing gate. Confirmation is unavailable from the supplied direct trace interval.

Latest investigation: Medium. The image evidence and code establish a plausible concrete mismatch; runtime gate diagnostics are missing, so the specific failed predicate cannot be confirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The issue concerns visual lifecycle classification and confirmation, within authoritative V8.1 scope and acceptance. Evidence supports investigating a possible static-scene HUD gate mismatch, but does not yet demonstrate the runtime rejection predicate or justify a corrective DEFECT classification. This proposal does not change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Previously established: The supplied component windows contain no exact CPU/tactical pre_action and post_action screenshot pair, and the top-level screenshots list is empty. Accordingly, no visual appropriateness judgment is made for those decisions. The trace excerpt does not expose whether OCR, signature matching, baseline availability, activity thresholding or input-interval attribution was the decisive failed gate. No decision_assessments are returned because the supplied windows do not support a semantic decision judgment for this lifecycle question.

Latest investigation: The supplied component windows have no exact CPU/tactical pre_action/post_action screenshot pair, and the top-level screenshots list is empty. No semantic decision assessments are returned: those windows do not support a visual judgment about lifecycle confirmation. The retained contextual screenshots establish gameplay was visually present at frames 108 and 208, but they do not establish the lifecycle detector’s per-observation OCR, baseline, timestamp, or signature gate values. No decision_assessments are returned.

**Proposed change**

Previously established: Instrument lifecycle confirmation with authoritative trace fields for the source feature frame, baseline identity/validity, activity threshold result, OCR/signature eligibility and each rejection reason. Then correct the gate shown by that evidence so a source-current active HUD/signature or distinct post-input playfield transition can confirm gameplay using official frame ordering, while retaining protection against menus and terminal overlays. Do not loosen the gate based on score or evaluator state.

Latest investigation: Add authoritative lifecycle evidence fields for each confirmation route: source frame/observation, episode and scene, timestamp/freshness eligibility, OCR scan completion and numeric-region validity, visual signature eligibility, activity features and baseline comparison, input interval, and the precise rejection reason. Then allow repeated source-current gameplay HUD evidence to confirm active state in a static scene when the numeric region is valid and consistent across distinct ordered observations after a dispatched start input. Preserve title/overlay/terminal precedence and episode/scene/freshness checks; do not use evaluator state.

**Regression test**

Previously established: No code change or gameplay run was performed. Proposed measurable acceptance: in a retained Blarglike trace, identify a source-grounded gameplay screenshot after the start input, transition to active within two eligible observations, record the confirming evidence and source observation IDs, and keep false active transitions at zero in title/overlay/failure fixtures.

Latest investigation: Use retained Blarglike traces or deterministic screenshot fixtures to verify: (1) title prompt remains title before start; (2) the observed gameplay HUD and static playfield confirm active within two eligible ordered observations after the start input; (3) each decision records its evidence source and gate outcomes; (4) title, overlay, loading, failure, and success fixtures produce zero false active transitions.

**Acceptance criteria**

Previously established: Investigation remains incomplete until the exact source observation feature/baseline and lifecycle gate outcome are available, and the suspected cause is confirmed. Progression acceptance should require trace-backed active confirmation in Blarglike while preserving title/overlay/terminal classification tests; report active-state confirmation latency and false-positive count.

Latest investigation: For Blarglike, confirm active from source-grounded visual evidence within two eligible observations following the start input, with source observation IDs and the passing gate recorded. Require zero false active transitions across title, overlay, loading, failure, and success fixtures. Keep the investigation open until a retained trace or deterministic replay confirms which gate rejected the observed HUD.

**Classification History**

```json
[
  {
    "fingerprint": "caaceb34815b0c99fd0d9df6d33ff5b4c32f540460a65b0c513956c0245ccdb2",
    "evidence": "Blarglike spent 97.98% of its episode in uncertain lifecycle state and recorded zero active gameplay seconds. The prior register records generic post-input visual-activity confirmation as implemented, but live validation remained pending.",
    "source": "E-01 and per-game lifecycle evidence; prior issue register entry V889-02",
    "root_cause": "The implemented lifecycle capability did not establish active state in this episode; the supplied evidence does not determine whether evidence was unavailable or the capability was insufficiently effective.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

**Investigation History**

```json
[
  {
    "fingerprint": "6e692bb6215e6a0fb241a297a130fd02e5d4eebb7892785fc79bab09650f8b24",
    "recorded_at": "2026-12-08T06:30:54Z",
    "result": {
      "status": "incomplete",
      "confirmed_evidence": "In the Blarglike episode, lifecycle evidence at event c31b7130e6b5454bb37d4bc0fc1beaf4 classified observation gga-1:blarglike:8 as title based on public start instructions, then dispatched ArrowUp. At observation gga-1:blarglike:32, lifecycle event 915faa30813342b5a0b64e750f258d40 reported uncertain with “no positive gameplay or lifecycle evidence.” The inspected contextual screenshots frame-000000108.jpg and frame-000000208.jpg show an active dungeon: battery/nutrient/floor HUD, player and dungeon objects, and a wall-collision message. They are not the exact pre/post action pair for the supplied windows. The objective-understanding response for observation gga-1:blarglike:164 also describes the HUD and dungeon, but lifecycle evidence for that observation was not supplied.",
      "root_cause": "The episode had visually available gameplay evidence, but the supplied records do not establish why lifecycle confirmation failed. The implementation in harnesses/lifecycle.py accepts explicit OCR/visual lifecycle evidence or a repeated, source-valid post-input activity signal; its generic path compares activity to an input-free baseline. The trace evidence shows the fallback remained uncertain, but does not include enough of the relevant feature/baseline calculations or lifecycle evidence events to identify which gate rejected confirmation. The inspected screenshots establish the screen was gameplay, not that the lifecycle detector had usable active-state evidence at those exact decision times.",
      "confidence": "Medium that lifecycle confirmation failed despite a gameplay screen being visible; low on the specific failing gate. Confirmation is unavailable from the supplied direct trace interval.",
      "source": "Read-only inspection: trace.jsonl lifecycle evidence events c31b7130e6b5454bb37d4bc0fc1beaf4 (observation gga-1:blarglike:8) and 915faa30813342b5a0b64e750f258d40 (observation gga-1:blarglike:32); screenshots episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/screenshots/frame-000000108.jpg and frame-000000208.jpg; harnesses/lifecycle.py lifecycle evidence arbitration and activity-confirmation gates. Context screenshots inspected; exact CPU pre_action/post_action images were absent in supplied windows.",
      "correction": "Instrument lifecycle confirmation with authoritative trace fields for the source feature frame, baseline identity/validity, activity threshold result, OCR/signature eligibility and each rejection reason. Then correct the gate shown by that evidence so a source-current active HUD/signature or distinct post-input playfield transition can confirm gameplay using official frame ordering, while retaining protection against menus and terminal overlays. Do not loosen the gate based on score or evaluator state.",
      "test": "No code change or gameplay run was performed. Proposed measurable acceptance: in a retained Blarglike trace, identify a source-grounded gameplay screenshot after the start input, transition to active within two eligible observations, record the confirming evidence and source observation IDs, and keep false active transitions at zero in title/overlay/failure fixtures.",
      "acceptance": "Investigation remains incomplete until the exact source observation feature/baseline and lifecycle gate outcome are available, and the suspected cause is confirmed. Progression acceptance should require trace-backed active confirmation in Blarglike while preserving title/overlay/terminal classification tests; report active-state confirmation latency and false-positive count.",
      "updated_classification": {
        "category": "INVESTIGATION",
        "severity": "high",
        "functions": [
          "F2",
          "F7"
        ],
        "roadmap_milestone": "V8.1",
        "target_version": "Unresolved",
        "blocks_progression": true,
        "justification": "This is lifecycle confirmation behavior covered by V8.1 acceptance criteria in docs/roadmap.md. The trace supports continued investigation but not a new roadmap association or correction target; V10 remains an unsupported association for this lifecycle-specific issue. This proposal does not change the persistent register."
      },
      "uncertainties": "The supplied component windows contain no exact CPU/tactical pre_action and post_action screenshot pair, and the top-level screenshots list is empty. Accordingly, no visual appropriateness judgment is made for those decisions. The trace excerpt does not expose whether OCR, signature matching, baseline availability, activity thresholding or input-interval attribution was the decisive failed gate. No decision_assessments are returned because the supplied windows do not support a semantic decision judgment for this lifecycle question.",
      "decision_assessments": []
    }
  }
]
```

### V887-01 — Objective indicator discovery does not reach measurement and reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

This run has zero objective reward events and zero indicator measurements, attributed rewards, and CPU learning updates in V82 checks. One indicator discovery event passed the objective-association check, but that alone does not establish measurement or learning.

**Source**

Supplied V10.2 artifact, especially `abti/analysis.json` objective_reward_pipeline and the four episode traces; implementation in `harnesses/hybrid.py` (request routing, indicator validation/registration, measurement and learning flow) and `harnesses/rewards.py` (`ObjectiveRewardEngine._applicability_reason`). Roadmap milestone V8.2 is the authoritative objective reward extraction milestone.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2, V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the supplied V10.2 traces, indicator discovery was routed once per episode, but only Asteroid Capitalist has recorded discovery and registration: event `a7c0fba448af42fbbe1121db4c9c5bcf` accepted two definitions for observation `gga-1:asteroid_capitalist:872`; `ee104797190d4db6b9e604c9eacdd1f6` registered them. The run’s pipeline summary records zero measurements and two skips, both `required_visual_anchor_missing` (events `e5e89c5e02ce49378d8fc01a41203ea3` and `7b393a5f155b477589e1d93b83a5be14`), with no reward events or learning updates. The other three episodes have no discovery attempt in the pipeline summary. Asteroid’s discovery inference took 15.733 seconds and completed at 59.375 seconds of a 60-second episode; its definitions were registered at 59.396 seconds. The retained frame 1180 screenshot shows the score and life HUD indicators, but the discovery source screenshot at frame 872 and measurement observation screenshot were not retained for direct comparison.

**Cause assessment**

The pipeline stops before reward learning because indicator discovery is late or does not complete: three episodes have routed requests but no recorded discovery attempt, and the one completed discovery arrived too near episode end to establish ongoing measurements. In Asteroid Capitalist, the registered indicators then failed the measurement applicability gate for missing visual anchors. Evidence does not identify why the other routed requests never became recorded attempts, nor reconcile the active lifecycle label in the skip records with the anchor-missing reason. Therefore the cause is only partly resolved.

**Confidence**

Medium for the observed pipeline stopping points; low for why three routed requests did not complete and why Asteroid’s anchor gate rejected measurement.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The supplied run confirms objective indicator discovery does not reliably progress to measurement, reward attribution or learning, but it does not establish a specific implementation defect as the cause. Preserve the V8.2 association and blocker pending confirmation of the missing request lifecycle and measurement gate behavior.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied artifact has no complete cancellation/terminal trace for the three routed discovery requests and lacks the exact discovery and measurement screenshots. The retained frame 1180 image was inspected but cannot establish what anchor evidence was available at observation 1188. No correction was implemented or validated. No component decision assessments are supported by the supplied windows: their CPU pre_action/post_action images are absent, and they do not directly establish this indicator-pipeline issue.

**Proposed change**

Trace the routed request lifecycle through queue submission, cancellation and episode teardown, then ensure discovery is scheduled early enough to return usable definitions during the episode. Reconcile the measurement skip state with the lifecycle/applicability gate and preserve the exact source and measurement screenshots or equivalent visual-anchor evidence. Do not infer reward attribution or learning until valid measurements and eligible physical-action links exist.

**Regression test**

Read-only evidence does not confirm the request cancellation path or reproduce the active-state/anchor-gate discrepancy. Confirm with focused deterministic cases for routed-but-cancelled discovery, timely accepted discovery, active-state measurement with absent OCR/signature anchors, and reward attribution/learning eligibility; then inspect retained trace evidence. No tests or gameplay were run for this investigation.

**Acceptance criteria**

For each applicable episode, the trace must show a routed discovery request reaching a recorded terminal outcome; accepted indicators must produce at least one valid measurement from an episode observation, followed by an objective reward only when a measured change is supported and linked to an eligible physical execution. Eligible attributed reward must produce exactly one CPU learning update. Invalid or missing evidence must emit a specific skip reason. Validate this path in deterministic tests and a later authorized benchmark; do not treat a discovery acceptance alone as pipeline success.

**Classification History**

```json
[
  {
    "fingerprint": "caaceb34815b0c99fd0d9df6d33ff5b4c32f540460a65b0c513956c0245ccdb2",
    "evidence": "The run records zero objective reward events and zero tactical memory effect or mechanic updates. V82 measurement, reward attribution, learning influence, and alignment checks have no qualifying samples. The previous register states that objective validation corrections were made after an earlier run, with live verification pending.",
    "source": "V82-02–V82-10 checks; per-episode agent metrics; prior issue register entry V887-01",
    "root_cause": "The current evidence does not establish whether indicators were undiscovered, unmeasurable, unattributed, or simply absent from this run.",
    "category": "INVESTIGATION",
    "severity": "high"
  }
]
```

### V889-05 — Tactical recommendations lack outcome evidence for effectiveness assessment

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

T-05 reports 577 recommendations, 119 decisions changed, and 501 dispatches, but zero outcomes. The supplied tactical decision windows lack linked pre-action and post-action screenshot pairs, so these records cannot establish appropriateness or outcomes.

**Source**

Supplied artifact `/home/zodrak/gca/data/experiments/V10.2/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes` (T-05 and component_decision_windows); `harnesses/hybrid.py` dispatch and reward linkage; `tools/abti/checks.py` T-05 trace accounting; authoritative roadmap label V8.8.9 in `docs/roadmap.md`. Read-only inspection only; no gameplay run or file changes.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the supplied V10.2 run, T-05 records 577 recommendations, 501 dispatches, and zero outcomes. Direct trace search confirms no `tactical.outcome` events in any of the four episode traces. The implementation does link a tactical dispatch to its request, execution, trial, and candidate (`harnesses/hybrid.py:6086–6109`); physical dispatch records can carry `source_observation_id` and `pre_action_observation_id`. However, the dispatch event itself does not include observation IDs or screenshot references. The supplied windows report missing pre/post screenshot pairs, so retained visual linkage is not confirmed. `_record_tactical_reward` emits outcomes only when a reward event’s attributed execution IDs match a recorded tactical dispatch (`harnesses/hybrid.py:6130–6160`).

**Cause assessment**

Outcome recording depends on an attributed RewardEvent matching the tactical execution ID. This run produced no such tactical outcome events, and the dispatch record omits direct observation and screenshot references. Although execution and observation IDs can be followed through surrounding trace events, retained pre/post images and attributable outcomes are not demonstrated end to end.

**Confidence**

High that this run has no recorded attributable tactical outcomes; moderate that missing reward-to-dispatch attribution is the primary implementation bottleneck. Whether suitable reward events were generated but failed to match dispatch IDs is not established by the supplied evidence.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F5", "F7", "F8", "F9"], "justification": "The authoritative issue register and roadmap place tactical outcome exploration and evidence accounting under V8.8.9. The supplied run still has zero tactical outcome events, and screenshot retention is unavailable for the sampled decision windows. No supported evidence associates the gap with V10; the register update remains a proposal only.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Cannot confirm whether this run generated eligible RewardEvents that failed execution-ID matching, or whether needed screenshots existed outside the supplied retained artifacts. The supplied windows have null pre_action and post_action images; no visual appropriateness judgments are supported.

**Proposed change**

For every dispatched recommendation, persist request, candidate, trial, execution, source/pre-action observation, subsequent outcome observation, and the retained screenshot references needed to inspect that pair. Emit a bounded `tactical.outcome` record when an eligible agent-visible outcome is attributable to that execution; record explicit unknown/unmatched status when attribution is insufficient. Ensure evidence survives metric-tail eviction and is present in the authoritative trace.

**Regression test**

Acceptance validation should use synthetic traces for matched and unmatched dispatches, missing screenshots, and positive/negative/neutral/unknown outcomes. In a retained tactical-enabled trace, verify exact linkage from recommendation through physical execution to pre/post observation and screenshots, and verify T-05 counts only outcomes with valid attribution. This investigation ran no tests or gameplay.

**Acceptance criteria**

On a subsequent retained tactical-enabled trace, every dispatch under assessment has resolvable request/candidate/trial/execution IDs, pre-action and post-action observation IDs, and retained exact screenshots; attributable outcomes reference the dispatched execution and are counted once. Unattributable cases remain explicitly unknown. Assessments must distinguish evidence of association from demonstrated causality.

**Classification History**

```json
[
  {
    "fingerprint": "caaceb34815b0c99fd0d9df6d33ff5b4c32f540460a65b0c513956c0245ccdb2",
    "evidence": "T-05 reports 577 recommendations, 119 changed CPU decisions, 501 dispatches, and zero outcome records. Per-decision samples include both selected and rejected recommendations, but action_screenshot_pair images are absent or incomplete, so appropriateness and outcome cannot be assessed visually.",
    "source": "T-05 check and supplied component decision windows; prior issue register entry V889-05",
    "root_cause": "The tactical capability influenced decisions, but this run did not provide attributed outcome evidence to assess its effectiveness.",
    "category": "CAPABILITY_GAP",
    "severity": "high"
  }
]
```

## Optimization opportunities

### V887-04 — Strategic objective and actionable guidance initialization is slow

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Validated objective delays were 13.8s Asteroid Capitalist, 31.1s Blarglike, 23.8s Cavebots, and 30.8s Off Line. Actionable guidance delays were approximately the same. Objective requests were provisional before the first decision in all episodes.

**Source**

docs/abti-issues.md; supplied V10.2 evidence, E-05

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Strategic initialization takes substantially longer than the run's 2s request, 15s objective, and 20s guidance targets.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

**Classification History**

```json
[
  {
    "fingerprint": "caaceb34815b0c99fd0d9df6d33ff5b4c32f540460a65b0c513956c0245ccdb2",
    "evidence": "Validated objective delays were 31.15s for Blarglike, 23.78s for Cavebots, and 30.82s for Off Line; actionable guidance delays were similar. The first episode’s objective delay was 13.80s. The benchmark’s E-05 targets are 15s for objective validation and 20s for guidance.",
    "source": "E-05 episode timing evidence; prior issue register entry V887-04",
    "root_cause": "Strategic initialization is operational but misses timing targets in three episodes.",
    "category": "OPTIMIZATION",
    "severity": "high"
  }
]
```

## Required investigations

### R-09 — Blarglike has a prolonged gap despite valid action proposals

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Blarglike

**Evidence**

R-09 records a 15.6-second action-starvation gap from 8.6s to 24.2s, with valid action proposals and no lifecycle owner. Blarglike was uncertain for 97.98% of the episode and had zero active gameplay seconds. This establishes the gap, but not its cause.

**Source**

Read-only inspection of episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/trace.jsonl around sequences 632–646, 658–660, 1709–1751, and the CPU plan selection in harnesses/hybrid.py around lines 5160–5190. The supplied component_decision_windows list has no exact pre_action/post_action image pair for its CPU/tactical entries, so no visual appropriateness judgment is supported. I did not inspect unrelated screenshots as substitutes for those pairs.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the retained Blarglike trace, the 8.6–24.0s interval contains repeated agent.decision events returning wait with release_inputs=true, including event ce2276ce443e4d09a4a313d19de3bc6d at observation gga-1:blarglike:172 and event 29fb499f11ab476c946150031ac35c60 at observation gga-1:blarglike:176. The decisions report no lifecycle owner and no lifecycle suppression. Their notes alternate between “finite objective UCB” and “continuing the current closed-loop action trial.” At 24.0s, event 02c20389f00f42a8a3c2fd92a06fe28c returns press_key; event 84d105475dff4562b07516d6a9949341 dispatches ArrowDown at 24.2s, followed by completed feedback event 8f77bbbbd6f64dfdacfa9ede2178270c. Thus the dispatch boundary was working when given an executable key action. The supplied 15.6s gap is a period of repeated wait decisions, not evidence of a dispatch-layer rejection.

**Cause assessment**

The observed immediate cause is in CPU decision selection: it repeatedly returned wait while describing its state as continuing an action trial, despite no lifecycle owner. A tactical/strategic request being pending does not by itself explain the waits: the scheduler is asynchronous, and decisions continued completing within budget. The evidence does not establish why UCB selected wait for this entire interval or why the trace-level action-starvation check treated the proposals as valid opportunities.

**Confidence**

High that the interval was spent outputting wait decisions rather than losing selected key actions in physical dispatch; medium on the deeper UCB/trial-state cause because the trace does not show the selection rationale for every interval decision in enough detail to establish it.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace localizes the observed gap to repeated CPU wait decisions before the dispatch boundary, but does not identify the deeper UCB/trial-state condition or support an authoritative roadmap association. This read-only finding proposes no register change.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The trace and inspected implementation establish the decision-versus-dispatch boundary, but do not establish why the trial continuation selected wait repeatedly or whether the R-09 detector’s “valid action proposals” are the same actions selected by CPU UCB during this interval.

**Proposed change**

Instrument and correct the CPU UCB/trial continuation path so that an active trial cannot repeatedly produce wait when it has no currently dispatched action to continue and an executable candidate is available. Keep async strategic work from suppressing that fallback. Also refine R-09 evidence so it distinguishes a deliberate wait decision from a selected executable action that fails to dispatch; validate both classifications against trace fixtures before using the metric for progression decisions.

**Regression test**

No tests or gameplay were run, per request. For a later authorized correction, use a trace-driven regression fixture replaying the 8.6–24.2s event pattern, and verify the wait/dispatch distinction in the action-starvation classifier.

**Acceptance criteria**

On the reproduced trace pattern, when lifecycle ownership is absent and an executable action candidate remains available, no more than 1.0s elapses between successful high-level action dispatches; every emitted wait is backed by an explicit continuation or cooldown state. A true selected-action dispatch failure must remain separately detectable. Gameplay score effect remains unvalidated until a benchmark runs.

**Classification History**

```json
[
  {
    "fingerprint": "caaceb34815b0c99fd0d9df6d33ff5b4c32f540460a65b0c513956c0245ccdb2",
    "evidence": "ABTI reports one 15.6-second gap from 8.6s to 24.2s despite valid action proposals; the run also records lifecycle ownership as false. This is a confirmed execution-path failure, but the supplied evidence does not identify its underlying mechanism.",
    "source": "R-09 check; Blarglike trace event ce2276ce443e4d09a4a313d19de3bc6d",
    "root_cause": "Unresolved: valid proposals were not dispatched during the gap, but the evidence does not establish why.",
    "category": "DEFECT",
    "severity": "high"
  }
]
```

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

Strategic guidance was initialized in all episodes, with delays of 13.8–31.1 seconds. The supplied run reports 18 strategic model calls total, but does not include a request-purpose breakdown that would establish request starvation or crowding.

**Source**

docs/abti-issues.md; supplied V10.2 evidence, model call totals and E-05

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current run does not expose enough request-purpose and scheduling evidence to determine whether the previously observed imbalance persists.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-03 — Strategic guidance effectiveness remains unverified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

E-06 found 191 applicable guidance events and zero guidance-followed-by-attributed-progress events. Its 32 temporal associations are explicitly non-causal. Objective reward checks recorded no reward events, preventing stronger effectiveness assessment.

**Source**

docs/abti-issues.md; supplied V10.2 evidence, E-06 and V82 checks

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributed objective progress or reward evidence is available to determine whether guidance helped or harmed gameplay.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

**Classification History**

```json
[
  {
    "fingerprint": "caaceb34815b0c99fd0d9df6d33ff5b4c32f540460a65b0c513956c0245ccdb2",
    "evidence": "E-06 reports 191 applicable guidance events and zero guidance events followed by attributed objective progress. The report explicitly characterizes its 32 temporal associations as non-causal. Objective reward events are absent.",
    "source": "E-06 check; prior issue register entry V887-03",
    "root_cause": "Available evidence cannot distinguish ineffective guidance from missing objective measurement or reward attribution.",
    "category": "INVESTIGATION",
    "severity": "medium"
  }
]
```

### V889-04 — Tactical influence and outcome accounting remains incomplete for judgment

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

The supplied run separates recommendation agreement, changed selections, dispatches, and outcomes. It reports 577 recommendations, 119 changed selections, 501 dispatches, and zero outcomes. This does not establish a counting defect, but it leaves effectiveness unresolved.

**Source**

docs/abti-issues.md; supplied V10.2 evidence, T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V10

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendation outcome evidence is absent, so the run cannot distinguish ineffective recommendations from a trace linkage or outcome-capture gap.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable
