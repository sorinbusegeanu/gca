# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Poor objective progress: the Core was not developed into an economy/defense, and the battle ended in defeat. Final evaluator score is 69 (normalized 0.28); the observed peak was 168 at 173.6 s, not the final score. The trace does not identify the specific gameplay cause of the score resets.
Evidence: gga-1:cavebots:5996, health-step-571, health-step-601, health-step-636, gga-1:cavebots:4480

#### Recovery

Two restarts were confirmed, averaging 6.76 s. They restarted battles but did not recover the run to its previous peak: score later reset again and the final score was 69. No initial start was recorded. Restart speed was reasonable; restart strategy/outcome was poor or uncertain.
Evidence: 7ee5fc681ee74edd9612f0db0f35fd32, bbc0b416ae5943e28b9926db3fd4dc9f, health-step-601, health-step-801, stop-final

#### Execution

No script validation or execution failures; 223 steps completed. Physical inputs were usually confirmed, but many representative strategic attempts were pending/unconfirmed. Repeated fixed-coordinate left-clicks and camera scrolling produced little demonstrated objective progress. No assessed action outcomes exist, so action effectiveness cannot be formally classified. Resource evidence shows Energy regeneration, while Iron remained 0 and Stone stayed low; no generator/turret/factory build is evidenced.
Evidence: 003f2ee01d264521b1b1f4ad0223a572, 6ef0657be386469fb5b4f387d9d11dbc, e1b81027038447cab0d520864641f83d, b40ba7e1d24242a0a92ea8b9ca3d0a42, gga-1:cavebots:5996, gga-1:cavebots:3252

#### Strategic LLM

37 requests, 34 responses, no recorded failures, but mean response latency was 7.33 s and median source-to-execution delay 9.37 s. Recommendations repeatedly guessed Core location and proposed digging without reliably resolving adjacency; some contradicted the visible 'Unreachable block' / failed-dig evidence, and repeated moving/scrolling delayed setup. The advice correctly recognized right-click movement and the need to establish resources/defenses, but did not convert that into verified construction. Zero A03 assessments means no formal classifications were recorded, not that runtime reward attribution or CPU learning was absent.
Evidence: 81bbae0a0bc54103a644cf49f5bdbb14, 0dc8217cfacc4da9aba165938d530c39, 68023e829c2e4bf48c6ec241c071514b, 60505fc5bda44353b807954295bd371f, gga-1:cavebots:5996

#### OCR

OCR captured useful instructions and errors: 'Harvesters collect it,' 'Unreachable block,' 'Error: can't dig here,' 'Forest area >> RMB to move here,' and 'Order: move here.' Yet the strategic classification count is zero across 4,082 recognized regions, so postmortem classification is absent; it does not prove the controller ignored OCR at runtime. Core HP OCR often failed/was blank, limiting health interpretation.
Evidence: gga-1:cavebots:740, gga-1:cavebots:3252, gga-1:cavebots:4820, gga-1:cavebots:4984, gga-1:cavebots:5996

#### Memory

Strategic memory retained the key constraint that digging requires adjacency to open ground and noted repeated dig errors; this was useful. However, later findings continued to repeat uncertain Core-position guesses and retry similar fixed-coordinate digs despite those warnings. Four memory records were omitted from the supplied sample, so broader retention quality is uncertain.
Evidence: 81bbae0a0bc54103a644cf49f5bdbb14, 0dc8217cfacc4da9aba165938d530c39, 60505fc5bda44353b807954295bd371f, gga-1:cavebots:3252

#### Prioritized recommendations

1. Replace speculative repeated clicks with a short closed-loop dig routine: use current screenshot/tooltips to identify a confirmed reachable adjacent tile, issue one dig, then verify terrain/resource or error change before selecting the next tile. Stop repeating a coordinate after a failed-dig message. (evidence: gga-1:cavebots:3252, gga-1:cavebots:5348, gga-1:cavebots:5996, 101b2dc55c454e37949697578ab46389)
2. Once a valid route/resource tile is found, prioritize the stated economy-to-defense sequence: collect resources and build a generator, then turret/bot production before mutant pressure escalates. No such structure is evidenced in this run. (evidence: gga-1:cavebots:740, gga-1:cavebots:4820, gga-1:cavebots:5996)
3. Use restart only after defeat is confirmed; on restart, apply a concise tested opening rather than repeating exploration. Preserve the best single-battle survival score and avoid unverified actions that risk ending it. (evidence: gga-1:cavebots:4480, 7ee5fc681ee74edd9612f0db0f35fd32, bbc0b416ae5943e28b9926db3fd4dc9f, health-step-601)
4. Reduce strategic latency and stale spatial actions: keep plans brief, ground coordinates in the latest frame, and avoid long camera-scroll sequences when the Core/target can be re-localized directly. (evidence: 81acc41ff14940e09f8dcb8eb13f2860, 85956f5ef90647f18887077c4b9173ec, d1304ade8b8d4f1d9382babe424890cd)

