# GCA Starter offline LLM evaluator V0.3.1 — A–E default on dataset V2

The default dataset remains the corrected V2 scenario set. The default variant selection is now A, B, C, D and E, so one run compares the original baseline profiles and the two new reasoning-off prompt variants. All existing per-variant schemas and inference settings remain as configured. The Codex app-server GPT-6-Luna medium vision judge remains the default.

No evaluation was run for this configuration change. Use `.venv/bin/python -m tools.gcastarter_llm_eval` with the configured Qwen endpoint to start the run; the output directory will use evaluator version V0.3.1.
