# PP-OCRv5 Mobile gameplay tools: offline screenshot assessment

## Scope and evidence

This is an assessment of one shared CPU OCR pass using the retained PP-OCRv5 Mobile detection and recognition models in `data/experiments/ppocrv5_score_recognition/`. The source run is `v243-20261221_120059-gcastarter`. Its retained `gcastarter_debug` screenshots comprise 285 images: Asteroid Capitalist 50, Blarglike 57, Cavebots 78, and Off Line 100. Existing output `full_screen_results.jsonl` contains OCR regions, text, confidence and elapsed time for all 285, as well as other artifact sources. No model was rerun.

Screenshots were inspected in game-separated contact sheets to establish visible UI families and examples. This inspection confirms that screenshots within a game include repeated states and that the games differ substantially in whether requested information is visibly rendered. It does not provide a complete, independently transcribed ground-truth record for every screenshot. Therefore the requested detection precision/recall, exact numeric accuracy, instruction text accuracy, and per-screenshot correctness/confidence cannot be calculated honestly from the current artifacts. OCR output cannot serve as its own ground truth. Those metrics are marked N/A below rather than inferred from keyword hits.

## Per-game results

| Tool | Game | Screenshots | Information present | Correctly identified | Missed | False detections | Recognition accuracy |
|---|---|---:|---:|---:|---:|---:|---:|
| GetScore | Asteroid Capitalist | 50 | N/A | N/A | N/A | N/A | N/A |
| GetScore | Blarglike | 57 | N/A | N/A | N/A | N/A | N/A |
| GetScore | Cavebots | 78 | N/A | N/A | N/A | N/A | N/A |
| GetScore | Off Line | 100 | N/A | N/A | N/A | N/A | N/A |
| GetIndicators | Asteroid Capitalist | 50 | N/A | N/A | N/A | N/A | N/A |
| GetIndicators | Blarglike | 57 | N/A | N/A | N/A | N/A | N/A |
| GetIndicators | Cavebots | 78 | N/A | N/A | N/A | N/A | N/A |
| GetIndicators | Off Line | 100 | N/A | N/A | N/A | N/A | N/A |
| ReadInstructions | Asteroid Capitalist | 50 | N/A | N/A | N/A | N/A | N/A |
| ReadInstructions | Blarglike | 57 | N/A | N/A | N/A | N/A | N/A |
| ReadInstructions | Cavebots | 78 | N/A | N/A | N/A | N/A | N/A |
| ReadInstructions | Off Line | 100 | N/A | N/A | N/A | N/A | N/A |
| **Each tool, overall** | **All four** | **285** | **N/A** | **N/A** | **N/A** | **N/A** | **N/A** |

N/A here means unavailable without a complete independent transcription and a specified tool-level extraction/acceptance rule. Detection precision/recall are likewise not derivable from OCR region counts alone. The same OCR regions are the shared input evidence for each proposed tool; no separate recognizer or game-specific rules were applied.

## CPU inference latency

Elapsed times are from the saved OCR run and are per screenshot for the shared detection-plus-recognition pipeline. They are not separate timings for the three proposed wrappers.

| Game | Screenshots | Mean (ms) | P95 (ms) |
|---|---:|---:|---:|
| Asteroid Capitalist | 50 | 296.5 | 1021.4 |
| Blarglike | 57 | 379.6 | 498.1 |
| Cavebots | 78 | 207.1 | 278.6 |
| Off Line | 100 | 143.5 | 170.5 |
| **Overall** | **285** | **235.0** | **409.3** |

Percentile uses nearest-rank P95. Timing is sensitive to CPU contention and should be treated as an observed run, not a throughput guarantee.

## Screenshot-level examples from independent visual inspection

The following examples contrast what is visible in the source screenshot with the stored OCR output. Confidence is the OCR recognizer confidence for the cited text where present; it does not mean the semantic field is correct.

| Screenshot | Expected information (visually inspected) | Recognized information | Correctness | Confidence |
|---|---|---|---|---|
| Off Line `gga-1_off_line_1000.jpg` | Score 46, high score 46; controls and rules on title screen | `Score: 46`, `Highscore: 46`, `Move around with Arrow Keys`, score/health rules | Exact visible values and rule text in OCR output | 0.99–1.00 for score fields; 0.93–0.98 for rule lines |
| Cavebots `gga-1_cavebots_100.jpg` | Energy 20 (+1.0), Iron 0, Stone 0; contextual hint panel | `Energy: 20 {+1.0]`, `Iron：日`, `Stone:日`; welcome/context hint text | Energy label/value mostly correct; Iron and Stone zero glyphs misrecognized | 0.834 energy; 0.804 Iron; 0.878 Stone |
| Blarglike `gga-1_blarglike_1004.jpg` | HUD numeric resources and score (small top-line game UI) | `Battery: 48 / 50 Nutrients:1 Floor:1Score:1High Score:` | Partial text capture; semantic field boundaries and final high score value are not resolved | 0.908 |
| Asteroid Capitalist `gga-1_asteroid_capitalist_100.jpg` | Gameplay HUD with score and life icons | Mostly isolated symbols such as `S`, `□`, `9`; no dependable numeric score value | HUD text detection/recognition and semantic identification fail on this visual style | Low, typically below 0.6 in this example |

## Failure analysis

- **Text detection:** Small, low-contrast HUD elements and symbol-based indicators in Asteroid Capitalist are fragmented into many candidate regions. Decorative/gameplay imagery in Blarglike also yields non-text regions. OCR region output alone cannot distinguish a missed text box from a game that has no textual representation for an indicator.
- **Text recognition:** Cavebots' `Iron: 日` in a screenshot where the visible value is `0` is a direct recognition failure. In Off Line, score and rules are readable. Blarglike often produces a long merged HUD line, indicating inadequate separation of adjacent fields.
- **Semantic identification:** Blarglike's merged `Floor`, `Score`, and `High Score` text demonstrates that OCR text presence does not establish correctly parsed fields or values. Likewise, icons are not numeric indicators, and title-screen rules should not count as current score/indicator values.
- **Ground-truth limitation:** The artifact includes no independent per-screenshot labels. The existing OCR output and annotations establish predictions only. A fully scored evaluation needs independent expected fields/text transcribed for all 285 screenshots, including a policy for partial instruction text and multiple numeric fields per image.

## Conclusion

The saved pass provides credible evidence of useful extraction on clear Off Line score/instruction text and Cavebots' HUD, but weaker extraction on dense/symbol-heavy Asteroid Capitalist HUD and merged Blarglike fields. It does not support the requested aggregate accuracy claims yet. No gameplay integration or harness changes were made.
