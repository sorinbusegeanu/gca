# GCA Starter V3.3.38 — Log images attached to strategic requests

## Change

Each `model.request.created` trace event now contains `attached_image_count`, calculated from the exact prepared image-path list passed to the asynchronous model client. The debug trace records the count immediately at submission, including a request still in flight when the episode ends; response-side inference records preserve it as well.

## Validation

- Regression verifies the request trace count equals the number of paths received by the client: passed.
- Debug writer regression verifies `attached_image_count` survives in `vlm.request`: passed.
- Focused gameplay, debug and version suites: 197 passed.
- First 30-second smoke: 3 runtime request events each showed 1 attached image; the secondary debug file recorded only 2 requests because the final request was still in flight. This exposed the need for submission-time debug events.
- Repeat 30-second Cavebots smoke with `--no-postmortem`: complete, raw 29 / normalized 0.048333; all 3 submitted requests were present in both the runtime trace and debug events, each with `attached_image_count: 1`. Two responses completed before episode end; the third request was still in flight.
- Score impact is not expected; this was a short instrumentation smoke, not a gameplay optimization comparison.

## Version

- GCA Starter version: `V3.3.38`
- Benchmark profile: `V3.3.38-GCA-Starter`
