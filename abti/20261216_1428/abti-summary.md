# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — 20261216_1428_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked no relevant entity roles recorded; 3 meaningful state changes; lifecycle uncertain 75%; weakness: no spatial snapshots were recorded Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: asteroid_capitalist:lifecycle_uncertainty (medium; observed_weakness).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via wait with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 3 behaviour transitions Justification: 3 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/3 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** no execution failure or long interruption observed; 1 confirmed inputs Justification: 1 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:lifecycle_uncertainty [G2; high_potential]:** Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation. Evidence: 4b84b27e8cf64f438bfaf59c0e0a9a2a.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: daa6bb762ab449eca10f2c5581f91cfc, a76ed50002884da6be6e407f7fd7fd5c, 0c3e016b907f4fcd974b6394829ce4ee.

### Confirmed root causes and recommended corrections

- **V889-02 [G2, G4]** (asteroid_capitalist:lifecycle_uncertainty): Confirmed for the exact V10.2.80 run: lifecycle was disabled in the profile. Independently, the exact committed OCR crop omitted the visible Play control and nearby instructions, so Play localization could not use the generic control-instruction context. The visible Play control and instruction text are confirmed by the retained initial screenshot. No exact post-transition screenshot evidence establishes that the later active transition was visually correct. Correction: For standalone Lumine, route decisions through lifecycle ownership and enable visual lifecycle assessment. Extend the OCR crop to include the complete Play control and its nearby instructions, then require a fresh, source-valid post-input observation to confirm the active transition before handing gameplay to Lumine. Keep bounded retries and input release behavior. The current working tree appears to contain changes in this direction, but this investigation did not execute or validate them.
- **NEW-02 [G2, G3, G4]** (asteroid_capitalist:lifecycle_uncertainty, asteroid_capitalist:visual_quality_not_assessed): The issue is an evidence-window coverage gap, not an observed reusable-behavior selection/arbitration failure: this trace has no reusable-behavior candidate or selection events to reconcile for these transitions. The transition at observation 52 is additionally obscured by a runtime failure. Exact screenshots exist for frames 4, 40, 44, and 48, but no retained screenshot is evidenced for observation 52; therefore a complete exact pre/post pair for the final transition cannot be confirmed. Correction: For visual assessment, create a bounded window per lifecycle transition, including transitions with no reusable candidate. Link each window to candidate-pool evidence when present, otherwise record explicit `no candidate observed`; correlate CPU selection, final arbitration, physical dispatch, and outcome independently. Retain exact pre-action and post-action screenshots where available and emit an explicit missing-frame reason where not. Keep the observation-52 runtime failure visible as a failed decision rather than inferring arbitration or dispatch.
- **V889-04 [G4, G5]** (asteroid_capitalist:visual_quality_not_assessed): Confirmed aggregation defect: `_read_official_run` adds completed execution IDs and accepted atomic steps without deduplicating the same high-level action across those sources. The indexed sample confirms both sources can describe one selected action. The indexed totals show the two 12-count terms produce 24. The one physical dispatch is a separate measure and is not the source of the doubling. Correction: Count each completed high-level action once. Reconcile accepted runner steps with completion events by a shared execution/decision identifier where available; otherwise use one authoritative source for the action class rather than summing overlapping counters. Keep physical dispatches, completions, and selected decisions as separate reported measures.

## Run and benchmark

- **Run:** `V10.2.80` / `20261216_1428`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 17 / 51 registered checks supported by evidence
- **Checklist results:** 15 pass, 0 warning, 2 fail, 14 insufficient evidence, 20 not applicable
- **Model calls:** 0

Check-level details and evidence gaps are in `trace-analysis.md`.
