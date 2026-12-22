# GCA Starter V3.2.5 — Gameplay module naming

## Change

Renamed `agents/_gcastarter/v2.py` to `agents/_gcastarter/gameplay.py`. The shared mixin is now `GcaStarterGameplayMixin`, and the standalone policy is `GcaStarterGameplayPolicy`. Main and standalone policy imports, adapter construction, tests, and current architecture documentation use the descriptive names. The gameplay test module is now `tests/test_gcastarter_gameplay_scripts.py`.

Historical V2 release records and compatibility configuration keys remain as recorded. The module and class renames do not change gameplay behavior; the OCR timeout adjustments below only affect how long asynchronous recognition waits for its result.

The full suite exposed intermittent retained-screenshot OCR failures under local test load. Numeric glyph recognition used a 100 ms Tesseract subprocess timeout while local calls took roughly 100–115 ms; the numeric crop timeout is now 250 ms. The asynchronous StartRestart OCR budget is now five seconds with a three-second per-pass limit, allowing fallback scans to complete when the initial recognition pass is inconclusive under load. These OCR calls remain off the gameplay decision thread.

## Validation

- `.venv/bin/python -m pytest -q`: **2,175 passed, 14 skipped**.
- `git diff --check`: passed.
- No gameplay benchmark was run; gameplay impact is unvalidated.
