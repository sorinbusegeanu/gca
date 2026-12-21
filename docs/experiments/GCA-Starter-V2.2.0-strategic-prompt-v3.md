# GCA Starter V2.2.0 — Strategic prompt V3

## Scope

Adds the V3 strategic prompt as an optional prompt variant. V1 remains the default, and the existing V1 and V2 prompt files are unchanged. V3 uses the existing strategic response schema, script library, request cadence and CPU execution policy.

## Prompt contract

The V3 system prompt is the requested score-focused controller prompt. It organizes strategic work under **Understand**, **Evaluate**, **Decide**, **Compose** and **Learn**. Cumulative gameplay knowledge uses the configured `{max_words}` limit and the MECHANICS, EFFECTIVE, INEFFECTIVE and OBJECTIVE sections.

The V3 user prompt is organized into the requested sections: Game, Temporal context, Visual observations, Execution history, Available scripts and Previous gameplay knowledge. It distinguishes runtime command acceptance from verified physical execution and pixel change from score. All values are rendered from the existing V2 runtime context.

## CLI

Select the variant with:

```bash
.venv/bin/python -m tools.gcastarter --strategic-prompt v3
```

The existing backend and evaluation options remain available. Omit `--strategic-prompt` to retain V1.

## Validation

Focused tests verify CLI acceptance, CPU-only V3 policy initialization, system prompt word-limit interpolation, user prompt rendering and active version registration. No gameplay evaluation was run; prompt quality and score impact are unvalidated.
