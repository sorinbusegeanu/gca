# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.058898847631242; coverage: {'scored': 1, 'total': 1}.

### off_line — gcastarter-v2-0-11-offline-restart-60s_r01_01_off_line_off_line

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 299 behaviour transitions Justification: 299 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/299 behavior-transition observations; 0 paired windows Priority: off_line:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 16.4s (held-input state must be checked); 48 confirmed inputs Justification: 48 physical action(s) were confirmed without recorded execution failures. Priority: off_line:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **off_line:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 5f5e62f603824d039421b925bcf2cfff, 7190075b454947f78135d68e6432cc58, 52c792b0a11a44ff8e4507aa2dc57137, 9d36b63076544f998d15921b6b92a224.
- **off_line:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 66c08b926f564848a494fb76a1687396, 3a3f42fa9a7348e0b828b27d5566b855, 98bdff7a354341519707eedd3c43a444, ae3d36df31d848a68529802e62903575.

### Confirmed root causes and recommended corrections

- **off_line:long_inter_dispatch_gap [G4]** (off_line:long_inter_dispatch_gap): The evidence does not establish that a confirmed held action continued across both gaps, nor that the controller failed to dispatch an available action. The first interval is consistent with sustained Space input followed by release at the endpoint. The second has no held key confirmed at either boundary. Since the trace records repeated CPU decisions and completed programs, absence of a physical keydown dispatch alone does not demonstrate a suppressed action. The gap finding may conflate time between physical input events with time without controller execution; whether the second interval included sustained input or idle gameplay remains unresolved. Correction: Keep the investigation open. Improve gap interpretation to correlate physical input transitions with execution start/completion, program duration, and confirmed held-state transitions; classify a controller dispatch failure only when an available executable action has no corresponding execution. Preserve raw inter-dispatch timing as a separate measurement.
- **B-01 [G1–G6]** (off_line:visual_quality_not_assessed): Unresolved whether choosing GameScaling was an intentional model experiment or an unintended configuration override. The artifacts show a consistent GameScaling runtime selection in both benchmark and official-agent configuration, alongside a GPT-6-Luna profile path, but provide no recorded invocation or intent explaining that combination. Correction: Record the effective model/backend selection and the requested profile/override in the run manifest, including the runner invocation or an explicit experiment label. For custom subsets, mark the run as a model experiment when its effective model differs from the registered profile; retain the invalid-for-reference-comparison status unless the registered configuration is actually used.

## Run and benchmark

- **Run:** `V2.0.11-GCA-Starter` / `gcastarter-v2-0-11-offline-restart-60s`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.058898847631242
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 1 warning, 1 fail, 8 insufficient evidence, 20 not applicable
- **Model calls:** 1

Check-level details and evidence gaps are in `trace-analysis.md`.
