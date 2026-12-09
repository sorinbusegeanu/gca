# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0752_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, and reach the in 6.5s; refined to Traverse the turn-based dungeon, collecting nutrients f for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked resource; 548 meaningful state changes; lifecycle uncertain 24%; identity diagnostics 1755 candidate samples, 325 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowLeft with target unavailable because recorded score terms: objective_exploitation=-0.5215, exploration; visual assessment unclear; observed outcome unavailable; 86 behaviour transitions Justification: 1 assessed behaviour selection(s) were appropriate, but 85 selection(s) lack independent assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=1/86 behavior-transition observations; 0 paired windows Priority: no priority finding.
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 271 confirmed inputs Justification: 271 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Effective):** progress -0.076 after linked behaviour; indicator battery Justification: 38 objective reward(s) were attributed with 381 valid indicator measurement(s). Priority: no priority finding.
- **G6 — Learning and adaptation (Degraded):** objective learning 37 applied updates (attributed_reward_not_applied); 21 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Justification: Objective learning was applied and 21 later behaviour change(s) were observed, but their causal link is unproven. Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection. Evidence: b66f4e02d9e840308d6fef167f91dc53, 42d95939561d4a20a03382ff0c220e61, df13262fb68f48929c79a6488c32e38f, f8272db06ae541d1bdd517df4b883326, 9d4e8fd01d5e4cac93d2f25fe5acd37c.
- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 686eaed469ec428382f6c16dd7b5b417, 9eeaa975d55149bc90b8e6391e2768e1, 165104cfddff4ed3898292d23bd43e3d, 6ad059f0886b4acbbbc6a882541f72d4.

### Confirmed root causes and recommended corrections

- **V8.8.9-T05 [G3, G4, G5, G6]**: Asynchronous tactical responses commonly completed after the decision for their source observation had already been made. The trace establishes this ordering for the cited examples, but does not establish why no later arbitration selected any response or whether any response remained fresh and applicable then. Overall cause remains partially unresolved. Correction: Preserve and expose response source-observation ID, response completion time, expiry, and the arbitration observation ID. At arbitration, explicitly reject and trace a response if its source observation is no longer the current observation or if its candidate is no longer in the current candidate set; otherwise pass the still-fresh candidate into the selector. If recommendations are intended to affect a later observation, define and validate a bounded freshness policy against current scene/objective and candidate identity rather than applying stale source-frame state implicitly.
- **V887-01 [G5, G6]**: The specific defect is missing temporal predecessor provenance for a classified reward change. The event records a transition and links it to an attributed CPU execution, but omits the observation that established the prior `false` value. The supplied trace does not establish why the predecessor was absent or whether the reward engine lacked a prior confirmed measurement versus failed to propagate it. Correction: At reward-event construction, require a distinct prior observation ID for every non-uncertain change. Populate it from the prior confirmed measurement for the same indicator and lifecycle/scene. If no valid predecessor exists, preserve the measurement as uncertain or suppress the classified change and learning eligibility; emit bounded trace evidence for the rejection reason. Do not infer a predecessor from the action’s pre-action observation unless it actually supplied the previous indicator value.

## Run and benchmark

- **Run:** `V10.2.53` / `20261209_0752`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 40 / 51 registered checks supported by evidence
- **Checklist results:** 36 pass, 3 warning, 1 fail, 6 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
