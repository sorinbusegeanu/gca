# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-103-clear-visual-association-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:165; tracked no relevant entity roles recorded; 52 meaningful state changes; lifecycle uncertain 0%; identity diagnostics 408 candidate samples, 94 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via wait with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 18 behaviour transitions Justification: 18 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/18 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.0s (held-input state must be checked); 70 confirmed inputs Justification: 70 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: f01788bdfe2e44708822058cac5afd46, c5b25ae60f804f9080cfb966ed8da877, ddfb552fec334db29f60e809c881cc3b, 6a5b5e9580964ebe8bb61cb0bdba8e80.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.103-lumine2-cpu-clear-visual-association` / `v10-2-103-clear-visual-association-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 24 pass, 0 warning, 0 fail, 9 insufficient evidence, 18 not applicable
- **Model calls:** 25

Check-level details and evidence gaps are in `trace-analysis.md`.
