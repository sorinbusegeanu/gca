# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261217_0749_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowDown with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 94 behaviour transitions Justification: 94 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/94 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 4.2s (held-input state must be checked); 556 confirmed inputs Justification: 556 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 6e65a5ac6b1e4dd39bf7c7adf1e94e87, 9d69ad293fc34264852f629619528234, 074ca6d5b6c74729aa45396966f92ba0, 03fd270d5d8f489d922cd4eb477573b6.

### Confirmed root causes and recommended corrections

- **V81-05 [G2, G4]** (blarglike:visual_quality_not_assessed): The episode confirms an active gameplay recognition failure or failure to propagate confirmed state: state remains unknown even at a visually active late observation. It also lacks the lifecycle evidence events that would expose confirmation gate outcomes. In the current source, `VisualLifecycleManager.observe` is invoked in `harnesses/hybrid.py` within lifecycle evaluation, and `lifecycle.evidence` is emitted when there is a transition, positive gameplay evidence, a visual match, or a non-active state (`harnesses/hybrid.py`, lifecycle evaluation and trace emission around lines 4750–4855). Since the decision trace reports unknown but none of those evidence events appear, the artifact cannot establish which gate rejected confirmation or whether this benchmark process followed the inspected source revision. Episode metadata identifies harness commit `5069720c6bd5b522081fedc2257be4952b14ae92`; the checked-out source revision was not verified against that commit. Therefore the precise defect versus runtime/source mismatch remains unresolved. Correction: Compare the artifact’s recorded harness commit with the source used for the run. In the matching revision, ensure every lifecycle evaluation on the enabled GameScaling path records bounded `lifecycle.evidence` including state, observation ID, confirmation gates, and rejection gates. Then correct the gate shown to block confirmation: fresh positive gameplay evidence should yield active state; stale, uncertain, or title evidence should remain non-active without hiding the reason. Preserve CPU decision fallback while state is unknown.
- **blarglike:visual_quality_not_assessed [G2, G4]**: The requested reusable-behavior assessment cannot be made for this run because the capability was disabled and no reusable-behavior candidates or decision windows were recorded. Trace evidence does retain a CPU-arbitration action window with exact IDs and paired screenshots, but that is not evidence of reusable-behavior selection or execution. Correction: For runs where reusable behaviors are enabled, persist a bounded, authoritative behavior-window record that links the selected behavior/candidate, decision and source observation IDs, arbitration result, execution ID and physical dispatch, execution feedback, and exact pre-action and post-action screenshot references. Preserve explicit capability-disabled and zero-opportunity cases as not assessable rather than treating generic CPU actions as behaviors.

## Run and benchmark

- **Run:** `V10.2.96-gamescaling-direct-fresh-proposals` / `20261217_0749`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 21 / 51 registered checks supported by evidence
- **Checklist results:** 20 pass, 1 warning, 0 fail, 12 insufficient evidence, 18 not applicable
- **Model calls:** 0

Check-level details and evidence gaps are in `trace-analysis.md`.
