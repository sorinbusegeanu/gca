# GCA Starter V3.0.1 Strategic Context Corrections

## Scope

This patch addresses G1–G9 in the standalone GCA Starter V3 runtime:

- Lifecycle observation and context invalidation precede response harvest and request scheduling; requests are scheduled only during confirmed active gameplay.
- Game-time reset detection occurs before screenshot capture. It clears short-term screenshots and execution history and resets the initial strategic wait.
- Screenshots and execution rows are restricted to the exact preceding ten-second interval.
- Empty findings responses preserve existing knowledge. All prompt variants ask for a complete, reviewed cumulative replacement within the configured findings limit.
- Lifecycle/scene invalidation clears short-term evidence and recommendation queues while retaining learned scripts and durable findings. Async response generation checks remain active.
- Temporary spatial statements are isolated in `SPATIAL`; expiry removes that field rather than deleting durable findings based on coordinate keywords.
- Shared memory loading and consolidation enforce 1,200 words while retaining complete Markdown lessons.
- CPU and strategic gameplay scripts using engine-declared lifecycle keys are excluded before registration.
- `_strategic_max_scripts` bounds the prompt catalogue and generated-script validation.

The existing V3.0.1 PP-OCRv5 array truth-value fix remains part of this profile and is documented separately in `GCA-Starter-V3.0.1-ppocr-array-truth-value.md`.

## Validation

`.venv/bin/python -m pytest tests/test_gcastarter*.py tests/test_version_registry.py -q`
passed: 339 tests.

No gameplay benchmark was run. Gameplay score impact is unvalidated.
