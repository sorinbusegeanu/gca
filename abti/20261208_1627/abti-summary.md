# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1627_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Gather nutrients from flowers and batteries, then descend the stairs before battery power runs out; score in 22.7s; refined to Gather nutrients from flowers and batteries, then desce for new evidence Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked obstacle, resource, threat; 655 meaningful state changes; lifecycle uncertain 23%; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 42 behaviour transitions Justification: 42 behaviour selection(s) were recorded without independent visual assessment. Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 1 request(s); terminal states {'cancelled': 1}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at indicator_discovery_or_registration; findings none Justification: Objective progress could not be assessed because indicator discovery or measurement did not produce usable evidence. Priority: no priority finding.
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (no_attributed_reward_to_learn_from); 9 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 4f2eed0e45e64af28c58e901cf3df8f9, 18ee86471b3d4e45b095a53ad554dce1, a7c2484edf7943799b58c072d25bc185, b2375d37ff7649909e8c768948c0d3c8.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: aa076682c6fb4e35ad578c66d593166e.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 0e997ea2553b4b0a87793c415452d71e, 08f83c320f7241f8aefbcb08bb24d832, 373c7e153c194213967c9c284655bedd, a8892b37252f414f8de3cedcbae9f5e9.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.26` / `20261208_1627`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 28 pass, 6 warning, 0 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
