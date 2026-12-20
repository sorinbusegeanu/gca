# GCA Starter V2.0.15 — Strata Qwen4 option

## Change

Adds `--qwen4` to `tools/gcastarter.py`. It selects the Strata OpenAI-compatible
endpoint `http://127.0.0.1:8080/v1` and model `qwen4-35b-a3b-ultra`, preflights
the advertised model, and uses the existing GameScaling strategic inference
integration. The existing `--qwen3.8` option and endpoint remain unchanged.

## Validation

- Focused CLI and backend-selection regressions: see test results for this change.
- Strata `/v1/models` preflight: passed; `qwen4-35b-a3b-ultra` was advertised.
- Gameplay benchmark: not run. Score impact is unvalidated.

## Example

```bash
.venv/bin/python tools/gcastarter.py --qwen4 --strategic-prompt v2 --fasteval --debug
```
