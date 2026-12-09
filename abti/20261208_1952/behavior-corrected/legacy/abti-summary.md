# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1952_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs do in 6.5s; refined to Traverse the turn-based dungeon, collecting nutrients f for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:8963e194fa:player_entity:1; tracked player, resource; 537 meaningful state changes; lifecycle uncertain 29%; identity diagnostics 1761 candidate samples, 322 input-correlated, semantic claims 32 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 86 behaviour transitions Justification: 86 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/0 observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 238 valid of 250 attempted indicator measurements (174 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 238 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 18 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: 17a1a6369c9441d5b9ec4e39e674c767, 32597e51769f41c6876c3b39c65e2d68, a1c7dffe22384ab0bae183f2bb469863, a428558395854cf89fe8a49799af882c, e20bf0b4cd5844f4b89c4560126f7d94.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: cec991f4d300480d9b2a7ba0e0598cdc, 5f56cde083424fdfa7fb08da522ecaca, 97e41a074f5748f5917bb9b3651e50ef, c3ec5aed40cf4542ab0a92d5fed79154.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.31` / `20261208_1952`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 36 / 51 registered checks supported by evidence
- **Checklist results:** 33 pass, 3 warning, 0 fail, 10 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.
