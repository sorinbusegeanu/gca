# GCA Starter V3.5.2 — strategic prompt cleanup

## Hypothesis

Removing zero-value progress and internal memory bookkeeping from the prompt will reduce noise without discarding the stored spatial finding or meaningful objective changes.

## Changes

- Zero-delta objective changes are not rendered as unattributed progress.
- In the V6 prompt, episode memory is rendered as quoted content lines; internal record IDs and category wrappers stay in runtime storage and are omitted from the prompt. Other prompt variants retain their existing format.
- Token-budget compaction no longer adds the `[older indicator regions omitted]` placeholder.

## Validation

Focused regressions cover zero-delta filtering, indicator-budget compaction and episode-memory prompt rendering without IDs. Gameplay score impact is unvalidated; no benchmark has run for V3.5.2.
