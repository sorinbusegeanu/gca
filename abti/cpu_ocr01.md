# CPU OCR offline evaluation — PP-OCRv5 Mobile

## Scope and protocol

This evaluation reuses the saved CPU inference output in `data/experiments/ppocrv5_score_recognition/full_screen_results.jsonl`. The model pass used the retained `PP-OCRv5_mobile_det` and `PP-OCRv5_mobile_rec` models, CPU, four threads. I visually inspected all 285 retained debug screenshots in game-separated contact sheets (and checked readable OCR crops against the source images). The labels below describe visible fields/text, not game state from traces.

The tool definitions are independent queries over the same OCR output:

- **GetScore:** current score, including a score shown on a title/restart panel.
- **GetIndicators:** numeric Battery/Nutrients or Energy/Iron/Stone HUD fields. Icons without a numeric value do not count.
- **ReadInstructions:** visible controls, rules, tutorial and contextual hint text.

The artifact stores raw OCR regions, recognized strings, confidence and a single end-to-end `elapsed_ms` for each screenshot. It does **not** store outputs from three structured tools, detector-only time, recognizer-only time, or full independently transcribed expected strings/values for every screenshot. Consequently, the measurements below distinguish observable OCR field/text coverage from semantic tool accuracy. A literal field was counted as recognized only when its label and a numeric value were present in the OCR string. Per-screenshot recognition coverage is not the same as exact numeric accuracy or instruction word accuracy.

Detailed record: [cpu_ocr01_annotations.csv](cpu_ocr01_annotations.csv), three rows per screenshot, 855 rows total. It contains screenshot-level visually expected information, saved OCR text, confidence and the observed failure class. The evidence includes only debug screenshots; no gameplay rerun or model inference was done.

## Results: field/screenshot coverage

A relevant screenshot is one where the specified field/text is visible. “Correctly identified” here means that the saved OCR output includes a relevant literal field/text candidate. Where the output field's numeric value can be checked against the visible screenshot, it is reported in the exact-value column. Counts in this table are screenshot-level, so a screenshot with multiple indicator fields contributes one candidate hit if at least one requested field was recovered. False detections count a recognized field/value when the source image has no such field. OCR symbol fragments are not false semantic values unless they are presented as a field value.

### GetScore

| Game | Screenshots | Relevant | Correctly identified | Missed | False | Precision | Recall | Exact numeric value |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 50 | 45 | 0 | 45 | 0 | N/A | 0.0% | 0/45 (0.0%) |
| Blarglike | 57 | 54 | 53 | 1 | 0 | 100.0% | 98.1% | 53/54 (98.1%) |
| Cavebots | 78 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| Off Line | 100 | 100 | 87 | 13 | 0 | 100.0% | 87.0% | 87/100 (87.0%) |
| **Overall** | **285** | **199** | **140** | **59** | **0** | **100.0%** | **70.4%** | **140/199 (70.4%)** |

Precision is N/A when there are no positive predictions. Cavebots has no visible score field in these screenshots and is excluded from the accuracy denominator. Off Line’s 13 active-play screenshots have a visible numeric score but the OCR output does not reliably associate the isolated numeral with “Score”; this is a detection/field-association miss. The Blarglike combined OCR line contains `Score: 1` or `Score: 0`; the one relevant screenshot without a score candidate is a miss.

### GetIndicators

| Game | Screenshots | Relevant | Correctly identified | Missed | False | Precision | Recall | Numeric field/value accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 50 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| Blarglike | 57 | 54 | 53 | 1 | 0 | 100.0% | 98.1% | 106/108 fields (98.1%) |
| Cavebots | 78 | 78 | 78 partial | 0 complete / 78 partial | 0 | N/A | 59.5% field-level | 139/234 fields (59.4%) |
| Off Line | 100 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| **Overall** | **285** | **132** | **131** | **1** | **0** | **100.0%*** | **99.2% screenshot-level** | **245/342 fields (71.6%)** |

For Cavebots, the 78 screenshots each contain Energy, Iron and Stone. OCR produced a numeric Energy field in 75, a numeric Stone field in 64, and a numeric Iron field in **0** (the visible zero is commonly rendered as `日`). Thus no Cavebots screenshot has a complete three-field numeric result; all have at least partial indicator output. The field-level count is 139 numeric field candidates of 234 expected fields. For Blarglike, the two requested numeric indicators are Battery and Nutrients: 53 screenshots contain both recognized fields and one misses them. The 100%* precision refers only to syntactically recognized numeric fields; the artifact cannot prove every parsed value’s semantic correctness. The full-screen values checked in the sample evidence below include exact matches and direct failures.

### ReadInstructions

| Game | Screenshots | Relevant | Correctly identified | Missed | False | Precision | Recall | Screenshot text coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 50 | 5 | 4 | 1 | 0 | 100.0% | 80.0% | 4/5 (80.0%) |
| Blarglike | 57 | 0 | 0 | 0 | 0 | N/A | N/A | N/A |
| Cavebots | 78 | 78 | 57 | 21 | 0 | 100.0% | 73.1% | 57/78 (73.1%) |
| Off Line | 100 | 87 | 87 | 0 | 0 | 100.0% | 100.0% | 87/87 (100.0%) |
| **Overall** | **285** | **170** | **148** | **22** | **0** | **100.0%** | **87.1%** | **148/170 (87.1%)** |

Text coverage counts a screenshot as covered when at least one task-relevant instruction line or contextual hint is recovered. It does not claim character-level text accuracy. In Off Line, each of the six recurring control/rule lines is present as an exact OCR string on all 87 screenshots where it is visible: 522/522 repeated line instances (100%). Cavebots contextual hints are more variable; an instruction/hint candidate is recovered on 57/78 screenshots. For Asteroid Capitalist, useful controls/objective text is captured on four of five title/tutorial screenshots.

