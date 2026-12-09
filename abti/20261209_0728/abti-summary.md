# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0728_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend to lower dungeon floors by reaching the stairs before the battery runs out, gathering nutrients a in 6.8s; refined to Descend to lower dungeon floors by reaching the stairs  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:2c56ea6d7c:yellow_robot:2; tracked player, resource, threat; 617 meaningful state changes; lifecycle uncertain 26%; identity diagnostics 1763 candidate samples, 345 input-correlated, semantic claims 50 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowUp with target unavailable because recorded score terms: objective_exploitation=-0.3512, exploration; visual assessment unclear; observed outcome unavailable; 66 behaviour transitions Justification: 3 of 5 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=19/7/7/9/0; independent visual behavior review=5/66 behavior-transition observations; 19 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 270 confirmed inputs Justification: 270 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Effective):** progress -0.0014400000000000012 after linked behaviour; indicator battery_remaining Justification: 13 objective reward(s) were attributed with 38 valid indicator measurement(s). Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence).
- **G6 — Learning and adaptation (Degraded):** objective learning 13 applied updates (updated); 17 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was applied and 17 later behaviour change(s) were observed, but their causal link is unproven. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: c72733acc0fc415093fe3f89e3db1e03, 0f609f69d6de458ba66cacdabf3f6d78, dcc9749a3b48485fa5de3253078e5cfe.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 5be296a951fb4ddebe413b039464c8c0, 8458f2108b044749a021e563fd5a5ce7, 06d9e88d60e94cdbab06913438a9eccf, f0ab809a04464afaac5c31bb323e98a0, 5e628a5b4ef84f35ba5681a4cd2211e2.

### Confirmed root causes and recommended corrections

- **V10248-01 [G1, G2, G3, G6]** (blarglike:reusable_behavior_effect_unverified): The handoff is intended to occur in `HybridHarness._advance_lifecycle_entry_objective` after a confirmed transition to active play, with a late-initialization fallback in the strategic update commit path. Candidate construction in `AdaptiveExplorer.update_visual_candidates` reads `_current_objective_id` and `gameplay_context.objective` as supplied and does not independently retire a completed lifecycle entry objective. The trace shows no subsequent objective-state change in the targeted evidence and candidates still use `begin_run`; it does not identify whether lifecycle recognition missed the transition, the late-initialization condition did not run, or a later objective-model merge restored the entry objective. Outcome linkage beyond the cited selection/dispatch windows is also not proven by this targeted inspection. Correction: Make the objective handoff authoritative and monotonic: whenever a validated objective model is committed while the latest same-episode lifecycle state is active, retire a lifecycle-entry intermediate objective before storing or exposing that model. Ensure subsequent objective merges cannot restore a completed entry objective, and pass the resulting current objective ID and text together into candidate generation. Emit trace evidence containing prior/current objective IDs, transition source, and whether a later commit was rejected or normalized.
- **V10248-02 [G3, G5, G6]** (blarglike:reusable_behavior_effect_unverified): Confirmed local defect: a reusable follow_target candidate retained the begin_run/title-screen objective during active gameplay and was selected at observation 624. Broader score-regression cause remains unresolved: the supplied evidence does not establish compatible protocol or trace-linked behavior differences against V10.2 and V10.2.47. Correction: Invalidate or suppress candidates whose objective/lifecycle prerequisites no longer match the current observation. In particular, a begin_run behavior must not remain eligible after active gameplay is visible. Log the prerequisite and rejection reason so stale candidates can be distinguished from valid target following. Compare current and historical runs under a verified compatible protocol before attributing the overall score gap.

## Run and benchmark

- **Run:** `V10.2.48` / `20261209_0728`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 41 / 51 registered checks supported by evidence
- **Checklist results:** 37 pass, 4 warning, 0 fail, 5 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
