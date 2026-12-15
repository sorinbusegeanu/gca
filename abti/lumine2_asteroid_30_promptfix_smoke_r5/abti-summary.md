# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — lumine2_asteroid_30_promptfix_smoke_r5_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 42 behaviour transitions Justification: 42 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/42 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 9.8s (held-input state must be checked); 146 confirmed inputs Justification: 146 physical action(s) were confirmed without recorded execution failures. Priority: asteroid_capitalist:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 371ed9b92d184b5e9b339df38d2b510b, de351883f06542a5a2bf7ac3fc8c7e18, ad0aec093b2e4acf9f776548ba252df1, 4833b2bfc3554207b3ed932427eb6bd2, f9987a4491be4a25a415ec873c4a3d2b.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 287c1d697bd545439fd0e20294baf2a8, 42bf739cf3604e5fa87b54150f829305, 3bfec67d899e46dbb5496c85952d24cc, 31ac827ed135474896c58b3fb8e49f5f.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.71-lumine2` / `lumine2_asteroid_30_promptfix_smoke_r5`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 18 / 51 registered checks supported by evidence
- **Checklist results:** 17 pass, 0 warning, 1 fail, 13 insufficient evidence, 20 not applicable
- **Model calls:** 69

Check-level details and evidence gaps are in `trace-analysis.md`.
