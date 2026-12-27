# GCA Starter V4.0.3: V4 LLM calls in debug HTML

## Defect

V4 records strategic requests as `model.request.created` and `model.response` events, with request IDs nested in each payload. The HTML history renderer only recognized the older `vlm.request` and `vlm.response` events with top-level IDs, so V4 pages showed screenshots and an empty LLM section.

## Change

The HTML renderer now recognizes both event formats and pairs V4 requests and responses by their nested request IDs. It displays status, timing, errors and screenshots associated with each request. V4 debug capture now persists the full system and user prompts, attached screenshot references, parsed response and request errors through the existing asynchronous debug writer.

The retained V4.0.1 Blarglike report was regenerated and the managed HTML server restarted. The page now displays the two recorded strategic calls; both had failed with HTTP 502 from the configured model endpoint, so no model response content exists for that run.

## Acceptance tests

- A V4-only model event pair with nested IDs renders one LLM card, its attached screenshot and its failure text without legacy `vlm.*` events.
- A V4 strategic request writes the system/user prompts, request ID, attached screenshot observation IDs and parsed response through the debug writer.
- Existing GCA Starter debug rendering, ZIP generation and V4 policy behavior remain covered by the debug/V4 test suites.

## Validation

`tests/test_gcastarter_debug.py tests/test_gcav4.py`: 53 passed before V4.0.3 profile-registration assertions were updated. No gameplay benchmark was run.
