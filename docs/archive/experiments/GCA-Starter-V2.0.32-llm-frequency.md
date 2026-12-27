# GCA Starter V2.0.32 — Configurable strategic LLM frequency

## Change

Added `--llm-freq SECONDS` to GCA Starter. It sets the strategic LLM request
cadence in gameplay seconds and defaults to 10. The selected interval is passed
through benchmark configuration to the runtime scheduler and rendered in the
strategic prompt. The screenshot sampling and gameplay evidence window remain at
their existing 1-second and 10-second intervals.

Examples:

```bash
.venv/bin/python -m tools.gcastarter --llm-freq 5
.venv/bin/python -m tools.gcastarter --qwen4 --reasoning off --llm-freq 15
```

## Validation

Focused tests verify the default, positive numeric overrides, rejection of zero,
configuration propagation, prompt wording and request timing at both the default
and a custom interval. No gameplay benchmark was run.
