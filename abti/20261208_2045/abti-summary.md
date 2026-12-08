# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2045_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend through the turn-based dungeon by reaching the stairs on each floor before the battery runs out;  in 8.3s; refined to Descend through the turn-based dungeon by reaching the  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:17f96b787f:yellow_robot:1; tracked player, resource; 414 meaningful state changes; lifecycle uncertain 31%; identity diagnostics 1749 candidate samples, 336 input-correlated, semantic claims 0 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowDown with target unavailable because recorded score terms: exploration_bonus=0.4, strategic_preference; visual assessment unclear; observed outcome unavailable; 43 behaviour transitions Justification: 1 of 2 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/selected/dispatched/progress=0/0/0/0 Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 266 confirmed inputs Justification: 266 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 4 accepted from 2 request(s); terminal states {'completed': 1, 'cancelled': 1}; 60 valid of 176 attempted indicator measurements (19 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 60 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 4 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: bee636e55b1d4166bd130e15a63d4f80, a706848d885445efa146e4ceed57401b, 02c288ae04464b8d8c129f3fded45425, e5a94d609e204cd78758b293dc01e3ab, e7db130c36974cc0bdb135770531c258.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 7ff61ea849844c54bc03435bf86e305c.

### Confirmed root causes and recommended corrections

- **V889-03 [G1, G5, G6]** (blarglike:objective_reward_unattributed): Attribution links are attached first at physical dispatch: `ObjectiveRewardEngine.record_executions` reconstructs execution history from observation action outcomes and carries candidate/trial IDs (`harnesses/rewards.py::ObjectiveRewardEngine.record_executions`; called from `harnesses/hybrid.py` near line 4018). The reward engine then filters dispatches by scene, timing, and expected action semantics, groups them by trial, and sets `winner_rows` only when exactly one trial matches (`harnesses/rewards.py`, around lines 1269–1324). In the confirmed battery example, two distinct trials match the measurement window, so `winner_rows` is empty and the event has no attribution. This is an ambiguity gate, not evidence that dispatch-to-trial identifiers were dropped upstream. The later learning gate in `harnesses/hybrid.py` near lines 4154–4165 correctly declines to learn without attributed execution and eligibility. Correction: Make ambiguous attribution explicit and auditable: retain the complete set of eligible execution, candidate, and trial IDs plus a reason such as `multiple_trials_in_effect_window` on each unattributed objective event. Only attribute and learn when the available timestamps and trial boundaries identify a unique trial; do not arbitrarily select one of overlapping trials. If attribution coverage is to be improved, validate a narrower effect window against recorded indicator timing before changing it.

## Run and benchmark

- **Run:** `V10.2.33` / `20261208_2045`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 37 / 51 registered checks supported by evidence
- **Checklist results:** 34 pass, 3 warning, 0 fail, 9 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.
