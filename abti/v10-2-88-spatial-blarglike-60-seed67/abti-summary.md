# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-88-spatial-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player cpu-provisional:gga-1:blarglike:1716; tracked no relevant entity roles recorded; 185 meaningful state changes; lifecycle uncertain 20%; identity diagnostics 1743 candidate samples, 139 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: Usable player localization was available in 0% of active-gameplay spatial updates (1/291); a latest position alone does not establish sustained localization. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowDown with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 16 behaviour transitions Justification: 16 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/16 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 5.8s (held-input state must be checked); 208 confirmed inputs Justification: 208 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 4dcd36d1240345d2a76e7e7b33cccffb, 0b1258b5e2744cffa5752bb8d72efa92, 8440013aa5774439a12429e74960e121, de84df7c5e4d4096a1670be1d800c978, 6f7004af10044fff901158c6e65b6114.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 3c3a12a442cf421b839abd4bcf96d0ef, fe101cd063a9457e9702a2485f965cd0, d5bda2abf4c347a08de5a2d6a66bf217, edc21ddf8bf34f64ab543b5c7d0c7690.

### Confirmed root causes and recommended corrections

- **V889-04 [G4]** (blarglike:long_inter_dispatch_gap): The compared values count different things. `effective_actions` counts successful low-level executor commands, while `selected_action_decisions` counts decisions and `completed_actions` counts feedback trace events. Thus 583 is not expected to equal either 292 or 291. The source establishes the metric producer and its counting rule. The supplied evidence does not identify which 292 of the 583 command completions lack a corresponding feedback event, or whether feedback is intentionally emitted at a different granularity; the detailed mismatch remains unresolved. Correction: Use an explicit shared counting unit and execution identity for accounting: either report effective actions as completed executor commands and compare it to command-completion records, or derive a separately named decision-level count from feedback. Ensure every successful executor command has one authoritative completion event carrying its command ID and parent decision/execution ID, including wait and multi-command programs; preserve physical dispatch as a separate measure.

## Run and benchmark

- **Run:** `V10.2.88-lumine2-cpu-spatial-feedback` / `v10-2-88-spatial-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 0 warning, 2 fail, 10 insufficient evidence, 18 not applicable
- **Model calls:** 39

Check-level details and evidence gaps are in `trace-analysis.md`.
