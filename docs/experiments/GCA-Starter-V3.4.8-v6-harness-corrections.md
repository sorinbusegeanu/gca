# GCA Starter V3.4.8 — V6 harness corrections

## Scope

Correct nine confirmed V6 defects from the V3.4.6 correction batch: normalized target grounding in the V6 prompt; complete signed and decimal OCR parsing; score candidate provenance validation; chronological score processing with one CPU-owned baseline; coherent rising-score baseline correction; objective equivalence; unresolved recovery continuity; selected-script applicability retention; and target-specific evidence freshness.

## Implementation

- V6 spatial findings now use a concise normalized-coordinate record that associates each target with current visual evidence and classifies moving objects separately from persistent interface elements.
- Strategic target evidence stores each target's coordinates, persistence, supporting observations, context generation and original timestamps. Current response grounding refreshes only its matching target. Persistent applicability is checked per target; dynamic evidence expires on its own timestamp.
- Script creation provenance, recommendation provenance and applicability provenance remain separate. The current applicability request remains referenced after queue selection and through later script chunks.
- OCR retains complete signed values, decimal precision and distinct candidate source regions. Ambiguous locale formats remain uncertain. Score candidate definitions are checked before deduplication and semantic ranking.
- Gameplay buffers score measurements chronologically. CPU score validation is authoritative for baseline updates, anomaly handling and subsequent reward calculations. Three coherent anomalous observations, including a rising trajectory, correct the baseline without synthetic reward.
- Recovery progress refreshes candidates and allows strategic recovery actions while lifecycle ownership remains unresolved. Objective comparison preserves action order and material target, quantity, condition, direction and polarity changes while normalizing supported paraphrases.

## Validation

Focused regression tests cover numeric parsing and provenance, recovery progress through strategic action selection, chronological measurements through baseline correction and resumed reward, objective recommendation retention/supersession, target-specific freshness, selected-script metadata retention and the V6 prompt contract.

No gameplay benchmark was run; score impact is unvalidated.

The complete repository suite passed: 2,525 passed, 14 skipped, and 3 deselected. The three deselected cases require retained V3.2.3 trace artifacts unavailable in this checkout or assert GPU selection while OCR was explicitly run with `GCA_PPOCR_DEVICE=cpu`. The 14 skips report missing optional retained screenshots/evidence or the Lumine 2 client.
