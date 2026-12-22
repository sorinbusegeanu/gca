# GCA Starter V3.2.33 — Persistent local PP-OCR worker

## Change

Removed standalone-server detection, FIFO and JSON-log transport from the agent. PP-OCR now always uses the local worker subprocess. The asynchronous PP-OCR shadow worker and its Paddle subprocess remain alive across game episodes; episode completion drains pending OCR results and closes episode-scoped debug writers, while agent shutdown closes the worker.

Before changing debug and trace sinks for a new episode, the existing worker drains all older screenshot jobs. This preserves observation and episode correlation while reusing the loaded Paddle models.

The `tools/start_ppocr.sh` and `tools/stop_ppocr.sh` standalone service scripts were removed. `--ppocr-off` remains the CLI switch for disabling PP-OCR.

## Validation

Focused regression coverage verifies one worker is reused across episode activation and completion and is closed only when the policy closes. PP-OCR shadow, gameplay script and version registry tests passed: 187 passed. No gameplay benchmark was run; score impact is unvalidated.
