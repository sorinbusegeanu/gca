# GCA Starter V1.1.2 corrections

V1.1.2 fixes three defects while retaining the V1.1.1 gameplay and reporting
behavior:

- Reasoning memory counts the fully rendered context with the selected model's
  tokenizer, retains at most five entries, evicts oldest entries as needed, and
  clips an oversized final entry at a token boundary. GameScaling and Qwen use
  their local Hugging Face `tokenizer.json`; GPT-6-Luna uses `o200k_base`. Set
  `GCASTARTER_TOKENIZER` to a local tokenizer JSON path to override tokenizer
  selection for a served model alias.
- A successfully parsed GameScaling response contributes reasoning even when it
  yields no executable action. A successfully normalized Codex response with no
  action also contributes reasoning. Unparsed, stale-generation, or invalid
  executable actions remain excluded.
- `GcaStarterPolicy.activate()` resets CPU suppression to its initial `-1.0` value
  for each benchmark episode.

The benchmark profile is `V1.1.2-GCA-Starter`; artifacts go under
`data/experiments/GCA-Starter/V1.1.2/`. Targeted tests cover token-budget enforcement,
no-action reasoning capture, and suppression reset. No gameplay benchmark was run.
