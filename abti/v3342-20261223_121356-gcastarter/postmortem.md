# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Across three 300-second runs, the agent mostly explored/moved and repeatedly attempted resource interactions rather than executing the stated core strategy of digging out, building generators/turrets/factories, and defending. Final evaluator raw scores were 73, 75, and 28 (normalized 0.2233, 0.1983, 0.2767); these differ from observed peaks of 134, 119, and 166. Resource progress was limited/inconsistent: run 1 recorded Energy/Iron/Stone changes, run 2 only Energy, and run 3 only Energy/Stone. No formal per-action outcome assessments were recorded, so exact effective/ineffective counts are unknown. Still, explicit evidence shows digging adjacent cave blocks could increase Stone (run 3: 0→1→2), while repeated E-key “collect/interact stone” attempts left Stone at 0. Repeated movement and click patterns often lacked evidence of useful resource change; pixel changes alone do not establish success.
Evidence: v3342-20261223_121356-gcastarter_r01_01_cavebots, gga-1:cavebots:1148, gga-1:cavebots:1132, gga-1:cavebots:2848, gga-1:cavebots:5996, health-step-1, health-step-926, stop-final

#### Recovery

No initial start was recorded (start_count 0); confirmed restarts numbered 3, 3, and 2, averaging 4.69s, 5.14s, and 3.62s respectively. Restarting was reliable, but repeated resets discarded battle time; the largest observed score peaks were not retained as final evaluator scores. Optimize recovery by restarting promptly after defeat, then resume a tested build/defense sequence rather than repeating exploration.
Evidence: 2fd01b2d9d28440c84ebec1859957a14, 6fd62776cb3d4b449412c8e6094620c9, d18e77d04fc04395b64b09b48a2f342c, 2121484df89e428a8c0fe77f071d14b6, 971ce907b96045519c39d0e125481407, ad1292859ceb444bbd6ef3ee35109da1, 8db66e51a0ea4ac5ab323d91282fe876, 2b7b11d0423e47d4826d18b585c7997e

#### Execution

Physical execution generally completed without execution failures, but strategic script validation rejected 16, 20, and 13 scripts. Many proposals were variants of move-to-stone, mine/interact, or movement; repeated actions often continued without verifying resource change. Long no-input windows and repeated clicks/keys occurred, including E presses and directional movement, while final state remained active and resource objectives largely unchanged. The trace confirms execution mechanics, not that clicks caused visible changes or useful outcomes.
Evidence: 00ad989c6cb646c68177782acc90bfa6, 6a29fc13da0440c38a58fa3d6f1076e0, validation_failure_count, rejected_script_ids, step_status_counts, repeated_action_candidates_requiring_visual_result_check, gga-1:cavebots:5992

#### Strategic LLM

Recommendations were often misaligned with the supplied objective and controls: the agent repeatedly treated rocks as harvest targets, proposed E-key interaction, and described movement/control hypotheses despite documented left-click-to-dig, right-click-to-move, and Q/W/E/R building controls. Some advice was directionally useful—identify unreachable blocks and seek adjacent diggable terrain—but it did not reliably turn into a build-and-defend plan. Across runs, 95/96/97% of strategic responses were valid (27/32, 29/32, 30/31); response latency averaged about 4.2–4.5s. Recommendation-to-execution delay was typically about 9s, and spatial recommendations were mostly uncertain or stale. Failures included 502s and invalid response formats/bboxes; their direct score effect is uncertain.
Evidence: game_context, strategic_llm, recommendation_freshness_metrics, 71ee61d2c3474efc81ba2f31e4b44afe, 791c6d017ba04d9590917bd8101a0275, 157cc55703a04490bcba47e17199a6ef, d6532b3292424fb5a15a87b8cc456d54, e39881d4bdc245e097fecdc14de51632

#### OCR

OCR recognized thousands of regions per run, including useful cues such as “Unreachable block,” “Outer block (indestructible),” “Iron resource,” “Harvesters collect it,” and “Monster (hostile).” However, zero strategically classified OCR regions means no formal postmortem classifications were recorded—not that the runtime controller ignored OCR. Failure-message metrics report zero detected failures, while OCR examples include the above instructions and obstacles; exact runtime use is unknown.
Evidence: gga-1:cavebots:1784, gga-1:cavebots:2224, gga-1:cavebots:1132, gga-1:cavebots:3392, gga-1:cavebots:5996, gameplay_failure_metrics

#### Memory

Strategic memory did retain observations and action history, including the useful lesson that adjacent cave digging can yield Stone and that some blocks are unreachable. Retention/use was incomplete: later findings again guessed that stone deposits could be collected with E or clicking, and repeatedly revisited failed approaches. Whether memory influenced runtime decisions consistently is uncertain.
Evidence: strategic_memory, 3af9587c36a34a298b992cb0846a364a, 61de6ec73beb4a2abbc1d9a6520c3c61, 82aca90e8bac4f3986557f7eb58a1e42

#### Prioritized recommendations

1. Replace exploration-first behavior with a short, validated opening: follow the documented dig/build controls, excavate only blocks adjacent to open ground, then build generators, turrets, and bot factories as soon as resource prerequisites permit. Confirm each step through HUD/resource state before continuing. (evidence: game_context, gga-1:cavebots:1148, gga-1:cavebots:1132, script_changes)
2. Make action selection closed-loop: after an action, inspect the next state and stop repeating it unless the expected resource, position, or build change is confirmed. In particular, abandon E-key stone interactions and unreachable/indestructible targets; prefer adjacent diggable blocks and use resource-change evidence. (evidence: gga-1:cavebots:1784, gga-1:cavebots:2224, gga-1:cavebots:5996, repeated_action_candidates_requiring_visual_result_check)
3. Use the exact documented controls and distinguish the Core from units/resources: left-click adjacent blocks to dig; right-click to move the Core; hover a building spot/factory and press Q/W/E/R. Avoid treating a stone-looking object or a pixel change as proof of harvest or progress. (evidence: game_context, gga-1:cavebots:1132, gga-1:cavebots:3392)
4. Reduce strategic-loop delay and improve script validity: use fresh spatial frames, keep action batches short, validate script fields/bboxes, and retry 502/invalid responses without replaying stale coordinates. This should preserve more battle time for defense, though score impact is not directly established. (evidence: strategic_llm, recommendation_freshness_metrics, script_execution, 71ee61d2c3474efc81ba2f31e4b44afe, 157cc55703a04490bcba47e17199a6ef)
5. After defeat, restart promptly and reuse the best verified opening rather than resetting into another exploratory cycle; track final evaluator score separately from peaks and benchmark best (not supplied). (evidence: start_restart_metrics, score_semantics, score_progression)

## Cross-game assessment

**Status:** complete

### Common harness defects

