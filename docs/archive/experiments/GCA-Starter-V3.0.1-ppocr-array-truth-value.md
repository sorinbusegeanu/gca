# GCA Starter V3.0.1 PP-OCRv5 Array Truth-Value Fix

## Hypothesis

PP-OCRv5 shadow processing failed on every frame because the worker evaluated a
NumPy polygon array as a Boolean value. Iterating the array directly should
allow populated arrays to be recognized and empty arrays to produce no regions.

## Change

`agents/_gcastarter/ppocr_worker.py` now defaults to an empty tuple only when
both polygon fields are absent, then iterates the selected value directly. The
regression in `tests/test_gcastarter_ppocr_shadow.py` exercises populated and
empty NumPy arrays using deterministic detector and recognizer doubles.

## Validation and status

Focused regression: `.venv/bin/python -m pytest
tests/test_gcastarter_ppocr_shadow.py -q` passed (6 tests), including populated
and empty NumPy polygon arrays.

The V277 trace recorded 5,765 PP-OCR errors with the ambiguous-array error and
51 observations without a completed result event. This patch addresses the
reported shared worker failure. No gameplay benchmark was run; OCR runtime
success and gameplay score impact remain unvalidated against the run.
