# GCA Starter V3.3.46 — deterministic postmortem

## Change

The postmortem now derives JSON and Markdown from retained episode traces. It reports evaluator benchmark score progression and repetition statistics separately from peak/final gameplay score; objective indicators, lifecycle/recovery, physically executed repeated actions, OCR messages, script execution, strategic request/recommendation correlations and evidence references. Missing measurements remain `null`.

Removed the embedded Codex backend/session and assessment stages, per-game and cross-game assessments, script consolidation invocation, detailed measurement coverage, formal outcome classification, strategic memory statistics, P01–P12 breakdown, screenshot selection/resizing, prompt/schema/request-budget logic and evidence omission statistics. Shared trace calculations and runtime diagnostic events remain available.

The `gca-score-optimization` skill now directs the investigator to use the deterministic report to locate source evidence and confirm causes against raw traces, screenshots, requests, definitions and current source.

## Validation

- `.venv/bin/python -m pytest tests/test_gga_postmortem.py tests/test_gcastarter_start_restart.py tests/test_gga_script_consolidation.py tests/test_gga.py tests/test_gcastarter_debug.py tests/test_version_registry.py -q`: **215 passed**.
- No gameplay benchmark was run. Gameplay score impact is unvalidated.

## Artifacts

- Implementation: `tools/gga_postmortem.py`
- Regression tests: `tests/test_gga_postmortem.py`
- Skill: `.agents/skills/gca-score-optimization/SKILL.md`
