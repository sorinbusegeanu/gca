# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.003329633740288568; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0826_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before t in 10.5s; refined to Traverse the dungeon, collecting nutrients from flowers for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:3daff69e03:yellow_robot:1; tracked player, resource; 462 meaningful state changes; lifecycle uncertain 27%; identity diagnostics 1755 candidate samples, 378 input-correlated, semantic claims 35 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via press_key ArrowRight with target unavailable because recorded score terms: objective_exploitation=-0.5157, exploration; visual assessment unclear; observed outcome unavailable; 65 behaviour transitions Justification: All 3 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=17/4/4/10/0; independent visual behavior review=3/65 behavior-transition observations; 11 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 271 confirmed inputs Justification: 271 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Effective):** progress -0.95 after linked behaviour; indicator battery Justification: 31 objective reward(s) were attributed with 410 valid indicator measurement(s). Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence).
- **G6 — Learning and adaptation (Degraded):** objective learning 31 applied updates (updated); 34 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was applied and 34 later behaviour change(s) were observed, but their causal link is unproven. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 90731a7a35ad4ddb94093b172bedc949, 245532da32d047c1b09c78a8647149cb, 262487af214c4f368d085013c84e73ed.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 4283d831023c49be958c58b485da51b2, fc4f869549414cfe9a08271330c6363f, ec88e251d9934060926a14c5f7d8627b, 695b2dbd377840438ca0ac79f6f1c570, 8df509c28a404683acfad967005e2a65.

### Confirmed root causes and recommended corrections

- **blarglike:reusable_behavior_effect_unverified [G2, G3, G5, G6]** (blarglike:reusable_behavior_effect_unverified): The outcome monitor does not consistently monitor CPU-opportunity behavior dispatches. `_evaluate_active_reusable_behavior` evaluates only `_active_reusable_behavior`, which is set by the strategic reusable-behavior path. CPU-opportunity candidates instead get progress/regression lifecycle events in the objective-reward handling path only when a reward event already carries that candidate ID. In this trace, subsequent battery and score events were unattributed, so that path emitted no behavior outcome. The ABTI pipeline then counts progress/completion only from candidate-linked `behavior.lifecycle` records. Thus missing attribution masks possible outcomes; the monitor does not independently associate later visual progress with this CPU dispatch. The observed battery depletion and unchanged score suggest this instance was ineffective, but do not establish that the ArrowLeft dispatch caused the outcome. Correction: Add bounded observation-based monitoring for every dispatched CPU behavior, keyed by candidate, trial, execution, and source observation. Compare its declared expected effect and target against later fresh visual/entity and objective-indicator evidence; emit candidate-linked progress, regression, completion, failure, or explicit unresolved/expired lifecycle records. Keep reward learning attribution separate and require its existing unambiguous evidence; do not infer causal reward attribution from temporal proximity alone.
- **run-20261209_0826-T05 [G3, G4, G5, G6]**: Unresolved as to recommendation quality and outcome. The trace establishes non-selection: the CPU chose ArrowRight while the tactical candidate proposed ArrowDown. Source `Hybrid` authority policy in `harnesses/hybrid.py` grants only advisory authority under `limited_outcome_evidence`, except bounded periodic exploration; the selected events are consistent with that policy. No recommendation-to-dispatch-to-outcome causal chain is evidenced for these samples. Correction: For the next authorized corrective initiative, preserve advisory arbitration while outcome evidence is limited, and ensure every fresh tactical recommendation can be joined by request/candidate/observation ID to arbitration, any physical dispatch, and subsequent visual/objective outcome assessment. Record an explicit terminal state when a recommendation is rejected or expires so outcome coverage gaps can be distinguished from missing telemetry. Do not raise tactical authority based on these observations alone.

## Run and benchmark

- **Run:** `V10.2.56` / `20261209_0826`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.003329633740288568
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 41 / 51 registered checks supported by evidence
- **Checklist results:** 38 pass, 3 warning, 0 fail, 5 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