## Error categories and examples

| Tool / screenshot | Expected from visual inspection | Saved OCR output | Error classification |
|---|---|---|---|
| GetScore / Asteroid Capitalist `gga-1_asteroid_capitalist_100.jpg` | Gameplay score `$0` and nonnumeric life icons | `S`, `□`, `9`, `5`, symbol fragments; no score field/value | **Text not detected as a score field.** Tiny HUD contrast/scale fragments the score and confuses icons with characters. No score value can be safely identified. |
| GetScore / Blarglike `gga-1_blarglike_1004.jpg` | `Score: 1` in the HUD | `Battery: 48 / 50 Nutrients:1 Floor:1Score:1High Score:` | **Text detected and recognized, but semantic field boundaries are weak.** The score literal is recoverable; high score has no value and fields are concatenated. |
| GetIndicators / Cavebots `gga-1_cavebots_100.jpg` | Energy 20 (+1.0), Iron 0, Stone 0 | `Energy: 20 {+1.0]`, `Iron：日`, `Stone:日` | **Text detected, numeric text incorrectly recognized.** Energy is substantially correct; both zero glyphs are recognized as `日`. |
| GetIndicators / Cavebots `gga-1_cavebots_1004.jpg` | Energy 21 (+0.7), Iron 0, Stone 1 | `Energy: 21 (+0.7]`, `Iron:日`, `Stone: 1` | Energy and Stone are recognized; Iron zero is a recognizer failure, punctuation in the rate is also off. |
| GetScore / Off Line `gga-1_off_line_1000.jpg` | Title/restart screen score 46 and high score 46 | `Score: 46`, `Highscore: 46` | Correct field and value recognition; confidence 0.990 and 0.997 respectively. |
| ReadInstructions / Off Line `gga-1_off_line_1000.jpg` | Space to start, arrow-key movement, score rule, green-line health rule, blue-square recovery, orange-square hazard | All six corresponding lines present in OCR output | Correct text detection and recognition for the repeated rule panel; confidence ranges 0.933–0.985. |
| ReadInstructions / Asteroid Capitalist `gga-1_asteroid_capitalist_28.jpg` | WASD/arrow movement and mouse shooting, plus objective text | OCR captures controls and several objective lines with substitutions such as `HEYS` for `KEYS`, `MOUE` for `MOVE`, and `HAUE` for `HAVE` | Detected, with recognition substitutions. Meaning is mostly recoverable to a person, but no semantic normalization was evaluated. |

The CSV gives the saved OCR text and all region confidences for each screenshot. For every missed field, failure class is recorded as one of: relevant text/value not detected; text detected but numeric text not recognized; or candidate text detected but field meaning not identified. Semantic failures are only assigned where OCR text is present but a requested field cannot be safely separated or attributed. No tool implementation was run, so the study cannot measure errors introduced by a future parser after OCR.

## CPU latency

The stored per-screenshot `elapsed_ms` is the end-to-end call duration for detection plus recognition. The following values are recalculated from the 285 debug screenshot records using nearest-rank P95:

| Game | Screenshots | Mean CPU latency (ms) | P95 CPU latency (ms) | Detection stage | Recognition stage |
|---|---:|---:|---:|---|---|
| Asteroid Capitalist | 50 | 296.5 | 1021.4 | Not separately recorded | Not separately recorded |
| Blarglike | 57 | 379.6 | 498.1 | Not separately recorded | Not separately recorded |
| Cavebots | 78 | 207.1 | 278.6 | Not separately recorded | Not separately recorded |
| Off Line | 100 | 143.5 | 170.5 | Not separately recorded | Not separately recorded |
| **Overall** | **285** | **235.0** | **409.3** | **Not separately recorded** | **Not separately recorded** |

The older `latency_summary.json` pools all 533 screenshots across debug, episode and start/restart artifacts (235.4 ms mean, 424.1 ms P95); it is not used for the table above. No stage split can be reconstructed from saved total times.

## Integration assessment

- **GetScore — integrate only for clean, text-labelled HUDs, behind confidence and field checks.** Off Line and Blarglike show high screenshot-level coverage (87% and 98.1%). Asteroid Capitalist score is not extracted from its small symbolic HUD (0/45). Off Line active-play scores are missed when the only visible value is an isolated numeral. Further experimentation is justified on small HUD scale and explicit numeric-field association, without game-specific rules.
- **GetIndicators — limited integration is justified for Cavebots and Blarglike, but not as a universal numeric HUD reader.** Blarglike’s Battery/Nutrients OCR is strong. Cavebots reliably sees Energy and Stone values in many frames but fails to read the Iron zero glyph, leaving no complete three-indicator screenshot. Further experimentation is justified for tiny pixel-font numerals and field-wise confidence; avoid consuming uncertain numeric output as authoritative state.
- **ReadInstructions — strongest integration candidate.** Off Line’s repeated rules are recovered on all 87 relevant screenshots. Asteroid Capitalist controls/objective capture is useful but contains character substitutions. Cavebots contextual text is captured on 57/78 screenshots, with missed and small tooltip text. A consumer should preserve raw OCR text and confidence and treat outputs as partial observations. Further evaluation should score word/character accuracy on manually transcribed text before using instructions as reliable policy facts.

These are offline findings from one saved run and one game set. The OCR model/environment was not restored because no additional inference was needed to analyze the saved predictions. The agent, harness, CPU loop and reward mechanism remain unchanged.
