# PP-OCR detector evaluation benchmark

## Reproduction

Run the isolated evaluator with the existing Paddle environment:

```bash
data/experiments/.ppocrv5-venv/bin/python tools/ppocr_detector_benchmark.py
```

The default run evaluates the same frozen 285 retained screenshots over four
detectors and six scenarios. The manifest records each source path and SHA-256
and is saved with outputs. `--models`, `--scenarios`, `--device`, `--limit`, and
`--output` allow selecting a subset or a temporary output directory. A capped
run is a smoke run and must not be reported as the benchmark result.

The detector models are `PP-OCRv5_mobile_det`, `PP-OCRv5_server_det`,
`PP-OCRv6_tiny_det`, and `PP-OCRv6_small_det`. The recognition model is always
`PP-OCRv5_mobile_rec`. Scenario S01 uses PaddleX's 960 px detector limit. S02
and S04 use original screenshots, S03 applies CLAHE contrast normalization,
and S05/S06 resize screenshots to 2x before detector preprocessing. S04/S06
run the contrast pass when first-pass OCR has no lifecycle cue and combine
non-overlapping recognized regions.

For native and 2x cases, the detector's max-side limit is 4000 px. PaddleX
rounds each detector input dimension to the nearest multiple of 32. The
evaluator instruments its installed `DetResizeForTest.resize` call and stores
the actual raster dimensions by scenario in each JSON result. This records
model alignment/cap behavior instead of assuming requested and effective sizes
are identical.

## Metric and label scope

All 285 rows come from the retained `text_regions/start_restart_ground_truth`
audit and cover Asteroid Capitalist (50), Blarglike (57), Cavebots (78), and
Off Line (100). The same screenshots and labels are reused for every cell.
Score ground truth is joined where available; it covers 200 annotated
screenshots in three games. `cpu_ocr01_annotations.csv` contains semantic
presence notes, but not exact numeric values or text boxes for all screenshots.

The complete lifecycle metric is reported as N/A: the retained 285-image set
has start and active labels but no restart examples, and does not fully label
recovery-control correctness. Score exact-value accuracy and detection coverage
are measured only on the manually labeled score ROIs. They must not be
interpreted as full-page text detection coverage. General independent text-box
annotations, including systematic small/low-contrast/resource boxes, are not
present in the retained corpus. No aggregate full-text coverage or complete
lifecycle accuracy should be claimed until those labels are added.

Latency measures the complete per-image pipeline: image loading, requested
scale/preprocessing, detector pass(es), recognition, region combination, and
capability extraction. P50/P95 are over image-level end-to-end times. VRAM is
the Paddle allocator peak for the evaluator process after models are loaded;
CPU runs report N/A. The production OCR worker/configuration is not imported or
modified.

## Artifacts

The default output directory is `data/experiments/ppocr_detector_benchmark/`.
It contains the frozen manifest, run metadata, one JSON file per detector and
scenario with per-image outputs and per-game summaries, and a sorted Markdown
results table. Results are sorted worst to best using lifecycle accuracy,
indicator accuracy, text coverage, P95 latency, then peak VRAM. Unsupported
metrics remain N/A and therefore cannot be mistaken for measured zeroes.
