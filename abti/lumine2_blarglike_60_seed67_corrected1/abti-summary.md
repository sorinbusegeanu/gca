# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — lumine2_blarglike_60_seed67_corrected1_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 25 behaviour transitions Justification: 25 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/25 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 6.8s (held-input state must be checked); 407 confirmed inputs Justification: 407 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: a6e039053e5e49e39aeeb7ff053eb0c9, 8c686a7a32e945b885a9a809af57bed1, 338647a23654427dba8c6c4452021381, 997955dc2a1f47c19393b2736b94b8cb, 7be6a296fd1447b1b099ce0b22ee6cb9.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 9ea3c3da4fd845feaaaef17e2f0c5fc2, 69f3ed9db20d4559bed5daae666006f0, 012b569c83714a7e91d65631cc4e4811, dfd0deb428dd413c83e986fe9e1827b2.

### Confirmed root causes and recommended corrections

- **LUMINE2-01 [G4, G5]** (blarglike:visual_quality_not_assessed, blarglike:long_inter_dispatch_gap): Unresolved. The cited trace confirms a no-input action proposal followed by a long interval without a cited physical dispatch, and shows that the first execution lacked a terminal state in the supplied evidence. It does not establish whether no-input sequences stalled or completed without physical input events, whether timeouts produced fallback actions, what arbitration selected during the interval, or whether held inputs persisted through each gap. Timeout events are observation-correlated, not action-lifecycle-correlated, so the supplied samples cannot link each timeout to an execution. Correction: Keep the issue classified as an investigation until lifecycle evidence identifies the failure path. For a corrective patch, correlate every decision request/timeout with its returned proposal or fallback, arbitration result, execution ID, physical dispatches, terminal state, and held-input snapshot. Ensure no-input sequences have an explicit completed terminal event and that each timed-out decision records whether a fallback was dispatched and what input state it held. Do not infer a gameplay-policy correction from this evidence.

## Run and benchmark

- **Run:** `V10.2.64-lumine2` / `lumine2_blarglike_60_seed67_corrected1`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 18 / 51 registered checks supported by evidence
- **Checklist results:** 15 pass, 0 warning, 3 fail, 13 insufficient evidence, 20 not applicable
- **Model calls:** 127

Check-level details and evidence gaps are in `trace-analysis.md`.
