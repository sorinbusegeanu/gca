# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — v10-2-84-asteroid-grounding-diagnostic-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked no relevant entity roles recorded; 3 meaningful state changes; lifecycle uncertain 77%; weakness: no spatial snapshots were recorded Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: asteroid_capitalist:lifecycle_uncertainty (medium; observed_weakness).
- **G3 — Behaviour selection (Degraded):** selected behaviour not recorded via skip with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 13 behaviour transitions Justification: 1 assessed behaviour selection(s) were appropriate, but 12 selection(s) lack independent assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=1/13 behavior-transition observations; 0 paired windows Priority: no priority finding.
- **G4 — Action execution (Effective):** possible interruption 10.8s (held-input state must be checked); 6 confirmed inputs Justification: 6 physical action(s) were confirmed without recorded execution failures. Priority: asteroid_capitalist:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:lifecycle_uncertainty [G2; high_potential]:** Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation. Evidence: 0acbef593b0c4bb194b409f5f0dd49e7.
- **asteroid_capitalist:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 4d3717fe5e984b188b5c0907fcd030bd, ec87d0ac09214d3083feb9bf6af8b6c5.

### Confirmed root causes and recommended corrections

- **AST-UNCERTAIN-LIFECYCLE [G2, G4]** (asteroid_capitalist:lifecycle_uncertainty): Unresolved. The evidence establishes that positive lifecycle evidence was not accepted despite a frame showing the title screen, but does not identify which freshness or confirmation gate rejected it. The later click is consistent with delayed startup interaction, but the available evidence does not show that the uncertainty state suppressed that action or establish a causal effect. Correction: Add bounded lifecycle diagnostics at the decision boundary that record each confirmation gate’s result and relevant input: frame age and timestamp confidence, episode/scene match, post-dispatch ordering, activity streak, OCR freshness, and stronger terminal evidence. For the retained title-screen frame, identify and correct the first rejecting gate only if the frame meets its intended source and freshness requirements; preserve lifecycle confirmation rather than bypassing it.

## Run and benchmark

- **Run:** `V10.2.84-lumine2-gameplay-recovery` / `v10-2-84-asteroid-grounding-diagnostic-20261216`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 18 / 51 registered checks supported by evidence
- **Checklist results:** 15 pass, 0 warning, 3 fail, 13 insufficient evidence, 20 not applicable
- **Model calls:** 13

Check-level details and evidence gaps are in `trace-analysis.md`.
