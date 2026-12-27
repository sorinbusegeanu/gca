# GCA Starter V1.2.8 — Qwen default and endpoint preflight

## Diagnosis

Run `gcastarter-20261219_080443` recorded `model=gamescaling`, while the configured vLLM endpoint only served Qwen3.5-0.8B. All 5,994 gameplay calls returned HTTP 404 and all 752 Agent57 score-reading requests ended in `HTTPError`. No gameplay model response or Agent57 score reading succeeded. The CPU explorer supplied the gameplay decisions. `model_response_time_p95=N/A` was correct because there were zero successful gameplay model responses; reporting a numeric latency would conceal the endpoint failure.

At inspection time, `GET /v1/models` returned `Qwen/Qwen3.5-0.8B`. The run completed before this Qwen model was advertised by the local endpoint. A missing endpoint route/model during the run therefore went undetected until after all four games.

## Change

The CLI now defaults to `Qwen/Qwen3.5-0.8B`, matching the model served by this endpoint. Before launching any games, it requests `/v1/models` and verifies that the selected model is advertised. A route failure or model mismatch exits with an error on stderr before gameplay starts. Explicit `--model gamescaling` and `--model codex` remain supported; Codex does not use the OpenAI-compatible endpoint preflight.

## Validation

Targeted tests cover model-list parsing, model mismatch, endpoint failure short-circuiting, default selection and benchmark profile registration. No gameplay benchmark or model inference was run for this fix. The V1.2.7 scores and artifacts remain unchanged and must be treated as CPU-only results.
