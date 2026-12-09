# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2354_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, collect nutrients from flowers and batteries, and descend the stairs bef in 8.3s; refined to Traverse the turn-based dungeon, collect nutrients from for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:1ff6dd9894:yellow_robot:1; tracked objective, player, resource; 479 meaningful state changes; lifecycle uncertain 32%; identity diagnostics 1755 candidate samples, 341 input-correlated, semantic claims 6 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via press_key ArrowUp with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment inappropriate; observed outcome unavailable; 44 behaviour transitions Justification: All 4 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=4/44 behavior-transition observations; 14 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 271 confirmed inputs Justification: 271 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Effective):** progress None after linked behaviour; indicator battery Justification: 1 objective reward(s) were attributed with 63 valid indicator measurement(s). Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (attributed_reward_not_applied); 6 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection. Evidence: fe635a36aeab4d8cbc2e55a0132e5d76, fbfce29b48a54cc5989f7d762faed5c4, 40c1a74a5de74acbaef1f8f18aff8a97, 31b97ff150bf4437846233e65c1f6f97, 7a0bfd12b4ac4e45aac7528068c16024.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 6d8e659c4f4e4e9d9538033ec8841ed7, 7f35d22811a84fa78e54df50dee95225, 7fbbf75268d74201b57b56b99cb535f9, 36dfcc1c9ab546d8ae3b7ebfc636f242.

### Confirmed root causes and recommended corrections

- **V887-01 [G1, G5, G6]**: The event was attributed and passed eligibility, but it was neutral with zero reward. harnesses/cpu/adaptive_explorer.py::apply_objective_reward explicitly returns false when reward == 0, so it does not update CPU reward statistics. This is consistent with the implementation’s stated objective of learning from nonzero objective evidence; the trace does not establish a failure to apply a valid positive or negative reward. The ABTI finding therefore overstates what this event proves by treating an attributed neutral change as a missed learning update. Correction: No runtime correction is supported by this evidence. Correct the investigation interpretation: distinguish an eligible attributed neutral measurement from a nonzero reward eligible for a CPU update. If later evidence finds a nonzero attributed reward that is not applied, trace its eligibility dimensions and return value through harnesses/hybrid.py::objective reward application and AdaptiveExplorer.apply_objective_reward before changing behavior.

## Run and benchmark

- **Run:** `V10.2.38` / `20261208_2354`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 39 / 51 registered checks supported by evidence
- **Checklist results:** 35 pass, 4 warning, 0 fail, 7 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
