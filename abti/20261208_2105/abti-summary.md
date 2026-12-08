# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2105_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, gathering nutrients from flowers and batteries for power, then reach the in 6.3s; refined to Traverse the turn-based dungeon, gathering nutrients fr for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:98a309c64c:yellow_robot:3; tracked player, resource, threat; 682 meaningful state changes; lifecycle uncertain 34%; identity diagnostics 1761 candidate samples, 348 input-correlated, semantic claims 41 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via press_key ArrowRight with target unavailable because recorded score terms: exploration_bonus=0.4, strategic_preference; visual assessment unclear; observed outcome unavailable; 59 behaviour transitions Justification: 59 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/selected/dispatched/progress=13/0/0/0 Priority: blarglike:reusable_behavior_not_selected (medium; observed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 267 confirmed inputs Justification: 267 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Ineffective):** no behaviour-linked progress observed; indicator discovery 4 accepted from 2 request(s); terminal states {'completed': 1, 'cancelled': 1}; 0 valid of 16 attempted indicator measurements (0 unchanged); pipeline stopped at measurement_applicability_or_extraction; findings blarglike:no_valid_objective_measurements Justification: 16 indicator measurement attempt(s) produced no valid measurement. Priority: blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (blocked_by_g5_evidence); 8 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: 19fde34b69d943be897139a6174b2fe6, 300a4a27a31d4658867cd64638f34efa, e0dc86c2b98848fc8dca78328987d91f, 76fa7753938f48cb853649ec34da8026, d3154a963ee44fb096914a0c3c64145b.
- **blarglike:reusable_behavior_not_selected [G3; high_potential]:** Inspect the candidate score and arbitration chain for applicable reusable behaviors; preserve productive behavior candidates ahead of primitive coverage and record the rejection reason. Evidence: 0aabfff0236740de93cbc299ef208161, d1feb7a85b2741bdac8fc230f01a9951, a99af9a6f474490aadce37e419fa8d12, 24a409d8e1564f79a1e1a02f00b066d9, db5d3891d76c43cbb96ca94c8b1bd48f.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.35` / `20261208_2105`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 35 / 51 registered checks supported by evidence
- **Checklist results:** 31 pass, 4 warning, 0 fail, 11 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
