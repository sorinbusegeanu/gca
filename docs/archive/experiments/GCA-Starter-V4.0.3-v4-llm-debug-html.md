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

## V4.0.3 structured-request corrections (B17–B22)

The active V4 profile resolves `--gamescaling-max-tokens` to 4,096 when the option is omitted. Explicit values still win, and the resolved value is passed to the Gamescaling Chat Completions request. The V8 text is fitted to the V3.x 3,000-token text-only budget with `ContextManager`; screenshots are estimated separately and do not consume that text budget. V8 rules, controls, current strategy and behavioural guidance, and gameplay feedback are retained while optional memory and older detail are compacted.

Screenshot sampling now follows `--sample-freq`, keeps at most `--llm-img` images in chronological order, includes the current frame, and uses the V3 strategic image preparation helper. Prompt construction, token estimation and image preparation run in a worker thread while native CPU decisions continue. Truncated API responses (`finish_reason=length`) are recorded as incomplete before JSON parsing; their raw text and finish reason reach debug events, and the last accepted strategy remains installed. V8 gameplay feedback now preserves separate behaviour/target-descriptor/object-count entries when multiple targets share a behaviour.

The V4 benchmark stdout now includes `Model response latency P50/P95` in seconds, computed from successful strategic model response samples across the run. It reports `N/A` when there are no successful response samples.

Acceptance coverage includes profile default and explicit output-token override, the outgoing request limit, 3,000-token prompt fitting, screenshot ordering/cap/current-frame handling, background preparation, incomplete-response retention and debug details, target-specific feedback, and V4 stdout P50/P95 formatting. Focused tests pass (56). The complete suite passes 2,456 tests and skips 13; 11 pre-existing tests fail because they assume the benchmark CLI defaults to `hybrid`, while the current requested CLI default is `gcastarter`. These failures are outside B17–B22 and this stdout addition. No gameplay benchmark was run.
