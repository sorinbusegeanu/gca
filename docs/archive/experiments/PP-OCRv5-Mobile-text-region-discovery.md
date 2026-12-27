# PP-OCRv5 Mobile text-region discovery experiment

## Scope and protocol

Offline CPU run on the 285 retained `gcastarter_debug` screenshot files from
`v243-20261221_120059-gcastarter`. The existing PP-OCRv5 Mobile detector ran once
per file. Every returned polygon was cropped from the original image and passed
independently to the existing PP-OCRv5 Mobile recognizer, matching the localized
recognition path used in the score experiment. Four CPU threads were configured.
No new model, package, agent or harness change was made. The screenshot set was
read only.

The raw output and annotated images are in
`data/experiments/ppocrv5_score_recognition/text_regions/`. Each JSONL record
contains source path, game, detection latency, summed crop-recognition latency,
total latency, every polygon and bounding box, recognized text, confidence and
per-crop recognition latency. `per_screenshot_expected_vs_recognized.jsonl`
joins those outputs to available independent labels.

## Ground-truth audit

`abti/cpu_ocr01_annotations.csv` supplies 855 labels (three capability rows for
each of 285 screenshots) for score, numeric indicators and instructions. It
records whether information is present and some prior OCR output, but it does
not provide manually drawn text-region coordinates. Most positive rows use the
status `recognized literal output; verify expected value/text`, without the
expected literal value or text. The separate verified score annotations are
available for 200 matching screenshots. There are no StartRestart labels, no
numeric health value transcriptions, and no graphical-indicator annotations.

Therefore that source is useful for screenshot-level field presence, but it is
not sufficient to calculate independent box localization precision/recall,
per-field exact recognition, false text-region detections, StartRestart metrics,
or graphical-health availability. Detector polygons cannot be relabeled as
ground truth. Individual unreadable text is not silently counted as a miss;
those fields remain unverified. This report leaves unsupported metrics as N/A.

## Detection and localized-recognition timing

Mean / nearest-rank P95 in milliseconds, for all 285 files. Crop recognition is
the sum of independent recognizer calls for the screenshot; total is detection
plus crop recognition.

| Game | Screenshots | Detection | Crop recognition sum | Total |
|---|---:|---:|---:|---:|
| Asteroid Capitalist | 50 | 69.0 / 91.7 | 255.5 / 992.3 | 324.5 / 1,045.4 |
| Blarglike | 57 | 61.2 / 72.1 | 154.3 / 174.3 | 215.5 / 243.4 |
| Cavebots | 78 | 59.5 / 68.8 | 142.8 / 248.8 | 202.3 / 314.6 |
| Off Line | 100 | 46.5 / 54.7 | 246.0 / 296.8 | 292.5 / 347.3 |
| **Overall** | **285** | **57.0 / 77.6** | **201.1 / 293.1** | **258.0 / 343.8** |

The earlier combined full-screen OCR run measured 235.0 / 409.3 ms overall. The
current pipeline's detection time is 57.0 / 77.6 ms, and its 201.1 ms mean crop
recognition sum brings total mean to 258.0 ms. This is a different timing
boundary from PaddleOCR's combined call, so total means are descriptive rather
than a strict speedup comparison. The earlier localized score-only recognition
experiment measured 18.0 / 45.6 ms per manually selected score crop overall;
the current figures include many text crops per screenshot and are not
directly comparable as a per-request latency.

## Capability results and comparison

| Capability | Screenshots | Relevant information | Localized regions / exact text / semantics | Precision / recall / accuracy | Assessment |
|---|---:|---:|---|---|---|
| GetTextRegions | 285 | N/A | N/A: no independent region boxes or full expected text transcripts | N/A | Not established |
| GetScore | 285 | 200 score-relevant labels; verified values on 200 matching screenshots | New pipeline exact values N/A; existing annotations report screenshot-level prior OCR hits 137/200 (68.5% recall) | Prior parser precision 100%, recall 68.5%; new exact accuracy N/A | Not suitable for integration from this result |
| StartRestart | 285 | N/A | N/A: no independent labels for instructions, controls or button coordinates | N/A | Not established |
| GetHealth | 285 | 132 indicator-relevant screenshots in existing annotations | New numeric exactness and graphical availability N/A | Prior parser: 131/132 screenshot-level candidates (99.2% recall), 100% precision; not full-field exactness | Numeric candidate extraction is promising, graphical support untested |
| ReadInstructions | 285 | 169 instruction-relevant screenshots | New exact transcript and semantic correctness N/A | Prior parser: 137 hits, 1 false positive; 99.3% precision and 81.1% recall | Candidate extraction only; not suitable as authoritative semantics |

