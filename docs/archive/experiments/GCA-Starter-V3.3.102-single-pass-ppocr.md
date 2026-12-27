# GCA Starter V3.3.102 — Single-pass PP-OCR lifecycle handling

## Change

Removed contrast-autocontrast OCR retries. Each screenshot now uses one original PP-OCR detection/recognition pass, and the existing per-pass trace records that pass. Added lifecycle recognition for `press torestart` when OCR omits the key between `press` and `to` and fuses `to` with `restart`.

## Evidence and cause

In `v33101-20261224_143048-gcastarter`, original PP-OCR averaged about 143 ms across detection, recognition and extraction. Contrast retries averaged about 469 ms and produced substantially more empty regions. At 32.0, 32.4 and 33.0 seconds, contrast OCR read separate `press` and `torestart!` regions, but lifecycle state was `active`; the retry was therefore discarded.

The parser required either a complete `press <key> to restart` instruction or a recognized standalone restart cue. `torestart` did not match standalone `restart`, and the restart-key expression did not match a missing key. The same combined OCR text contained `score:2`, so active HUD recognition selected `active`. The original pass at 30.6 seconds did recognize standalone `restart!` and classified the screenshot as `restart`.

## Verification

Focused PP-OCR, StartRestart and version suites pass (143 tests). A matched 60-second Blarglike run scored raw 2 / normalized 0.0011099, tying V3.3.101. Its final screenshot visibly contained the terminal message, but original-pass detection returned only the opening `==` region on that line. No recovery opportunity was recorded, so the fused-phrase parser correction was not exercised and did not improve this run's gameplay outcome. Artifact: `data/experiments/v33102-20261224_144530-gcastarter`; assessment: `gameplay_assessment.md`.