- The strategic loop is too slow for fresh gameplay decisions: recommendations take roughly 4.2–4.5s on average, while source-to-execution is typically about 9s and sometimes exceeds 15s. Spatial advice is overwhelmingly uncertain or stale, and repeated recommendations can execute against old frames. Evidence: recommendation_freshness_metrics; strategic_latency_and_scheduling.
- Strategic proposals often fail validation (13–20 per run), and responses also include HTTP 502s, invalid schemas/bboxes, and unanswered requests. Physical input execution itself is generally reliable, so the main harness bottleneck is strategy generation, validation, and scheduling—not input delivery. Evidence: script_execution_counts; strategic_request_counts; verified_steps.
- Outcome telemetry is insufficient for learning: formal A03 classifications are zero, most score-change coverage is absent or very low, and repeated-action links are empty. This limits reliable action attribution; it does not show that runtime reward attribution, learning, or OCR-informed behavior was absent. Evidence: measurement_coverage; failure_messages_and_repeated_actions; score_and_resources.
- OCR is processed at high volume but no OCR regions are strategically classified postmortem. Improve selective classification and connect recognized actionable cues to decisions; do not treat the zero classifications as evidence that runtime ignored OCR. Evidence: failure_messages_and_repeated_actions; ocr.

### Game-specific problems

- Cavebots did not consistently convert exploration and resource interaction into the documented build-and-defend strategy. Across three runs, final evaluator raw scores were 73, 75, and 28 (normalized 0.2233, 0.1983, 0.2767), while observed peaks were 134, 119, and 166. These are distinct measures; no benchmark best score was supplied. Evidence: benchmark_results; score_semantics.
- Resource progress was inconsistent and resets erased progress: runs restarted 3, 3, and 2 times; later traces show repeated stone interaction attempts despite Stone remaining at zero in some runs. The score collapses in two progressions also coincide with restarts, but the trace does not establish restart as the cause of every score change. Evidence: score_progression; lifecycle_and_recovery; score_and_resources.
- The agent repeatedly proposed variants of movement, mining, and stone interaction rather than a verified construction sequence. Many proposals were rejected, and some long-duration requests only partially executed (for example, requested 500ms but executed 200ms). Evidence: script_changes; script_execution_counts.

### Transferable gameplay knowledge

- Use short closed-loop actions: verify position, resource, or build-state change before retrying; pixel change alone is not proof of success. Evidence: score_and_resources; script_execution_counts.
- Preserve only confirmed mechanics across runs: the supplied assessment reports adjacent cave digging can yield Stone, while repeated E-key stone interactions did not; abandon targets identified as unreachable or indestructible. Evidence: gameplay; ocr.
- Keep final evaluator score separate from observed score peak, and do not claim a benchmark-best comparison when that measure is unavailable. Evidence: score_semantics.

### Script consolidation decisions

- Merge coordinate- and name-variant movement scripts into a small set of parameterized, frame-fresh navigation actions; retain distinct actions only where the input semantics differ (for example, move versus dig). Evidence: script_changes; recommendation_freshness.
- Retire unverified repeated stone/E-key mining variants. Keep a dig action only when aimed at a currently verified adjacent diggable block, followed by a resource-state check. Evidence: gameplay; script_changes; verified_steps.
- Replace long multi-step exploratory macros with a reusable opening/build sequence composed of short validated steps and explicit checkpoints. Evidence: game_assessments.cavebots.recommendations; script_execution_counts.

### Prioritized recommendations

- 1. Implement and validate a concise cavebots opening that follows documented controls: dig adjacent blocks, satisfy resource prerequisites, then build generators, turrets, and bot factories. Confirm each transition from HUD/state before proceeding. Evidence: game_assessments.cavebots.recommendations; ocr.
- 2. Enforce closed-loop execution and freshness: invalidate queued spatial actions when their source frame is stale, prevent duplicate replay, and require observed expected state change before repeating an action. Evidence: recommendation_freshness; repeated_action_associations; script_execution_counts.
- 3. Improve strategic response reliability by enforcing script schema/bbox validation before scheduling, retrying failed requests safely, and falling back to a deterministic tested action when responses fail or arrive late. Evidence: strategic_request_counts; script_execution_counts.
- 4. Reduce resets and resume the best verified sequence promptly after defeat; evaluate recovery against final evaluator scores, not peaks. Evidence: lifecycle_and_recovery; score_semantics.
- 5. Add outcome-linked telemetry and selective OCR classification for mechanics, resources, and target constraints, so future assessments can distinguish ineffective actions from merely unobserved outcomes. Evidence: measurement_coverage; failure_messages_and_repeated_actions.

## Deterministic evidence and metrics

## cavebots — v3342-20261223_121356-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 73.0; highest observed evaluator sample: 134.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 31 change(s) across Energy, Iron, Stone: 29 increased and 2 decreased; maximum values changed in 0 reading(s); 28 change(s) overlap verified script executions. Progress attribution: 4 passive, 20 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4324; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4324.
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

- Average findings length: 71.8 words across 26 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3342-20261223_121356-gcastarter_r02_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 75.0; highest observed evaluator sample: 119.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 26 change(s) across Energy: 26 increased and 0 decreased; maximum values changed in 0 reading(s); 22 change(s) overlap verified script executions. Progress attribution: 5 passive, 15 action-associated, and 6 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4066; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4066.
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

- Average findings length: 78.0 words across 27 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3342-20261223_121356-gcastarter_r03_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 28.0; highest observed evaluator sample: 166.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 32 change(s) across Energy, Stone: 29 increased and 3 decreased; maximum values changed in 0 reading(s); 23 change(s) overlap verified script executions. Progress attribution: 9 passive, 7 action-associated, and 16 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4330; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4330.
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

