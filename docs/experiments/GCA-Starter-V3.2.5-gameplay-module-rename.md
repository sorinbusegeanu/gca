# GCA Starter V3.2.5 — Gameplay module naming

## Change

Renamed `agents/_gcastarter/v2.py` to `agents/_gcastarter/gameplay.py`. The shared mixin is now `GcaStarterGameplayMixin`, and the standalone policy is `GcaStarterGameplayPolicy`. Main and standalone policy imports, adapter construction, tests, and current architecture documentation use the descriptive names. The gameplay test module is now `tests/test_gcastarter_gameplay_scripts.py`.

Historical V2 release records and compatibility configuration keys remain as recorded. This refactor changes no runtime behavior.

The full suite exposed an intermittent retained-screenshot OCR failure: numeric glyph recognition used a 100 ms Tesseract subprocess timeout while local calls took roughly 100–115 ms. The timeout is now 250 ms so the retained screenshot regression can complete consistently.

## Validation

Full unit test suite results will be recorded after the run. No gameplay benchmark was run; gameplay impact is unvalidated.
