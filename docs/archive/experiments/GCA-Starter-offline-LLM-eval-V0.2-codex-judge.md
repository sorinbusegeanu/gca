# GCA Starter offline LLM evaluator V0.2 — Codex vision judge default

## Change

The evaluator now runs the qualitative vision judge by default through the existing Codex app-server integration, using `gpt-6-luna` at medium reasoning effort. It reuses one app-server process and starts a fresh ephemeral thread for each judge request, keeping scenario context isolated. The judge receives the recorded recent screenshots and action history as local images and returns the existing structured assessment schema.

OpenAI-compatible gameplay inference remains unchanged. A different judge can be selected with `--judge-backend openai_compatible --judge-model ... --judge-endpoint ...`; Codex model and effort remain configurable with `--judge-model` and `--judge-effort`. No judge flags are needed for the default.

## Verification

Targeted offline evaluator tests cover the default backend/model/effort, local screenshot forwarding, structured output schema, run metadata, and raw judge result persistence. No live Codex request or gameplay benchmark was run; live app-server availability and judge quality remain unvalidated.
