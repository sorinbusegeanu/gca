# GCA Starter V3.2.25 — Qwen4 endpoint model discovery

The `--qwen4` path now selects the first ID advertised by its configured OpenAI-compatible `/v1/models` endpoint and sends that ID in inference requests. This removes the exact-name preflight requirement when the server exposes the loaded Qwen4 model under a different ID. Glimmer keeps the same endpoint-discovery behavior; Qwen3.8 still validates its configured model ID exactly.

Validation mocks the Qwen4 endpoint advertising `qwen4-server-alias` and confirms the runner forwards that ID to the existing Strata endpoint. Focused runner and version-registry tests pass. No live inference or gameplay benchmark was run.
