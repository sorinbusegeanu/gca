# PP-OCRv5 Mobile score recognition experiment

## Scope

This is a standalone CPU OCR experiment against the latest retained four-game evaluation, `v243-20261221_120059-gcastarter` (2026-12-21). It processed all 537 retained game screenshots across the episode screenshot, debug screenshot, start/restart, and four final-frame folders. Those files contain 159 unique image hashes; copied screenshots are repeated between artifact folders and remain in the reported instance counts because they were all retained by the run.

The run used start/restart evaluation. Its `results.json` has no evaluator raw score values (`raw_score` and `normalized_score` are null), so score ground truth below is transcribed from visible score fields in the screenshots. We did not treat energy, inventory, or resource counters as scores. Cavebots shows Energy/Iron/Stone counters but no visible score field in the retained screenshots, so score-specific accuracy for Cavebots is N/A.

The ground-truth audit covers 387 screenshot instances with a visible score field: Asteroid Capitalist 103, Blarglike 69, Off Line 215. It marks the other 149 instances as no visible score field. Ground-truth values were transcribed from actual score fields and manually cross-checked on deduplicated score crops: 55 unique Asteroid Capitalist images, 5 Blarglike images, and 17 Off Line images. Values observed were Asteroid Capitalist: 0 in all 103; Blarglike: 0 in 8 and 1 in 61; Off Line: 0 in 9, 10/17/21/23/25/28/32/35/39/43 in the active gameplay captures, and 46 in 181 terminal or active captures. Counts reflect retained image instances, including duplicates.

## Models and runtime

- Official detection archive: `PP-OCRv5_mobile_det_infer.tar`, 4.7 MB, SHA-256 `50446e5d01ac2a73d5319c89513281f6578414c888c602f9af13f93feefffc58`.
- Official recognition archive: `PP-OCRv5_mobile_rec_infer.tar`, 16.0 MB, SHA-256 `566b9512b34e34a9f0db54d87b51fa5a0b9ed2cf1ab7e49728cc0b8b5a64f414`.
- Download source: PaddleOCR's official `paddle3.0.0` inference model archives, unpacked under `models/`; see [official model list and local inference docs](https://www.paddleocr.ai/latest/en/version3.x/inference_deployment/local_inference/cpp/OCR.html), [mobile detector model card](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det), and [mobile recognizer model card](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec).
- Isolated runtime: Python 3.12, PaddlePaddle 3.2.2, PaddleOCR 3.8.0, PaddleX 3.8.0, NumPy 2.3.5. `device='cpu'`; four OpenMP/BLAS threads. Runtime check returned `cpu`.
- The inference scripts point directly to the local model directories. No remote inference endpoint or game/agent runtime was used.

## Results

Full-screen latency includes PP-OCRv5 Mobile detection and recognition on the complete screenshot. Localized latency covers only PP-OCRv5 Mobile recognition on a manually annotated score crop (crop decoding and file I/O are excluded). Latencies are wall-clock milliseconds after model initialization.

| Game | Score text detection recall | Full-screen exact numeric | Full-screen incorrect / missed | Localized exact numeric | Localized incorrect / missed | Full-screen latency mean / P95 (ms) | Localized latency mean / P95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 101/103 (98.1%) | 0/103 (0.0%) | 101 / 2 | 103/103 (100%) | 0 / 0 | 376.3 / 1,696.9 | 11.9 / 13.1 |
| Blarglike | 67/69 (97.1%) | 67/69 (97.1%) | 0 / 2 | 67/69 (97.1%) | 2 / 0 | 378.3 / 504.7 | 39.3 / 53.3 |
| Cavebots | N/A: no visible score field | N/A | N/A | N/A | N/A | 224.3 / 306.0 | N/A |
| Off Line | 205/215 (95.3%) | 196/215 (91.2%) | 9 / 10 | 215/215 (100%) | 0 / 0 | 176.6 / 210.7 | 14.0 / 19.5 |
| **Overall scored instances** | **373/387 (96.4%)** | **263/387 (68.0%)** | **110 / 14** | **385/387 (99.5%)** | **2 / 0** | **261.0 / 464.2** | **18.0 / 45.6** |

