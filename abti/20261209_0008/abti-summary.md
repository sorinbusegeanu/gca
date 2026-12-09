# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0022197558268590455; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0008_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, collect nutrients from flowers and batteries, and reach the stairs down  in 8.2s; refined to Traverse the turn-based dungeon, gather nutrients from  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:dd9ce75da1:yellow_robot:1; tracked player, resource, threat; 488 meaningful state changes; lifecycle uncertain 17%; identity diagnostics 1767 candidate samples, 245 input-correlated, semantic claims 28 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 76 behaviour transitions Justification: All 1 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=100/14/14/36/0; independent visual behavior review=1/76 behavior-transition observations; 15 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 199 confirmed inputs Justification: 199 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Ineffective):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 0 valid of 4 attempted indicator measurements (0 unchanged); pipeline stopped at measurement_applicability_or_extraction; findings blarglike:reusable_behavior_effect_unverified, blarglike:no_valid_objective_measurements Justification: 4 indicator measurement attempt(s) produced no valid measurement. Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence), blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (blocked_by_g5_evidence); 29 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: 2b01ee2fa7a540788ecfe70ebc48397a, fc0d54e2321544fa84c18fcc4153392b, 55c2a97de59e4f749ad4c91eee938941, 28c6fbf1b5084abe8a95cd4c757fc5b3, 738d51afa5f94273a245f2f04984a712.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: ed56817278b343d78d92d96423d389f7.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 51364588299f4656a8d7379d10fa09fc, 256538a53f3145649e90fa1f9cca2785, 643ba2193f9d48ba94ed2da7d942adf0, c0cc5114154d40fbb10b81876b7dcd90, 66b39356b2c34ca5ab0c435ab90a559e.

### Confirmed root causes and recommended corrections

- **V102-01 [G4, G5]**: The confirmed starvation gate is lifecycle terminal-state ownership: `LifecycleManager.observe` keeps `control_required` true for a recognized terminal text/visual state even when no lifecycle action is produced, and the hybrid arbitration then suppresses CPU proposals. The five-second ownership watchdog exists, but its timer is reset whenever the evidence cue key changes; that key includes the full OCR text excerpt, so changing OCR output for the same `success` state can renew ownership. The trace confirms repeated success-state ownership and suppression, but does not expose `_ownership_since` or `_ownership_timed_out`, so the specific watchdog-reset path is strongly supported by source and trace, not directly recorded as a runtime field. Correction: Keep the ownership watchdog deadline stable across OCR text variations that classify to the same lifecycle state; reset it only when the semantic lifecycle state or episode/scene changes. Also release lifecycle ownership after the bounded deadline when the terminal state has no executable lifecycle recovery action or pending recovery program. Retain ownership while a validated recovery action is actively executing, and record the watchdog deadline/expiry and release reason in the trace.
- **V102-02 [G2, G3, G5, G6]**: No single implementation defect is established. In harnesses/cpu/adaptive_explorer.py, _score_candidate ranks candidates using objective outcome estimates, exploration, preferences and penalties, but the observed ranking has no explicit target-direction term; both sampled selections have objective_exploitation 0 and exploration_bonus 0.4. This supports a policy-scoring gap as a candidate explanation, while the 5 unassessed dispatches and absent objective outcomes prevent a full dispatch-level conclusion. Dispatch and nonmovement are associated in the two visible windows; they do not prove the behavior alone caused the lack of progress. Correction: Consider extending candidate scoring with a bounded target-direction/path-alignment estimate and updating it from confirmed post-dispatch movement and objective outcomes. Penalize repeated behavior only when the target and movement evidence are fresh and attributable; otherwise retain an inconclusive outcome rather than treating missing progress measurement as failure.

## Run and benchmark

- **Run:** `V10.2.39` / `20261209_0008`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0022197558268590455
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 36 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 4 warning, 2 fail, 10 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.
