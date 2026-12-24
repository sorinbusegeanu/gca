# GCA Starter V3.3.101 — PP-OCR pass logging

## Change

Each PP-OCR result now logs each OCR pass separately, including detector box count, analyzed/unprocessed counts, recognized and empty text counts, per-region text/confidence/latency, lifecycle classification, and whether the pass contributed to the returned result. The original and contrast-autocontrast passes are distinguished. This is diagnostic-only; selection and fallback behavior are unchanged.

## Verification

- Focused regression covers a punctuation-only original pass followed by an unresolved contrast retry and verifies both pass records and their disposition.
- PP-OCR service and version-registry suites: 59 passed.
- Matched 60-second Blarglike run: raw 2, normalized 0.0011098779, 62 actions; response P50/P95 4.855596/6.031827 s.
- The trace records 77 original passes (813 detector boxes, all processed) and 75 contrast retries (4,264 boxes, all processed; 2,287 empty recognition results). All 75 contrast results were discarded as unresolved. The original pass recognized restart at 30.6 seconds, but the single recovery attempt was unconfirmed.
- Score ties V3.3.100; diagnostic logging has no gameplay impact claim.

Reports: `data/experiments/v33101-20261224_143048-gcastarter/ocr_pass_analysis.md` and `gameplay_assessment.md`.
