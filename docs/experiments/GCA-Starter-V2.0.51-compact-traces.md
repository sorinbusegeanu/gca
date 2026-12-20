# GCA Starter V2.0.51 — Compact V2 traces

## Hypothesis

A compact, episode-scoped trace format will reduce redundant debug data while retaining the evidence needed by post-mortem analysis, script consolidation, ABTI and trace viewing.

## Changes

- Added a V2-only trace header for schema version, run/game/episode identity, episode start UTC and constant screenshot capture metadata.
- Removed those repeated identifiers and event UTC timestamps from compact V2 event records. Correlation IDs live only in `correlations`; null and empty diagnostic mappings are omitted while zero, false and empty input lists remain.
- Removed Lumine2-specific trace fields, omitted empty timing diagnostics and redundant unattributed latency, and combined routine decision timing with script arbitration.
- Kept timing events for failures, timeouts and late decisions. Activation timing is classified separately from gameplay decisions.
- Moved screenshot retention status and role onto `observation.available` where possible.
- Updated post-mortem, consolidation, ABTI, debug import and trace rendering consumers to read the header and compact events.

## Validation

Focused trace and affected consumer suites pass (346 passed). No gameplay benchmark was run; score impact is unvalidated. Gameplay decisions and action execution are unchanged.
