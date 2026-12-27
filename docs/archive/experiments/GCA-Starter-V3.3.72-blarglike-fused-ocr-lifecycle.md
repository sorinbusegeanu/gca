# GCA Starter V3.3.72 — Fused OCR lifecycle phrases

## Evidence and correction

The comparable V3.3.70 Blarglike run scored 1, 2 and 1 (normalized mean
0.000370). Its retained screenshot at `frame-000005796.jpg` visibly contains
`MISSION SUCCESS` and `Press 'R' to restart`. The initial contrast-enhanced replay
returned `MISSIONSUCCESS`, motivating the V3.3.72 matcher change. A later replay
through the actual production PP-OCR worker showed that the standard pass
returned only HUD text and `==`; therefore the regex correction alone did not
fix the runtime recognition failure. V3.3.72 completed two matched 300-second
runs scoring raw 2 and 1 (normalized mean 0.000555), versus baseline mean
0.000370. The comparison retained V3.3.72 without establishing a score gain.

The remaining implementation defect and correction are recorded in the V3.3.73
experiment note.

## Verification

- Added a regression using the fused PP-OCR result and an active HUD; it failed
  before the correction and now expects `restart`.
- Matched 300-second Blarglike benchmark: pending.
- Score impact: unvalidated.
