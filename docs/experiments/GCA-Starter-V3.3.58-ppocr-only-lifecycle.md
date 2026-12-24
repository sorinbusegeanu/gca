# GCA Starter V3.3.58 — PP-OCR lifecycle recognition

## Change

The normal GCA gameplay lifecycle controller now uses the fresh, observation-
correlated asynchronous PP-OCR lifecycle result as its only text-recognition
source. It no longer starts background or synchronous Tesseract recognition.
When no fresh PP-OCR result is available, lifecycle recognition remains unknown
and the existing recovery ownership rules apply. The independent `StartRestart`
tool retains its Tesseract-capable default for standalone use and tests.

The `--ocr-comparison` CLI option and runtime comparator hookup were removed so a
GCA run cannot enable Tesseract comparison work. Historical comparison event
records remain readable by the report generator.

## Verification

- Added a regression that makes Tesseract submission fail if attempted and
  confirms a fresh PP-OCR restart result is used to select the recovery key.
- Relevant lifecycle, OCR, CLI, config and version regression suites: 409 passed.
- No gameplay benchmark was run; gameplay impact is unvalidated.
