# GCA Starter V3.2.29 — Strategic context and input budget

## Change

Strategic LLM requests no longer contain debug-only failure or execution outcome assessment instructions, schemas or raw OCR region records. Existing harness debug evidence remains correlated in debug logs for GPT Luna's post-game analysis. Compact explicit gameplay failure feedback extracted by harness tools and current objective indicators remain in the gameplay context.

The evidence window now matches the configured `--llm-freq`. A conservative complete-input estimate includes system instructions, user text, structured response schema and images. The harness retains the current screenshot, removes older screenshots first, then truncates historical prompt text to fit within 3,000 estimated input tokens.

## Validation

Focused prompt, schema, context-window, token-budget, gameplay, OCR and version registry tests passed. No gameplay benchmark was run; gameplay impact is unvalidated.
