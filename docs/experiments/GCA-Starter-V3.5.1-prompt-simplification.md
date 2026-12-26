# GCA Starter V3.5.1 — strategic prompt simplification

## Hypothesis

Removing empty context and repeated execution rollups will make strategic requests easier to scan while keeping decision-relevant objective changes, feedback, screenshots and the V6 response contract.

## Changes

- Screenshot history now lists compact observation numbers in chronological order, such as `268, 284, ..., 404`.
- Empty objective-indicator, gameplay-feedback, execution-history, script-catalogue, gameplay-plan, transferable-knowledge, episode-memory and objective-value sections are omitted.
- CPU script invocation counts and per-call timing lists are no longer included in strategic prompts.
- Meaningful objective changes and gameplay feedback remain available to the model.
- The V6 strategic system prompt and response schema are unchanged.

## Validation

Focused prompt formatter tests cover compact screenshot indices, empty-section omission, removal of CPU-only execution summaries and preservation of meaningful progress and feedback. Gameplay score impact is unvalidated; no benchmark has run for V3.5.1.
