# GCA Starter V2.7.0 — PP-OCRv5 shadow processing and CPU exploration decay

## Changes

- Debug-enabled V2 episodes submit screenshots to a single asynchronous PP-OCRv5 Mobile worker. It initializes once, uses a latest-frame queue, performs one detection/recognition pass and reports text regions plus StartRestart, score, health and instruction extraction. The source screenshot and observation identity, inference timestamps, latency and errors are retained in debug output and trace evidence. Results are shadow-only and do not affect CPU actions, lifecycle decisions, rewards or strategic prompts.
- NotebookExplorer applies the same `exp(-elapsed_s/30)` decay to novelty reward weight and random arm reselection probability. Both restore their initial weights in `reset_game()`.

## Validation

Focused unit tests cover decay, reset, asynchronous result correlation, latest-frame replacement, debug isolation, capability extraction and capability-health evidence. No gameplay evaluation or benchmark was run. CPU score impact and PP-OCR output quality during live games are unvalidated.
