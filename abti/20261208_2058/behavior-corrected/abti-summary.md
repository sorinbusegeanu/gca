# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2058_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and reach the stairs down b in 6.6s; refined to Traverse the turn-based dungeon, gather nutrients from  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:8d343e18ae:yellow_robot:1; tracked player, resource, threat; 780 meaningful state changes; lifecycle uncertain 17%; identity diagnostics 1767 candidate samples, 215 input-correlated, semantic claims 7 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 51 behaviour transitions Justification: 2 of 3 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=2/1/0/0/0; independent visual behavior review=3/51 behavior-transition observations; 9 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 169 confirmed inputs Justification: 169 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:reusable_behavior_decision_failed_before_arbitration (high; confirmed_runtime_failure).
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 148 valid of 148 attempted indicator measurements (144 unchanged); valid indicators were unchanged; pipeline stopped at no_objective_change_observed; findings none Justification: 148 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (no_objective_change_observed); 22 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No objective change was observed to produce an objective-driven learning update. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 3d25e195141a473f8d293a326812bd98, 5c6ccc0e32574a56ba49575076161674.
- **blarglike:reusable_behavior_decision_failed_before_arbitration [G4; high_potential]:** A reusable behavior was CPU-selected, then decision processing failed before final arbitration and physical dispatch. Recorded failure: runtime_failure:AttributeError:'ControllerProposal' object has no attribute 'reason'. Inspect the benchmark source revision's decision-selection path; the trace does not show an alternate final owner, selected candidate, or physical input. Evidence: 875f2d95302e41829196fd59cbaeb0fd.

### Confirmed root causes and recommended corrections

- **V10.2.34-01 [G4, G6]** (blarglike:reusable_behavior_decision_failed_before_arbitration): The failing decision-selection branch is the reusable behavior selection trace emission in `HybridHarness.decide`: its `behavior.lifecycle` payload obtains `selection_reason` from the CPU proposal. `ControllerProposal` declares `decision` but no `reason` field (`harnesses/runtime.py`, class `ControllerProposal`). The appropriate rationale contract is `proposal.decision.note`; the helper should safely read that field and return an empty string when absent or non-string. The available checkout already routes the trace emission through `_proposal_selection_reason`, which uses `getattr` and falls back to `decision.note`, so the failing artifact and current source do not represent the same effective implementation. The historical failing expression/revision cannot be confirmed from the supplied evidence. Correction: Keep the selection trace branch calling `_proposal_selection_reason(cpu)` and use `cpu.decision.note` as the declared rationale source; do not add a `reason` field to `ControllerProposal` solely to satisfy this consumer. Ensure the helper tolerates missing, null, or non-string notes. Verify that the benchmark revision actually includes this implementation, since it is present in the inspected checkout but the trace records the earlier failure.

## Run and benchmark

- **Run:** `V10.2.34` / `20261208_2058`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 35 / 51 registered checks supported by evidence
- **Checklist results:** 29 pass, 4 warning, 2 fail, 11 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
