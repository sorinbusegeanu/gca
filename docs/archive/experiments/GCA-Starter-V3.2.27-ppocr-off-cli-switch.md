# GCA Starter V3.2.27 — PP-OCR opt-out switch

## Change

Adds `--ppocr-off` to the GCA Starter CLI. When supplied, PP-OCR workers are not started in either Starter policy path, so no PP-OCR processing occurs. The switch defaults off, keeping PP-OCR enabled for existing runs. Other OCR handling, including Tesseract lifecycle recognition, remains available. The setting is persisted in the run configuration and disables PP-OCR-backed capability health entries.

## Validation

Focused CLI parsing, policy worker startup, persisted configuration, capability health and version registry tests were run. No gameplay benchmark was run; gameplay impact is unvalidated.
