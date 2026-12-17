# GCA Starter V1.4.1: context-aware score extraction

## Change

Agent57's asynchronous score reader now receives the current game's public name and
rules from the episode context. Its system and user prompts identify the score as
progress toward the scoring objective and distinguish it from other game statistics.
vLLM constrains the response to the requested JSON schema. A valid `score: null` is
recorded as an abstention and does not enter score-delta reward attribution.

The reader continues to use the Starter's Qwen model, disabled thinking, temperature
zero, asynchronous inference and 1.5-second capture interval. Strategy selection and
reward attribution are unchanged.

## Validation

Targeted tests cover prompt/context composition, schema submission, numeric score
validation, null-score abstention, and preservation of the async strategy-controller
flow. No gameplay benchmark was run; score impact remains unvalidated.

## Profile

- Benchmark identifier: `V1.4.1-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
- Score extraction: opt-in with `--use-agent57`
- Capture interval: 1.5 seconds
- Null score: valid abstention; no reward update
