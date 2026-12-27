# GCA Starter V4.0.1: Native V8 behaviours and Tesseract lifecycle

## Scope

V4.0.1 keeps V4 gameplay coordination in `agents/_gcav4`. It uses native CPU
actions, OpenCV behaviour perception, UCB exploration, asynchronous Strategic
Prompt V8 requests, Tesseract lifecycle recognition, and LLM-supplied gameplay
measurements. The V4 package no longer contains PaddleOCR services or the
strategic script module. V3 profiles and code remain selectable.

The gameplay loop observes the current frame, processes asynchronous lifecycle
OCR and V8 responses, detects objects, scores native actions, dispatches the
selected input, then attributes visual and LLM measurement changes to reward
and behavioural feedback. The lifecycle OCR worker runs off the decision loop
and sends source-frame-correlated recognition to `StartRestart`.

## Validation

Focused checks:

```text
.venv/bin/pytest -q tests/test_gcav4.py tests/test_capability_health.py
62 passed
```

The Tesseract regression synthesizes a title screen and verifies recognition of
`Press Any Key to Begin!`. The capability-health check verifies that the
historical PaddleOCR catalogue entry is disabled for target-oriented V4 while
remaining available to older profiles.

Two 30-second Blarglike episodes used the configured local Qwen V8 backend at
`http://127.0.0.1:8080/v1`. They are smoke validations, not a matched score
comparison:

| Run | Raw score | Normalized score | Trace evidence |
|---|---:|---:|---|
| `v401-blarglike-30s` | 4 | 0.0033296 | 3 model calls; 2 completed strategy responses; 38 guided decisions and 111 exploring decisions; player and target localization were both present in guided decisions; 149 action selections and 207 input dispatch events. |
| `v401-blarglike-30s-tesseract` | 1 | 0.0000 | Tesseract completed 29 recognitions: 2 start, 22 active, 2 restart and 3 unknown. The episode had 3 model calls, 1 completed and 1 invalid V8 response, 130 action executions and 175 input dispatch events. Behaviour remained in UCB exploration; no player or target localization was recorded. |

The second run verified the corrected Tesseract TSV invocation through the
integrated lifecycle path. The two outcomes vary substantially and do not
establish a score improvement. Perception and V8 guidance were exercised in the
first run; lifecycle recognition was verified in the second. A full acceptance
run and gameplay performance comparison remain unvalidated.

An earlier requested 300-second attempt also completed, but its endpoint
argument was empty, so all 30 strategic requests failed to connect. Its score
is excluded from V4 validation. No further 300-second episode was run after the
user set 30 seconds as the maximum duration for subsequent runs.

## Remaining evidence gaps

- The short episodes do not establish stable score performance.
- The second run did not localize player or targets; target-oriented execution
  was therefore not exercised there.
- A full-duration benchmark is intentionally not run under the user's current
  30-second limit.
- ABTI staged investigations completed with limited investigation status.

See the retained traces and results under
`data/experiments/V4.0.1-GCA-Starter/` for both 30-second runs.
