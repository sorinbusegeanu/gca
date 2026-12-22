# GCA Starter V3.2.24 — Glimmer endpoint model discovery

The `--glimmer` path no longer requires the endpoint's `/v1/models` list to contain the configured local name `glimmer-nvfp4`. It reads the endpoint's advertised model IDs and sends the request using the first available ID. An empty or malformed model list and endpoint connectivity errors still fail preflight with a useful message. Qwen3.8 and Qwen4 retain their exact configured-ID checks.

Validation uses a mocked OpenAI-compatible endpoint and runner: the endpoint advertises `strata-current-model`, and the runner forwards that ID with the Strata endpoint. Focused CLI and version-registry tests pass. No live model call or gameplay benchmark was run.
