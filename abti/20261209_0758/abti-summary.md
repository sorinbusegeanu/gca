# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0758_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend to lower floors by reaching the stairs before the battery runs out, while gathering nutrients to  in 10.6s; refined to Descend to lower floors by reaching the stairs before t for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:ef590a1dd9:player_bot:1; tracked player, resource; 370 meaningful state changes; lifecycle uncertain 15%; identity diagnostics 1761 candidate samples, 233 input-correlated, semantic claims 23 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 66 behaviour transitions Justification: 66 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=46/10/10/36/0; independent visual behavior review=0/66 behavior-transition observations; 20 paired windows Priority: no priority finding.
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 181 confirmed inputs Justification: 181 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Effective):** progress -0.39999999999999997 after linked behaviour; indicator battery Justification: 4 objective reward(s) were attributed with 102 valid indicator measurement(s). Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence).
- **G6 — Learning and adaptation (Degraded):** objective learning 4 applied updates (updated); 28 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was applied and 28 later behaviour change(s) were observed, but their causal link is unproven. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 9570aaafb447411b9ee3de47d7676c43, f4f267be293747adb8ebb989c654021d, a8009cd2d9fc47c0a2240f7ba3835e5d, a4314c692dcf47e8b68e9c3d91b51a99, 19d868f1a9b34b4f9c84d8526cb4b075.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.54` / `20261209_0758`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 40 / 51 registered checks supported by evidence
- **Checklist results:** 36 pass, 2 warning, 2 fail, 6 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
