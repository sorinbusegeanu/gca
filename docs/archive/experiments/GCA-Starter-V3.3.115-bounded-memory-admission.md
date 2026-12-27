# GCA Starter V3.3.115 — bounded episode-memory admission

## Hypothesis

V3.3.114 delivered exact memory-category budgets to the model, but 28/28 responses still exceeded MECHANICS or SPATIAL limits. Deterministically compacting or omitting only touched entries before one atomic commit should retain bounded, recent facts while preserving untouched memory and avoiding loss of otherwise valid gameplay decisions.

## Change

Normal in-budget `apply_memory_updates` behavior is unchanged. When a well-formed batch overflows, V3.3.115 stages all operations, preserves untouched entries, gives remaining category space to touched entries newest-first, truncates excess content at whitespace boundaries, and validates/commits the complete result atomically. Trace records `applied_compacted`, compacted/omitted entry IDs and final category word counts. Structurally invalid operations still follow the existing rejection path.

## Validation

- Added pure compaction coverage for multi-entry MECHANICS overflow, SPATIAL snapshot replacement, category hard limits and compaction metadata.
- Updated strategic-response integration coverage to confirm that an over-budget memory field is compacted while valid scripts and other fields are retained.
- Full targeted test results and independent review are pending in the execution log.

## Benchmark

Matched 300-second Cavebots V3.3.115 run pending. Baseline and best-performing reference: V3.3.112, raw 111 / normalized 0.185 (n=1). V3.3.114 is provisionally retained as current working for the prompt-delivery correction, also raw 111 / normalized 0.185 (n=1; comparison inconclusive). V3.3.113 remains a failed, non-exercised candidate (raw 101 / normalized 0.168333).
