# GCA Starter V3.3.84 — Functional naming

## Scope

Renamed active GCA Starter gameplay methods, runtime mode state, configuration type and official runner entry point to describe their responsibilities. Updated runtime references and focused tests. The active architecture value is now `strategic_scripts`; `script_v2` remains accepted as a compatibility alias. Versioned prompt profiles, prompt/schema identifiers, compact trace formats and historical benchmark records remain versioned.

No superseded selectable policy was removed: the legacy GCA Starter policy remains reachable through the existing `v1` architecture fallback.

## Validation

The focused GCA Starter, adapter, capability-health, trace and version-registry suites passed (647 tests). The complete existing test suite passed (2,389 passed, 14 skipped). No gameplay benchmark was run, so gameplay score impact is unvalidated.
