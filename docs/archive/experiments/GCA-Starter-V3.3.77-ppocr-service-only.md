# GCA Starter V3.3.77 — PP-OCR service only

## Change

GCA Starter uses `PPOCRService` from `agents/_gcastarter/ppocr_service.py` to
process the latest screenshots asynchronously through one PP-OCRv5 worker. The
functional OCR interfaces continue sharing that worker's source-correlated
detection and recognition result. `StartRestart` and its evaluation monitor
consume PP-OCR lifecycle evidence; they do not run a second OCR engine.

The old Tesseract comparison path and its runtime configuration and reporting
were removed. Historical reports and experiment records remain unchanged.

## Validation

Focused PP-OCR service, lifecycle, debug and version-registry tests pass. No
gameplay benchmark was run. Gameplay score impact is unvalidated.
