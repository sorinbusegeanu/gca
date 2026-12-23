# GCA Starter V3.3.6 — Recovery target freshness

## Hypothesis

The strategic recovery click from the V3.3.5 Asteroid run was grounded in the visible Play button but rejected because unrelated background animation made whole-frame OCR freshness fail. Rechecking the unchanged OCR-labeled target should permit the valid click without accepting a changed or ungrounded target.

## Evidence and change

In `v335-20261222_230309-gcastarter`, the source screenshot at observation 24 and later screenshot at observation 108 have whole-frame visual similarity 0.933, below the effective OCR freshness check after local changes. The OCR-recognized Play region is `(0.420625, 0.537, 0.579375, 0.669)`, containing the strategic click `(0.5, 0.63)`. Comparing only that crop gives similarity 0.825, above the existing 0.80 threshold. V3.3.6 uses this target-local validation only for delayed click recommendations with a recognized button region.

## Validation

- Focused Start_Restart, gameplay-script and version-registry tests: 265 passed.
- Matched four-game 100-second run: `v336-20261222_232117-gcastarter`.
- Aggregate normalized score: 0.070890, versus 0.046644 for V3.3.5.
- Per-game raw/normalized: Asteroid Capitalist 330/0.057292; Blarglike 2/0.001110; Cavebots 89/0.148333; Off Line 60/0.076825.
- In Asteroid, strategic recovery selected and physically dispatched a Play click at pixel `(800,600)` around 3.0 s; gameplay actions followed and the run reached a raw best of 330. The postmortem still marks the start unconfirmed and attributes a later score reset to an unresolved lifecycle transition. The click is executed evidence, while recovery success remains uncertain.
- Gameplay score improved in this single run; repeatability is not established.
