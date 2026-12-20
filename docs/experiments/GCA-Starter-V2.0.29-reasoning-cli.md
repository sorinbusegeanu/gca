# GCA Starter V2.0.29 — Reasoning CLI option

## Change

The GCA Starter CLI accepts `--reasoning low|medium|high`. An explicit value is
passed to the selected backend: local OpenAI-compatible APIs receive it as
`reasoning_effort`, while Codex app-server receives it as its effort setting.
Qwen4 retains the existing `low` default when the option is omitted; Qwen3.8
remains unset and Codex remains `medium` by default.

Examples:

```bash
.venv/bin/python -m tools.gcastarter --qwen4 --reasoning low --fasteval
.venv/bin/python -m tools.gcastarter --qwen3.8 --reasoning medium --fasteval
.venv/bin/python -m tools.gcastarter --reasoning high --fasteval
```

## Validation

Targeted CLI tests cover supported values, rejection of invalid values, explicit
override and preservation of the Qwen4 default. No gameplay benchmark was run;
score and latency effects are unvalidated.
