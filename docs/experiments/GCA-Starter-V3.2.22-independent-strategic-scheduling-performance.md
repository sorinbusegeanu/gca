# GCA Starter V3.2.22 — Independent strategic scheduling and performance

## Change

Strategic cadence is driven by an episode-scoped async scheduler outside the CPU decision callback. Each wake uses the latest observation plus shallow snapshots of script, execution, OCR and indicator context. The scheduler retains the configured initial wait and LLM interval, honors gameplay and recovery eligibility, and submits an overdue request as soon as the preceding response has passed through the existing harvest/validation handoff.

Prompt construction, execution/OCR history serialization, screenshot resizing and file preparation, and strategic debug evidence assembly run through background workers. Debug-only performance events P01–P12 measure screenshot preparation, prompt construction, schedule-to-submission delay, in-callback OCR result processing, debug evidence enqueue, gameplay callback duration, event-loop scheduling delay, debug writer backlog and processing time, actual strategic request interval, inference duration, total request duration and agent/OCR process CPU utilization. Events retain observation and request correlation. The postmortem reports per-game median, P95 and maximum values and identifies request intervals beyond the configured cadence with associated request and observation measurements.

Gameplay prompts, script selection, recovery eligibility/ownership and reward calculation remain unchanged.

## Validation

Gameplay-script, postmortem, trace and version suites pass (188 passed). Selected PP-OCR and debug tests pass (20 passed). No gameplay benchmark was run; gameplay impact is unvalidated.