The localized recognition rows use the manually identified score region as input. Therefore, localized “missed” counts are zero by construction of the recognition-only task; full-screen score-region misses remain included in full-screen recall and full-screen numeric accuracy. This localized result does not measure an automatic score-region locator.

## Failure inspection

- **Asteroid Capitalist:** the full-screen pass sees the stylized score glyphs as separate boxes and emits values such as `S`, `5`, `□`, or `口` for the visible `$ 0`. It detected the score area in 101 of 103 score-visible screenshots but read no numeric score exactly. On the manually annotated numeric-only crop, the recognizer returned `0` in all 103 screenshots, with 0.58 confidence on the initial example. The crop resolves recognition only because the score digit has already been located.
- **Blarglike:** full-screen OCR read the score field correctly in 67 screenshots. Two screenshots show a partially occluded HUD. The localized model returned `I sc :0 |` for both rather than a usable number; both are retained as errors. Other score lines were read as 0 or 1.
- **Off Line:** full-screen OCR read 196 values exactly, missed 10 score readings, and misread the title-screen `Score: 0` as `Score: O` in 9 screenshots. With manually supplied score crops, the recognizer read all 215 numeric values exactly.
- **Cavebots:** numeric resource counters are readable, but they are not score fields and were excluded from score accuracy.

The `gt-audit-*.jpg` sheets retain the deduplicated visual ground-truth review. `failure_reviews/` images mark ground-truth score regions and show the full-screen and localized output side by side. `annotated/` contains all 537 full-screen overlays with detected polygons, recognized strings, and model confidence. `localized_annotated/` contains annotated score crops for all 387 score-visible instances.

## Assessment

PP-OCRv5 Mobile is fast and highly accurate once a score-only region is supplied: 99.5% exact numeric accuracy over 387 retained instances, with 18.0 ms mean and 45.6 ms P95 CPU recognition latency. That result is conditional on manual score-region annotation and is concentrated in three visible score styles; many image instances are exact duplicates.

As a standalone full-screen Score_Recognition tool, the model is not sufficiently reliable on this evidence. Full-screen score text detection recall was 96.4%, but exact numeric accuracy was 68.0%. The largest failure is the Asteroid Capitalist stylized HUD: the score region is detected, but the digit is never recognized as numeric. Off Line also has 10 full-screen misses and 9 `O`/`0` confusions. Full-screen inference has 261 ms mean latency and 464 ms P95, with Asteroid Capitalist at 1,697 ms P95 on CPU. Localized recognition could be a useful component after a general score-region locator is independently validated; this experiment does not establish that locator or justify integration.

## Reproduction and artifacts

Use the isolated environment and local model files:

```bash
data/experiments/.ppocrv5-venv/bin/python data/experiments/ppocrv5_score_recognition/run_ocr.py
data/experiments/.ppocrv5-venv/bin/python data/experiments/ppocrv5_score_recognition/run_localized.py
data/experiments/.ppocrv5-venv/bin/python data/experiments/ppocrv5_score_recognition/recheck_asteroid_numeric_crop.py
data/experiments/.ppocrv5-venv/bin/python data/experiments/ppocrv5_score_recognition/complete_localized_misses.py
data/experiments/.ppocrv5-venv/bin/python data/experiments/ppocrv5_score_recognition/score_final_frames.py
data/experiments/.ppocrv5-venv/bin/python data/experiments/ppocrv5_score_recognition/finalize.py
```

Key retained outputs:

- `metrics.json` — per-game and aggregate metrics.
- `score_ground_truth.jsonl` — visible score values, full-screen reads, localized reads, confidence, and manually annotated score crop coordinates.
- `full_screen_results.jsonl` — full-screen recognized boxes and confidence per screenshot.
- `localized_results.jsonl`, `localized_manual_misses.jsonl`, and `final_frame_localized.jsonl` — recognition-only crop results.
- `annotated/`, `localized_annotated/`, `failure_reviews/` — retained visual evidence.
- `models/` — both official pretrained model archives and extracted inference files.

No agent, existing OCR tool, benchmark configuration, or game code was modified.
