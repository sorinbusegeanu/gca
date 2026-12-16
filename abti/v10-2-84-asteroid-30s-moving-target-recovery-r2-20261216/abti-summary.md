# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked no relevant entity roles recorded; 3 meaningful state changes; lifecycle uncertain 77%; weakness: no spatial snapshots were recorded Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: asteroid_capitalist:lifecycle_uncertainty (medium; observed_weakness).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 52 behaviour transitions Justification: 52 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/52 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 10.8s (held-input state must be checked); 27 confirmed inputs Justification: 27 physical action(s) were confirmed without recorded execution failures. Priority: asteroid_capitalist:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:lifecycle_uncertainty [G2; high_potential]:** Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation. Evidence: fd0d1952d98946dabda350eff1398ec3.
- **asteroid_capitalist:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 21d3bc57a2194c019a9eb1e77bfbd709, 856eb58fc0ac4d98bcdfab08b251999a, 31d4b417f5744074b0e4083daa3b9e6d, cc596446dedf4899b3c9c9eb670fe867.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: e305fdd8f5c946289d52e1172a21c615, ffc5c19ce9954826b0e355b2e54e21b5, 57d0c8e1a4c84cd49234b44736ea0904, ccd5993a2c794d74941f90055921f1d9.

### Confirmed root causes and recommended corrections

- **R-12 [G4]**: R-12 contains an invalid cross-unit comparison: tools.abti.checks.run_checks compares effective action totals and raw completed feedback record counts against selected non-skip decision count. tools.abti.runtime_evidence.episode_runtime defines completed_actions as the number of completed feedback records, while the benchmark's effective_actions uses a different aggregation. The evidence supports a defect in the R-12 comparison logic. It does not establish that executions were duplicated in the runtime or attributed to unselected decisions; the aggregate totals alone cannot prove either. Correction: Change R-12 to compare like units with explicit provenance. Count completed executions by unique execution_id and terminal state, treating running updates as nonterminal and repeated updates as one execution. Keep effective action commands, selected decisions, physical dispatches, and program completions as separate measures; do not fail merely because one measure exceeds another unless the trace establishes an invalid correlation or duplicate terminal completion. Label unavailable reconciliation evidence as insufficient rather than faulty.
- **asteroid_capitalist:long_inter_dispatch_gap [G4]**: Unresolved. The evidence does not confirm continuous held input across either long interval. The 200ms key sequence plus empty-key release step indicates the intended action is brief, but the trace lacks an authoritative per-input held/released timeline. Decision/dispatch responsibility also cannot be assigned: there are long stretches with no recorded `agent.decision` events, and supplied lifecycle telemetry is absent (R-07 and R-11 insufficient evidence). Correction: Add authoritative bounded input-state evidence at the runtime boundary: record confirmed key/button down and up transitions with execution ID, observation ID, monotonic time, and held-state snapshot. Record decision scheduling/selection and dispatch suppression or rejection reasons over the same interval. Once evidence identifies a stage, correct that stage to preserve an intended action only for its declared duration and promptly dispatch an eligible replacement action; do not infer a need to extend holds from dispatch gaps alone.

## Run and benchmark

- **Run:** `V10.2.84-lumine2-gameplay-recovery` / `v10-2-84-asteroid-30s-moving-target-recovery-r2-20261216`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 19 / 51 registered checks supported by evidence
- **Checklist results:** 16 pass, 0 warning, 3 fail, 12 insufficient evidence, 20 not applicable
- **Model calls:** 16

Check-level details and evidence gaps are in `trace-analysis.md`.
