# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-99-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:2668; tracked no relevant entity roles recorded; 187 meaningful state changes; lifecycle uncertain 23%; identity diagnostics 1164 candidate samples, 163 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: Usable player localization was available in 60% of active-gameplay spatial updates (117/194); a latest position alone does not establish sustained localization. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowRight with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 33 behaviour transitions Justification: 33 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/33 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.0s (held-input state must be checked); 197 confirmed inputs Justification: 197 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 5cad3d14e0a243b4be962c63d870d15d, fde16fbfb63a4cd5b4ca702dc5978ad8, a0b692eb0ada44c4bfe86c7610d8eee4, 9687783f270d40b39bf3dc052f75bf5d, 48330e29c0b940459d57a1c952fb3214.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: a5ccb2275690482cb62dca60e2d1f29f, 1cbf59886ffc49f592dc3c905b328e65, 752369bd385e40e099cb120f63d48a91, e05c54a0c0f44956ba5f28de5e403550.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.99-lumine2-cpu-frontier-navigation` / `v10-2-99-frontier-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 23 pass, 0 warning, 1 fail, 9 insufficient evidence, 18 not applicable
- **Model calls:** 41

Check-level details and evidence gaps are in `trace-analysis.md`.
