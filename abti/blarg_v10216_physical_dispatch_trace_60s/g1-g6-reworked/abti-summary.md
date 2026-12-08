# ABTI Summary

- **Run:** `V10.2.16` / `blarg_v10216_physical_dispatch_trace_60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 37 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 7 warning, 0 fail, 9 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. `Observed` is not a causal score claim; expected impact tiers are qualitative and require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_v10216_physical_dispatch_trace_60s_r01_01_blarglike_blarglike

- **G1 — Objective understanding (observed):** understood validated objective Gather nutrients and batteries, then reach the stairs down before battery runs out. in 35.4s; refined to {'primary': {'text': 'Gather nutrients and batteries, then reach  because Initial state: limited battery and a constrai Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (observed):** player unidentified; tracked resource; 200 meaningful state changes; lifecycle uncertain 21%; weakness: player identity was unresolved Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (observed):** selected produce the documented effect of ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome maximum_duration; 111 behaviour transitions Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (observed):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Priority: no priority finding.
- **G5 — Objective progress (observed):** no behaviour-linked progress observed; 0 valid of 355 attempted indicator measurements; findings blarglike:no_valid_objective_measurements Priority: blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (observed):** objective learning 0 applied updates; 5 observed action-selection changes after learning events; 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: f19e0263047f4105afd17cbf2232ca11, 8e1a44ae83b843999f14080ebb2bf382, eb8ae499ea7342bd9ee42c133c4e2748, f7a1ea62ce254ce3824ae0003b0544fb, 68408cc2e6f641beafaa62d874e45e23.
- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Resolve the linked G5 measurement failure first, then verify that a supported objective reward is attributed to a dispatched behaviour and changes a subsequent learning value or action ranking. Evidence: f19e0263047f4105afd17cbf2232ca11, 8e1a44ae83b843999f14080ebb2bf382, eb8ae499ea7342bd9ee42c133c4e2748, f7a1ea62ce254ce3824ae0003b0544fb, 68408cc2e6f641beafaa62d874e45e23.
- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: d6af5b5f2d0949a7847ede9864bcdb35, 60e4e0277b854746a8b79b62968afd10, 7bc5cb6ac6f84336ba70d2f254bbeba4, 0e3b6576b2db4d93bf298482630c6cc2.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: c43e9c8d9a7247fa91ffdc7738d15e97.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: dc71695b464a4b0f88fe0da4a999ade0, c1fba14cdabd4d5da0cf48983f0481b1, 087ba01018f64bf197d8f6c3509b41f4, 7aed595def6a4b1082b197716523b09f.

### Confirmed root causes and recommended corrections

- **V887-01 [G1, G2, G5, G6]** (blarglike:late_objective_initialization, blarglike:player_identity_unresolved, blarglike:no_valid_objective_measurements, blarglike:objective_learning_not_adapting): The primary measurement failure is in harnesses/rewards.py::_ocr_value: Tesseract TSV columns are indexed incorrectly. TSV column 9 is confidence and column 10 is recognized text, but the code tries to parse fields[10] as confidence and reads recognized text from fields[11]. The float conversion therefore fails for normal TSV rows and no numeric tokens are collected. The separate battery-definition rejection is caused by the response omitting the required target_range; it is not the cause of the three accepted indicators' OCR failures. Correction: Correct _ocr_value to read TSV confidence from fields[9] and text from fields[10], with bounds checks for the TSV row shape. Separately, have objective-definition validation or adaptation reject or repair target_range indicators that lack target_range, or use a supported direction when no range is known. Preserve unknown ranges as unknown rather than inventing a target.
