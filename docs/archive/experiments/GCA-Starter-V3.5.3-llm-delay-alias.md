# GCA Starter V3.5.3 — LLM delay CLI alias

## Change

The CLI accepts `--llm-delay SECONDS` as an alias for the existing `--wait-llm-call SECONDS` option. Both configure the initial strategic request wait, default to 10 seconds, allow zero, and leave recurring `--llm-freq` unchanged.

## Validation

CLI regression tests verify the default, both option spellings, zero, and invalid negative values. No gameplay benchmark has run for V3.5.3.
