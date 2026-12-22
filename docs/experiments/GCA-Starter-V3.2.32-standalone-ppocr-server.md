# GCA Starter V3.2.32 — Standalone PP-OCR server

## Change

The PP-OCR worker now detects and connects to the resident FIFO server started by `tools/start_ppocr.sh`. It sends a unique request ID with each screenshot and waits for the matching JSON result in `.cache/ppocr-standalone/server.jsonl`. This keeps PaddleOCR loaded in one shared server process across gameplay episodes and correlates concurrent clients through a process-shared lock.

`GCA_PPOCR_STANDALONE` selects `auto` (default), `on`, or `off`. Auto mode uses the standalone service when its PID, FIFO and readiness record are valid, and retains the previous local subprocess when the server is absent. On requires the server; off forces local inference. The existing `--ppocr-off` switch still prevents PP-OCR processing.

## Validation

Focused tests cover standalone attachment, FIFO request/response correlation, worker request ID echo, required-server errors, PP-OCR processing and version registration. No gameplay benchmark was run; gameplay impact is unvalidated.
