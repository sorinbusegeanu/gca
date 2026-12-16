# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.03298611111111111; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — 20261216_1707_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked no relevant entity roles recorded; 3 meaningful state changes; lifecycle uncertain 7%; weakness: no spatial snapshots were recorded Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via drag left with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 139 behaviour transitions Justification: 139 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/139 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** no execution failure or long interruption observed; 136 confirmed inputs Justification: 136 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: ae1bc4a499bc47d7a9a0b99165424b14, 30b80f58797a4f039b1d29432779e4ec, 952d4f532b1146dabba20903977b59b8, 6abfc212751c46d2bb3127aba2eecd2c.

### Confirmed root causes and recommended corrections

- **V889-04 [G4, G5]**: Confirmed metric accounting defect in `gca.gga_official_benchmark._read_official_run`: it adds the count of completed execution IDs to the count of successful non-skip/non-sequence steps. The step count can represent the same executions, and the calculation has no identity reconciliation. `tools.abti.runtime_evidence.episode_runtime` independently derives completed executions and selected decisions from trace events; `tools.abti.checks.run_checks` compares these with the reported metric and correctly flags the mismatch. The 12 completions lacking physical dispatch are a distinct reconciliation issue, not the cause of 297. Correction: Use one non-overlapping action identity set when calculating `effective_actions`: count each completed execution once, and count an accepted step only if it cannot be correlated with an already-counted execution. Keep physical dispatch as a separate metric so completed-without-dispatch executions remain visible without inflating action throughput.
- **asteroid_capitalist:visual_quality_not_assessed [G2, G4]**: The 139 count represents ABTI G3 behavior/action transitions built from changes in selected action fields, not confirmed reusable-behavior decisions. The issue evidence conflates generic selected-action transitions with use of the reusable-behaviors capability. The capability is disabled in this run, and no reusable-behavior candidate or lifecycle record is supplied. Correction: Clarify the finding and report wording so generic selected-action transitions are not presented as reusable-behavior selections. Gate reusable-behavior claims and counts on explicit reusable-behavior candidate/selection evidence (for example, candidate IDs and behavior lifecycle events); retain a separate generic action-visual-assessment finding when those decisions lack independent screenshot assessment.

## Run and benchmark

- **Run:** `V10.2.87-lumine2-cpu-shared-candidate-pool` / `20261216_1707`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.03298611111111111
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 21 / 51 registered checks supported by evidence
- **Checklist results:** 20 pass, 0 warning, 1 fail, 10 insufficient evidence, 20 not applicable
- **Model calls:** 20

Check-level details and evidence gaps are in `trace-analysis.md`.
