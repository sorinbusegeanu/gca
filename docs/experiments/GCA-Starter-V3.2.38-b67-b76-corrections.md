# GCA Starter V3.2.38 — B67–B76 corrections

## Scope and evidence

This patch addresses B67–B76 from the V3.2.36 postmortem. The retained run
directory contains only Markdown reports, not raw traces, screenshots or effective
run configuration. The report establishes that the run had no recorded strategic
requests/responses and no valid score readings, but it cannot establish whether
the model was configured, whether the run was CPU-only, or which scheduler/OCR
branch occurred. Those run-specific root causes remain unverified.

## Corrections

- Retain a compact `gcastarter.strategic_scheduler` trace event for active and
  recovery eligibility, CPU-only/client/library exclusions, rejected submissions
  and accepted requests. Add a regression proving that an unresolved recovery
  with exhausted candidates submits a request correlated to its recovery ID.
- Keep the already-independent active-gameplay and unresolved-recovery scheduler
  paths. B64–B65 context validation remains in place and has regression coverage
  for stale-context rejection and same-context newer observations.
- Bound each postmortem structured request using its system prompt, user prompt,
  output schema, screenshot base64-equivalent payload and fixed protocol headroom.
  Retry `input_too_large` by splitting the actual current batch, including when
  the current batch is smaller than the configured maximum.
- Finalize available deterministic and GPT assessment results even when visual
  review is unavailable or fails. Missing screenshot states remain `unknown`.
- Deduplicate eligible invocations and physical confirmation by canonical
  execution ID; measurement numerators are capped at the eligible denominator.
- Keep OCR recognized, classified and awaiting-assessment counts sourced from the
  same canonical evidence. Consolidate normalized repeated text by source region,
  preserving first/last observations, times and occurrence count.
- Recognize a visually localized Play/Start control on the pre-game screen as a
  start state. A successful old click is now a preference only if the current
  screenshot independently grounds that same target; strategic clicks are
  centered within their currently grounded visible target.
- Verify the PP-OCR GetScore callback, objective-indicator OCR path, pending score
  result collection and cumulative-reward integration in current source/tests.
  The historical `None` readings have no retained trace evidence to distinguish
  absent indicator definitions from OCR recognition failure, so no speculative
  score heuristic was added.

## Validation

- Affected postmortem, gameplay scheduler, Start_Restart, PP-OCR, score-tool and
  version suites: 354 passed.
- Full repository suite: 2,317 passed, 14 skipped.
- Gameplay benchmark: not run; score impact is unvalidated.