These prior parser values come from the independent presence-label analysis in
`abti/cpu_ocr02.md`; they are not results for the new per-region pipeline.
Previous score experiments found 373/387 (96.4%) score-field detection recall
and 263/387 (68.0%) full-screen exact numeric accuracy, compared with 385/387
(99.5%) exact numeric accuracy when manually localized score crops were given
to the recognizer. Those localized results are conditional on a supplied score
region and do not establish an automatic locator. The new run makes region
predictions available but cannot quantify their accuracy without drawn GT boxes
and a new-model exact transcript audit.

## Failure attribution and annotated evidence

Every screenshot has an annotated prediction image under
`text_regions/annotated/<game>/`; polygons, recognized text and confidence are
shown. Per-screenshot expected/prediction joins are in
`text_regions/per_screenshot_expected_vs_recognized.jsonl`. The available
labels allow some field-presence miss analysis, but they do not distinguish a
new detector miss from a new recognizer error or semantic-parser error for each
positive field. Such failures are not inferred from the older OCR output.

Earlier independently checked evidence remains relevant: Asteroid Capitalist's
symbolic HUD defeated full-screen score reading; Cavebots `Iron: 0` was read as
`Iron: 日` even on localized crops; Off Line had three `Score: O` confusions
recovered by localized recognition. These findings motivate the region-first
experiment but do not substitute for current-model ground truth.

## Conclusion

The run demonstrates region boxes, per-crop text and confidence across all 285
files at 258.0 ms mean and 343.8 ms P95. The visual audit and available labels
support the additional screenshot-level results below. Complete
GetTextRegions box precision/recall and exact health/instruction text still
require per-region transcriptions that are absent from retained annotations.

## Visual audit and capability scoring of the saved run

All 285 screenshots were visually reviewed in 15 game-ordered contact sheets.
This established the StartRestart positive set (Asteroid Capitalist 4,
Blarglike 3, Cavebots 0, Off Line 87), confirmed the visible layouts, and
identified Asteroid Capitalist's graphical life-icon row. Existing independent
CSV labels provide screenshot-level GetScore, GetHealth and ReadInstructions
presence. The verified score file provides values and manual score crop
coordinates for 200 screenshot instances.

Screenshot-level semantic candidates were extracted from saved crop strings.
Because detector regions can split one line, boxes were grouped by visual line
and read left to right before applying generic field and instruction cues. A
hit means at least one relevant candidate was returned. Precision and recall
below are screenshot-level, not field-level exactness.

