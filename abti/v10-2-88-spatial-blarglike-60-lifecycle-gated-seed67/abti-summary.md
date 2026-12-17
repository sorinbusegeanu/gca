# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-88-spatial-blarglike-60-lifecycle-gated-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:2015; tracked no relevant entity roles recorded; 173 meaningful state changes; lifecycle uncertain 20%; identity diagnostics 1218 candidate samples, 116 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: Usable player localization was available in 6% of active-gameplay spatial updates (13/203); a latest position alone does not establish sustained localization. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowDown with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 16 behaviour transitions Justification: 16 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/16 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 5.8s (held-input state must be checked); 207 confirmed inputs Justification: 207 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 0f4fffb838e94ef5b00327d69923818f, 31067a6e5fd542769bdd90799b9b8093, 5949ef277b094155a4a85cbbc6f7afff, cd0f9027dab04e6cb3c08c5467796c7c, 6e434abc284648acb3a89ffe5cdcf017.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 0082f0f0eb7945d4a4ab6abfec080f34, d9670f92c4084e2e9d425082819b94de, 86f4be9b6c614c1fa3c5dd940616dd47, 9d10c74d8777454b93df216075d9b7a9.

### Confirmed root causes and recommended corrections

- **blarglike:action_accounting_mismatch [G4]** (blarglike:long_inter_dispatch_gap): Unresolved. Source semantics and deterministic trace counts confirm the metric is meant to count successful high-level executor completions, but the supplied trace samples and source do not establish the second contribution of 291. The extra amount equals the selected-decision count, but no inspected evidence proves that decisions were added to the completion counter or identifies where that happened. Correction: Instrument the metric boundary with a bounded trace record containing the before/after counter, execution ID, command index, and completion state; reconcile the exported counter against the unique completed high-level execution IDs. Ensure counter initialization and aggregation occur once per episode and count only successful command completions. Do not adjust the counter to force agreement with physical dispatches, since valid commands may complete without physical dispatch.

## Run and benchmark

- **Run:** `V10.2.88-lumine2-cpu-spatial-feedback` / `v10-2-88-spatial-blarglike-60-lifecycle-gated-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 0 warning, 2 fail, 10 insufficient evidence, 18 not applicable
- **Model calls:** 46

Check-level details and evidence gaps are in `trace-analysis.md`.
