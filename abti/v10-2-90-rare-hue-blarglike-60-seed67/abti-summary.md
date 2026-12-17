# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-90-rare-hue-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Ineffective):** player unidentified; tracked no relevant entity roles recorded; 187 meaningful state changes; lifecycle uncertain 21%; identity diagnostics 1206 candidate samples, 145 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was unresolved Justification: Spatial snapshots were recorded without identifying the player or relevant entities. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowDown with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 35 behaviour transitions Justification: 35 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/35 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 5.8s (held-input state must be checked); 204 confirmed inputs Justification: 204 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: df083a3839574d9281f98277707f9269, c5bac0e238c64df1b77d419ec4b3dc16, 74b3175f8f2441b483aa25db7f86772a, 5001c06906e24c90aa495be140a0aba7.
- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 22f6180b512c4135b20a3c7511e76b3a, 435cbde1ff1c48fa913c9ad7859576fd, 667790378d764921ad73a4a72768ddd1, 6a0fdd912ecc45c38f48f1fde583b95c, 4c9b540ddbc6434e87949a93a86c6f88.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 3721e714bc9b4ce3a52162703b90f1d4, 90b1685b6b2941e9a1d3c7809192ccf7, 8491e638149342ff8ba11276338b1a19, 523a4d557a934c6cb8afc3a50b6fbe31.

### Confirmed root causes and recommended corrections

- **blarglike:long_inter_dispatch_gap [G3, G4]** (blarglike:long_inter_dispatch_gap): Repeated lifecycle-owned wait decisions account for the gaps. The trace does not establish why the lifecycle remained in success/uncertain states or whether an alternate executable action should have been selected, so a gameplay defect is not confirmed. Correction: If later evidence confirms these waits suppress a usable gameplay action, change lifecycle handling so prolonged success/uncertain states trigger bounded reassessment and resume eligible CPU action selection after lifecycle ownership is no longer required. Preserve input release on ownership changes.
- **R12-action-accounting [G4]**: `_read_official_run` adds unique completed execution IDs from trace feedback to accepted atomic steps from the official runner. These are overlapping representations of action activity, so the sum double-counts. The aggregate should use trace completion records when present and use accepted steps only as a fallback when completion feedback is unavailable. Correction: In `_read_official_run`, make completed trace execution IDs authoritative whenever action completion feedback exists; use accepted atomic steps only when no completion feedback is available. Keep one documented counting unit for a successfully completed high-level action and do not add both sources.

## Run and benchmark

- **Run:** `V10.2.90-lumine2-cpu-rare-hue-proposals` / `v10-2-90-rare-hue-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 22 pass, 0 warning, 2 fail, 9 insufficient evidence, 18 not applicable
- **Model calls:** 53

Check-level details and evidence gaps are in `trace-analysis.md`.
