# GCA Starter V3.3.0 — Aggregate postmortem assessments

## Change

The postmortem now builds trace metrics deterministically and makes at most five GPT Luna calls: one structured assessment for each of up to four games, followed by one cross-game synthesis. Per-game calls run concurrently through isolated Codex sessions when supported. Each game request includes deterministic episode metrics, correlated execution/OCR/strategic/memory evidence, script changes, and up to eight selected screenshots. Requests are checked against the existing serialized input limit. Failed requests are recorded as unavailable and are not retried. Execution-level GPT classifications are replaced by representative action-pattern assessment; exact counts and evidence coverage remain deterministic.

## Validation

Focused postmortem, consolidation and version-registry tests: 113 passed. Full repository suite: 2,343 passed, 14 skipped. No gameplay benchmark was run, so runtime improvement and score impact remain unvalidated.