- Average findings length: 71.1 words across 24 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 4.59s | 4.59s | 8 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 1514 | 31 | 2547 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/575 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 11 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 551/613 (89.9%) | 575/613 (93.8%) | 11/613 (1.8%) | 541/613 (88.3%) | 380/613 (62.0%) | 207/613 (33.8%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 575 | 0 | 0 | 0 | 0 | 0 | 0/575 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 179 | 5.67s / 7.82s | 3.10s / 8.71s | 9.12s / 14.30s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 12 | 106 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2194 | 0.2643 | 0.2903 | 95 |
| cavebots | Strategic prompt construction (P02) | 0.0025 | 0.0064 | 0.0091 | 95 |
| cavebots | Scheduled to inference submission (P03) | 0.2308 | 0.6825 | 0.7526 | 95 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0019 | 0.0053 | 1514 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0002 | 90 |
| cavebots | Gameplay callback duration (P06) | 0.1702 | 0.6366 | 5.1083 | 1514 |
| cavebots | Event loop scheduling delay (P07) | 0.0017 | 0.4744 | 0.5741 | 95 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 5.0000 | 1514 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0015 | 0.0088 | 1514 |
| cavebots | Strategic request interval (P09) | 10.3028 | 10.7183 | 11.3272 | 92 |
| cavebots | Strategic inference duration (P10) | 4.4134 | 6.3714 | 7.6860 | 92 |
| cavebots | Total strategic request duration (P11) | 4.7416 | 6.7086 | 7.7793 | 92 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 150.6075 | 194.8132 | 261.4937 | 2963 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.8115 | 197.6368 | 261.4937 | 1514 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 164.8067 | 193.3532 | 229.2119 | 1449 |
| cavebots | Delayed strategic requests | N/A | N/A | 82 | 82 |
| cavebots | Delayed `aec1f3b16bc1427bbe48089946d6878f`: 11.189s vs 10.000s | N/A | N/A | P01=0.2279, P02=0.0021, P03=0.7139, P04=0.0002, P05=0.0000, P06=0.5877, P07=0.4744, P08=1.0000, P08_processing_duration=0.0007, P09=11.1891, P10=4.8396, P11=5.5535, P12=178.1600, P12_agent_process=117.2155, P12_ppocr_worker_process=178.1600 | 1 |
| cavebots | Delayed `653bf1253da141e58629e28360bb57b8`: 10.922s vs 10.000s | N/A | N/A | P01=0.2678, P02=0.0016, P03=0.4219, P04=0.0002, P05=0.0001, P06=0.5487, P07=0.4994, P08=3.0000, P08_processing_duration=0.0012, P09=10.9224, P10=3.5167, P11=3.9386, P12=167.2925, P12_agent_process=102.3834, P12_ppocr_worker_process=167.2925 | 1 |
| cavebots | Delayed `834659b785de44a098e6a4eb5730aab7`: 10.685s vs 10.000s | N/A | N/A | P01=0.2218, P02=0.0016, P03=0.6825, P04=0.0002, P05=0.0001, P06=0.1462, P07=0.0018, P08=2.0000, P08_processing_duration=0.0004, P09=10.6848, P10=3.6719, P11=4.3545, P12=170.8508, P12_agent_process=119.6247, P12_ppocr_worker_process=170.8508 | 1 |
| cavebots | Delayed `9165598db5cf4e95accf53834f856ba2`: 10.675s vs 10.000s | N/A | N/A | P01=0.2172, P02=0.0025, P03=0.2201, P04=0.0012, P06=0.5622, P07=0.4531, P08=2.0000, P08_processing_duration=0.0045, P09=10.6754, P10=4.3513, P11=4.5713, P12=157.7515, P12_agent_process=177.1291, P12_ppocr_worker_process=157.7515 | 1 |
| cavebots | Delayed `9efeae4047824b1eb8e27c32dc7b7084`: 10.659s vs 10.000s | N/A | N/A | P01=0.2380, P02=0.0025, P03=0.2411, P04=0.0012, P05=0.0001, P06=0.5508, P07=0.4170, P08=1.0000, P08_processing_duration=0.0007, P09=10.6591, P10=3.7251, P11=3.9663, P12=168.3331, P12_agent_process=176.0742, P12_ppocr_worker_process=168.3331 | 1 |
| cavebots | Delayed `fdb63ab1c10241c890526dd9bfa1d13a`: 10.607s vs 10.000s | N/A | N/A | P01=0.1915, P02=0.0038, P03=0.1958, P04=0.0013, P06=0.5512, P07=0.4108, P08=1.0000, P08_processing_duration=0.0009, P09=10.6071, P12=161.5172, P12_agent_process=103.3530, P12_ppocr_worker_process=161.5172 | 1 |
| cavebots | Delayed `9e5fcf27fe814df5bd581b8126f73444`: 10.578s vs 10.000s | N/A | N/A | P01=0.2376, P02=0.0015, P03=0.5755, P04=0.0014, P05=0.0000, P06=0.5257, P07=0.0020, P08=1.0000, P08_processing_duration=0.0007, P09=10.5783, P10=6.2913, P11=6.8667, P12=144.2662, P12_agent_process=108.5106, P12_ppocr_worker_process=144.2662 | 1 |
| cavebots | Delayed `bb85d13d3fbb4381ab4d64a1852d904b`: 10.557s vs 10.000s | N/A | N/A | P01=0.1753, P02=0.0014, P03=0.1770, P04=0.0003, P05=0.0001, P06=0.4801, P07=0.4113, P08=1.0000, P08_processing_duration=0.0011, P09=10.5565, P10=5.4766, P11=5.6536, P12=168.0354, P12_agent_process=103.6427, P12_ppocr_worker_process=168.0354 | 1 |
| cavebots | Delayed `4271781a5fb64503b450febf199f9b36`: 10.509s vs 10.000s | N/A | N/A | P01=0.2293, P02=0.0036, P03=0.5068, P04=0.0003, P05=0.0000, P06=0.5298, P07=0.0012, P08=2.0000, P08_processing_duration=0.0003, P09=10.5089, P10=3.4359, P11=3.9427, P12=206.0517, P12_agent_process=124.1261, P12_ppocr_worker_process=206.0517 | 1 |
| cavebots | Delayed `71ee61d2c3474efc81ba2f31e4b44afe`: 10.411s vs 10.000s | N/A | N/A | P01=0.1428, P02=0.0013, P03=0.1443, P04=0.0012, P05=0.0001, P06=0.5394, P07=0.2990, P08=3.0000, P08_processing_duration=0.0018, P09=10.4113, P10=5.5311, P11=5.6754, P12=152.1979, P12_agent_process=117.0957, P12_ppocr_worker_process=152.1979 | 1 |
| cavebots | Delayed `4e4b583fee764a57a3dd0719fe08edc7`: 10.396s vs 10.000s | N/A | N/A | P01=0.2253, P02=0.0068, P03=0.3927, P04=0.0014, P05=0.0001, P06=0.1547, P07=0.0012, P08=1.0000, P08_processing_duration=0.0007, P09=10.3964, P10=4.2794, P11=4.6721, P12=163.2154, P12_agent_process=100.2409, P12_ppocr_worker_process=163.2154 | 1 |
| cavebots | Delayed `c31ce4ad1c23474db548f7f52b266ae8`: 10.389s vs 10.000s | N/A | N/A | P01=0.1999, P02=0.0032, P03=0.2034, P04=0.0012, P05=0.0001, P06=0.1915, P07=0.1854, P08=2.0000, P08_processing_duration=0.0010, P09=10.3892, P10=5.5372, P11=5.7406, P12=164.7011, P12_agent_process=100.9475, P12_ppocr_worker_process=164.7011 | 1 |
| cavebots | Delayed `a20f4f844d7446e086faaf53f32fa4d6`: 10.379s vs 10.000s | N/A | N/A | P01=0.2487, P02=0.0063, P03=0.3764, P04=0.0004, P05=0.0001, P06=0.2920, P07=0.0017, P08=2.0000, P08_processing_duration=0.0011, P09=10.3788, P10=4.9641, P11=5.3405, P12=176.7304, P12_agent_process=121.8548, P12_ppocr_worker_process=176.7304 | 1 |
| cavebots | Delayed `058c63c2545648b3add13aa268cf9fea`: 10.350s vs 10.000s | N/A | N/A | P01=0.2244, P02=0.0049, P03=0.2300, P04=0.0012, P05=0.0000, P06=0.1276, P07=0.1193, P08=2.0000, P08_processing_duration=0.0007, P09=10.3499, P10=3.9371, P11=4.1671, P12=172.3560, P12_agent_process=100.9514, P12_ppocr_worker_process=172.3560 | 1 |
| cavebots | Delayed `7588e9c276bd45dcb3993d19fcf1ffd6`: 10.301s vs 10.000s | N/A | N/A | P01=0.2266, P02=0.0039, P03=0.2991, P04=0.0003, P05=0.0000, P06=0.5367, P07=0.0008, P08=3.0000, P08_processing_duration=0.0004, P09=10.3008, P10=5.1152, P11=5.4144, P12=169.3619, P12_agent_process=154.8457, P12_ppocr_worker_process=169.3619 | 1 |
| cavebots | Delayed `02e555a1bf2441169e078d209938a0d2`: 10.286s vs 10.000s | N/A | N/A | P01=0.2303, P02=0.0013, P03=0.2321, P04=0.0015, P05=0.0000, P06=0.1646, P07=0.0531, P08=3.0000, P08_processing_duration=0.0011, P09=10.2859, P10=6.0547, P11=6.2868, P12=156.1150, P12_agent_process=103.0005, P12_ppocr_worker_process=156.1150 | 1 |
| cavebots | Delayed `3d5cf6dc8dfe4817b70a34e0d64c6568`: 10.279s vs 10.000s | N/A | N/A | P01=0.2452, P02=0.0025, P03=0.2775, P04=0.0002, P05=0.0001, P06=0.1239, P07=0.0011, P08=2.0000, P08_processing_duration=0.0009, P09=10.2790, P10=5.1446, P11=5.4221, P12=178.6756, P12_agent_process=101.3288, P12_ppocr_worker_process=178.6756 | 1 |
| cavebots | Delayed `89b9eefcaf314a5f8adcab44af7e7d29`: 10.273s vs 10.000s | N/A | N/A | P01=0.2288, P02=0.0020, P03=0.2310, P04=0.0012, P05=0.0001, P06=0.1276, P07=0.0414, P08=1.0000, P08_processing_duration=0.0008, P09=10.2728, P10=5.5744, P11=5.8054, P12=142.2510, P12_agent_process=100.8567, P12_ppocr_worker_process=142.2510 | 1 |
| cavebots | Delayed `e6414d0c713c442da970acd0f65669be`: 10.257s vs 10.000s | N/A | N/A | P01=0.2516, P02=0.0020, P03=0.2539, P04=0.0002, P05=0.0000, P06=0.1543, P07=0.0011, P08=3.0000, P08_processing_duration=0.0002, P09=10.2566, P10=4.7648, P11=5.0186, P12=161.4349, P12_agent_process=99.8958, P12_ppocr_worker_process=161.4349 | 1 |
| cavebots | Delayed `e39881d4bdc245e097fecdc14de51632`: 10.245s vs 10.000s | N/A | N/A | P01=0.2380, P02=0.0043, P03=0.2432, P04=0.0003, P05=0.0000, P06=0.1235, P07=0.0016, P08=1.0000, P08_processing_duration=0.0007, P09=10.2454, P10=5.3353, P11=5.5785, P12=183.2993, P12_agent_process=111.7027, P12_ppocr_worker_process=183.2993 | 1 |
| cavebots | Delayed `bf663944dc7a4db888b9914ba9d04fb3`: 10.237s vs 10.000s | N/A | N/A | P01=0.2314, P02=0.0036, P03=0.2354, P04=0.0003, P05=0.0001, P06=0.1105, P07=0.0005, P08=1.0000, P08_processing_duration=0.0007, P09=10.2368, P10=3.4523, P11=3.6877, P12=196.5077, P12_agent_process=101.1858, P12_ppocr_worker_process=196.5077 | 1 |
| cavebots | Delayed `890e69d0962c4b6480b040e1510c4fb8`: 10.232s vs 10.000s | N/A | N/A | P01=0.2266, P02=0.0038, P03=0.2308, P04=0.0002, P05=0.0001, P06=0.1145, P07=0.0009, P08=3.0000, P08_processing_duration=0.0003, P09=10.2323, P10=3.0369, P11=3.2677, P12=194.8005, P12_agent_process=101.3214, P12_ppocr_worker_process=194.8005 | 1 |
| cavebots | Delayed `4805ee0961c140918dd7dcfb780ca222`: 10.230s vs 10.000s | N/A | N/A | P01=0.2263, P02=0.0025, P03=0.2292, P04=0.0015, P05=0.0001, P06=0.1590, P07=0.0006, P08=1.0000, P08_processing_duration=0.0004, P09=10.2304, P10=4.9170, P11=5.1462, P12=163.3514, P12_agent_process=100.9667, P12_ppocr_worker_process=163.3514 | 1 |
| cavebots | Delayed `a65b9f52fe8e49dbbf5383b6b9c91e6d`: 10.215s vs 10.000s | N/A | N/A | P01=0.2117, P02=0.0016, P03=0.2136, P04=0.0002, P05=0.0001, P06=0.5834, P07=0.0012, P08=2.0000, P08_processing_duration=0.0002, P09=10.2153, P10=4.8763, P11=5.0899, P12=168.7073, P12_agent_process=117.2890, P12_ppocr_worker_process=168.7073 | 1 |
| cavebots | Delayed `18fbe43fd5614afc915410437123b1c7`: 10.213s vs 10.000s | N/A | N/A | P01=0.2048, P02=0.0052, P03=0.2104, P04=0.0013, P05=0.0001, P06=0.1303, P07=0.0019, P08=2.0000, P08_processing_duration=0.0004, P09=10.2130, P10=4.5543, P11=4.7647, P12=161.2866, P12_agent_process=101.0091, P12_ppocr_worker_process=161.2866 | 1 |
| cavebots | Delayed `533ef7df89cf4f13be49ea8a1393ae0b`: 10.205s vs 10.000s | N/A | N/A | P01=0.1996, P02=0.0031, P03=0.2029, P04=0.0002, P05=0.0000, P06=0.2328, P07=0.0010, P08=2.0000, P08_processing_duration=0.0004, P09=10.2054, P10=4.3419, P11=4.5448, P12=168.4123, P12_agent_process=193.0574, P12_ppocr_worker_process=168.4123 | 1 |
| cavebots | Delayed `45c27757812c41348e0ec08da237cda2`: 10.123s vs 10.000s | N/A | N/A | P01=0.1179, P02=0.0019, P03=0.1202, P04=0.0002, P05=0.0000, P06=0.1745, P07=0.0026, P08=2.0000, P08_processing_duration=0.0007, P09=10.1233, P10=3.8178, P11=3.9380, P12=146.6305, P12_agent_process=100.3122, P12_ppocr_worker_process=146.6305 | 1 |
| cavebots | Delayed `40786f01281a43f9bd269333bdceb567`: 11.327s vs 10.000s | N/A | N/A | P01=0.2254, P02=0.0064, P03=0.7526, P04=0.0004, P06=0.6117, P07=0.5741, P08=0.0000, P08_processing_duration=0.0003, P09=11.3272, P10=4.8495, P11=5.6021, P12=171.0428, P12_agent_process=120.9879, P12_ppocr_worker_process=171.0428 | 1 |
| cavebots | Delayed `f52ebcf892564a8aad8121b39e8aba15`: 10.731s vs 10.000s | N/A | N/A | P01=0.2159, P02=0.0020, P03=0.2183, P04=0.0002, P05=0.0001, P06=0.5931, P07=0.5124, P08=2.0000, P08_processing_duration=0.0004, P09=10.7314, P10=3.7954, P11=4.0137, P12=156.8414, P12_agent_process=176.6449, P12_ppocr_worker_process=156.8414 | 1 |
| cavebots | Delayed `cc7d97f104c141d494b953c900e747fd`: 10.699s vs 10.000s | N/A | N/A | P01=0.2016, P02=0.0019, P03=0.2039, P04=0.0012, P05=0.0000, P06=0.5377, P07=0.4951, P08=3.0000, P08_processing_duration=0.0011, P09=10.6995, P10=3.5338, P11=3.7377, P12=150.7556, P12_agent_process=103.1646, P12_ppocr_worker_process=150.7556 | 1 |
| cavebots | Delayed `8be699711ba445bcb5822835600cf448`: 10.693s vs 10.000s | N/A | N/A | P01=0.2620, P02=0.0020, P03=0.6914, P04=0.0013, P05=0.0000, P06=0.5718, P07=0.0012, P08=1.0000, P08_processing_duration=0.0011, P09=10.6930, P10=5.0925, P11=5.7838, P12=170.9608, P12_agent_process=102.3011, P12_ppocr_worker_process=170.9608 | 1 |
| cavebots | Delayed `1f768fe41a31420fbe1cd63841dde737`: 10.677s vs 10.000s | N/A | N/A | P01=0.2114, P02=0.0042, P03=0.2162, P04=0.0003, P05=0.0000, P06=0.5462, P07=0.4604, P08=3.0000, P08_processing_duration=0.0021, P09=10.6769, P10=5.8308, P11=6.0470, P12=172.7951, P12_agent_process=103.0706, P12_ppocr_worker_process=172.7951 | 1 |
| cavebots | Delayed `0c9b5d90b01649228a597ec90feedecc`: 10.620s vs 10.000s | N/A | N/A | P01=0.2533, P02=0.0032, P03=0.6183, P04=0.0004, P05=0.0001, P06=0.6317, P07=0.0011, P08=1.0000, P08_processing_duration=0.0009, P09=10.6200, P10=6.5211, P11=7.1395, P12=189.4127, P12_agent_process=114.7402, P12_ppocr_worker_process=189.4127 | 1 |
| cavebots | Delayed `83aba157a8d047f5892c29fe0d5d2a0b`: 10.612s vs 10.000s | N/A | N/A | P01=0.2379, P02=0.0026, P03=0.2407, P04=0.0002, P05=0.0001, P06=0.6080, P07=0.3710, P08=2.0000, P08_processing_duration=0.0005, P09=10.6124, P10=4.4778, P11=4.7185, P12=158.5222, P12_agent_process=116.6522, P12_ppocr_worker_process=158.5222 | 1 |
| cavebots | Delayed `f170bbc94d824ad48ec7ecc2660ecbea`: 10.579s vs 10.000s | N/A | N/A | P01=0.1438, P02=0.0015, P03=0.6078, P04=0.0012, P05=0.0001, P06=0.4573, P07=0.0006, P08=3.0000, P08_processing_duration=0.0008, P09=10.5794, P10=4.2936, P11=4.9014, P12=158.3238, P12_agent_process=122.0681, P12_ppocr_worker_process=158.3238 | 1 |
| cavebots | Delayed `5658fafded544be9866c305f0fc03fe6`: 10.578s vs 10.000s | N/A | N/A | P01=0.1959, P02=0.0021, P03=0.1984, P04=0.0034, P05=0.0000, P06=0.5477, P07=0.3790, P08=0.0000, P08_processing_duration=0.0006, P09=10.5779, P10=4.4173, P11=4.6157, P12=180.6280, P12_agent_process=104.3264, P12_ppocr_worker_process=180.6280 | 1 |
| cavebots | Delayed `b3cf821aad0e426faff3ea65e193a06d`: 10.563s vs 10.000s | N/A | N/A | P01=0.2194, P02=0.0016, P03=0.5580, P04=0.0021, P05=0.0000, P06=0.1433, P07=0.0011, P08=2.0000, P08_processing_duration=0.0012, P09=10.5632, P10=4.3020, P11=4.8600, P12=172.6222, P12_agent_process=100.5587, P12_ppocr_worker_process=172.6222 | 1 |
| cavebots | Delayed `65feb3b679bf49499f6555c1228e2b1b`: 10.545s vs 10.000s | N/A | N/A | P01=0.1818, P02=0.0015, P03=0.1840, P04=0.0014, P05=0.0001, P06=0.5090, P07=0.3929, P08=1.0000, P08_processing_duration=0.0003, P09=10.5448, P10=3.6675, P11=3.8515, P12=159.7087, P12_agent_process=103.0445, P12_ppocr_worker_process=159.7087 | 1 |
| cavebots | Delayed `bcd80620780f46dfb004d033f55d836b`: 10.542s vs 10.000s | N/A | N/A | P01=0.1775, P02=0.0039, P03=0.1817, P04=0.0015, P05=0.0000, P06=0.6240, P07=0.3602, P08=3.0000, P08_processing_duration=0.0007, P09=10.5423, P10=4.8805, P11=5.0622, P12=177.9788, P12_agent_process=121.6857, P12_ppocr_worker_process=177.9788 | 1 |
| cavebots | Delayed `ac741b873c5740baa36800caea504005`: 10.425s vs 10.000s | N/A | N/A | P01=0.2046, P02=0.0017, P03=0.2065, P04=0.0014, P05=0.0000, P06=0.5980, P07=0.2178, P08=2.0000, P08_processing_duration=0.0006, P09=10.4247, P10=3.8347, P11=4.0413, P12=153.5345, P12_agent_process=174.8764, P12_ppocr_worker_process=153.5345 | 1 |
| cavebots | Delayed `57669b94fdfc4877b3c938da757778df`: 10.365s vs 10.000s | N/A | N/A | P01=0.2591, P02=0.0021, P03=0.2616, P04=0.0002, P05=0.0002, P06=0.1713, P07=0.1032, P08=2.0000, P08_processing_duration=0.0007, P09=10.3652, P10=4.9597, P11=5.2213, P12=169.4500, P12_agent_process=109.7800, P12_ppocr_worker_process=169.4500 | 1 |
| cavebots | Delayed `5f6a0efa73fc4410b42a15cf0a70c13d`: 10.363s vs 10.000s | N/A | N/A | P01=0.2199, P02=0.0035, P03=0.3619, P04=0.0002, P05=0.0001, P06=0.1401, P07=0.0008, P08=3.0000, P08_processing_duration=0.0008, P09=10.3633, P10=5.1890, P11=5.5508, P12=183.5910, P12_agent_process=99.5413, P12_ppocr_worker_process=183.5910 | 1 |
| cavebots | Delayed `a078759f901f451cacaf4d8a6ef3a5aa`: 10.315s vs 10.000s | N/A | N/A | P01=0.2261, P02=0.0022, P03=0.3117, P04=0.0002, P05=0.0001, P06=0.1638, P07=0.0023, P08=2.0000, P08_processing_duration=0.0011, P09=10.3147, P10=3.9351, P11=4.2468, P12=181.2234, P12_agent_process=100.2891, P12_ppocr_worker_process=181.2234 | 1 |
| cavebots | Delayed `976f8f628ed54c7699c9fabad7e9cab6`: 10.305s vs 10.000s | N/A | N/A | P01=0.2340, P02=0.0028, P03=0.3035, P04=0.0007, P05=0.0000, P06=0.1644, P07=0.0009, P08=2.0000, P08_processing_duration=0.0010, P09=10.3053, P10=4.6201, P11=4.9236, P12=178.8586, P12_agent_process=100.8325, P12_ppocr_worker_process=178.8586 | 1 |
| cavebots | Delayed `52bdd0eaf499499fb1a8f0ae69641f2d`: 10.305s vs 10.000s | N/A | N/A | P01=0.2259, P02=0.0031, P03=0.3037, P04=0.0006, P05=0.0001, P06=0.1520, P07=0.0006, P08=3.0000, P08_processing_duration=0.0006, P09=10.3048, P10=4.8210, P11=5.1247, P12=185.4907, P12_agent_process=199.4430, P12_ppocr_worker_process=185.4907 | 1 |
| cavebots | Delayed `1059fe3b42f84d56b19ba27fe214d9c2`: 10.276s vs 10.000s | N/A | N/A | P01=0.2339, P02=0.0035, P03=0.2745, P04=0.0002, P05=0.0001, P06=0.1591, P07=0.0013, P08=3.0000, P08_processing_duration=0.0008, P09=10.2765, P10=4.2826, P11=4.5571, P12=178.5759, P12_agent_process=232.6915, P12_ppocr_worker_process=178.5759 | 1 |
| cavebots | Delayed `3c17a3d9b7c34f80b07de38900aade68`: 10.257s vs 10.000s | N/A | N/A | P01=0.2518, P02=0.0025, P03=0.2546, P04=0.0028, P05=0.0001, P06=0.1585, P07=0.0006, P08=2.0000, P08_processing_duration=0.0020, P09=10.2568, P10=5.3192, P11=5.5738, P12=196.3867, P12_agent_process=99.7406, P12_ppocr_worker_process=196.3867 | 1 |
| cavebots | Delayed `86af7daa4a574954b9ec42f350b0cbbe`: 10.251s vs 10.000s | N/A | N/A | P01=0.2299, P02=0.0029, P03=0.2498, P04=0.0015, P06=0.1613, P07=0.0006, P08=2.0000, P08_processing_duration=0.0002, P09=10.2509, P12=173.9534, P12_agent_process=100.5622, P12_ppocr_worker_process=173.9534 | 1 |
| cavebots | Delayed `0661207942c84c9a9d6c96eb51ab424d`: 10.244s vs 10.000s | N/A | N/A | P01=0.2373, P02=0.0032, P03=0.2408, P04=0.0002, P05=0.0001, P06=0.1429, P07=0.0022, P08=1.0000, P08_processing_duration=0.0004, P09=10.2437, P10=6.3714, P11=6.6122, P12=177.2142, P12_agent_process=100.1363, P12_ppocr_worker_process=177.2142 | 1 |
| cavebots | Delayed `05a3de36557e46ea90127e92d8bb0a76`: 10.232s vs 10.000s | N/A | N/A | P01=0.2137, P02=0.0022, P03=0.2161, P04=0.0002, P05=0.0001, P06=0.1677, P07=0.0152, P08=2.0000, P08_processing_duration=0.0004, P09=10.2320, P10=3.8617, P11=4.0778, P12=160.3061, P12_agent_process=199.1725, P12_ppocr_worker_process=160.3061 | 1 |
| cavebots | Delayed `7f8ce4e8054342a6931317cdbb4f15ee`: 10.221s vs 10.000s | N/A | N/A | P01=0.2170, P02=0.0026, P03=0.2200, P04=0.0005, P05=0.0001, P06=0.1643, P07=0.0006, P08=2.0000, P08_processing_duration=0.0004, P09=10.2210, P10=3.9243, P11=4.1443, P12=189.6483, P12_agent_process=100.8188, P12_ppocr_worker_process=189.6483 | 1 |
| cavebots | Delayed `8395520074d749f5966eed8deabdde9b`: 10.210s vs 10.000s | N/A | N/A | P01=0.2065, P02=0.0018, P03=0.2086, P04=0.0002, P05=0.0001, P06=0.1281, P07=0.0006, P08=2.0000, P08_processing_duration=0.0007, P09=10.2098, P10=4.8979, P11=5.1065, P12=181.1740, P12_agent_process=100.5192, P12_ppocr_worker_process=181.1740 | 1 |
| cavebots | Delayed `d1a477d4d70f488590ee199d5f75d690`: 10.206s vs 10.000s | N/A | N/A | P01=0.2031, P02=0.0017, P03=0.2051, P04=0.0014, P05=0.0001, P06=0.1228, P07=0.0006, P08=2.0000, P08_processing_duration=0.0009, P09=10.2060, P10=5.1253, P11=5.3304, P12=157.1348, P12_agent_process=114.5079, P12_ppocr_worker_process=157.1348 | 1 |
| cavebots | Delayed `178eb86a4ee448a48b5c36279a5b6e84`: 10.198s vs 10.000s | N/A | N/A | P01=0.1935, P02=0.0028, P03=0.1967, P04=0.0002, P05=0.0000, P06=0.1556, P07=0.0010, P08=2.0000, P08_processing_duration=0.0009, P09=10.1982, P10=3.4890, P11=3.6857, P12=190.5310, P12_agent_process=100.4575, P12_ppocr_worker_process=190.5310 | 1 |
| cavebots | Delayed `61d6181592dc4bd296bfdfe21d811f0c`: 10.718s vs 10.000s | N/A | N/A | P01=0.1775, P02=0.0020, P03=0.7175, P04=0.0002, P05=0.0001, P06=0.4914, P07=0.0003, P08=2.0000, P08_processing_duration=0.0003, P09=10.7183, P10=4.0706, P11=4.7881, P12=163.2863, P12_agent_process=103.0451, P12_ppocr_worker_process=163.2863 | 1 |
| cavebots | Delayed `61de6ec73beb4a2abbc1d9a6520c3c61`: 10.682s vs 10.000s | N/A | N/A | P01=0.2288, P02=0.0046, P03=0.2341, P04=0.0004, P05=0.0000, P06=0.5335, P07=0.4466, P08=1.0000, P08_processing_duration=0.0022, P09=10.6817, P10=4.0150, P11=4.2491, P12=152.3120, P12_agent_process=103.2966, P12_ppocr_worker_process=152.3120 | 1 |
| cavebots | Delayed `420804a770d04adf9d418a7caf97a132`: 10.645s vs 10.000s | N/A | N/A | P01=0.2176, P02=0.0023, P03=0.2204, P04=0.0014, P05=0.0001, P06=0.5777, P07=0.4246, P08=2.0000, P08_processing_duration=0.0005, P09=10.6455, P10=5.6745, P11=5.8949, P12=160.8363, P12_agent_process=117.0535, P12_ppocr_worker_process=160.8363 | 1 |
| cavebots | Delayed `14e19a1238d04272b6f9716e0274f11b`: 10.641s vs 10.000s | N/A | N/A | P01=0.1974, P02=0.0025, P03=0.2002, P04=0.0013, P06=0.5635, P07=0.4401, P08=2.0000, P08_processing_duration=0.0007, P09=10.6408, P12=159.9902, P12_agent_process=153.9834, P12_ppocr_worker_process=159.9902 | 1 |
| cavebots | Delayed `05d38ce94785468da965069b48397d52`: 10.622s vs 10.000s | N/A | N/A | P01=0.1878, P02=0.0046, P03=0.1931, P04=0.0002, P05=0.0001, P06=0.5498, P07=0.4283, P08=2.0000, P08_processing_duration=0.0007, P09=10.6223, P10=3.7794, P11=3.9725, P12=183.8282, P12_agent_process=102.8458, P12_ppocr_worker_process=183.8282 | 1 |
| cavebots | Delayed `d9020ae9401641a3852c9938a0a60e4a`: 10.581s vs 10.000s | N/A | N/A | P01=0.2704, P02=0.0020, P03=0.5799, P04=0.0021, P05=0.0001, P06=0.5510, P07=0.0005, P08=3.0000, P08_processing_duration=0.0002, P09=10.5813, P10=5.1749, P11=5.7547, P12=154.7521, P12_agent_process=101.8839, P12_ppocr_worker_process=154.7521 | 1 |
| cavebots | Delayed `2d334eb89cef4c0bb1ad6d5f952079f2`: 10.527s vs 10.000s | N/A | N/A | P01=0.1759, P02=0.0033, P03=0.1798, P04=0.0003, P05=0.0000, P06=0.4985, P07=0.3466, P08=2.0000, P08_processing_duration=0.0011, P09=10.5268, P10=6.5289, P11=6.7086, P12=169.3955, P12_agent_process=102.3231, P12_ppocr_worker_process=169.3955 | 1 |
| cavebots | Delayed `e64e37f1ab474d118eeeadc0e74b96ae`: 10.460s vs 10.000s | N/A | N/A | P01=0.2682, P02=0.0077, P03=0.4162, P04=0.0002, P05=0.0001, P06=0.1300, P07=0.0427, P08=2.0000, P08_processing_duration=0.0007, P09=10.4597, P10=5.9117, P11=6.3279, P12=173.1337, P12_agent_process=100.8014, P12_ppocr_worker_process=173.1337 | 1 |
| cavebots | Delayed `7103e331d2fa4264a284181485d5568c`: 10.373s vs 10.000s | N/A | N/A | P01=0.2261, P02=0.0037, P03=0.2302, P04=0.0002, P05=0.0001, P06=0.2290, P07=0.1397, P08=3.0000, P08_processing_duration=0.0007, P09=10.3725, P10=3.9404, P11=4.1706, P12=167.1212, P12_agent_process=135.3105, P12_ppocr_worker_process=167.1212 | 1 |
| cavebots | Delayed `d5e5ace1643e406d93a99bc4238a9eeb`: 10.355s vs 10.000s | N/A | N/A | P01=0.2274, P02=0.0091, P03=0.3533, P04=0.0003, P05=0.0001, P06=0.1308, P07=0.0009, P08=2.0000, P08_processing_duration=0.0004, P09=10.3551, P10=4.7359, P11=5.0892, P12=182.4809, P12_agent_process=101.1605, P12_ppocr_worker_process=182.4809 | 1 |
| cavebots | Delayed `a2007712d89f407ab04ff80bcc39e6d3`: 10.349s vs 10.000s | N/A | N/A | P01=0.1937, P02=0.0030, P03=0.1972, P04=0.0018, P05=0.0001, P06=0.5886, P07=0.1506, P08=2.0000, P08_processing_duration=0.0005, P09=10.3486, P10=3.2808, P11=3.4779, P12=163.6807, P12_agent_process=103.1139, P12_ppocr_worker_process=163.6807 | 1 |
| cavebots | Delayed `9d2d95a45a26499e9b3587f1c1dff68f`: 10.348s vs 10.000s | N/A | N/A | P01=0.2643, P02=0.0066, P03=0.3456, P04=0.0007, P05=0.0000, P06=0.1434, P07=0.0016, P08=3.0000, P08_processing_duration=0.0006, P09=10.3480, P10=4.4199, P11=4.7655, P12=162.5281, P12_agent_process=100.7109, P12_ppocr_worker_process=162.5281 | 1 |
| cavebots | Delayed `157cc55703a04490bcba47e17199a6ef`: 10.347s vs 10.000s | N/A | N/A | P01=0.2442, P02=0.0029, P03=0.2474, P04=0.0002, P05=0.0001, P06=0.5331, P07=0.0989, P08=1.0000, P08_processing_duration=0.0011, P09=10.3471, P10=4.6556, P11=4.9031, P12=169.5165, P12_agent_process=102.6736, P12_ppocr_worker_process=169.5165 | 1 |
| cavebots | Delayed `c900ab4378bc4d1c9ea147e3b9187660`: 10.330s vs 10.000s | N/A | N/A | P01=0.2624, P02=0.0016, P03=0.2656, P04=0.0012, P05=0.0000, P06=0.5304, P07=0.0634, P08=2.0000, P08_processing_duration=0.0008, P09=10.3296, P10=3.9716, P11=4.2372, P12=154.8329, P12_agent_process=103.2099, P12_ppocr_worker_process=154.8329 | 1 |
| cavebots | Delayed `2cdd6d921aff48999b8bf21069be02d8`: 10.296s vs 10.000s | N/A | N/A | P01=0.2086, P02=0.0030, P03=0.2120, P04=0.0012, P05=0.0001, P06=0.1302, P07=0.0834, P08=2.0000, P08_processing_duration=0.0003, P09=10.2959, P10=4.5065, P11=4.7184, P12=156.5513, P12_agent_process=101.1696, P12_ppocr_worker_process=156.5513 | 1 |
| cavebots | Delayed `d6532b3292424fb5a15a87b8cc456d54`: 10.292s vs 10.000s | N/A | N/A | P01=0.2516, P02=0.0058, P03=0.2580, P04=0.0003, P05=0.0001, P06=0.1251, P07=0.0338, P08=3.0000, P08_processing_duration=0.0004, P09=10.2925, P10=4.8265, P11=5.0845, P12=155.6574, P12_agent_process=100.5593, P12_ppocr_worker_process=155.6574 | 1 |
| cavebots | Delayed `cf6bc1af0a324050bab24042e5360139`: 10.292s vs 10.000s | N/A | N/A | P01=0.2262, P02=0.0048, P03=0.2314, P04=0.0002, P05=0.0000, P06=0.1232, P07=0.0593, P08=2.0000, P08_processing_duration=0.0007, P09=10.2918, P10=3.9851, P11=4.2165, P12=155.6326, P12_agent_process=100.6419, P12_ppocr_worker_process=155.6326 | 1 |
| cavebots | Delayed `a0cad8cf4a7344fdb8eff77823e9fc99`: 10.289s vs 10.000s | N/A | N/A | P01=0.2627, P02=0.0025, P03=0.2654, P04=0.0012, P05=0.0000, P06=0.2185, P07=0.0227, P08=1.0000, P08_processing_duration=0.0008, P09=10.2886, P10=6.0177, P11=6.2831, P12=161.2742, P12_agent_process=99.7954, P12_ppocr_worker_process=161.2742 | 1 |
| cavebots | Delayed `3c44da4045a44c15829aeed37ba8133d`: 10.285s vs 10.000s | N/A | N/A | P01=0.2010, P02=0.0021, P03=0.2034, P04=0.0012, P05=0.0001, P06=0.5516, P07=0.0799, P08=1.0000, P08_processing_duration=0.0004, P09=10.2848, P10=5.1505, P11=5.3540, P12=165.9068, P12_agent_process=182.1008, P12_ppocr_worker_process=165.9068 | 1 |
| cavebots | Delayed `ad0d8503eea545e1acc7bfbcaebb1fa6`: 10.270s vs 10.000s | N/A | N/A | P01=0.2610, P02=0.0061, P03=0.2676, P04=0.0003, P05=0.0001, P06=0.1246, P07=0.0004, P08=2.0000, P08_processing_duration=0.0007, P09=10.2696, P10=4.2426, P11=4.5102, P12=170.2299, P12_agent_process=100.8124, P12_ppocr_worker_process=170.2299 | 1 |
| cavebots | Delayed `3af9587c36a34a298b992cb0846a364a`: 10.262s vs 10.000s | N/A | N/A | P01=0.1939, P02=0.0027, P03=0.2600, P04=0.0003, P05=0.0001, P06=0.6074, P07=0.0010, P08=3.0000, P08_processing_duration=0.0046, P09=10.2615, P10=3.8344, P11=4.0944, P12=165.9446, P12_agent_process=121.9422, P12_ppocr_worker_process=165.9446 | 1 |
| cavebots | Delayed `82aca90e8bac4f3986557f7eb58a1e42`: 10.248s vs 10.000s | N/A | N/A | P01=0.2388, P02=0.0035, P03=0.2467, P04=0.0002, P05=0.0002, P06=0.1292, P07=0.0008, P08=3.0000, P08_processing_duration=0.0009, P09=10.2483, P10=4.8440, P11=5.0907, P12=177.2283, P12_agent_process=99.6264, P12_ppocr_worker_process=177.2283 | 1 |
| cavebots | Delayed `791c6d017ba04d9590917bd8101a0275`: 10.230s vs 10.000s | N/A | N/A | P01=0.1751, P02=0.0024, P03=0.1780, P04=0.0002, P05=0.0001, P06=0.5861, P07=0.0512, P08=2.0000, P08_processing_duration=0.0007, P09=10.2298, P10=3.3295, P11=3.5075, P12=148.1712, P12_agent_process=115.2937, P12_ppocr_worker_process=148.1712 | 1 |
| cavebots | Delayed `d0d2e7e4d4ea4c1fbf43d6afd64021a7`: 10.226s vs 10.000s | N/A | N/A | P01=0.2175, P02=0.0056, P03=0.2239, P04=0.0004, P05=0.0000, P06=0.5443, P07=0.0009, P08=3.0000, P08_processing_duration=0.0008, P09=10.2259, P10=3.7020, P11=3.9259, P12=155.9352, P12_agent_process=180.9721, P12_ppocr_worker_process=155.9352 | 1 |
| cavebots | Delayed `a871d4ed748644d8a163e37025a95694`: 10.224s vs 10.000s | N/A | N/A | P01=0.2171, P02=0.0049, P03=0.2223, P04=0.0002, P05=0.0001, P06=0.4806, P07=0.0005, P08=3.0000, P08_processing_duration=0.0011, P09=10.2236, P10=4.4096, P11=4.6319, P12=174.4206, P12_agent_process=104.2922, P12_ppocr_worker_process=174.4206 | 1 |
| cavebots | Delayed `e5b5d39e7cb74f41af746c29a8baa6d0`: 10.197s vs 10.000s | N/A | N/A | P01=0.1929, P02=0.0030, P03=0.1963, P04=0.0002, P05=0.0000, P06=0.6084, P07=0.0003, P08=3.0000, P08_processing_duration=0.0003, P09=10.1972, P10=3.6527, P11=3.8490, P12=181.7160, P12_agent_process=118.5427, P12_ppocr_worker_process=181.7160 | 1 |
| cavebots | Delayed `56676a2e76044467a66ede7a2bad8210`: 10.152s vs 10.000s | N/A | N/A | P01=0.1702, P02=0.0043, P03=0.1815, P04=0.0012, P05=0.0000, P06=0.4150, P07=0.0014, P08=3.0000, P08_processing_duration=0.0011, P09=10.1521, P10=5.9396, P11=6.1211, P12=157.2164, P12_agent_process=103.0780, P12_ppocr_worker_process=157.2164 | 1 |
| cavebots | Delayed `ff78d29c52a244f8ae24d1cc73c5361d`: 10.147s vs 10.000s | N/A | N/A | P01=0.1778, P02=0.0047, P03=0.1828, P04=0.0003, P05=0.0001, P06=0.5246, P07=0.0007, P08=1.0000, P08_processing_duration=0.0008, P09=10.1471, P10=5.5301, P11=5.7129, P12=159.8996, P12_agent_process=171.3336, P12_ppocr_worker_process=159.8996 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 12720 | 0 | 12720 | 0 |
