# GCA Starter V2.7.7 — PP-OCR shadow worker lifecycle

## Change

The official GGA adapter selects `GcaStarterV2Policy` for the `script_v2`
architecture. Its debug activation created the debug dump writer but did not
create the PP-OCRv5 shadow worker, leaving `_submit_ppocr_shadow()` without a
worker. V2.7.7 starts the worker with the active debug and trace writers and
closes it before the debug writer at episode end. Re-activation also drains any
previous worker before replacing its writer.

## Validation

- A regression test first failed on the standalone V2 path because PP-OCR
  submission returned `False` after debug activation.
- The focused test uses the real asynchronous shadow worker with a deterministic
  injected OCR processor. It verifies correlated `started` and `complete` trace
  events, debug event content, and worker/writer cleanup.
- No gameplay benchmark was run. PP-OCR runtime behavior with the installed
  Paddle environment and model files remains unvalidated; the test covers the
  policy-to-worker integration and event capture.
