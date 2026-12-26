# GCA Starter V3.4.13 — lifecycle OCR noise token

## Hypothesis

The baseline Blarglike terminal screen was misclassified because PP-OCR inserted a one-character token between the words of a recognized completion phrase. Allowing one short inserted OCR token in lifecycle phrase matching should restore lifecycle recovery on the next opportunity without changing game-specific strategy.

## Evidence

V3.4.12 baseline run 1, `data/experiments/v3412-20261225_211820-gcastarter/`, scored raw 130 / normalized 0.022569 on Asteroid Capitalist, raw 1 / 0.0 on Blarglike, raw 158 / 0.263333 on Cavebots, and raw 46 / 0.058899 on Off Line; official unweighted aggregate 0.0862004. Blarglike observation `gga-1:blarglike:2880` at 144 seconds visibly showed `MISSION SUCCESS — Press R to restart`, while assembled OCR text contained `MI8SION H SUcCESs Press 2 tD rastar`. Lifecycle remained active and movement continued through the remainder of the episode. Full four-game assessment: `data/experiments/v3412-20261225_211820-gcastarter/gameplay_assessment.md`.

## Change

V3.4.13 allows a single OCR token of at most two alphanumeric characters to be skipped while matching all expected lifecycle phrase words in order. It keeps the existing per-word edit bound and fused-token matching. No game-specific phrase or strategy was added.

## Validation and benchmark

The new regression failed before the change (`unknown`) and passes after it (`restart`). Focused lifecycle/version test results and the matched four-game candidate benchmark will be appended after validation. Gameplay effect remains unvalidated until the candidate run completes.

The exact 300-second four-game candidate run completed with seed 67. Scores were Asteroid Capitalist raw 350 / 0.060764, Blarglike raw 1 / 0, Cavebots raw 162 / 0.270000, and Off Line raw 46 / 0.058899; aggregate 0.097416. The V3.4.12 baseline scores were 130 / 0.022569, 1 / 0, 158 / 0.263333 and 46 / 0.058899; aggregate 0.086200. The deterministic comparison is inconclusive with one run per version. Blarglike trace confirms `restart` at observation `gga-1:blarglike:2652` (132.6 s) and confirmed recovery at 164.2 s; score remains 1 after restart. Full integrated assessment: `data/experiments/v3413-20261225_215426-gcastarter/gameplay_assessment.md`. No score improvement is claimed. V3.4.13 is provisionally retained as current working because the confirmed lifecycle correction was exercised; V3.4.12 remains best-performing reference until matched measurements establish otherwise.

Focused lifecycle/version tests passed (95). Full suite: 2,551 passed, 14 skipped due unavailable retained evidence or optional local resources.
