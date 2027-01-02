# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.03329065300896287; coverage: {'scored': 1, 'total': 1}.

### off_line — step3-offline-v4_5_160-20270102_r01_01_off_line_off_line

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; lifecycle uncertain 0%; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 599 behaviour transitions Justification: 599 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/599 behavior-transition observations; 0 paired windows Priority: off_line:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** no execution failure or long interruption observed; 412 confirmed inputs Justification: 412 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **off_line:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: b4501ef8c3e64bb3abde585e3cde1a78, e02ad61a3f504d028f2c045ea0d2428f, 87537edf2aa74ff9a861a913de4d57c1, a149d7c1c29c4599a39e5657a1e7c7e0.

### Confirmed root causes and recommended corrections

- **off_line:visual_quality_not_assessed [G2, G3]** (off_line:visual_quality_not_assessed): Unresolved whether reusable behaviors were absent or their availability was not instrumented. The trace and diagnostics establish that no reusable behavior was observed as available, selected, arbitrated, or dispatched. They do not establish that none was actually available. The 599 transitions are primitive Gamescaling decisions and do not demonstrate reusable-behavior quality. Correction: No policy correction is supported by this evidence. For a future investigation, emit a candidate-pool record for every observation, including explicit zero-candidate results, and correlate any available candidate through CPU selection, final arbitration, physical dispatch, and the following observation. Retain exact pre/post screenshots for dispatched candidates.

## Run and benchmark

- **Run:** `V4.5.160-GCA-Starter` / `step3-offline-v4_5_160-20270102`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.03329065300896287
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 21 / 51 registered checks supported by evidence
- **Checklist results:** 20 pass, 0 warning, 1 fail, 10 insufficient evidence, 20 not applicable
- **Model calls:** 0

Check-level details and evidence gaps are in `trace-analysis.md`.