## Cross-game assessment

**Status:** complete

### Common harness defects

- No cross-game comparison is possible from the supplied evidence: only cavebots is represented. Cavebots has 0 recorded score-change measurements despite an evaluator score progression, so harness action-outcome attribution is incomplete.
- A03 outcome classifications are zero and 4,082 OCR regions await strategic assessment. These are missing postmortem classifications, not proof that runtime reward attribution, learning, or OCR use was absent.
- Strategic recommendations are slow for spatial decisions: mean response latency is 7.33 s and median source-to-execution delay is 9.37 s; 33 requests exceeded the 10 s expected interval.

### Game-specific problems

- Cavebots ended at evaluator raw score 69 / normalized 0.28, below the observed peak of 168 at 173.6 s. The cause of the score resets is not established; benchmark best score was not supplied. [stop-final, health-step-571]
- The run did not demonstrate an economy/defense build: Iron remained at 0, Stone stayed low, and no generator, turret, or factory construction was evidenced. Repeated fixed-coordinate digging continued despite a recorded “can't dig here” message. [gga-1:cavebots:5996, gga-1:cavebots:3252]
- Two confirmed restarts averaged 6.76 s, but score later reset again. Restarting without a tested opening did not preserve the earlier observed peak. [7ee5fc681ee74edd9612f0db0f35fd32, bbc0b416ae5943e28b9926db3fd4dc9f, health-step-601, health-step-801]
- Spatial findings often relied on uncertain or stale localization; recommendations repeated speculative digging and scrolling rather than establishing a verified route. [81bbae0a0bc54103a644cf49f5bdbb14, 85956f5ef90647f18887077c4b9173ec]

### Transferable gameplay knowledge

- Use short closed-loop interactions for spatial tasks: localize a reachable target from the current frame, act once, verify the result, and change the plan after a failure. Cavebots explicitly showed both failed digging and move-here instructions. [gga-1:cavebots:3252, gga-1:cavebots:4820, gga-1:cavebots:4984]
- In Cavebots, prioritize resource collection and an economy-to-defense progression before pressure escalates; OCR indicates harvesters collect resources, while the run provides no evidence that production or defenses were built. [gga-1:cavebots:740, gga-1:cavebots:5996]
- Restart only after confirmed defeat and resume with a concise, tested opening; this is more promising than repeating exploration that did not recover the run’s earlier score. [gga-1:cavebots:4480, 7ee5fc681ee74edd9612f0db0f35fd32, health-step-601]

### Script consolidation decisions

- Replace the 99 registered, mostly one-off coordinate variants with a small parameterized dig/move/scroll toolkit. Keep actions distinct where the control semantics differ, but do not preserve speculative duplicates as separate learned scripts. [script_changes, script_execution_counts]
- Retain verified input primitives, but attach fresh-frame preconditions and a post-action check to spatial scripts; prevent replaying a coordinate after a failed-dig signal. [gga-1:cavebots:3252, 003f2ee01d264521b1b1f4ad0223a572, 6ef0657be386469fb5b4f387d9d11dbc]
- Fix duration/status reconciliation before relying on scripts as evidence of completion: one scroll request for 500 ms was recorded as 200 ms and pending/unconfirmed, despite no script-level execution failure. [script_execution_counts]

### Prioritized recommendations

- P1 — Implement the verified adjacent-tile dig loop and stop on failure; confirm terrain/resource change before continuing. This directly addresses repeated ineffective coordinate actions. [gga-1:cavebots:3252, 101b2dc55c454e37949697578ab46389]
- P2 — Use a tested opening that gathers resources and builds generator, then defenses/production; require observed construction and resource deltas rather than assuming a click succeeded. [gga-1:cavebots:740, gga-1:cavebots:5996]
- P3 — Reduce spatial-action latency and stale plans: shorten strategic responses, ground coordinates in the newest screenshot, and avoid unnecessary scrolling. [81acc41ff14940e09f8dcb8eb13f2860, 85956f5ef90647f18887077c4b9173ec]
- P4 — Audit score/reset and harness attribution separately: preserve the distinction between final evaluator score 69, observed peak 168, and unavailable benchmark best; add score-change/action linkage and formal outcome assessment without inferring cause from pixel changes. [stop-final, health-step-571, benchmark_score]

