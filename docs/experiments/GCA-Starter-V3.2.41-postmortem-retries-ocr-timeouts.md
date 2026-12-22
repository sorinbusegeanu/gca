# GCA Starter V3.2.41 — B93–B99 corrections

## Scope

Fix postmortem retry payloads and evidence handling, distinguish intermittent OCR message occurrences, and bound local PP-OCR subprocess I/O. Keep game behavior and scoring unchanged.

## Changes

- Strategic retries now rebuild source and execution-time screenshot references only from unresolved recommendations and re-run full serialized request fitting. If an oversized retry splits, already accepted results remain retained and only unresolved records are reprocessed.
- Visual problems are retained only when grounded in accepted screenshot assessments and interval evidence. Unknown screenshot/execution references are removed. Overlapping same-category findings with matching execution evidence or similar descriptions consolidate, while contradictory causes become `unknown`.
- Execution-assessment failures are tracked per execution ID, including schema, script identity, observation reference, omission, and request errors. Fallback reasons no longer include unrelated executions' failures.
- OCR messages include relevant prior execution times and requested/confirmed action evidence. The classifier's returned execution IDs are restricted to that evidence and temporally checked; invalid links retry while valid message classification is retained.
- OCR observations consolidate into a message interval only while the message remains present in consecutive observations. A disappearance closes the interval, and a later reappearance starts a new occurrence.
- PP-OCR subprocess initialization and per-request response reads have bounded timeouts. A timeout closes the failed process and allows the shadow worker to recreate it through the existing initialization retry path. `close()` uses bounded terminate/kill waits.
- B98 was investigated against the backend and local test coverage. Each Codex backend instance owns its own subprocess, queues, locks, and temporary working directory. No local runtime evidence confirmed resource contention, so the existing parallel-stage scheduling remains unchanged.

## Validation

- Focused postmortem, PP-OCR shadow, script-consolidation and version-registry suites: 146 passed.
- Full test suite: 2,341 passed, 14 skipped.
- Gameplay benchmark: not run; score impact is unvalidated.
