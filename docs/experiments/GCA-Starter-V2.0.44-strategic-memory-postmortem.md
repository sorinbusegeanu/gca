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
- No gameplay evaluation was run; score impact is unvalidated.
