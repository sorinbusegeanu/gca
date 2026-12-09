# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2120_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, gather nutrients from flowers and batteries for power, and reach the sta in 8.4s; refined to Traverse the turn-based dungeon, gather nutrients from  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:0527b2674e:yellow_robot:1; tracked player, resource; 333 meaningful state changes; lifecycle uncertain 11%; identity diagnostics 1758 candidate samples, 124 input-correlated, semantic claims 4 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 54 behaviour transitions Justification: All 1 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/selected/dispatched/progress=5/3/3/0 Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 130 confirmed inputs Justification: 130 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Ineffective):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 0 valid of 4 attempted indicator measurements (0 unchanged); pipeline stopped at measurement_applicability_or_extraction; findings blarglike:reusable_behavior_effect_unverified, blarglike:no_valid_objective_measurements Justification: 4 indicator measurement attempt(s) produced no valid measurement. Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence), blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (blocked_by_g5_evidence); 18 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: ffb545a966a5407c878057a4986c6286, 66981dc7910146a081a3dc64a1677a1d, af7baec1519d4bd4b7df4caa513c444e, dbf8ad049b9d4e90b3a1562569c525a2, 804c1f558ea5444086c558184aa387ff.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: c453ba6b1e1e456e94d2e0770dcacd74.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 4e13a6d8d03f4944a7d470fc94fe4a10, 949aeb83f2a3414b813f9048041078c4, edd8c10e52cd49ab9d42528f9dd431c7, aa5ec2ee7d1a4a098ec0b578a5f47df2.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.37` / `20261208_2120`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 2 warning, 2 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
