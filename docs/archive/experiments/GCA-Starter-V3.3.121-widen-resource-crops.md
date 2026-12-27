# GCA Starter V3.3.121 — widen targeted resource crops

## Evidence and hypothesis

V3.3.119 event `gga-1:cavebots:5892` has a full-screen Stone box ending at x=1279, while its targeted crop is localized to x=1072..1232 and returns `Stone:` without the value. The right edge misses 47 pixels of observed OCR text. V3.3.120's numeric-precedence branch was not exercised in its benchmark because targeted `stone:日` readings were corrected to numeric zero first.

Hypothesis: extending targeted resource crop padding to the right will include clipped trailing values and improve resource observation. Stop expansion at the nearest vertically overlapping indicator to limit cross-indicator contamination.

## Change

Resource crop padding is asymmetric: 4% left and up to 35% right. Expansion on either side is capped by the nearest vertically overlapping localized indicator; non-resource crop padding is unchanged. This uses only visual localization geometry and remains general-purpose.

## Validation

- Regression reproduced the former crop width and checks that rightward padding reaches the clipped text.
- A neighboring-indicator regression checks that expansion stops at the neighbor's left boundary.
- Targeted PP-OCR service and version registry suite: 69 passed.
- Independent review: pending.

## Benchmark and retention

The matched run completed as `data/experiments/v33121-20261224_234731-gcastarter`: raw 196 / normalized 0.326667, coverage 1/1. Comparison with current V3.3.119 (0.165) is inconclusive, difference +0.161667, n=1 each. Comparison with best reference V3.3.112 (0.185) is inconclusive, difference +0.141667, n=1 each; SD and p-values are unavailable.

The integrated assessment is in the run artifact. The target crop extended past the former x=0.77 edge in 288 observations and returned positive numeric Stone in 141. Screenshot `screenshots/gga-1_cavebots_3640.jpg` shows Stone 1 and “Status: dig complete” at 182.0 seconds; a `dig-stone-adjacent` action had completed at 179.4 seconds, but another CPU input overlapped and attribution remains uncertain. Stone reached 2 in postmortem indicators. This verifies the perception path and resource-positive gameplay evidence, not a causal score gain. Provisionally retain V3.3.121 as current working because its targeted behavior was exercised and improved evidence of resource state; keep V3.3.112 as best-performing. Highest observed score is now V3.3.121 raw 196 / normalized 0.326667, not statistically validated.
