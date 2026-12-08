# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2037_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend through the turn-based dungeon by gathering nutrients and reaching the stairs before the battery  in 6.5s; refined to Descend through the turn-based dungeon by gathering nut for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked resource; 479 meaningful state changes; lifecycle uncertain 19%; identity diagnostics 1767 candidate samples, 233 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 35 behaviour transitions Justification: 35 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/selected/dispatched/progress=0/0/0/0 Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure), blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 172 confirmed inputs Justification: 172 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Ineffective):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 0 valid of 4 attempted indicator measurements (0 unchanged); pipeline stopped at measurement_applicability_or_extraction; findings blarglike:no_valid_objective_measurements Justification: 4 indicator measurement attempt(s) produced no valid measurement. Priority: blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (blocked_by_g5_evidence); 12 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 4c74f3d6c16548bdaee31bd364f7e93e, d807804242384c9bb53e29ee73930a3b, 92d7b73785d24fa29e89f24249aa0bdc, 0dd528a70633410eb33e87edfee0d762.
- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: f92614f6981741308f9098a9fce62c70, faeefb48b1cb49d58eb9da77cd3a05ee, 8b5bc0ee961a46429bd352ce87e0aa85, 49a568eaefc143d99ace5beb165f366f, d1bb235e0b454414a762b32a75df9ef2.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: no event refs.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 314a7801030342758419563f6b80990b, 1b96e6b707b84221ab81ea01200d57d1, 3a70a223769e4f32b2af5e49104d9a87, 0ae142bf8217425fb1464df0df92ff2c.

### Confirmed root causes and recommended corrections

- **V889-03 [G1, G2, G5, G6]** (blarglike:player_identity_unresolved, blarglike:no_valid_objective_measurements): The immediate skip cause is confirmed: ObjectiveRewardEngine._applicability_reason rejected every indicator because their applicability allows only active, while the observation was classified success. This investigation cannot establish whether success was a correct terminal state: lifecycle evidence earlier reports OCR text “MISSION SUCCESS” from observation gga-1:blarglike:264, while the supplied screenshot for observation 408 shows active gameplay. No screenshot for observation 840 was among the referenced screenshots, so whether a fresh active visual measurement opportunity existed at 840 remains unresolved. Screenshot 408 supports the indicator definitions but is not evidence of a fresh post-registration measurement opportunity. Correction: First verify lifecycle classification against the exact screenshot for observation 840 and its source evidence. If it shows active gameplay, correct the lifecycle recognition/state persistence path so active-only indicators are not suppressed by stale or false success evidence. If it shows a terminal success screen, the lifecycle gate is behaving as configured; then retain the skip and ensure a fresh measurement is attempted during the last active observation after registration, if that observation is available to the engine. Do not relax active-only applicability without that evidence.

## Run and benchmark

- **Run:** `V10.2.32` / `20261208_2037`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 29 pass, 3 warning, 2 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.
