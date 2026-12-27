# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.003329633740288568; coverage: {'scored': 1, 'total': 1}.

### blarglike — v401-blarglike-30s_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 142 behaviour transitions Justification: 142 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/142 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** no execution failure or long interruption observed; 207 confirmed inputs Justification: 207 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: e69db145bc934562adb0b7f8cc226917, 8cc92a8dcc61403092448540156617e5, 89b6661dde5f4b3e8a5ff9d783ff9517, d1e33797a4a448169be84075c916869b.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V4.0.1-GCA-Starter` / `v401-blarglike-30s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.003329633740288568
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 22 pass, 1 warning, 0 fail, 8 insufficient evidence, 20 not applicable
- **Model calls:** 3

Check-level details and evidence gaps are in `trace-analysis.md`.
