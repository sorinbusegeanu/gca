# GCA Starter V1.1 — M01 Reasoning Memory

## Change

V1.1 adds bounded reasoning memory to the GCA Starter request context. It captures
`Decision.thinking` only after a completed response belongs to the current
generation and contains one valid, grounded action. Empty reasoning is ignored and
consecutive identical reasoning is deduplicated. The memory retains up to five
entries, each with the gameplay elapsed time of its source observation, and bounds
the rendered memory to 512 UTF-8 bytes. The byte bound is conservative across model
tokenizers and includes the memory header and timestamps.

The current request's user message begins with:

```text
Previous reasoning:
[elapsed time] reasoning text

current game screen
```

GameScaling receives this in its existing current-screen turn; its system prompt,
five screenshot/action history pairs, and native action protocol are unchanged.
Qwen uses the same GameScaling request format. Codex app-server receives the same
memory before its existing current-screen context. No additional inference calls
are made.

Memory survives in-game restarts and is cleared when the benchmark activates a new
episode. Existing CPU exploration, model arbitration, and native action timing are
unchanged.

## Version and validation

The independent profile is `V1.1-GCA-Starter`; artifacts go beneath
`data/experiments/GCA-Starter/V1.1/`. V1.0 is the pre-M01 baseline. No gameplay
benchmark was run for this change, so score impact remains unvalidated.

Targeted tests cover memory bounds and deduplication, current-generation response
validation, episode reset, request placement, preserved history and prompt, and
Starter runner/version registration. Run them with:

```bash
.venv/bin/python -m pytest tests/test_gcastarter.py tests/test_gamescaling_agent.py
```
