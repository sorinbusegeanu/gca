# GCA Starter V2.2.1 — V3 memory invalidation

## Issue

V3 findings use `MECHANICS`, `EFFECTIVE`, `INEFFECTIVE` and `OBJECTIVE` headings, but lifecycle and scene changes previously recognized only the V1/V2 headings `OBSERVED`, `HYPOTHESIS` and `UNRESOLVED`. Compact V3 memory containing stale position-specific information could therefore be treated as one undivided span and removed in full.

## Correction

`expire_position_specific_findings()` now recognizes both heading sets when splitting cumulative knowledge into sections. A stale spatial section is expired while durable sections remain. Existing free-form findings without known section headings retain sentence-based processing.

## Validation

The regression uses a compact V3 memory with stale `EFFECTIVE` targeting and durable `MECHANICS`, `INEFFECTIVE` and `OBJECTIVE` sections. It confirms that only the stale positional section is removed. Focused tests pass; no gameplay benchmark was run and score impact is unvalidated.
