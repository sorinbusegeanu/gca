# GCA Starter V3.3.1 — Postmortem evidence corrections

## Scope

Corrects source-review findings B100–B107 in the five-call postmortem pipeline. The changes preserve the four per-game assessments and one cross-game assessment and do not alter gameplay behavior.

## Changes

- Request sizing and screenshot fitting use the actual aggregate postmortem system prompt.
- Screenshot selection protects the beginning and end of the episode and balances event evidence across temporal bands. Execution, OCR, strategic and memory evidence is selected across the full timeline rather than from only the earliest records.
- Request compaction preserves JSON object and list types and records omitted paths, counts and time spans. Cross-game synthesis receives deterministic per-game recovery, failure, strategic performance, freshness and script metrics even when a per-game LLM assessment fails.
- The five-request budget is reserved at the guarded structured-client submission boundary, after size validation.
- The coordinator checks static backend concurrency capability without constructing an unused Codex backend. Isolated sessions remain in use for concurrent game assessments.

## Validation

- Focused postmortem/version tests: 120 passed.
- Full test suite: 2,350 passed, 14 skipped.
- No gameplay benchmark or live postmortem was run. Runtime savings and assessment quality remain unmeasured.
