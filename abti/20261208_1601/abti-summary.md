# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1601_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and descend the stairs befo in 19.3s; refined to Traverse the turn-based dungeon, gather nutrients from  for new evidence Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Effective):** player entity:ee8a801110:player_sprite:1; tracked player, resource; 225 meaningful state changes; lifecycle uncertain 48% Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowDown with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 71 behaviour transitions Justification: 1 assessed behaviour selection(s) were appropriate, but 70 selection(s) lack independent assessment. Priority: no priority finding.
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 281 confirmed inputs Justification: 281 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 1 request(s); terminal states {'cancelled': 1}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at indicator_discovery_or_registration; findings none Justification: Objective progress could not be assessed because indicator discovery or measurement did not produce usable evidence. Priority: no priority finding.
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (no_attributed_reward_to_learn_from); 4 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: d0b30d12bbe54c0684fb8cbac64cf8d9.

### Confirmed root causes and recommended corrections

- **V883-01 [G1, G2, G5, G6]** (blarglike:late_objective_initialization): Unresolved whether a completed indicator-discovery response is proposed, accepted, registered, and followed by reward learning: this run contains no completed indicator_discovery response to evaluate. It does show late scheduling and cancellation. The selected request used observation gga-1:blarglike:764; its screenshot, frame-000000764.jpg, visibly shows Battery 0 and MISSION SUCCESS, so this trace does not establish a valid opportunity to complete discovery during active gameplay. Correction: For a subsequent authorized validation, ensure indicator discovery is selected early enough in active gameplay to finish before episode termination, and preserve request-to-response-to-registration correlation. If it is repeatedly delayed behind optional strategic work, adjust scheduling priority or reserve an active-gameplay opportunity. Do not infer a registration or reward-pipeline defect from this cancelled request.
- **V887-03 [G3, G5, G6]**: Unresolved for guidance effectiveness. The attributable outcome evidence is absent because no valid objective reward was produced. The trace confirms reward-discovery gates were blocked at sampled opportunities, but does not establish why an indicator discovery attempt was cancelled or whether the pipeline would complete in a run with sufficient opportunity. Correction: On a future run, ensure indicator discovery receives an opportunity when objective-model support is available, record whether the attempt completes or is cancelled and its reason, and retain valid indicator measurements linked to physical-dispatch IDs. Evaluate guidance only after those attributed outcomes exist; keep temporal association separate from causal claims.

## Run and benchmark

- **Run:** `V10.2.25` / `20261208_1601`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 28 pass, 5 warning, 0 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
