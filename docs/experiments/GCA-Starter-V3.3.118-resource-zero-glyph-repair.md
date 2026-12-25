# GCA Starter V3.3.118 — named resource zero-glyph repair

## Hypothesis

In Cavebots, visible `Iron: 0` was repeatedly recognized as `Iron:日`. The generic resource parser then emitted a named indicator with no numeric value. Repairing this single visually confusable glyph only in the value position after a recognized resource label and colon should recover a reliable zero reading without changing unrelated text or numeric fields.

## Change

V3.3.118 maps the single glyph `日` to `0` only after a recognized resource label and colon. It preserves raw OCR text and records the correction only on the indicator whose numeric span contains that glyph. Other indicators on the line, unrelated uses of `日` and all other OCR output are unchanged.

## Validation and benchmark

Focused OCR, registry and gameplay tests: 302 passed. Two stale screenshot-file dependencies in targeted-crop geometry tests were replaced by generated synthetic images. Independent review found and resolved per-indicator correction attribution; final review clear.

Matched benchmark: raw 98 / normalized 0.163333, artifact `data/experiments/v33118-20261224_231259-gcastarter`. OCR correction ran 394 times: Iron 264, Stone 130. Both resources remained zero; no gameplay score improvement was observed. Comparison with V3.3.117 is inconclusive at n=1 (both 0.163333). Comparison with V3.3.112 is inconclusive at n=1 (0.185 vs 0.163333). Provisionally retain V3.3.118 for the verified OCR correction; keep V3.3.112 as best-performing reference. The highest observed score remains V3.3.115 at 0.215, not validated. Ten-area report: `data/experiments/v33118-20261224_231259-gcastarter/gameplay_assessment.md`.
