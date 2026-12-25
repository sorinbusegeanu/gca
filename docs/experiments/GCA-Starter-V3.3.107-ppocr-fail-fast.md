# GCA Starter V3.3.107 — PP-OCR fail-fast and normal-run logging

## Hypothesis

If PP-OCR is enabled, GCA must verify that the OCR worker is ready before gameplay and must stop a run after worker or inference failure. OCR status and the selected device must be observable without enabling debug evidence capture.

## Evidence and change

The no-debug V3.3.106 run had `ppocr_enabled: true` and `debug.enabled: false`. Its persistent Paddle worker repeatedly appeared and exited while `nvidia-smi` showed only Strata. The OCR subprocess stderr was discarded, service initialization and inference errors were not logged, and the service retried failures without failing gameplay.

V3.3.107 waits for successful PP-OCR model initialization during agent activation. Initialization failure aborts the run. Runtime inference failures and subprocess exits emit a bounded, source-correlated trace event, are logged with the error, and fail the next gameplay decision. The subprocess stderr is inherited by the runner log. Normal traces include the worker PID, selected inference device, completion latency and result count without saving full OCR text; full OCR evidence remains debug-only. ABTI now treats PP-OCR as enabled independently of debug and recognizes startup worker errors.

The previous worker passed explicit model paths under `data/experiments/ppocrv5_score_recognition/models`, but those directories were absent in this checkout. PaddleX does not fall back to its cache when an explicit missing `model_dir` is supplied, so the worker exited before loading weights and acquiring VRAM. The PP-OCRv6 tiny detector and PP-OCRv5 mobile recognizer are now kept in `models/ocr/` and loaded from there. Their inference parameter checksums are `853f7ed317d4f2f80de646842e5bbc32f9d39c601562cbe466cda42e4bafb1b1` and `2460da90875937c94db97eba74ae3d9e5d4c4c57c42f1f41531c09a26bcc771a`, respectively.

## Validation

Focused tests cover startup and inference failures, fail-fast policy activation, no-debug trace/device reporting, capability-health classification and version registration. A live worker smoke using the isolated Paddle environment initialized both models on `gpu:0`, completed a screenshot inference, and appeared in `nvidia-smi` at 284 MiB while resident. The five-file focused pytest run reported 414 passed and two failures because retained Blarglike and Cavebots screenshot fixtures are absent from this checkout. `compileall` and `git diff --check` passed. Gameplay score impact is unvalidated; no benchmark was run.
