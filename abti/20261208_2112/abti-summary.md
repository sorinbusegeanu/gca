# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2112_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, then reach th in 6.6s; refined to Traverse the turn-based dungeon, collecting nutrients f for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:a80c9e7563:yellow_explorer:1; tracked player, resource, threat; 628 meaningful state changes; lifecycle uncertain 28%; identity diagnostics 1749 candidate samples, 344 input-correlated, semantic claims 10 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 45 behaviour transitions Justification: 45 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/selected/dispatched/progress=2/0/0/0 Priority: blarglike:reusable_behavior_not_selected (medium; observed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 268 confirmed inputs Justification: 268 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Ineffective):** no behaviour-linked progress observed; indicator discovery 5 accepted from 1 request(s); terminal states {'completed': 1}; 0 valid of 19 attempted indicator measurements (0 unchanged); pipeline stopped at measurement_applicability_or_extraction; findings blarglike:no_valid_objective_measurements Justification: 19 indicator measurement attempt(s) produced no valid measurement. Priority: blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (blocked_by_g5_evidence); 9 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: 5e9a86b4a42144d19720cf70c40ee112, d50268f1fd7b49bca8cd7fea7f212700, 776d2c0fafe24f188a9801783229af91, fd5d4dcc13d841e784b6feb30e83a2a2, 5d353069cad7432bb4a7ed7c7be7bc30.
- **blarglike:reusable_behavior_not_selected [G3; high_potential]:** Inspect the candidate score and arbitration chain for applicable reusable behaviors; preserve productive behavior candidates ahead of primitive coverage and record the rejection reason. Evidence: 95508bf050724786a8458383d8cd33da, 42c138b6476746969d0df6f855e5d2f6.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.36` / `20261208_2112`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 3 warning, 1 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
