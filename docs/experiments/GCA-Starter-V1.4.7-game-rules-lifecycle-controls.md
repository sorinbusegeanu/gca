# GCA Starter V1.4.7: game rules and lifecycle controls

## Change

Qwen gameplay prompts and the optional visible-score reader now use
`context.game.game_rules` as the authoritative rules source, with the legacy
`description` field retained only as a compatibility fallback. The active key set
now combines gameplay and lifecycle controls from the game's control profile,
normalizes them through the shared action vocabulary, and uses that set in Qwen's
structured output schema, response validation, action conversion and policy
execution grounding.

Regression coverage exercises Blarglike's `R` restart key and Off Line's `Space`
start/restart key through the full action path, including official GGA sequence
compilation.

## Validation

Focused prompt, score-reader and lifecycle-control regressions pass. Relevant GCA
Starter tests and syntax checks are run for this change. No gameplay benchmark was
run, so performance impact remains unvalidated.

## Profile

- Benchmark identifier: `V1.4.7-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
- Gameplay and Agent57 behavior: unchanged
