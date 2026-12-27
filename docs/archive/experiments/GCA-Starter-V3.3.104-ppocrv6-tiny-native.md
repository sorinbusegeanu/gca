# GCA Starter V3.3.104 — PP-OCRv6 tiny at native resolution

## Configuration

The production OCR worker uses `PP-OCRv6_tiny_det`, native screenshot
resolution (`limit_side_len=4000`, `limit_type=max`), and original image
preprocessing. It retains `PP-OCRv5_mobile_rec`. Detector inputs are aligned
by PaddleX to multiples of 32; the Blarglike screenshots were 1600×1000 and
the aligned detector raster was 1600×992. The model files are stored in
`data/experiments/ppocrv5_score_recognition/models/PP-OCRv6_tiny_det_infer/`.

## Verification

Focused tests:

```text
tests/test_version_registry.py
tests/test_gcastarter_ppocr_service.py
61 passed
```

The first V3.3.103 run exposed a worker initialization error:
`NameError: name 'models' is not defined`. All 121 PP-OCR events in that run
were errors, so its raw score is not evidence about the detector configuration.
V3.3.104 restores the local model path setup and reruns the benchmark.

## 60-second Blarglike run

Invocation kept the previous V3.3.102 settings: Qwen4 compact, reasoning off,
V5 strategic prompt, 8-second strategic interval, 10-second initial wait,
0.4-second screenshot interval, seed 67, and debug evidence enabled.

Artifact: `data/experiments/v33104-20261224_163910-gcastarter/`

- Raw score: **2**; normalized score: **0.0011098779**. This ties V3.3.102's
  prior single-run score and does not demonstrate a gameplay improvement.
- PP-OCR: **62/62 complete events**, zero errors, all on `gpu:0` at 1600×1000
  source resolution.
- The run captured 78 observations and completed OCR on 62 of them (79.5%).
  V3.3.102 completed 140 OCR events from 155 captured observations (90.3%).
- Score extraction: **61 found, 1 missing**. OCR values were `1` in 39 results
  and `2` in 22 results. The final retained screenshot visibly shows score 2,
  matching OCR's `Floor:1 | score: 2` at 59.8 seconds and the evaluator's raw
  score 2.
- Lifecycle results: one start classification and 61 active classifications;
  the run did not contain a restart screen.
- End-to-end PP-OCR latency across completed events: mean 335.5 ms, P50 322.9
  ms, P95 454.4 ms, maximum 1001.0 ms. This includes targeted indicator
  recognition and capability extraction.
- Against V3.3.102's 140 completed events, mean/P50/P95 were 161.2/157.1/220.1
  ms. V3.3.104's OCR pass was slower and completed on a smaller fraction of
  captured observations. This is a single-run comparison, so it does not
  isolate detector cost from runtime scheduling or concurrent inference load.
- Model response latency: P50 4.70 s, P95 6.88 s.

The observed OCR path initialized and produced useful HUD values. One missed
score occurred on the opening start screen, where no active score value was
available. The gameplay score ties the prior run; no score gain is established
by this single comparison.
