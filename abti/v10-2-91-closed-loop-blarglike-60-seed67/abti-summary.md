# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-91-closed-loop-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:2653; tracked no relevant entity roles recorded; 208 meaningful state changes; lifecycle uncertain 8%; identity diagnostics 1404 candidate samples, 207 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: Usable player localization was available in 3% of active-gameplay spatial updates (8/234); a latest position alone does not establish sustained localization. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowLeft with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 19 behaviour transitions Justification: 19 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/19 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.0s (held-input state must be checked); 241 confirmed inputs Justification: 241 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: bfd6467232314283aed7c05ee020e816, 112b0843909e4944ab93d2296f0ef4f3, d0af7410bd9943e586a6ff4999a220ce, 95498e8386b84d659037af93f715794b, dd779df0dc6e4f108758f1b13227184c.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 71f83827e6c2428fa73cce8cec725403, 38f50f136eb344a591d5f990eef3e2f4, 3d967b3af1bf421782abeaf7fb037728, 0368de6d0ae443edbfeb74e594cb2c3e.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.91-lumine2-cpu-closed-loop-feedback` / `v10-2-91-closed-loop-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 0 warning, 2 fail, 10 insufficient evidence, 18 not applicable
- **Model calls:** 63

Check-level details and evidence gaps are in `trace-analysis.md`.
