# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2058_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and reach the stairs down b in 6.6s; refined to Traverse the turn-based dungeon, gather nutrients from  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:8d343e18ae:yellow_robot:1; tracked player, resource, threat; 780 meaningful state changes; lifecycle uncertain 17%; identity diagnostics 1767 candidate samples, 215 input-correlated, semantic claims 7 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 51 behaviour transitions Justification: 51 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=2/1/0/0/0; independent visual behavior review=0/1 observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 169 confirmed inputs Justification: 169 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 148 valid of 148 attempted indicator measurements (144 unchanged); valid indicators were unchanged; pipeline stopped at no_objective_change_observed; findings none Justification: 148 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (no_objective_change_observed); 22 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No objective change was observed to produce an objective-driven learning update. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: bf2aa543bd8747789eabcd57c60a5954, 8acda2ac81314b6683aa327258c6988a, 4be8d285a3784d9cb74986fcd01fcb3a, 82a1bb34a3a7494fb1bd9612473c644b.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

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
