# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0701_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Gather nutrients from flowers and batteries, then reach the stairs down before the battery runs out; scor in 7.1s; refined to Gather nutrients from flowers and batteries, then reach for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:755350bae8:robot:3; tracked player, resource; 430 meaningful state changes; lifecycle uncertain 27%; identity diagnostics 1755 candidate samples, 351 input-correlated, semantic claims 36 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowRight with target unavailable because recorded score terms: objective_exploitation=-0.3578, exploration; visual assessment unclear; observed outcome unavailable; 80 behaviour transitions Justification: 3 of 6 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=25/6/6/14/0; independent visual behavior review=6/80 behavior-transition observations; 23 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Effective):** progress -0.0038135593220338174 after linked behaviour; indicator battery Justification: 13 objective reward(s) were attributed with 68 valid indicator measurement(s). Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence).
- **G6 — Learning and adaptation (Degraded):** objective learning 13 applied updates (updated); 16 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was applied and 16 later behaviour change(s) were observed, but their causal link is unproven. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 807c137a97bd4082b0219b557ad1ffa3, 43becda6e5384a8ea3e11d0bd879152b, 1af5102691ad48a690b76b9d2a024e86.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: e3a9d23dc8624ff8a0463dfd53d9a620, 2dc02b936a6b42de99cb9283fd45ca78, 0afe9cf7840444d990c2662a51d0aae9, dc4a44867c834f7b9b3784781c7d18ec, 978203e41330456a8e19a50706d18741.

### Confirmed root causes and recommended corrections

- **V10245-03 [G2, G4]** (blarglike:visually_inappropriate_behaviour): Confirmed runtime gating failure: terminal success was visible in the exact pre-action observation, yet lifecycle remained `active` and the CPU action was dispatched. The trace does not establish why recognition failed: the decision marks capture timing uncertain, and its lifecycle evidence contains no OCR success finding. `VisualLifecycleManager.classify_text` recognizes success text and `VisualLifecycleManager.observe` has freshness and timestamp gates; the available trace does not show whether OCR missed the text or its evidence was rejected by those gates. `HybridHarness` decision arbitration uses `lifecycle_decision.control_required` to suppress CPU actions, so the active classification left the CPU plan eligible for dispatch. Correction: Make current-observation terminal recognition a hard action gate: when success/failure is recognized from the same observation used for selection, clear or replace the CPU plan before dispatch. Preserve the freshness and provenance requirements; when capture uncertainty prevents confirmation, add a conservative terminal-text safeguard or explicit uncertain-state no-op policy so a visibly terminal screen cannot fall through to ordinary gameplay actions. Emit trace evidence for the recognized terminal signal, gate outcome, and suppression reason.

## Run and benchmark

- **Run:** `V10.2.45` / `20261209_0701`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 42 / 51 registered checks supported by evidence
- **Checklist results:** 38 pass, 4 warning, 0 fail, 4 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
