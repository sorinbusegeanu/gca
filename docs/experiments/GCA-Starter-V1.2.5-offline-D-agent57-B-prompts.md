# GCA Starter V1.2.5 — offline prompt D and Agent57 prompt B

## Changes

- Added the offline evaluation prompt D as a runtime Qwen JSON profile. It fills the active game name, rules and controls, requests JSON-schema output, disables thinking, and uses the profile's 256-token cap and zero temperature.
- Added an adapter from D's six 33 ms JSON steps, relative mouse displacement and once-per-sequence scroll to the existing GameScaling six-slice execution representation. Confirmed action history is serialized back as D-format JSON for subsequent requests.
- Added the offline Agent57 prompt B as the score-reader profile. The active game's name and rules are inserted into its user prompt, vLLM structured output uses `schema_agent57.json`, and high-confidence null scores are accepted as abstentions without reward updates.
- Added `--gameplay-prompt-variant D` and `--agent57-prompt-variant B`. The D profile is enabled for Qwen runs; the default GameScaling native prompt remains in use for the `gamescaling` model.
- Registered `V1.2.5-GCA-Starter` as the active profile.

## Test command

```bash
.venv/bin/python -m tools.gcastarter \
  --model qwen3.5-0.8B \
  --use-agent57 \
  --gameplay-prompt-variant D \
  --agent57-prompt-variant B \
  --duration 30
```

This runs each of the four official games for 30 seconds. It requires the Qwen OpenAI-compatible endpoint configured through the existing environment settings.

## Validation

- `.venv/bin/python -m pytest tests/test_gcastarter.py tests/test_gamescaling_agent.py tests/test_gcastarter_adaptive_strategy.py -q` — passed.
- No model inference or gameplay benchmark was run; prompt quality and gameplay score are unvalidated.
