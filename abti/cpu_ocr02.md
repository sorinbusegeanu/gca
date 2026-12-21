# PP-OCRv5 Mobile offline experiments E2–E4

## Run and artifacts

The experiments use the same 285 retained debug screenshots from run `v243-20261221_120059-gcastarter` and the same `PP-OCRv5_mobile_det` / `PP-OCRv5_mobile_rec` CPU models. The existing environment at `data/experiments/.ppocrv5-venv` was usable (Paddle 3.2.2, PaddleOCR 3.8.0); no package restore or new model was needed. Four CPU threads were configured. No agent or harness files were changed.

Artifacts:

- `data/experiments/ppocrv5_score_recognition/e2_upscale_results.jsonl`: 570 full-pipeline outputs, 2× and 3×, with OCR regions and per-image timings.
- `data/experiments/ppocrv5_score_recognition/e3_local_recognition.jsonl`: 548 recognition-only crops from numeric-field-labelled polygons already present in the saved original OCR output.
- `abti/cpu_ocr02_structured.jsonl`: E4’s extracted score, high score, indicator values and instruction candidates per screenshot.
- `abti/cpu_ocr01_annotations.csv`: screenshot presence labels and original predictions reused as the reference.

The original annotations contain per-screenshot field-presence labels, but not a fully transcribed expected numeric value for each visible field or a complete instruction transcript. Thus E4’s precision/recall measures **screenshot-level field/candidate extraction** against visually labelled presence. Exact numeric value accuracy and character/word error rate are only reported where a repeated visible string/value is directly verifiable; they are not inferred from the OCR prediction itself.

## Reconciliation with cpu_ocr01

This rerun exposed several counting inconsistencies in the first report. The screenshot annotation rows are the denominators used here: 46 (not 45) Asteroid Capitalist score screenshots, four (not five) Asteroid Capitalist instruction screenshots, and 200 total score-relevant screenshots. For Off Line, only 84 original OCR strings contain a numeric `Score:` value; three other title panels read `Score: O` and are recognition errors, not successful score outputs. The previous report counted those three as numeric score hits. Cavebots Energy uses a full-width colon in three predictions, so the field parser accepts `:` and `：`; that yields 78 numeric Energy candidates rather than 75. All tables below use the revised, explicit matching rules and this annotation CSV.

## E2 — full-image preprocessing at 2× and 3×

Images were resized with Lanczos, then sent through the same detection and recognition pipeline. The “hit” criterion is the same literal field/text coverage used for the original pass: numeric value attached to a recognized score/indicator label, or a recognizable task-relevant instruction phrase.

| Tool | Game | Relevant screenshots | Original hits | 2× hits | 3× hits | 2× recall | 3× recall |
|---|---|---:|---:|---:|---:|---:|---:|
| GetScore | Asteroid Capitalist | 46 | 0 | 0 | 0 | 0.0% | 0.0% |
| GetScore | Blarglike | 54 | 53 | 54 | 53 | 100.0% | 98.1% |
| GetScore | Cavebots | 0 | 0 | 0 | 0 | N/A | N/A |
| GetScore | Off Line | 100 | 84 | 84 | 87 | 84.0% | 87.0% |
| GetIndicators | Asteroid Capitalist | 0 | 0 | 0 | 0 | N/A | N/A |
| GetIndicators | Blarglike | 54 | 53 | 54 | 54 | 100.0% | 100.0% |
| GetIndicators | Cavebots | 78 | 78 | 78 | 78 | 100.0% | 100.0% |
| GetIndicators | Off Line | 0 | 0 | 0 | 0 | N/A | N/A |
| ReadInstructions | Asteroid Capitalist | 4 | 4 | 4 | 4 | 100.0% | 100.0% |
| ReadInstructions | Blarglike | 0 | 0 | 0 | 0 | N/A | N/A |
| ReadInstructions | Cavebots | 78 | 57 | 57 | 57 | 73.1% | 73.1% |
| ReadInstructions | Off Line | 87 | 87 | 87 | 87 | 100.0% | 100.0% |
| **GetScore overall** | **All** | **200** | **137** | **138** | **140** | **69.0%** | **70.0%** |
| **GetIndicators overall** | **All** | **132** | **131** | **132** | **132** | **100.0%** | **100.0%** |
| **ReadInstructions overall** | **All** | **169** | **148** | **148** | **148** | **87.6%** | **87.6%** |

Screenshot hit counts can hide per-field misses: Cavebots is counted as a hit when any numeric indicator field is returned, even though `Iron: 0` remains unreadable in the baseline and both upscaled passes. By field, the baseline has 248 numeric indicator candidates out of 342 visible indicator fields: Blarglike Battery 53/54 and Nutrients 53/54; Cavebots Energy 78/78, Iron 0/78, Stone 64/78. At 2× the counts are 53/54, 54/54, 78/78, 0/78, and 65/78 respectively (250/342); at 3× they are 53/54, 54/54, 78/78, 0/78, and 64/78 (249/342). These are numeric-field output counts, not a complete value-level exactness claim.

