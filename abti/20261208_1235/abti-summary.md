# ABTI Summary

- **Run:** `V10.2.21` / `20261208_1235`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 27 pass, 6 warning, 1 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1235_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Traverse the dungeon, collect nutrients from flowers and batteries, and reach the stairs down before batt in 17.1s; refined to {'primary': {'text': 'Traverse the dungeon, collect nutrients fro because Initial screen is a start prompt; active-game Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:16439; tracked resource, threat; 115 meaningful state changes; lifecycle uncertain 24%; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected produce the documented effect of ArrowRight with target unavailable because {'objective_exploitation': 0.0, 'exploration_bonus': 0.4, 'explor; visual assessment unclear; observed outcome confirmed_rejection; 18 behaviour transitions Justification: 18 behaviour selection(s) were recorded without independent visual assessment.; context compacted 6 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Unproven):** no behaviour-linked progress observed; 0 valid of 0 attempted indicator measurements (0 unchanged); findings none Justification: No objective progress measurement or attributed reward was recorded. Priority: no priority finding.
- **G6 — Learning and adaptation (Effective):** objective learning 0 applied updates (no_attributed_reward_to_learn_from); 6 observed action-selection changes after learning events; 0 mechanics acquired; findings none Justification: Learning was followed by 6 observed behaviour change(s); causality remains unproven. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 0050b1af27c0489b942eee128f858a02.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: f4217cc33192486894fc67c7b903f431, 3208b72cc7554bcf8f520d4ad5cb9310, cf13b29769674981b04d0b108a4a96a0, ccad85aa76a446fba57ff323bb893b97.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.
