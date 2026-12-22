# GCA Starter V3.2.39 — B77–B84

## Scope

Correct strategic request cadence after slow inference, bound GPT execution-assessment image payloads, validate OCR and strategic response completeness, isolate screenshot validation failures, run independent Codex postmortem stages concurrently, retry PP-OCR initialization, and keep consolidated OCR prompts compact.

## Implementation

- Strategic scheduling remains sequential. Its next deadline is based on request submission; completion wakes the scheduler, which uses the latest published eligible observation when that deadline has passed. Completed responses remain harvested separately for gameplay arbitration.
- Execution assessment requests downsample/compress screenshot copies until the full serialized request (system prompt, prompt, schema and images) fits the app-server limit. Batch splitting remains available for oversized textual evidence.
- OCR assessments are matched by source observation and normalized message. Strategic assessments are matched by request, script and execution IDs. Valid rows are retained; missing rows are retried once and then represented as uncertain with a failure reason.
- Screenshot assessments are validated individually. Unknown, duplicate and missing rows are recorded; missing states become `unknown`. Valid execution, OCR, strategic and memory assessments survive invalid visual rows.
- The default Codex app-server postmortem path runs independent analysis stages in isolated backend instances concurrently. Injected clients remain sequential.
- PP-OCR processor initialization is retried after a bounded interval; queue accounting and shutdown remain in the worker's existing `finally` path.
- Consolidated OCR evidence retains normalized text, bounding box, first/last observation IDs and timestamps, occurrence count and the complete underlying observation-ID history. Classification requests use representative first/last screenshots.

## Validation

Focused and full-suite test results will be recorded after the implementation test pass. No gameplay benchmark was run; gameplay score impact remains unvalidated.
