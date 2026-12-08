# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1323_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Gather nutrients from flowers and batteries, then reach the stairs down before battery power runs out; sc in 20.2s; refined to Gather nutrients from flowers and batteries, then reach for new evidence Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Effective):** player entity:cdef6d438d:orange_player_token:1; tracked player, resource; 1195 meaningful state changes; lifecycle uncertain 24% Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via press_key ArrowDown with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 183 behaviour transitions Justification: 183 behaviour selection(s) were recorded without independent visual assessment. Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 1332 confirmed inputs Justification: 1332 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 41 accepted from 11 request(s); terminal states {'completed': 10, 'cancelled': 1}; 93 valid of 3819 attempted indicator measurements (74 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 93 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 48 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: df115bc7eeb04b95b6755716076aa515, 5385f85370a843e39339eceb11d031a4, 5987a83f13a1460c965626ce287711f4, 6afdc07686d44bb2aedcf58952e399d2, 6a6a18e10bcf44e387024873b93e1058.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: bb517e28e7a644ec80cc96ae0bb25d6e.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: no event refs.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.24` / `20261208_1323`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 37 / 51 registered checks supported by evidence
- **Checklist results:** 31 pass, 5 warning, 1 fail, 9 insufficient evidence, 5 not applicable
- **Model calls:** 18

Check-level details and evidence gaps are in `trace-analysis.md`.
