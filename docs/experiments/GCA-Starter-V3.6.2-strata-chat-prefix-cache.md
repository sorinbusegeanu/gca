# GCA Starter V3.6.2 — Strata Chat Completions prefix cache

## Hypothesis

Replaying the unchanged textual episode prefix and marking its end allows Strata to reuse server-side KV state on later strategic requests. Screenshots remain request-local, so changing visuals do not change the reusable text prefix or persist old image payloads in conversation history.

## Implementation

- The V6 strategic client sends `strata_prefix: {"messages": 2}` for the stable system prompt and episode bootstrap when routed to Strata Qwen4/Glimmer.
- Episode context keeps prior textual prompts and accepted responses; the current request appends its prompt and current screenshot set.
- The client aggregates Strata's `usage.prompt_tokens_details.cached_tokens` as `cached_prompt_tokens` for runtime and postmortem metrics.
- The local Compact 32K Strata launch configuration includes `--prompt-cache 3`, the minimum documented capacity for a pinned prefix. Existing bounded conversation parking remains enabled.

## Verification

The focused request regression verifies the prefix marker, stable first two messages, current-only image attachment, and server cached-token metric parsing. Focused tests: pending. The running Strata server was not restarted during an active game episode, so the updated launch setting has not been loaded into the engine. Live reuse from this GCA client flow is therefore not yet validated. No gameplay benchmark has run; score impact is unvalidated.
