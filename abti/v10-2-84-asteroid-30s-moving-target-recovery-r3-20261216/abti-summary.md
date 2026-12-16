# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — v10-2-84-asteroid-30s-moving-target-recovery-r3-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked no relevant entity roles recorded; 3 meaningful state changes; lifecycle uncertain 77%; weakness: no spatial snapshots were recorded Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: asteroid_capitalist:lifecycle_uncertainty (medium; observed_weakness).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 53 behaviour transitions Justification: 53 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/53 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 10.6s (held-input state must be checked); 27 confirmed inputs Justification: 27 physical action(s) were confirmed without recorded execution failures. Priority: asteroid_capitalist:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:lifecycle_uncertainty [G2; high_potential]:** Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation. Evidence: 91fc11b2ad7446708347d912ea750806.
- **asteroid_capitalist:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: cd09c6552d614534b00505491bb7427c, 0650b2192e27479dbcd6e195e65035a3, ed0fe0d09d10405797d86669ce6dd1c5, ed42cca285464528bb1f5c5de8b2c2ab.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: a6f06dd1d60545499af8d5501e93c6f9, 3143a294845e4319aa987ea0daca40e1, e48c8bf6348c49619202481f8450ba23, 47fcfcfa4220496ebc2181f0662ce3c1.

### Confirmed root causes and recommended corrections

- **V81-02 [G4]** (asteroid_capitalist:visual_quality_not_assessed, asteroid_capitalist:long_inter_dispatch_gap): The first long dispatch gap spans an input that the trace confirms was held: the lifecycle click leaves the left mouse button down, and intervening lifecycle wait decisions have `release_inputs:false`. The recovery takeover eventually dispatches ArrowLeft, but the cited evidence does not show an explicit mouse-up transition at that ownership change. The later recovery dispatch intervals are repeated short 200 ms key actions; they do not establish a continuously held ArrowLeft across the multi-second gaps. The cited decision records contain executable recovery actions, so suppression or a wait decision is not the cause of these particular gaps. Confirmed defect is the lifecycle click's held-button cleanup/ownership transition; attribution of the separate gaps between recovery key taps remains unresolved without release/held-state evidence at their boundaries. Correction: On lifecycle ownership transfer, explicitly release every held key and mouse button before issuing a wait or changing controllers, including the Play-click-to-gameplay transition. Preserve the existing 200 ms recovery hold-and-release sequence. Add bounded trace evidence for the prior and resulting held-input sets and the release dispatch associated with each ownership transition; avoid treating a completed click's `mousedown` feedback as proof that the button is released.
- **V81-05 [G2, G4]** (asteroid_capitalist:lifecycle_uncertainty): The cited event is an initial-state classification, before any lifecycle input was dispatched. It therefore could not have failed post-input confirmation. The screenshot supports a title-screen interpretation, but the trace does not record which initial title/signature/OCR/start-control check ran or why it failed. `_confirm_pending_dispatch` is not the rejecting gate for this event: there was no pending dispatched action to confirm. Root cause for the uncertain classification remains unresolved; the trace’s missing gate diagnostics prevent identifying a specific rejecting initial-state gate. Correction: For initial observations, persist the applicable state-recognition evidence and gate outcomes with the lifecycle transition: whether a title signature, current OCR, or explicit start-control/bootstrap condition was detected, along with source observation and timestamp validity. Keep post-dispatch freshness/confirmation checks separate and only report them when an input has actually been dispatched. Then correct the initial classifier only if replay shows a particular valid title cue was rejected or omitted.

## Run and benchmark

- **Run:** `V10.2.84-lumine2-gameplay-recovery` / `v10-2-84-asteroid-30s-moving-target-recovery-r3-20261216`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 19 / 51 registered checks supported by evidence
- **Checklist results:** 16 pass, 0 warning, 3 fail, 12 insufficient evidence, 20 not applicable
- **Model calls:** 16

Check-level details and evidence gaps are in `trace-analysis.md`.
