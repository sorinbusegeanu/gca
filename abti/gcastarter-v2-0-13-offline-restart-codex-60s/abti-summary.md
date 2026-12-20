# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.019206145966709345; coverage: {'scored': 1, 'total': 1}.

### off_line — gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via skip with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 274 behaviour transitions Justification: 274 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/274 behavior-transition observations; 0 paired windows Priority: off_line:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.4s (held-input state must be checked); 1056 confirmed inputs Justification: 1056 physical action(s) were confirmed without recorded execution failures. Priority: off_line:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **off_line:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: f4b9a241b0c9401e8ec487afc8ebf6eb, e4c5069d2c0b45b2b7f1ccbbf828d1e6, 656e6e54640b428f9bf95a392fc87fa5, 76b9106362cb43fb90a85f5a9fc7b1e3, fd20eb4521314a72856b92fe42a2af51.
- **off_line:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 15e9aa18de764704bd0c37944c537c2a, 7fdc496b93f747968678ae11b99de316, 1e4d83bf0848431ba2bfdc5fe69a8001, d3ca5cfb6b3046f49893227ebd5261f0.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V2.0.13-GCA-Starter` / `gcastarter-v2-0-13-offline-restart-codex-60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.019206145966709345
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 1 warning, 1 fail, 8 insufficient evidence, 20 not applicable
- **Model calls:** 1

Check-level details and evidence gaps are in `trace-analysis.md`.
