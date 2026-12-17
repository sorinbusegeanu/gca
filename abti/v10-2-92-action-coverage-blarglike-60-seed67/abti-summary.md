# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-92-action-coverage-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:676; tracked no relevant entity roles recorded; 63 meaningful state changes; lifecycle uncertain 0%; identity diagnostics 420 candidate samples, 98 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via wait with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 25 behaviour transitions Justification: 25 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/25 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.0s (held-input state must be checked); 73 confirmed inputs Justification: 73 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 5aa24fa9e95b4687bc8d88b17374a5f4, 84e7ad46061c4b3386da2c7ec729ad44, bb789e2201e04b5ea1d60b8dd0db40ed, 52cb7e988d8c43cd8368e7401669d999.

### Confirmed root causes and recommended corrections

- **V10-R12-01 [G4]** (blarglike:visual_quality_not_assessed): Confirmed metric defect: `_read_official_run` adds accepted atomic step records to completed execution IDs, so overlapping commands are counted twice. The 288-action excess matches that added component. The 225 completed executions without physical dispatch are consistent with no-input actions such as `wait`; the indexed wait trace explicitly records `actual_input: false`. The evidence does not establish that every one of the 225 was a wait. Correction: Count effective actions once per successfully completed high-level execution ID, using the authoritative completion feedback. Do not add accepted API step records to that total; if useful, report successful atomic steps as a separate metric. Preserve no-input completions as completed actions while reporting physical dispatch separately.

## Run and benchmark

- **Run:** `V10.2.92-lumine2-cpu-preserved-action-coverage` / `v10-2-92-action-coverage-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 23 pass, 0 warning, 1 fail, 9 insufficient evidence, 18 not applicable
- **Model calls:** 26

Check-level details and evidence gaps are in `trace-analysis.md`.