## Deterministic evidence and metrics

## cavebots — v3333-20261223_081041-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 69.0; highest observed evaluator sample: 168.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 30 change(s) across Energy, StONE: 28 increased and 2 decreased; maximum values changed in 0 reading(s); 29 change(s) overlap verified script executions. Progress attribution: 1 passive, 16 action-associated, and 13 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4082; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4082.
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** unavailable (visual review did not complete).
- **Time stuck on death or restart screen:** unavailable (visual review did not complete).
- **Time stuck in menus:** unavailable (visual review did not complete).
- **Time repeating actions without visible results:** unavailable (visual review did not complete).
- **Time without input during active gameplay:** unavailable (visual review did not complete).


### Visual summary

See the representative per-game assessment above; this report does not request separate per-screenshot LLM reviews.

### Strategic LLM Memory

- Average findings length: 96.2 words across 34 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 6.76s | 6.76s | 2 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 496 | 0 | 703 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/228 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 221/240 (92.1%) | 228/240 (95.0%) | 0/240 (0.0%) | 217/240 (90.4%) | 118/240 (49.2%) | 72/240 (30.0%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 228 | 0 | 0 | 0 | 0 | 0 | 0/228 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 37 | 8.21s / 9.18s | 0.93s / 6.19s | 9.37s / 15.36s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 4 | 31 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0296 | 0.0340 | 0.0378 | 37 |
| cavebots | Strategic prompt construction (P02) | 0.0043 | 0.0077 | 0.0079 | 37 |
| cavebots | Scheduled to inference submission (P03) | 0.0348 | 0.0411 | 0.0425 | 37 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0024 | 0.0085 | 496 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 34 |
| cavebots | Gameplay callback duration (P06) | 0.2360 | 0.8498 | 1.0840 | 496 |
| cavebots | Event loop scheduling delay (P07) | 0.0634 | 0.4695 | 0.5492 | 37 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 496 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0023 | 0.0081 | 496 |
| cavebots | Strategic request interval (P09) | 10.1050 | 10.5019 | 10.5810 | 36 |
| cavebots | Strategic inference duration (P10) | 7.4286 | 8.4095 | 10.0283 | 37 |
| cavebots | Total strategic request duration (P11) | 7.4638 | 8.4471 | 10.0586 | 37 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 146.0518 | 190.0106 | 317.2903 | 970 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.3126 | 197.9228 | 216.5957 | 496 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.4517 | 187.6484 | 317.2903 | 474 |
| cavebots | Delayed strategic requests | N/A | N/A | 33 | 33 |
| cavebots | Delayed `60505fc5bda44353b807954295bd371f`: 10.581s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0045, P03=0.0309, P04=0.0006, P05=0.0000, P06=0.5651, P07=0.5492, P08=3.0000, P08_processing_duration=0.0003, P09=10.5810, P10=6.1564, P11=6.1872, P12=158.1864, P12_agent_process=117.0431, P12_ppocr_worker_process=158.1864 | 1 |
| cavebots | Delayed `81acc41ff14940e09f8dcb8eb13f2860`: 10.502s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0055, P03=0.0318, P04=0.0013, P05=0.0000, P06=0.5450, P07=0.4695, P08=3.0000, P08_processing_duration=0.0008, P09=10.5019, P10=7.9543, P11=7.9861, P12=163.6749, P12_agent_process=161.9967, P12_ppocr_worker_process=163.6749 | 1 |
| cavebots | Delayed `840f6324c9b64f53967afb5bb8a3e177`: 10.488s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0077, P03=0.0376, P04=0.0003, P05=0.0000, P06=0.5011, P07=0.4502, P08=3.0000, P08_processing_duration=0.0013, P09=10.4884, P10=8.4095, P11=8.4471, P12=153.0936, P12_agent_process=103.5754, P12_ppocr_worker_process=153.0936 | 1 |
| cavebots | Delayed `0dc8217cfacc4da9aba165938d530c39`: 10.480s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0070, P03=0.0376, P04=0.0009, P05=0.0000, P06=0.5072, P07=0.4421, P08=3.0000, P08_processing_duration=0.0012, P09=10.4802, P10=7.6312, P11=7.6688, P12=190.0106, P12_agent_process=103.0711, P12_ppocr_worker_process=190.0106 | 1 |
| cavebots | Delayed `f9015f9a7fb44cc1b5cbd091765e36ec`: 10.459s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0039, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.4954, P07=0.4234, P08=4.0000, P08_processing_duration=0.0008, P09=10.4592, P10=6.9585, P11=6.9938, P12=134.7306, P12_agent_process=103.1065, P12_ppocr_worker_process=134.7306 | 1 |
| cavebots | Delayed `101b2dc55c454e37949697578ab46389`: 10.346s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0039, P03=0.0381, P04=0.0003, P05=0.0000, P06=0.3802, P07=0.3070, P08=2.0000, P08_processing_duration=0.0005, P09=10.3457, P10=7.5134, P11=7.5515, P12=218.5245, P12_agent_process=100.6844, P12_ppocr_worker_process=218.5245 | 1 |
| cavebots | Delayed `85956f5ef90647f18887077c4b9173ec`: 10.344s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0068, P03=0.0333, P04=0.0006, P05=0.0000, P06=0.5549, P07=0.3085, P08=2.0000, P08_processing_duration=0.0007, P09=10.3441, P10=7.8080, P11=7.8413, P12=185.5991, P12_agent_process=116.7112, P12_ppocr_worker_process=185.5991 | 1 |
| cavebots | Delayed `ee335e6bbd0040c7917e481c56895021`: 10.340s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0064, P03=0.0354, P04=0.0004, P05=0.0000, P06=0.5056, P07=0.3038, P08=3.0000, P08_processing_duration=0.0006, P09=10.3404, P10=6.9425, P11=6.9779, P12=191.7025, P12_agent_process=103.1616, P12_ppocr_worker_process=191.7025 | 1 |
| cavebots | Delayed `dfa02154d23a41d298a441eb8623f78c`: 10.298s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0072, P03=0.0405, P04=0.0003, P05=0.0000, P06=0.5248, P07=0.2573, P08=2.0000, P08_processing_duration=0.0014, P09=10.2983, P10=6.9089, P11=6.9494, P12=156.9586, P12_agent_process=103.5388, P12_ppocr_worker_process=156.9586 | 1 |
| cavebots | Delayed `2562b5522ccd4886bc91543a90da6628`: 10.255s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0074, P03=0.0402, P04=0.0003, P05=0.0000, P06=0.5254, P07=0.2145, P08=4.0000, P08_processing_duration=0.0006, P09=10.2552, P10=7.9247, P11=7.9650, P12=170.2095, P12_agent_process=117.0591, P12_ppocr_worker_process=170.2095 | 1 |
| cavebots | Delayed `642769b8e4994e758e1fb019bf5ede0f`: 10.239s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0045, P03=0.0341, P04=0.0004, P05=0.0000, P06=0.5042, P07=0.2042, P08=4.0000, P08_processing_duration=0.0016, P09=10.2390, P10=7.0757, P11=7.1097, P12=180.8404, P12_agent_process=103.8100, P12_ppocr_worker_process=180.8404 | 1 |
| cavebots | Delayed `86f5b008a3544b54aba2e2d5d586ad9b`: 10.229s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0074, P03=0.0411, P04=0.0006, P05=0.0000, P06=0.4079, P07=0.1875, P08=2.0000, P08_processing_duration=0.0011, P09=10.2292, P10=6.6873, P11=6.7284, P12=168.9531, P12_agent_process=101.5242, P12_ppocr_worker_process=168.9531 | 1 |
| cavebots | Delayed `ef3d70b36a354badb0779000f40f816c`: 10.194s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0041, P03=0.0348, P04=0.0002, P05=0.0000, P06=0.5490, P07=0.1584, P08=2.0000, P08_processing_duration=0.0003, P09=10.1938, P10=7.4338, P11=7.4685, P12=199.7232, P12_agent_process=103.8525, P12_ppocr_worker_process=199.7232 | 1 |
| cavebots | Delayed `e455764c17144eef936f65c842c21f23`: 10.150s vs 10.000s | N/A | N/A | P01=0.0268, P02=0.0042, P03=0.0319, P04=0.0013, P05=0.0000, P06=0.4977, P07=0.1172, P08=2.0000, P08_processing_duration=0.0042, P09=10.1499, P10=7.6881, P11=7.7199, P12=152.8462, P12_agent_process=103.7123, P12_ppocr_worker_process=152.8462 | 1 |
| cavebots | Delayed `a0fab4f1172a43a18c413b349e73a354`: 10.147s vs 10.000s | N/A | N/A | P01=0.0378, P02=0.0043, P03=0.0425, P04=0.0016, P05=0.0000, P06=0.1358, P07=0.1038, P08=2.0000, P08_processing_duration=0.0004, P09=10.1469, P10=6.7684, P11=6.8109, P12=165.5715, P12_agent_process=114.1106, P12_ppocr_worker_process=165.5715 | 1 |
| cavebots | Delayed `68023e829c2e4bf48c6ec241c071514b`: 10.134s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0037, P03=0.0379, P04=0.0003, P05=0.0001, P06=0.5371, P07=0.0937, P08=2.0000, P08_processing_duration=0.0007, P09=10.1336, P10=6.9583, P11=6.9962, P12=166.6724, P12_agent_process=103.3849, P12_ppocr_worker_process=166.6724 | 1 |
| cavebots | Delayed `7497109a8d19412ab8cec4630a01583c`: 10.127s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0079, P03=0.0343, P04=0.0003, P06=0.4954, P07=0.0921, P08=1.0000, P08_processing_duration=0.0001, P09=10.1269, P10=7.5728, P11=7.6071, P12=177.4766, P12_agent_process=125.3939, P12_ppocr_worker_process=177.4766 | 1 |
| cavebots | Delayed `d25876ab138349fd83567dde89581e9c`: 10.112s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0053, P03=0.0371, P04=0.0003, P05=0.0000, P06=0.5269, P07=0.0748, P08=1.0000, P08_processing_duration=0.0004, P09=10.1124, P10=7.7995, P11=7.8366, P12=317.2903, P12_agent_process=115.4238, P12_ppocr_worker_process=317.2903 | 1 |
| cavebots | Delayed `e49ecbbfd45a4e18a38819857e3bc8bd`: 10.098s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0062, P03=0.0342, P04=0.0003, P05=0.0000, P06=0.2703, P07=0.0626, P08=2.0000, P08_processing_duration=0.0007, P09=10.0977, P10=7.5351, P11=7.5693, P12=161.3703, P12_agent_process=127.4545, P12_ppocr_worker_process=161.3703 | 1 |
| cavebots | Delayed `408dcc6a6f0a4f089208f266d91b3aee`: 10.082s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0063, P03=0.0382, P04=0.0003, P05=0.0000, P06=0.5230, P07=0.0434, P08=2.0000, P08_processing_duration=0.0009, P09=10.0823, P10=7.4849, P11=7.5232, P12=171.8324, P12_agent_process=168.5002, P12_ppocr_worker_process=171.8324 | 1 |
| cavebots | Delayed `cef14e4bf4eb48ad9795a60b3e6087d1`: 10.081s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0031, P03=0.0354, P04=0.0013, P05=0.0000, P06=0.4891, P07=0.0448, P08=3.0000, P08_processing_duration=0.0011, P09=10.0810, P10=7.5771, P11=7.6125, P12=129.0644, P12_agent_process=167.2300, P12_ppocr_worker_process=129.0644 | 1 |
| cavebots | Delayed `cdbc40d1f1b842b88165d535d22133d9`: 10.071s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0065, P03=0.0381, P04=0.0004, P05=0.0000, P06=0.1224, P07=0.0323, P08=3.0000, P08_processing_duration=0.0012, P09=10.0710, P10=7.4072, P11=7.4453, P12=191.5281, P12_agent_process=104.2944, P12_ppocr_worker_process=191.5281 | 1 |
| cavebots | Delayed `b89e14b934b948cbaf39deba4dd698ca`: 10.071s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0033, P03=0.0352, P04=0.0013, P05=0.0000, P06=0.1322, P07=0.0352, P08=1.0000, P08_processing_duration=0.0002, P09=10.0707, P10=7.4286, P11=7.4638, P12=151.4824, P12_agent_process=111.5676, P12_ppocr_worker_process=151.4824 | 1 |
| cavebots | Delayed `0b0a2e090a3745cdb88fece575700e80`: 10.064s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0024, P03=0.0320, P04=0.0018, P05=0.0000, P06=0.1518, P07=0.0634, P08=3.0000, P08_processing_duration=0.0003, P09=10.0637, P10=7.4209, P11=7.4528, P12=154.9709, P12_agent_process=100.9343, P12_ppocr_worker_process=154.9709 | 1 |
| cavebots | Delayed `89b33c1fec3b4218a5a1c1c540178460`: 10.062s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0040, P03=0.0338, P04=0.0013, P05=0.0000, P06=0.6556, P07=0.0278, P08=3.0000, P08_processing_duration=0.0008, P09=10.0621, P10=7.2582, P11=7.2920, P12=182.4349, P12_agent_process=167.8135, P12_ppocr_worker_process=182.4349 | 1 |
| cavebots | Delayed `ab09c7a9dab64da8836d130475b16259`: 10.049s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0061, P03=0.0379, P04=0.0003, P05=0.0000, P06=0.5046, P07=0.0101, P08=1.0000, P08_processing_duration=0.0009, P09=10.0485, P10=7.5370, P11=7.5749, P12=188.9383, P12_agent_process=121.6007, P12_ppocr_worker_process=188.9383 | 1 |
| cavebots | Delayed `9135b3507d2b4517aaf90e26a1d08450`: 10.037s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0037, P03=0.0355, P04=0.0002, P05=0.0000, P06=0.5941, P07=0.0011, P08=3.0000, P08_processing_duration=0.0003, P09=10.0371, P10=7.3032, P11=7.3387, P12=172.8347, P12_agent_process=121.4779, P12_ppocr_worker_process=172.8347 | 1 |
| cavebots | Delayed `b50822b6f79b4c2b979455a753b1fcea`: 10.036s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0037, P03=0.0344, P04=0.0003, P05=0.0001, P06=0.2947, P07=0.0004, P08=2.0000, P08_processing_duration=0.0008, P09=10.0355, P10=6.8207, P11=6.8551, P12=183.0458, P12_agent_process=101.6823, P12_ppocr_worker_process=183.0458 | 1 |
| cavebots | Delayed `5ffec70f2e2141f3b7a8c85308deb697`: 10.036s vs 10.000s | N/A | N/A | P01=0.0285, P02=0.0045, P03=0.0333, P04=0.0003, P05=0.0000, P06=0.5474, P07=0.0006, P08=3.0000, P08_processing_duration=0.0004, P09=10.0355, P10=7.1977, P11=7.2310, P12=180.3663, P12_agent_process=118.3062, P12_ppocr_worker_process=180.3663 | 1 |
| cavebots | Delayed `c14340e95b654e6db1729a9bfc13910c`: 10.034s vs 10.000s | N/A | N/A | P01=0.0282, P02=0.0037, P03=0.0322, P04=0.0003, P05=0.0000, P06=0.6380, P07=0.0017, P08=3.0000, P08_processing_duration=0.0007, P09=10.0343, P10=6.7004, P11=6.7327, P12=173.9442, P12_agent_process=170.0063, P12_ppocr_worker_process=173.9442 | 1 |
| cavebots | Delayed `63ae4010aba54d24b9f04bb6dd67ebd5`: 10.034s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0050, P03=0.0329, P04=0.0002, P05=0.0000, P06=0.4946, P07=0.0005, P08=1.0000, P08_processing_duration=0.0007, P09=10.0341, P10=7.6534, P11=7.6863, P12=187.6484, P12_agent_process=151.1504, P12_ppocr_worker_process=187.6484 | 1 |
| cavebots | Delayed `af47e646adfe4b9aba965a00ef14677b`: 10.032s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0030, P03=0.0303, P04=0.0020, P05=0.0000, P06=0.5320, P07=0.0009, P08=4.0000, P08_processing_duration=0.0016, P09=10.0318, P10=10.0283, P11=10.0586, P12=144.0742, P12_agent_process=103.0610, P12_ppocr_worker_process=144.0742 | 1 |
| cavebots | Delayed `0463dc2185df4f61ace998699d9ef004`: 10.031s vs 10.000s | N/A | N/A | P01=0.0252, P02=0.0038, P03=0.0293, P04=0.0012, P05=0.0000, P06=0.4974, P07=0.0007, P08=3.0000, P08_processing_duration=0.0009, P09=10.0307, P10=8.2851, P11=8.3144, P12=169.4255, P12_agent_process=112.8041, P12_ppocr_worker_process=169.4255 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4082 | 0 | 4082 | 0 |
