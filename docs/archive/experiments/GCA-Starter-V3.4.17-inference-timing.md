# GCA Starter V3.4.17 — consistent inference timing evidence

## Scope

Record request start and response arrival monotonic timestamps for lifecycle recovery and ordinary strategic inference in the same debug evidence format. Preserve the V6 prompt, gameplay policy and lifecycle behavior.

## Root cause

`_submit_strategic_request_internal()` already captured the request start boundary for both request types. `_strategic_request_finished()` already captured the completion boundary. Ordinary strategic response debug records included those values, but the successful lifecycle recovery response path omitted both when scheduling its prompt/response dump. `AsyncDebugDumpWriter` therefore wrote null timestamps for recovery `vlm.request` and `vlm.response` events.

## Correction

- `_harvest_strategic_response()` places its captured response-arrival boundary on the submission before response handling.
- `_schedule_strategic_debug_dump()` fills either timing field from the submission when a response branch does not pass it explicitly. The writer continues to put the same exact boundary on both the event timestamp and its payload field.
- The recovery response regression uses the real asynchronous dump writer and verifies request and response event timestamps and payload timing fields.
- The fix was registered in `V3.4.17-GCA-Starter`; the current V3.4.18 profile inherits it.

## Validation

The focused recovery timing regression passes. The GCA Starter debug and version-registry tests pass (25 passed), and the selected recovery regression set passes (3 passed). The combined gameplay, debug and version-registry command reports 316 passed and 3 failures in other cases: one failure-feedback delivery expectation and two client test doubles that do not accept the current `system_prompt` argument. None of those assertions cover timing metadata. No gameplay benchmark has run for V3.4.17; gameplay score impact is unvalidated.
