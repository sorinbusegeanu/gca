# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v401-blarglike-30s-tesseract_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 130 behaviour transitions Justification: 130 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/130 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 2.8s (held-input state must be checked); 175 confirmed inputs Justification: 175 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: a0e96f16439f4470b2dc2c71ac7f4d95, 3c324407156042478842d806090d8133, 75106f3d977c4a52bca64cf9fc360e08, 7ba5e6e2ddae4cbe935b1e2a227f7572.

### Confirmed root causes and recommended corrections

- **blarglike:action_accounting_mismatch [G4, G5]**: The mismatch is an accounting-unit mismatch, not evidence that 12 benchmark actions were lost. ABTI `episode_runtime` counts every feedback record whose state is `completed` or `complete` as a completed action (`completed_feedback`), while the benchmark effective-action counter is incremented once per successful high-level action passed through `execute_actions`. The benchmark result's 2 matches the supplied 2 completed programs/terminal executions. The supplied evidence does not establish whether the 14 feedback records are lower-level completions, repeated status updates, or another feedback granularity, so their precise relationship to the two high-level commands remains unresolved. Correction: Update R-12 so it does not require equality between benchmark effective high-level action commands and raw completed feedback records. Report both counts with explicit units, and compare only after deduplicating/aggregating feedback by the corresponding high-level execution or parent execution ID. Preserve a fault when a completed high-level execution lacks a matching selected command or when the benchmark counter disagrees with high-level terminal executions. Keep child feedback totals as a separate diagnostic. First confirm the 14 feedback records' execution-ID hierarchy from the referenced trace lines before applying this correction.

## Run and benchmark

- **Run:** `V4.0.1-GCA-Starter` / `v401-blarglike-30s-tesseract`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 2 warning, 1 fail, 7 insufficient evidence, 20 not applicable
- **Model calls:** 3

Check-level details and evidence gaps are in `trace-analysis.md`.
