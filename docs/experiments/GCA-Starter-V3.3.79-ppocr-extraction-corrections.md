# GCA Starter V3.3.79 — PP-OCR extraction corrections

## Change

PP-OCR score and resource readings now carry confidence-aware extraction. Values below the configured recognition threshold are reported as uncertain. Conflicting score candidates are resolved by confidence only when one candidate has a clear margin; otherwise score remains unavailable. Currency symbols without an explicit score indicator are classified as currency resources. Reliable full-screen resource readings take precedence over unreliable targeted recognition.

Instruction extraction now includes objectives, scoring mechanics, controls and prerequisites. Text line grouping requires both vertical alignment and horizontal proximity, preventing separate UI regions from being concatenated. Exceptions raised while publishing capability callbacks are logged and traced; the OCR service continues processing subsequent observations.

## Validation

Focused regression coverage was added for OCR confidence, score conflicts, currency semantics, targeted/full-screen resource precedence, instruction extraction, text grouping and callback resilience.

Validation: `.venv/bin/python -m pytest tests/test_gcastarter_ppocr_service.py tests/test_gcastarter_ppocr_service_api.py tests/test_gcastarter_start_restart.py tests/test_gcastarter_eval_start_restart.py -q` — 137 passed.

No gameplay benchmark was run. Score impact is unvalidated.
