# GCA Starter V2.0.8 — Qwen3.8 strategic backend

**Date:** 2026-12-19  
**Change type:** Optional inference backend  
**Gameplay benchmark:** Not run; score impact is unvalidated

## Changes

The `tools/gcastarter.py` CLI accepts `--qwen3.8`. This selects model
`qwen3.8-27b-iq3-s` at `http://127.0.0.1:30002/v1`, checks that `/v1/models`
advertises it, and runs the V2 strategic script recommendation request through
the existing OpenAI-compatible client. The request carries the same screenshot
attachments and strict `STRATEGIC_RESPONSE_SCHEMA` used by Codex app-server.
Actual HTTP calls, latency and returned token usage are recorded in client metrics.

Codex app-server remains the default when the flag is omitted. The post-mortem and
script-consolidation reports continue using GPT-6-Luna through Codex app-server.
The persistent script library, gameplay CPU, selection queue and report output are
unchanged.

Start a two-game 100-second run with:

```bash
.venv/bin/python tools/gcastarter.py --qwen3.8 --fasteval --debug
```

## Validation

- Focused CLI, backend, structured request and V2 script-policy regression tests
  pass.
- No live request to the local model server and no gameplay benchmark were run.
- Qwen's response adherence and gameplay score impact remain unvalidated.
