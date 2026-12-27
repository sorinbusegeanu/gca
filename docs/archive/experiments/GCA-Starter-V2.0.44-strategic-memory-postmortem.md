# GCA Starter V2.0.44 — Strategic LLM memory post-mortem

Extends the existing screenshot-based post-mortem review with a per-game,
per-repetition analysis of the strategic LLM's actual `findings` memory. The same
existing GPT-6-Luna medium post-mortem request now receives response-level
evidence: exact previous findings extracted from the request, current findings,
requested screenshot observation IDs, submitted execution history, later findings,
registered/recommended scripts and subsequent strategic selections with physical
execution confirmation where trace feedback supports it.

The response schema and `postmortem.md` renderer include useful discoveries,
redundant or stale information, incorrect observations, retained knowledge and
recommended improvements. Deterministic trace metrics report findings count and
average word length. The optimization skill now requires comparing these chapters
across all five FastEval5 repetitions and validating claims against raw evidence.

Validation:

- `.venv/bin/pytest -q tests/test_gga_postmortem.py tests/test_gga_script_consolidation.py` — 25 passed.

## Qwen4 FastEval5 baseline

Run `v2044-20261220_113459-gcastarter` completed all five repetitions for both
games using Qwen4 35B A3B Compact with reasoning off, prompt V2, 10-second initial
wait, 6-second request interval, 0.6-second screenshot sampling, 10-script output
limit and 50-word findings limit. All 10 scores and all 10 per-episode post-mortem
reviews completed.

- Asteroid Capitalist: raw average 532.0; normalized average 0.092361.
- Off Line: raw average 38.2; normalized average 0.048912.
- Aggregate normalized average: 0.070636.
- Model response latency: P50 2.877005s; P95 6.925007s.
- Artifacts: `data/experiments/GCA-Starter/V2.0.44/v2044-20261220_113459-gcastarter/`.
- Restorable source, prompt and script-library snapshot: the run's `source-snapshot/`.

This establishes a Qwen4 baseline. The older V2.0.21 and V2.0.22 GPT Luna results
are not comparable; score improvement against a Qwen4 predecessor remains
unvalidated.