**Interpretation:** 2× gained one Blarglike score and one Nutrients field; 3× gained three Off Line scores, while missing one Blarglike score and one Cavebots Stone field relative to the best variant. Neither scale helped Asteroid Capitalist’s symbolic score HUD or Cavebots’ zero-valued Iron field. No scale gives a consistent across-game improvement.

### E2 CPU timing

Each timing is a mean / nearest-rank P95 of the 285 images. “Inference” is `ocr.predict` only; preprocessing is measured separately. This includes both detector and recognizer because PaddleOCR exposes only a combined call in this run.

| Variant | Game | Mean preprocess (ms) | Mean inference (ms) | P95 inference (ms) | Mean total (ms) |
|---|---|---:|---:|---:|---:|
| 2× | Asteroid Capitalist | 78.4 | 1581.3 | 3055.1 | 1659.7 |
| 2× | Blarglike | 76.6 | 1630.0 | 1789.8 | 1706.6 |
| 2× | Cavebots | 68.0 | 1305.6 | 1423.4 | 1373.6 |
| 2× | Off Line | 19.7 | 396.8 | 466.3 | 416.5 |
| **2×** | **Overall** | **54.6** | **1100.0** | **1692.0** | **1154.6** |
| 3× | Asteroid Capitalist | 153.5 | 2719.4 | 4158.6 | 2872.9 |
| 3× | Blarglike | 149.0 | 2624.4 | 2881.0 | 2773.4 |
| 3× | Cavebots | 133.6 | 2060.0 | 2281.2 | 2193.6 |
| 3× | Off Line | 38.0 | 867.3 | 932.0 | 905.3 |
| **3×** | **Overall** | **106.6** | **1870.1** | **2772.3** | **1976.7** |

The original pass mean was 235.0 ms and P95 409.3 ms over the same 285 screenshots. PaddleOCR caps the longest image dimension at 4000 px; consequently some nominal 3× frames are reduced internally. Even with this cap, 3× inference averaged about 8× the original latency and 2× about 4.7×. Upscaling is not suitable for continuous gameplay at these costs without a materially narrower trigger.

## E3 — recognition on localized numeric regions

This pass reused the original detector polygons and ran only `TextRecognition` on expanded crops that already contained a score/indicator label. There were 548 crops: 53 Blarglike HUD boxes, 234 Cavebots fields, and 261 Off Line score/high-score/instruction-line boxes. No Asteroid Capitalist score-labelled numeric crop existed in the saved detection output, so its score was not eligible. As expected, E3 cannot recover a text region that E1 never detected.

| Game | Crops | Mean recognizer latency / crop (ms) | P95 (ms) | Numeric fields returned |
|---|---:|---:|---:|---|
| Asteroid Capitalist | 0 | N/A | N/A | No eligible score region |
| Blarglike | 53 | 38.3 | 50.4 | Battery 53, Nutrients 53, score 53 |
| Cavebots | 234 | 14.2 | 19.7 | Energy 78, Iron 0, Stone 66 |
| Off Line | 261 | 18.6 | 29.5 | Score 87 (84 values 46, 3 values 0) |
| **Overall** | **548** | **18.7** | **36.9** | **250 numeric indicator fields; 140 score screenshots** |

Total crop recognition time was 10.2 seconds (not counting crop extraction or model initialization). The recognizer improved Cavebots Stone from 64 to 66 numeric results and recovered three Off Line `Score: 0` values that the full-frame recognizer returned as `Score: O`. It did not fix any Cavebots Iron zero: all 78 localized crops still recognized the glyph as `日`. Blarglike fields were already one combined line, so localization produced no independent boxes and did not improve its field counts. Mean crop confidence was 0.860 Blarglike, 0.914 Cavebots and 0.993 Off Line; confidence did not rescue the Iron error.

## E4 — structured extraction from the saved raw OCR output

E4 is a deterministic parser over original OCR text; it performs no image inference. It extracts score and high-score numbers only when a text label and number are present, extracts numeric values after known indicator labels, and preserves instruction candidate strings verbatim when they contain generic control/objective language cues. No expected values are embedded in the extractor.

