# GCA Starter V2.0.43 — Grounded cumulative memory

## Change

Both strategic prompt variants now ask `findings` to maintain concise cumulative
game memory: preserve supported discoveries, correct contradicted beliefs,
update unresolved problems, distinguish observations from hypotheses and
prioritize the current game state. The prompt explicitly says pixel change is
not score or evidence of success. It no longer requires an explanation for each
new script in findings.

Grouped execution history now uses the label `pixel_change=` instead of
`visual=`. The default findings budget and prior-memory truncation are both 50
words. Explicit `--max-words` values remain supported.

## Validation

- Regression coverage checks the renamed history field, memory truncation,
  schema/default word cap and both prompt variants.
- Focused tests: GCA Starter, script-v2, debug and benchmark tests — 160 passed.
- Gameplay benchmark: not run; score is unvalidated.
