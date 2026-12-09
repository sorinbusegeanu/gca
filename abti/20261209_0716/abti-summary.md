# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0716_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend through the turn-based dungeon by gathering nutrients from flowers and batteries, then taking the in 7.8s; refined to Descend through the turn-based dungeon by gathering nut for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:5629c7cbad:yellow_robot:2; tracked player, resource; 462 meaningful state changes; lifecycle uncertain 27%; identity diagnostics 1761 candidate samples, 391 input-correlated, semantic claims 56 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via press_key ArrowDown with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 89 behaviour transitions Justification: All 8 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=79/16/15/68/0; independent visual behavior review=8/89 behavior-transition observations; 24 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 269 confirmed inputs Justification: 269 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:reusable_behavior_not_arbitrated (medium; observed_failure).
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 2 accepted from 1 request(s); terminal states {'completed': 1}; 88 valid of 96 attempted indicator measurements (84 unchanged); valid indicators were unchanged; pipeline stopped at no_objective_change_observed; findings none Justification: 88 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (no_objective_change_observed); 34 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No objective change was observed to produce an objective-driven learning update. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: eddfc064c72b442bbdcb2397370dcd80, 1ff4629b00e749dc9e6475ecdff607ac, 3679fef30fbd4760b66d419879b30274, 497ff260605c4946afcf8bb8c38ea1f5, 21c762300b744ba4b715b93df7a53a9c.
- **blarglike:reusable_behavior_not_arbitrated [G4; high_potential]:** CPU selected a reusable behavior but final arbitration selected another owner or candidate. Follow the same observation, candidate and trial IDs; preserve the arbitration reason and distinguish suppression from dispatch failure. Evidence: 4c89116a7a9d409d9e6a7f379015b44a, 04ce2a761ba74acb956e20d19484f365, 418acc9b502444b5b299391c929fdafd, 58ea82ad1bf544bc9546f366912cbd2e, 906a0a1351bd450481b5e0155d21af5d.

### Confirmed root causes and recommended corrections

- **V102-47-01 [G2, G3, G5, G6]**: The evidence supports a progress-attribution gap as the confirmed explanation for the zero recorded behavior outcomes. CPU opportunity behaviors are generated and dispatched as observation-scoped actions, while `HybridHarness._evaluate_active_reusable_behavior` evaluates the separate active reusable-behavior state and emits terminal lifecycle outcomes only for that state. `_trace_behavior_dispatches` records physical inputs but does not evaluate or emit progress for each dispatched CPU behavior trial. Thus the deterministic behavior-outcome count cannot establish that these one-step trials made no progress. The evidence does not establish generally inappropriate target/path direction, and the recorded dispatches do not support input-delivery failure as the common cause. Correction: For each dispatched CPU behavior trial, compare fresh pre-action and post-action spatial state and relevant objective indicator measurements, using the trial, candidate, source observation, execution, and episode IDs for correlation. Emit `progress`, `completed`, `failed`, or an explicitly inconclusive outcome for that trial. Keep physical dispatch separate from evidence that movement or objective progress occurred; do not infer progress from input dispatch alone.
- **V102-47-02 [G1, G3, G5, G6]**: Unresolved as to the issue’s broader lack of attributed progress. The sampled applicable guidance was a no-op continuation, so counting it as followed guidance conflates applicability with influence. A separate CPU action was demonstrably ineffective against a wall. Missing attributed reward events do not distinguish absent objective progress from incomplete measurement or attribution. Correction: Keep the issue as an investigation. Refine the effectiveness check so applicable guidance is considered followed only when it changes candidate scoring, selected action, or trial duration; report no-op `continue` guidance separately. To resolve attribution uncertainty, correlate registered indicator changes and skipped measurements with exact dispatches and emit evidence distinguishing no visible progress from progress that could not be attributed.

## Run and benchmark

- **Run:** `V10.2.47` / `20261209_0716`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 37 / 51 registered checks supported by evidence
- **Checklist results:** 33 pass, 4 warning, 0 fail, 9 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
