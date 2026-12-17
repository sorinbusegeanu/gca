# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-94-restartable-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:2700; tracked no relevant entity roles recorded; 201 meaningful state changes; lifecycle uncertain 15%; identity diagnostics 1320 candidate samples, 192 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: Usable player localization was available in 3% of active-gameplay spatial updates (6/220); a latest position alone does not establish sustained localization. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowLeft with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 22 behaviour transitions Justification: 22 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/22 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.4s (held-input state must be checked); 224 confirmed inputs Justification: 224 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 365a4b7eebc742519b801707e9854e64, 53eb6f50ac674e2ebe1a0a2d5b01e834, dcb9cf70188d49288e54bd136e00c744, 60c3e3fbb6b8401ab958f088743cffe9, ac43cc01368242048931a5c05f698118.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 03921dddb62349a3bdaa3fd841c8f7e9, 6e782e93627b42fba9ec77de6aadfee7, 7b4d3df59f304fcfb711d068139f0e80, d7c86fbf285d4e0f8ba9d0330da6b57a.

### Confirmed root causes and recommended corrections

- **V10294-01 [G4]** (blarglike:long_inter_dispatch_gap): Partially resolved. The timeout path produces a wait decision that requests input release while held-input state is unconfirmed. However, CPU arbitration and physical dispatch continue around all three timeout observations. This evidence does not identify why the reported long gaps occur or prove that the timeout fallback caused them. Correction: For a future corrective change, preserve the timeout and fallback decision as distinct trace outcomes, and record whether any confirmed input was held immediately before and after fallback. Correlate each timeout observation with the next and previous physical dispatch IDs and timestamps so a gap can be attributed to timeout, arbitration, execution, or ordinary dispatch cadence. Do not change runtime behavior based on this evidence alone.

## Run and benchmark

- **Run:** `V10.2.94-lumine2-cpu-restartable-attempt-lifecycle` / `v10-2-94-restartable-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 0 warning, 2 fail, 10 insufficient evidence, 18 not applicable
- **Model calls:** 53

Check-level details and evidence gaps are in `trace-analysis.md`.