| Capability | Game | Screenshots | Relevant | Candidate hits | False positives | Missed | Precision | Recall | Exact value/text |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GetScore | Asteroid Capitalist | 50 | 46 | 0 | 0 | 46 | N/A | 0.0% | 0/46 |
| GetScore | Blarglike | 57 | 54 | 0 | 0 | 54 | N/A | 0.0% | 0/54 |
| GetScore | Cavebots | 78 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| GetScore | Off Line | 100 | 100 | 87 | 0 | 13 | 100.0% | 87.0% | 97/100 verified values |
| **GetScore** | **Overall** | **285** | **200** | **87** | **0** | **113** | **100.0%** | **43.5%** | **97/200 (48.5%)** |
| GetHealth numeric | Asteroid Capitalist | 50 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| GetHealth numeric | Blarglike | 57 | 54 | 52 | 0 | 2 | 100.0% | 96.3% | N/A: full expected values unavailable |
| GetHealth numeric | Cavebots | 78 | 78 | 78 | 0 | 0 | 100.0% | 100.0% | N/A: complete field values not independently transcribed |
| GetHealth numeric | Off Line | 100 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| **GetHealth numeric** | **Overall** | **285** | **132** | **130** | **0** | **2** | **100.0%** | **98.5%** | **N/A** |
| StartRestart | Asteroid Capitalist | 50 | 4 | 4 | 0 | 0 | 100.0% | 100.0% | 4/4 prompts; button boxes not scored |
| StartRestart | Blarglike | 57 | 3 | 0 | 0 | 3 | N/A | 0.0% | 0/3 prompts |
| StartRestart | Cavebots | 78 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| StartRestart | Off Line | 100 | 87 | 3 | 0 | 84 | 100.0% | 3.4% | 3/87 prompts |
| **StartRestart** | **Overall** | **285** | **94** | **7** | **0** | **87** | **100.0%** | **7.4%** | **7/94 prompts** |
| ReadInstructions | Asteroid Capitalist | 50 | 4 | 4 | 0 | 0 | 100.0% | 100.0% | N/A: no complete transcript set |
| ReadInstructions | Blarglike | 57 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| ReadInstructions | Cavebots | 78 | 78 | 46 | 0 | 32 | 100.0% | 59.0% | N/A: partial hint transcripts |
| ReadInstructions | Off Line | 100 | 87 | 87 | 0 | 0 | 100.0% | 100.0% | N/A: no per-crop transcript audit |
| **ReadInstructions** | **Overall** | **285** | **169** | **137** | **0** | **32** | **100.0%** | **81.1%** | **N/A** |

StartRestart expected controls from visual inspection are Play-button click for
Asteroid Capitalist, any key for Blarglike, and Space for Off Line. Only
Asteroid Capitalist has a visible button box. All 50 Asteroid Capitalist
gameplay screens show graphical life icons and no readable numeric life value.
The icon row is separate from numeric health availability.

### Score localization and exact recognition

The detector boxes were compared against retained manual score crops on 200
score-relevant instances. A localization hit means the union of predicted
boxes intersecting the manual field has IoU >= 0.30, allowing for the detector
to split adjacent text crops. The previous Blarglike ROI covered a merged HUD
row; visual review narrowed its score field to `[530, 6, 625, 29]` in native
screenshot coordinates. Recall is over relevant fields. Score-field false
detections cannot be counted because complete non-score text GT boxes are not
available.

| Game | Relevant | Localized | Localization recall | Exact numeric | Exact accuracy | Exact given localization |
|---|---:|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 46 | 44 | 95.7% | 0 | 0.0% | 0.0% |
| Blarglike | 54 | 0 | 0.0% | 0 | 0.0% | N/A |
| Cavebots | 0 | 0 | N/A | N/A | N/A | N/A |
| Off Line | 100 | 97 | 97.0% | 97 | 97.0% | 100.0% |
| **Overall** | **200** | **141** | **70.5%** | **97** | **48.5%** | **68.8%** |

The region-first score exactness (48.5%) is below the previous full-screen
result of 68.5% (137/200). It misses all Blarglike score fields. Asteroid
Capitalist's score area is usually localized but `$0` is not recognized
numerically. Off Line reads correctly when localized. Prior manually localized
recognition remains 385/387 (99.5%), conditional on an externally supplied
score crop; it does not validate automatic localization.

### Latency and per-screenshot evidence

Semantic extraction took 0.037 ms mean / 0.057 ms P95. Including extraction,
end-to-end mean / P95 was 258.064 / 343.829 ms. Detection and crop-recognition
latencies per game are in the earlier table. These are one CPU run.

`text_regions/manual_visual_audit_and_predictions.jsonl` contains all 285
source screenshots, current boxes/text/confidences, independent presence
labels, StartRestart prompts/controls, and verified score values/ROIs where
available. `text_regions/score_per_screenshot.jsonl` includes each verified
score value, manual ROI, current prediction and exact-match result.
The 15 visual audit sheets are retained under
`text_regions/manual_review_sheets/`.

GetTextRegions still has no complete independently transcribed box set, so its
localization precision/recall and exact text accuracy are N/A. Full numeric
health values, complete instruction transcripts, and point-level StartRestart
button localization are also not fully scored. The available evidence supports
Off Line score recognition and Asteroid Capitalist StartRestart only as narrow
screenshot-family candidates; it does not justify authoritative general
harness integration.
