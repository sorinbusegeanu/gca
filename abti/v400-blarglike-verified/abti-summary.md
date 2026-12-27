# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0022197558268590455; coverage: {'scored': 1, 'total': 1}.

### blarglike — v400-blarglike-verified_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via skip with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 152 behaviour transitions Justification: 152 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/152 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.0s (held-input state must be checked); 220 confirmed inputs Justification: 220 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: cf905fbde62d420d8e637e7851e65099, ad5237abd0c44f38a71bc1e4c63c5b1f, 28f00f4f826246dabf3d3e3445ffd8c1, 3593eca7a0494fb28a8e460d4c27d594, 5a284744beca4e6da7ce6dad9cfac6d0.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 4d9477a6f53e4d7985784c7f1a7cf7ac, 7a5246a0dda54796a7633210f98482ab, 0c74f95696b54f6e9f33aa4e5f456a2f, 93b592f7041542f5a2a6ae6afd52ebae.

### Confirmed root causes and recommended corrections

- **benchmark:V4.0.0-GCA-Starter:action_accounting [G4]**: ABTI aggregation counts every `action.execution_feedback` record whose state is completed, including the adapter’s accepted no-input completion sentinel for a skip. This is an aggregation mismatch: the event is not a duplicate selected action or evidence of an extra physical completion. Correction: Adjust action accounting to count completed actionable executions separately from accepted no-input completions. Exclude feedback with `actual_input=false` and no execution ID from the completed-action total used for selected-action reconciliation; retain it in a separately named no-input completion count so the trace remains represented.

## Run and benchmark

- **Run:** `V4.0.0-GCA-Starter` / `v400-blarglike-verified`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0022197558268590455
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 19 pass, 2 warning, 3 fail, 7 insufficient evidence, 20 not applicable
- **Model calls:** 22

Check-level details and evidence gaps are in `trace-analysis.md`.
