# GCA Starter V3.2.40 — B85–B92 postmortem corrections

## Scope

This patch corrects post-game visual, execution, strategic and OCR assessment handling, recovers the PP-OCR subprocess after processor failure, and verifies the app-server's existing independent-session capability. Gameplay decisions and benchmark settings are unchanged.

## Changes

- Visual review validates each screenshot row independently, retains valid assessments and retries only missing or invalid screenshot IDs. Screenshots still unassessed after retry receive `unknown`.
- Strategic applicability assessment includes source and execution-time screenshots with observation IDs, timestamps and executed-action evidence. Applicability is `uncertain` when execution-time evidence cannot establish it.
- Execution assessment validates each execution ID, script ID and supporting observation ID. Accepted assessments remain intact; retries contain only unresolved executions and their associated screenshots. Remaining records receive source-labelled uncertain fallbacks.
- Coverage separates validated GPT assessments, fallback assessments and unassessed executions, with counts reconciled to the eligible execution population. GPT uncertain outcomes remain GPT assessments.
- OCR message identity includes a stable region ID so equal text in different regions is not merged or ambiguously classified.
- The PP-OCR shadow worker detects exited subprocesses, closes failed processors and retries processor initialization after the existing bounded interval. Queue tasks are completed even when inference or result publication fails.
- Codex app-server parallel sessions are supported by isolated backend instances, each with a distinct subprocess, queues, locks and temporary working directory. A regression verifies the advertised capability and per-instance isolation.

## Validation

- Focused postmortem, PP-OCR shadow, script-consolidation and version-registry suites: 139 passed.
- Full test suite: 2,334 passed, 14 skipped.
- Gameplay benchmark: not run; score impact is unvalidated.
