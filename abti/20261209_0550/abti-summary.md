# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0550_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Maximize score by gathering nutrients from flowers and batteries, then descend floors before the battery  in 9.5s; refined to Maximize score by gathering nutrients from flowers and  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:843b0342c5:yellow_robot:1; tracked player; 326 meaningful state changes; lifecycle uncertain 30%; identity diagnostics 1762 candidate samples, 341 input-correlated, semantic claims 51 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via press_key ArrowUp with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 46 behaviour transitions Justification: All 1 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=1/46 behavior-transition observations; 14 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'cancelled': 1}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at indicator_discovery_or_registration; findings none Justification: Objective progress could not be assessed because indicator discovery or measurement did not produce usable evidence. Priority: no priority finding.
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (no_attributed_reward_to_learn_from); 4 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: d256cb33b6f6457db7fc524a16f6c1be.

### Confirmed root causes and recommended corrections

- **V887-01 [G1, G2, G5, G6]**: Confirmed code-path defect: the response adapter validates and stages progress_indicators from entity_discovery, but HybridHarness._commit_strategic_update scopes entity_discovery updates to visual_entity_descriptions only. It therefore removes those accepted indicators before the registration block can call objective_reward_engine.register. Cancellation explains why the later indicator_discovery request supplied no alternative definitions, but not why the four accepted entity_discovery definitions were discarded. Correction: Preserve progress_indicators from entity_discovery through _commit_strategic_update when objective reward collection is enabled, consistent with the existing validation and registration path. Keep the objective_reward_mode disabled filter. Alternatively, route accepted definitions through a registration path before applying entity-only scoping.

## Run and benchmark

- **Run:** `V10.2.40` / `20261209_0550`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 29 pass, 4 warning, 0 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
