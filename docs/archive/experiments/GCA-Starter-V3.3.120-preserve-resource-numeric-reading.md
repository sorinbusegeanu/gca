# GCA Starter V3.3.120 — preserve numeric resource readings

## Hypothesis

In V3.3.119 at observation `gga-1:cavebots:5892`, full-screen OCR recognized `Stone: 1`, while a targeted Stone crop recognized only `Stone:` at higher confidence. Deduplication preferred targeted/high-confidence regions without requiring a numeric value, so it replaced the usable full-screen reading with an incomplete indicator. Prefer a reliable numeric reading over an incomplete targeted reading for the same named indicator.

## Change

V3.3.120 ranks reliable numeric resource values ahead of high-confidence entries with no value. Existing confidence and targeted-region precedence remain as tie-breakers when numeric availability matches. Raw regions and per-indicator provenance are preserved.

## Validation, benchmark and retention

Regression first reproduced the defect, then passed after the correction. Focused OCR, gameplay-script, registry and V5 prompt suite: 304 passed; independent review was clear. Benchmark artifact: `data/experiments/v33120-20261224_233450-gcastarter`, raw 111 / normalized 0.185, coverage 1/1. Comparison with current V3.3.119 (0.165) and best reference V3.3.112 (0.185) is inconclusive at n=1 each.

The integrated assessment is `data/experiments/v33120-20261224_233450-gcastarter/gameplay_assessment.md`. Although full-screen numeric Stone readings and targeted observations co-occurred in 191 observations, targeted `stone:日` text was repaired to numeric zero before deduplication. The new numeric-versus-missing-value branch was not exercised. Therefore V3.3.120 is not retained as a standalone current-working correction. The next iteration widens targeted resource crops to address the confirmed clipping cause directly. Highest observed remains V3.3.115 raw 129 / normalized 0.215; validated best remains N/A.
