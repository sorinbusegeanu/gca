# GCA Starter V3.4.14 — isolate targeted resource labels

## Hypothesis

A targeted resource OCR crop can span neighboring HUD labels. Parsing every numeric label in that crop assigns a neighboring resource's incorrect value to the crop's named indicator. Restricting a targeted resource region to its named label should preserve current resource evidence and stop cross-indicator contamination.

## Evidence

V3.4.13 run 3 (`data/experiments/v3413-20261225_222304-gcastarter/`) scored Blarglike raw 1 / normalized 0.0. In screenshot `gcastarter_debug/v3413-20261225_222304-gcastarter_r01_02_blarglike_Blarglike: Ascend. Detonate. Bloom./screenshots/gga-1_blarglike_1704.jpg`, the HUD visibly reads `Nutrients: 1`. The full-screen OCR regions include `Nutrients:` and `1`; the targeted Battery region 29 spans `[80,10,400,40]` and returns `Battery:9 / 50 I Nutrients: 11` at confidence 0.9017. The targeted Nutrients region begins at x=400 and returns `Floor: 1 | scor`, missing its label. The active parser accepts the extra `Nutrients: 11` from the Battery crop. This is a confirmed cross-indicator reading defect.

## Change

V3.4.14 restricts the text contribution from each targeted resource region to that region's declared indicator name. Other named resources in the same crop are ignored; their independent full-screen or targeted evidence remains eligible. No game-specific indicator or numeric heuristic is added.

## Validation

A regression combines the visible full-screen value `Nutrients: 1` with a targeted Battery crop containing `Nutrients: 11`; before the correction it returned 11. Focused and complete test results and the matched four-game benchmark will be recorded here. Gameplay score effect remains unvalidated until that run completes.

Focused PP-OCR and version tests passed (93); the full repository suite passed 2,552 tests with 14 skipped because retained evidence or optional local resources were unavailable. The exact matched four-game benchmark is pending. The prior V3.4.13 baseline and repeated candidate scores are preserved; no score improvement is claimed.