| Tool | Game | Screenshots | Relevant | Returned candidate | Missed | False-positive screenshots | Precision | Recall |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| GetScore | Asteroid Capitalist | 50 | 46 | 0 | 46 | 0 | N/A | 0.0% |
| GetScore | Blarglike | 57 | 54 | 53 | 1 | 0 | 100.0% | 98.1% |
| GetScore | Cavebots | 78 | 0 | 0 | 0 | 0 | N/A | N/A |
| GetScore | Off Line | 100 | 100 | 84 | 16 | 0 | 100.0% | 84.0% |
| **GetScore overall** | **All** | **285** | **200** | **137** | **63** | **0** | **100.0%** | **68.5%** |
| GetIndicators | Asteroid Capitalist | 50 | 0 | 0 | 0 | 0 | N/A | N/A |
| GetIndicators | Blarglike | 57 | 54 | 53 | 1 | 0 | 100.0% | 98.1% |
| GetIndicators | Cavebots | 78 | 78 | 78 partial | 0 complete | 0 | 100.0%* | 100.0%* |
| GetIndicators | Off Line | 100 | 0 | 0 | 0 | 0 | N/A | N/A |
| **GetIndicators overall** | **All** | **285** | **132** | **131** | **1** | **0** | **100.0%*** | **99.2% screenshot-level** |
| ReadInstructions | Asteroid Capitalist | 50 | 4 | 4 | 0 | 0 | 100.0% | 100.0% |
| ReadInstructions | Blarglike | 57 | 0 | 0 | 0 | 1 | 0.0% | N/A |
| ReadInstructions | Cavebots | 78 | 78 | 46 | 32 | 0 | 100.0% | 59.0% |
| ReadInstructions | Off Line | 100 | 87 | 87 | 0 | 0 | 100.0% | 100.0% |
| **ReadInstructions overall** | **All** | **285** | **169** | **137** | **32** | **1** | **99.3%** | **81.1%** |

`*` Screenshot-level presence only: it does not mean all three Cavebots values are correct. Numeric field output is 106/108 Blarglike fields and 144/234 Cavebots fields (Energy 78, Iron 0, Stone 66), 250/342 total. For visible, repeated Off Line score panels, 87 numeric outputs match the screenshot values (84×46 and 3×0); 13 active-play scores are missed. Blarglike score values are returned on 53/54 relevant screenshots. Full value-by-value accuracy across every dynamic Cavebots numeric state is not asserted because the retained independent annotation file records visible-field presence rather than a complete expected-value transcription.

The generic instructions parser has one false positive: Blarglike title text `Press Any`, which is an input prompt but not one of the annotated gameplay rules/objectives. It misses 32 Cavebots contextual-hint screenshots because their short tooltip wording does not match its generic language cues. This shows that raw OCR alone does not establish instruction semantics; a text candidate can be recognized while the gameplay meaning is still wrong or omitted.

## Failure-type comparison

- **Text not detected:** Asteroid Capitalist score remains absent at every scale; its HUD is small and symbol-like. Thirteen Off Line active-play scores remain unavailable to labelled extraction, despite isolated numerals appearing in OCR. E3 cannot repair these detector/field-association gaps.
- **Detected, incorrectly recognized:** Cavebots `Iron: 0` is consistently recognized as `Iron: 日` by full-frame, 2×, 3× and localized recognition. Three Off Line `Score: O` cases show why the 3×/localized recognizer recovered three values as zero. Cavebots Stone has intermittent zero recognition (`日`) and only slight recovery with localization.
- **Recognized text, wrong gameplay meaning:** Blarglike `High Score:` has no value but can be confused with the current score in naive text matching. E4’s `Press Any` candidate is real text but not a gameplay rule. Cavebots tooltip strings can be returned as raw text, but the generic extractor misses their contextual meaning. Structured extraction must preserve field labels and avoid interpreting OCR text fragments as tool answers.

## Conclusions

- **E2 preprocessing:** Further experimentation is justified only for event-triggered or selected-region scaling. 2×/3× yield small, inconsistent coverage changes and substantially higher latency; neither addresses the hardest missing symbolic score/zero-value cases. A 3× scale should be described as capped for the affected inputs.
- **E3 localized recognition:** This is the most promising efficiency experiment when a detector box already exists: tens of milliseconds per crop and small gains on Off Line and Stone. It is not a general fix. It cannot improve missing regions, and the key Cavebots Iron failure persists. Further work is justified for crop/recognizer settings on zero glyphs and isolated score boxes, with manual exact-value validation.
- **E4 structured extraction:** Label-driven extraction is effective on Blarglike and Off Line text-labelled scores and numeric indicators, but it cannot create evidence absent from OCR. Its recall remains limited by missed fields and its instruction extractor has a measured false positive and contextual misses. It is suitable as a transparent, confidence-bearing candidate tool with raw text retained, not as authoritative state. Further experimentation is justified on value-level ground truth and an explicitly evaluated instruction classifier/parser.

No additional model, fine-tuning, game-specific screen region, gameplay rule, or runtime integration was introduced. All experiments are offline and use the retained screenshots.
