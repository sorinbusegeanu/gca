# GCA Starter V2.0.54 — Independent CLI and runtime configuration

## Hypothesis

A dedicated V2 config and explicit adapter to the official GGA runtime will keep
legacy GCA, Agent57 and tactical settings out of V2 setup and artifacts while
preserving official execution, scoring and post-mortem evaluation.

## Changes

- Added `GcaStarterV2Config` with evaluation, strategic model, strategic prompt,
  script execution and debug settings.
- Removed generic benchmark parser construction from `tools.gcastarter`.
- Added a direct V2 bridge to the shared official GGA runner. The generated
  `config.json` and `official_agent_config.json` contain only V2 settings.
- Added a standalone V2 policy in `agents/_gcastarter/agent.py` and moved CPU
  exploration primitives to `agents/_gcastarter/cpu.py`. The official adapter
  selects this policy directly for V2, leaving the legacy policy import out of
  the V2 runtime path.
- Made `--cpu` independent of strategic backend configuration. CPU mode does not
  create an inference client or reasoning memory, perform endpoint preflight,
  prepare strategic screenshots, or capture/submit strategic requests.
- Changed cross-argument and endpoint errors to the dedicated V2 parser.

## Verification

- `.venv/bin/python -m pytest -q tests/test_gcastarter.py
  tests/test_gcastarter_adaptive_strategy.py tests/test_gcastarter_debug.py
  tests/test_gga_adapter.py` — 171 passed.
- `.venv/bin/python -m tools.gcastarter --help` — verified; only V2 CLI
  parameters appear.
- Regression coverage includes CPU-only policy construction and decisions,
  strategic pipeline bypass, Codex and both Qwen model setups, CLI evaluation
  modes, clean V2 runtime artifacts, and CLI validation.
- Full suite: 1,978 passed, 14 skipped, 2 pre-existing failures. The failures
  are a missing retained benchmark trace and a stale dependency-lock expectation.

## Limits

No gameplay evaluation was run. Runtime scoring impact is unvalidated.
