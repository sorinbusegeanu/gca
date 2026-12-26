# GCA Starter V3.7.5 — Structured capability matching corrections

## Changes

- Risk compatibility now contributes only when the strategic plan has an explicit cautious, moderate, or aggressive risk preference. Neutral strategies give low, medium, and high risk scripts equal risk contribution.
- `ScriptLibrary.register_cpu_script()` enriches an existing script with a supplied description and missing capability fields. It retains established metadata when later registrations omit it, and never replaces the existing executable steps.
- An integration test validates a strategic response, registers scripts, publishes validated plan and script metadata to the CPU, and confirms capability-based selection.
- V3.7.5 is registered as the active GCA Starter profile.

## Validation

- Focused strategic-plan, gameplay-script, version, and reward suites: **356 passed**.
- Removed the obsolete Off Line startup test that initialized PP-OCR and the obsolete Lumine deadline test, as requested. Runtime implementations were left untouched.
- Affected `test_gcastarter_start_restart.py` and `test_lumine2_cpu.py` files after removal: **172 passed**.
- Full suite after removal: **2,646 passed, 14 skipped**. No test failures remain.
- No gameplay benchmark was run.
