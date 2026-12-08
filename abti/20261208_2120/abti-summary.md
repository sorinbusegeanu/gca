# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2120_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, gather nutrients from flowers and batteries for power, and reach the sta in 8.4s; refined to Traverse the turn-based dungeon, gather nutrients from  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:0527b2674e:yellow_robot:1; tracked player, resource; 333 meaningful state changes; lifecycle uncertain 11%; identity diagnostics 1758 candidate samples, 124 input-correlated, semantic claims 4 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 54 behaviour transitions Justification: All 1 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/selected/dispatched/progress=5/3/3/0 Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure), blarglike:reusable_behavior_not_selected (medium; observed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 130 confirmed inputs Justification: 130 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Ineffective):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 0 valid of 4 attempted indicator measurements (0 unchanged); pipeline stopped at measurement_applicability_or_extraction; findings blarglike:no_valid_objective_measurements Justification: 4 indicator measurement attempt(s) produced no valid measurement. Priority: blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (blocked_by_g5_evidence); 18 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: c453ba6b1e1e456e94d2e0770dcacd74.
- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: ffb545a966a5407c878057a4986c6286, 66981dc7910146a081a3dc64a1677a1d, af7baec1519d4bd4b7df4caa513c444e, dbf8ad049b9d4e90b3a1562569c525a2, 804c1f558ea5444086c558184aa387ff.
- **blarglike:reusable_behavior_not_selected [G3; high_potential]:** Inspect the candidate score and arbitration chain for applicable reusable behaviors; preserve productive behavior candidates ahead of primitive coverage and record the rejection reason. Evidence: 4f4ecdecd7de40f08787bd890f453284, 80c27d227e8541569288643b8bb34cb8, dec555620a86453c9218fda11ff75fd1, 27a41e1e171843f2b15901b99e5e7658, 845d9584fb5c41d39d0d3b105b6a9a4d.

### Confirmed root causes and recommended corrections

- **V889-03 [G1, G2, G5, G6]** (blarglike:no_valid_objective_measurements): The skips follow an erroneous lifecycle `success` classification. The reward engine intentionally defaults indicators to lifecycle `active` and rejects other states; its applicability gate is behaving as configured. Lifecycle OCR classification accepts the broad standalone `success` regex, and the trace shows that uncertain-timestamp OCR results were repeatedly treated as success despite no positive active confirmation. The exact OCR text for frames 980/992 and a screenshot of observation 1012 are not retained in the supplied evidence, so the specific OCR misread cannot be confirmed. Correction: Require fresh, current-frame, sufficiently specific terminal evidence before accepting OCR-only success, especially when capture timestamps are uncertain; otherwise preserve an uncertain/active-eligible state and allow the existing indicator applicability and extraction path to run. Keep terminal safeguards and explicit skip reasons. Validate extraction independently with an active-play screenshot replay containing visible indicator anchors.
- **V889-05 [G3, G6]** (blarglike:visually_inappropriate_behaviour, blarglike:reusable_behavior_not_selected): The reported failure is a false positive in ABTI’s aggregation, not evidence that reusable behaviors were categorically excluded. `tools/abti/analysis.py::_functional_diagnostics` compares the number of distinct candidate IDs seen in `candidate_available` events with the number of distinct IDs ever seen in `selected` events. Since a selection chooses among multiple eligible alternatives, candidate count exceeding selected count is expected and does not establish a selection defect. The CPU scorer selected a behavior in each cited decision window; alternatives lost on score, including the 0.035 switching cost. Correction: Correct the ABTI finding gate to evaluate candidates per observation and selection opportunity. Do not classify the existence of unselected alternatives as a failure. Emit a finding only when a behavior is shown eligible but no behavior is selected, or when a particular candidate repeatedly loses without a recorded score/arbitration explanation. Include the winner, candidate score, relevant score components and selection rationale in the finding evidence.

## Run and benchmark

- **Run:** `V10.2.37` / `20261208_2120`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 2 warning, 2 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
