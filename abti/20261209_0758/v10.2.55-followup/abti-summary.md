# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0758_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend to lower floors by reaching the stairs before the battery runs out, while gathering nutrients to  in 10.6s; refined to Descend to lower floors by reaching the stairs before t for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:ef590a1dd9:player_bot:1; tracked player, resource; 370 meaningful state changes; lifecycle uncertain 15%; identity diagnostics 1761 candidate samples, 233 input-correlated, semantic claims 23 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 66 behaviour transitions Justification: 6 of 8 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=46/10/10/36/0; independent visual behavior review=8/66 behavior-transition observations; 20 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 181 confirmed inputs Justification: 181 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Effective):** progress -0.39999999999999997 after linked behaviour; indicator battery Justification: 4 objective reward(s) were attributed with 102 valid indicator measurement(s). Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence).
- **G6 — Learning and adaptation (Degraded):** objective learning 4 applied updates (updated); 28 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was applied and 28 later behaviour change(s) were observed, but their causal link is unproven. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 0ab7f3096a844e74be3de19723c7ab2f, d85950d97fbe4fc78193bd318241a0be, 7b80089adacf4dd5bf8736b5cf672d55, 8c717c43d633455e9b185e50156ac650, 8c21b555780f4cd390b08693c46396fc.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 9570aaafb447411b9ee3de47d7676c43, f4f267be293747adb8ebb989c654021d, a8009cd2d9fc47c0a2240f7ba3835e5d, a4314c692dcf47e8b68e9c3d91b51a99, 19d868f1a9b34b4f9c84d8526cb4b075.

### Confirmed root causes and recommended corrections

- **R-09 [G4, G5]**: Previously established: The reported gap is a terminal-state interval mislabeled as action starvation. The lifecycle manager identified success, and lifecycle ownership suppressed ordinary CPU proposals. The displayed terminal screen confirms that success detection was appropriate for this episode. The evidence does not establish why the success transition first occurred, and that is not needed to answer why dispatch did not resume.

Latest investigation: Dispatch did not resume because the lifecycle manager continued to own execution after recognizing terminal success. The reported action-starvation failure is a checker false positive: `episode_runtime` in `tools/abti/runtime_evidence.py` counts valid, undispatched proposals during lifecycle-owned intervals without excluding terminal success/failure states; `tools/abti/checks.py` then reports those intervals in R-09 and R-10. Correction: Previously established: Correct the R-09/R-10 investigation logic so an interval beginning with an authoritative `success` or `failure` lifecycle state is not counted as unexplained action starvation. Preserve the lifecycle stop behavior; if terminal classification is later challenged, investigate that separately with the transition’s source screenshot and evidence.

Latest investigation: Update starvation interval classification so intervals beginning in authoritative terminal lifecycle states (`success` or `failure`) are not reported as unexplained action starvation or unresolved lifecycle ownership. Preserve reporting for prolonged no-dispatch intervals while the lifecycle is active or otherwise unresolved.
- **blarglike:reusable_behavior_effect_unverified [G2, G3, G5, G6]**: Previously established: Unresolved for target identity accuracy and aggregate behavior effectiveness. The candidate records carry target track IDs, but the inspected evidence does not link those IDs to verified target positions across pre/post observations. A specific follow-target dispatch at :612 was followed by a wall-collision message and no visible objective increase; the available evidence cannot establish causality or generalize that outcome to the other dispatched behaviors.

Latest investigation: Unresolved for target identity accuracy and aggregate behavior effectiveness. The executor checks target entity type, track ID, confidence, missed observations, and freshness before generating follow/intercept steps, but the evidence does not establish that the selected tracks accurately identify the intended targets or that dispatched movement produces progress. A specific follow_target movement at :612 was blocked during the observed interval; causality remains unresolved. Correction: Previously established: For follow_target and intercept_target, validate that the current target track is fresh and that the proposed movement has a traversable route before dispatch; otherwise select a reachable target or abstain. Emit bounded trace data linking the target track and position, player position, selected action, dispatch, subsequent track state, and any objective progress/failure outcome. Preserve uncertainty when no progress signal is available.

Latest investigation: For follow_target and intercept_target, validate that the target track is fresh and semantically supported, then check whether the proposed short movement is traversable before dispatch. Replan toward an observed reachable route or abstain when blocked. Record bounded candidate/trial-correlated evidence for target and player positions before and after dispatch, action execution, and any measurable objective progress, failure, or unresolved result. Do not infer progress from dispatch alone.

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
