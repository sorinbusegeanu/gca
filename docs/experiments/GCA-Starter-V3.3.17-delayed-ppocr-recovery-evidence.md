# GCA Starter V3.3.17 — Delayed PP-OCR recovery evidence

## Evidence and hypothesis

The V3.3.16 debug run `v3316-20261223_023237-gcastarter` retained an Asteroid Capitalist results screen at observation `gga-1:asteroid_capitalist:1712`. PP-OCR recognized the screen as `restart`, identified `PLAY`, and localized its button region. The lifecycle check had already run for that observation. On the next observation, the full-frame similarity check rejected the delayed result although recovery evidence should remain usable when the same labeled target is still present.

V3.3.17 accepts delayed PP-OCR `start`/`restart` evidence only when the recognized button coordinate is inside a labeled button region and that region still matches between the source and current screenshot. If the button region changes, the delayed evidence remains rejected. This reuses the existing target-local recovery validation; it does not relax evidence freshness for generic active-state OCR.

## Validation

- Added regressions for a changed background with an unchanged labeled Play button and for a changed button. Expected acceptance/rejection passed.
- Focused Start_Restart selection: pending.
- Comparable four-game 100-second gameplay score: pending.
- The V3.3.16 debug run scored aggregate normalized 0.081262; this is the pre-change comparison for V3.3.17.

## Corrected V3.3.17 gameplay validation

The first V3.3.17 run `v3317-20261223_024658-gcastarter` scored 0.070712, but exposed an integration gap: the gameplay freshness helper rejected the delayed OCR record before Start_Restart could apply the target-local check. The upstream freshness gate was corrected and exercised in the next run, `v3317-20261223_025923-gcastarter`: Asteroid 500 (0.086806), Blarglike 2 (0.001110), Cavebots 99 (0.165000), Off Line 53 (0.067862), aggregate 0.080194. Its Asteroid trace confirms recovery ownership, a grounded Play click, physical completion and active gameplay at 87.2s after recovery began at 85.4s (1.8s). Compared with V3.3.16's debug run at 0.081262, the overall score is lower by 0.001068; the lifecycle correction is validated, but score improvement is not.
