# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score: 109 s (normalized 0.1817); observed peak was also 109 s, with progress stopping at 109 s by 113.4 s and remaining flat through 300 s. The episode did not produce a sustained battle: after one restart opportunity was started at 115 s, screenshots from 122.8 s onward show the Credits/OK screen, persisting through the end. Early play dug a small tunnel but did not establish a lasting defense; available evidence shows Iron stayed at 0 and Stone at 1, and no confirmed turret or bot-factory build. This is consistent with failure to progress from excavation into defense, though the trace does not establish why the credits screen appeared. Start/restart metrics record one started restart, zero confirmed and one unconfirmed; effectiveness cannot be established. Reliable completed inputs include digging and moving the Core, but repeated clicks and keypresses without fresh state checks, and later repeated right-clicks at a fixed spot, are not demonstrated to improve survival. A dig at 0.52,0.58 was followed by Stone increasing to 1, while an earlier selected dig and later targeted digs showed no resource change; attribution remains uncertain. Most important gameplay issue: after the score plateau, the controller did not recover into a confirmed active battle.
Evidence: gga-1:cavebots:4, gga-1:cavebots:1384, gga-1:cavebots:2456, gga-1:cavebots:2760, gga-1:cavebots:5988, health-step-36, health-step-396, health-step-431, stop-final, 50df51396fa5473f8e00515ba84c131d, start_count, restart_count

#### Recovery

The only recorded recovery opportunity was a restart started at 115 s, but it was not confirmed by the deterministic metrics; the later Credits screen and unchanged score provide no evidence of a successful return to battle. Start/restart latency averages are unavailable. The trace does not show a confirmed PLAY action after the apparent defeat/credits transition, so restart effectiveness is uncertain rather than proven absent.
Evidence: bf8888df8a6b48f4bc74ae0eefff3869, gga-1:cavebots:2320, gga-1:cavebots:2456, gga-1:cavebots:5988, health-step-396, health-step-431

#### Execution

Execution plumbing was generally sound: 224 steps completed, with zero validation or execution failures, although two steps remained pending/unconfirmed in the deterministic summary. Useful early actions included verified Core movement and a dig followed by Stone reaching 1. Ineffective or unverified patterns include repeated clicks at unchanged coordinates despite 'can't dig here'/'Unreachable block' messages, repeated generator Q presses without confirmed build or resource evidence, and scrolling/clicking that did not restore active play. Pixel changes alone do not prove action success. A single 500 ms scroll request was truncated to 200 ms pending, so re-observation and completion confirmation matter.
Evidence: 00c05453e5294753a25e652210a73f92, 50df51396fa5473f8e00515ba84c131d, gga-1:cavebots:100, gga-1:cavebots:2160, 95c9d1808c7a45999aba4d8621585e18, step_status_counts, fce91a11828d4f40b9bbe5744024d558

#### Strategic LLM

Strategic requests returned 31 responses from 32, with no recorded request failures; responses were timely enough in aggregate (mean latency 3.44 s). Recommendation quality was mixed: advice repeatedly asserted uncertain Core positions or tunnel direction, misread context, and repeated dig targets despite error hints. Several spatial recommendations used stale or uncertain source frames, and the median source-to-execution delay was 9.53 s (p95 18.16 s), undermining coordinate-sensitive guidance. The generator recommendation was directionally sensible but repeated Q without confirming a build; no score lift followed the plateau. Contribution to score is unproven: there were zero formal A03 assessments, which does not establish that runtime score reward attribution or CPU learning was absent.
Evidence: strategic_llm, recommendation_freshness_metrics, 944ee95008284070a68d03d07b502a87, 50b722fd76c24ac983eb12d539039308, a2489e444f10401292856be19bbf9a09, gameplay_outcome_metrics

#### OCR

OCR captured useful instruction and state hints: 'Hover over things to get contextual hints,' 'Forest area >> RMB to move here,' 'Unreachable block,' and 'Error: can't dig here'; it also showed resource values and later 'PLAY'/'OK'. Yet OCR produced 4,304 recognized regions and zero detected failure messages, with zero strategically classified OCR regions. This shows postmortem classification was missing, not that runtime control ignored OCR. The repeated dig attempts after the error/unreachable hints suggest those messages were not effectively incorporated into the recorded strategy, but runtime use cannot be determined from these metrics alone.
Evidence: gga-1:cavebots:100, gga-1:cavebots:668, gga-1:cavebots:2160, gga-1:cavebots:2320, gga-1:cavebots:2456, gameplay_failure_metrics

#### Memory

Strategic memory retained useful observations that digging requires adjacency to open ground and that the game supports right-click movement; it also preserved the error hints. However, subsequent findings repeatedly contradicted earlier assumptions (east/west access, Core location, battle state) and continued recommending stale coordinates and repeated digs. Thus memory retention occurred, but its calibration and use were weak. The truncated memory text prevents judging its full content.
Evidence: be4d60d7629b4e3db47ccd9744c5a801, 50b722fd76c24ac983eb12d539039308, 9dc3233a111a48228791fa730d3f43e0, a4abc9f3ae044ea98b1dc1151c34c963, strategic_memory

#### Prioritized recommendations

1. Add an explicit lifecycle recovery loop: detect the defeat/credits screen, dismiss OK, click PLAY, and verify active battle plus score advancement before resuming play. Treat unconfirmed restart attempts as incomplete. (evidence: gga-1:cavebots:2456, gga-1:cavebots:5988, bf8888df8a6b48f4bc74ae0eefff3869, health-step-431)
2. Make excavation feedback-driven: after each dig, inspect the tooltip/resource/tunnel state; stop repeating coordinates after 'can't dig here' or 'Unreachable block' and select a visibly adjacent diggable block using a fresh screenshot. (evidence: gga-1:cavebots:100, gga-1:cavebots:2160, gga-1:cavebots:2280, 50df51396fa5473f8e00515ba84c131d)
3. Use a short build sequence only after confirming valid placement and sufficient resources; verify a generator/turret/factory appears and resource or defense state changes before proceeding. Prioritize defensive production against eastern attacks over prolonged exploratory clicking. (evidence: 944ee95008284070a68d03d07b502a87, gga-1:cavebots:1384, gga-1:cavebots:1472)
4. Reduce stale strategic execution: refresh the observation before spatial actions, invalidate coordinates after scrolling or Core movement, and shorten recommendation-to-action delay. Log explicit outcome assessments against score, resources, and health. (evidence: recommendation_freshness_metrics, strategic_performance_metrics, gameplay_outcome_metrics)
5. Classify OCR hints and failure messages in postmortem analysis, while keeping the distinction between missing classifications and actual runtime controller behavior. (evidence: gameplay_failure_metrics, gga-1:cavebots:100, gga-1:cavebots:2160)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Evidence is single-game, so cross-game common defects and transferable mechanics cannot be established; do not generalize CaveBots issues as universal.
- Score changes are sparsely sampled (29/230 eligible executions); only 53/230 have before/after screenshots. Add denser, outcome-linked measurements to distinguish ineffective actions from unobserved effects. [health-step-36; health-step-396; measurement_coverage]
- Postmortem instrumentation is incomplete: 4,304 OCR regions await strategic classification and there are zero formal A03 outcome assessments. These gaps limit evaluation; they do not show that runtime ignored OCR or lacked reward attribution/learning. [gameplay_failure_metrics; gameplay_outcome_metrics]
- Strategic advice is too slow for spatial control: median source-to-execution delay is 9.53 s and p95 is 18.16 s; 15 spatial recommendations are stale or uncertain. [recommendation_freshness_metrics]

### Game-specific problems

- CaveBots plateaued at evaluator raw score 109 (normalized 0.1817) by 113.4 s and stayed there through 300 s. The observed peak is also 109; no separate benchmark-best measurement was supplied. [health-step-396; health-step-431; stop-final; benchmark_score]
- Play did not transition into sustained defense: Stone remained at 1 and Iron at 0 in the cited assessment, with no confirmed turret or factory. A restart opportunity began at 115 s but was unconfirmed; the later Credits/OK screen persisted, and active play was not verified. The cause of that transition is undetermined. [bf8888df8a6b48f4bc74ae0eefff3869; gga-1:cavebots:2456; gga-1:cavebots:5988]
- The action pattern was poorly closed-loop: repeated fixed-coordinate digs despite 'can't dig here'/'Unreachable block' hints, repeated generator Q presses without confirming construction, and a 500 ms scroll request truncated to 200 ms pending. [gga-1:cavebots:100; gga-1:cavebots:2160; 95c9d1808c7a45999aba4d8621585e18; fce91a11828d4f40b9bbe5744024d558]

### Transferable gameplay knowledge

- Use a feedback loop rather than replaying fixed coordinates: CaveBots hints say digging requires reachable/adjacent terrain and right-click moves the Core; re-observe after movement, scrolling, or any failed dig. [be4d60d7629b4e3db47ccd9744c5a801; gga-1:cavebots:100; gga-1:cavebots:668]
- Treat completion of input as distinct from gameplay success. Most steps completed, but execution confirmation alone did not establish resource gain, construction, survival, or score improvement. [step_status_counts; fce91a11828d4f40b9bbe5744024d558; gameplay_outcome_metrics]
- No cross-game gameplay rule is supported by this supplied run; transfer the instrumentation and feedback-loop lessons, not CaveBots-specific controls.

### Script consolidation decisions

- Consolidate the many one-off dig scripts into a small parameterized, observation-relative dig action; retain separate movement, scroll, build, and lifecycle actions because they have distinct intent and verification requirements. [script_changes; 50df51396fa5473f8e00515ba84c131d]
- Keep a repeated action only when the latest observation confirms its preconditions and outcome. Retire or gate repeated same-target dig/build scripts when error hints or absent resource/build confirmation indicate no progress. [gga-1:cavebots:100; gga-1:cavebots:2160; 944ee95008284070a68d03d07b502a87]
- Make long inputs resumable: split truncated/pending actions into bounded steps followed by explicit completion and state checks. [95c9d1808c7a45999aba4d8621585e18]

### Prioritized recommendations

- 1. Add and verify lifecycle recovery: detect defeat/credits, dismiss the dialog, select PLAY, and require evidence of active play and renewed score progress before continuing. This targets the long flat score and unconfirmed restart. [bf8888df8a6b48f4bc74ae0eefff3869; gga-1:cavebots:2456; health-step-431]
- 2. Replace exploratory clicking with a resource-to-defense plan: dig only freshly observed reachable blocks; verify resource gain; then confirm generator/turret/factory placement before spending further actions. This directly targets the plateau without claiming a particular action caused it. [gga-1:cavebots:100; 50df51396fa5473f8e00515ba84c131d; 944ee95008284070a68d03d07b502a87; gga-1:cavebots:1384]
- 3. Reduce stale spatial actions: refresh state after scroll/Core movement, invalidate old coordinates, and cancel recommendations whose source frame is no longer current. [recommendation_freshness_metrics; 9dc3233a111a48228791fa730d3f43e0; a4abc9f3ae044ea98b1dc1151c34c963]
- 4. Improve evaluation instrumentation: classify OCR hints and failures, link executions to resource/health/score deltas, and record explicit action outcomes. Preserve the distinction between missing postmortem classifications and runtime behavior. [gameplay_failure_metrics; gameplay_outcome_metrics; measurement_coverage]
- 5. Prefer score-driven iteration over latency-only optimization: strategic requests completed without recorded failures, while the score plateau coincided with no confirmed defense/recovery. First improve the verified action loop; then assess whether reducing the roughly 3.44 s mean response latency adds measurable score. [strategic_request_counts; strategic_llm; benchmark_score]

## Deterministic evidence and metrics

## cavebots — v3336-20261223_084622-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 109.0; highest observed evaluator sample: 109.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 13 change(s) across Energy, stone: 12 increased and 1 decreased; maximum values changed in 0 reading(s); 13 change(s) overlap verified script executions. Progress attribution: 0 passive, 11 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4304; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4304.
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

- Average findings length: 95.8 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | N/A | N/A | 0 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 503 | 66 | 332 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/89 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 1 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 223/230 (97.0%) | 89/230 (38.7%) | 29/230 (12.6%) | 80/230 (34.8%) | 71/230 (30.9%) | 53/230 (23.0%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 89 | 0 | 0 | 0 | 0 | 0 | 0/89 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 19 | 8.80s / 9.67s | 1.36s / 9.20s | 9.53s / 18.16s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 4 | 11 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0274 | 0.0325 | 0.0335 | 32 |
| cavebots | Strategic prompt construction (P02) | 0.0004 | 0.0073 | 0.0079 | 32 |
| cavebots | Scheduled to inference submission (P03) | 0.0351 | 0.3862 | 0.4069 | 32 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0000 | 0.0015 | 0.0065 | 503 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 31 |
| cavebots | Gameplay callback duration (P06) | 0.3601 | 0.6356 | 0.8723 | 503 |
| cavebots | Event loop scheduling delay (P07) | 0.0786 | 0.3713 | 0.3743 | 32 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 503 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0012 | 0.0074 | 503 |
| cavebots | Strategic request interval (P09) | 10.2110 | 10.4078 | 10.4112 | 31 |
| cavebots | Strategic inference duration (P10) | 0.6697 | 8.4064 | 8.6169 | 32 |
| cavebots | Total strategic request duration (P11) | 1.0248 | 8.4428 | 8.6511 | 32 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 143.9980 | 175.8518 | 231.0936 | 985 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 100.1744 | 168.0408 | 201.6470 | 503 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 160.4310 | 177.3722 | 231.0936 | 482 |
| cavebots | Delayed strategic requests | N/A | N/A | 30 | 30 |
| cavebots | Delayed `a2489e444f10401292856be19bbf9a09`: 10.411s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0079, P03=0.0363, P04=0.0002, P05=0.0001, P06=0.3995, P07=0.3743, P08=3.0000, P08_processing_duration=0.0007, P09=10.4112, P10=8.0703, P11=8.1066, P12=160.7182, P12_agent_process=102.8755, P12_ppocr_worker_process=160.7182 | 1 |
| cavebots | Delayed `585c97a23807481683954489ba0ced27`: 10.408s vs 10.000s | N/A | N/A | P01=0.0232, P02=0.0005, P03=0.4069, P04=0.0000, P05=0.0000, P06=0.3558, P07=0.0006, P08=2.0000, P08_processing_duration=0.0003, P09=10.4078, P10=0.6202, P11=1.0271, P12=154.8434, P12_agent_process=99.2264, P12_ppocr_worker_process=154.8434 | 1 |
| cavebots | Delayed `832c554686674f159558f36b3cf2ae50`: 10.407s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0041, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.4956, P07=0.3713, P08=2.0000, P08_processing_duration=0.0001, P09=10.4072, P10=7.5885, P11=7.6237, P12=175.3546, P12_agent_process=167.2265, P12_ppocr_worker_process=175.3546 | 1 |
| cavebots | Delayed `ca44de6d69904a66a076428e1f370bb0`: 10.388s vs 10.000s | N/A | N/A | P01=0.0257, P02=0.0003, P03=0.3862, P04=0.0000, P05=0.0000, P06=0.3600, P07=0.0013, P08=2.0000, P08_processing_duration=0.0002, P09=10.3877, P10=0.6234, P11=1.0097, P12=159.3087, P12_agent_process=99.6834, P12_ppocr_worker_process=159.3087 | 1 |
| cavebots | Delayed `5bf3a63909824c09ad7bc4cf8767af4e`: 10.386s vs 10.000s | N/A | N/A | P01=0.0250, P02=0.0002, P03=0.3848, P04=0.0000, P05=0.0000, P06=0.3499, P07=0.0009, P08=2.0000, P08_processing_duration=0.0003, P09=10.3859, P10=0.6376, P11=1.0224, P12=160.1738, P12_agent_process=99.7714, P12_ppocr_worker_process=160.1738 | 1 |
| cavebots | Delayed `a1c657e2ba4c4f0e8be9da4f1d115dcd`: 10.385s vs 10.000s | N/A | N/A | P01=0.0246, P02=0.0003, P03=0.3842, P04=0.0000, P05=0.0000, P06=0.3457, P07=0.0006, P08=2.0000, P08_processing_duration=0.0002, P09=10.3851, P10=0.6305, P11=1.0147, P12=151.9756, P12_agent_process=100.1629, P12_ppocr_worker_process=151.9756 | 1 |
| cavebots | Delayed `1bd9dc64066b4d65b4bce12cdfdc8c7c`: 10.382s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0002, P03=0.0274, P04=0.0000, P05=0.0000, P06=0.3552, P07=0.3547, P08=2.0000, P08_processing_duration=0.0003, P09=10.3824, P10=0.6508, P11=0.6782, P12=156.0150, P12_agent_process=99.9801, P12_ppocr_worker_process=156.0150 | 1 |
| cavebots | Delayed `2a981cb01ccf4552a6376ade4b408519`: 10.382s vs 10.000s | N/A | N/A | P01=0.0229, P02=0.0003, P03=0.3802, P04=0.0000, P05=0.0000, P06=0.3484, P07=0.0018, P08=2.0000, P08_processing_duration=0.0002, P09=10.3822, P10=0.6424, P11=1.0226, P12=146.5472, P12_agent_process=98.9676, P12_ppocr_worker_process=146.5472 | 1 |
| cavebots | Delayed `2533136be7ae40db8ca4cbc42c20888d`: 10.373s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0002, P03=0.0285, P04=0.0000, P05=0.0000, P06=0.3512, P07=0.3443, P08=2.0000, P08_processing_duration=0.0003, P09=10.3731, P10=0.6745, P11=0.7031, P12=145.2788, P12_agent_process=100.1012, P12_ppocr_worker_process=145.2788 | 1 |
| cavebots | Delayed `1474d1072a1347308800bda4c853043e`: 10.363s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0002, P03=0.3615, P04=0.0000, P05=0.0000, P06=0.3744, P07=0.0010, P08=2.0000, P08_processing_duration=0.0003, P09=10.3627, P10=0.6842, P11=1.0457, P12=155.6641, P12_agent_process=98.1093, P12_ppocr_worker_process=155.6641 | 1 |
| cavebots | Delayed `a4abc9f3ae044ea98b1dc1151c34c963`: 10.279s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0055, P03=0.0355, P04=0.0012, P05=0.0000, P06=0.4018, P07=0.2427, P08=3.0000, P08_processing_duration=0.0003, P09=10.2786, P10=7.5640, P11=7.5995, P12=164.8045, P12_agent_process=175.7524, P12_ppocr_worker_process=164.8045 | 1 |
| cavebots | Delayed `f6cb29e47f0441c88bc62a8efc49e487`: 10.271s vs 10.000s | N/A | N/A | P01=0.0222, P02=0.0002, P03=0.0227, P04=0.0000, P05=0.0000, P06=0.3842, P07=0.2484, P08=1.0000, P08_processing_duration=0.0002, P09=10.2714, P10=0.6603, P11=0.6830, P12=156.3267, P12_agent_process=99.7831, P12_ppocr_worker_process=156.3267 | 1 |
| cavebots | Delayed `944ee95008284070a68d03d07b502a87`: 10.264s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0042, P03=0.0369, P04=0.0002, P05=0.0000, P06=0.4289, P07=0.2259, P08=2.0000, P08_processing_duration=0.0012, P09=10.2636, P10=7.7148, P11=7.7517, P12=155.4722, P12_agent_process=105.1328, P12_ppocr_worker_process=155.4722 | 1 |
| cavebots | Delayed `7e7ca11f3fb54978bbe47539f501fcda`: 10.218s vs 10.000s | N/A | N/A | P01=0.0242, P02=0.0002, P03=0.0249, P04=0.0000, P05=0.0000, P06=0.3770, P07=0.1930, P08=2.0000, P08_processing_duration=0.0003, P09=10.2181, P10=0.6185, P11=0.6434, P12=153.7816, P12_agent_process=99.9787, P12_ppocr_worker_process=153.7816 | 1 |
| cavebots | Delayed `10c907aa1bca4851900e9ed05fd09a9f`: 10.217s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0002, P03=0.0283, P04=0.0000, P05=0.0000, P06=0.3540, P07=0.1871, P08=2.0000, P08_processing_duration=0.0002, P09=10.2169, P10=0.6583, P11=0.6867, P12=149.3768, P12_agent_process=99.2317, P12_ppocr_worker_process=149.3768 | 1 |
| cavebots | Delayed `af83785a939e46849eea860855f89ff5`: 10.211s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0003, P03=0.0275, P04=0.0000, P05=0.0000, P06=0.3522, P07=0.1830, P08=2.0000, P08_processing_duration=0.0003, P09=10.2110, P10=0.6621, P11=0.6896, P12=133.9251, P12_agent_process=99.7111, P12_ppocr_worker_process=133.9251 | 1 |
| cavebots | Delayed `51e608f281834e46a6ef3524493b5d40`: 10.207s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0003, P03=0.0269, P04=0.0000, P05=0.0000, P06=0.3478, P07=0.1794, P08=2.0000, P08_processing_duration=0.0002, P09=10.2065, P10=0.6640, P11=0.6910, P12=150.4020, P12_agent_process=99.9421, P12_ppocr_worker_process=150.4020 | 1 |
| cavebots | Delayed `310bbdc772a84cbcbc75c9a11bd36338`: 10.197s vs 10.000s | N/A | N/A | P01=0.0230, P02=0.0004, P03=0.0251, P04=0.0000, P05=0.0000, P06=0.3684, P07=0.1720, P08=1.0000, P08_processing_duration=0.0002, P09=10.1973, P10=0.6211, P11=0.6462, P12=157.1755, P12_agent_process=99.7905, P12_ppocr_worker_process=157.1755 | 1 |
| cavebots | Delayed `e710249a956a48e08732cda36c445667`: 10.184s vs 10.000s | N/A | N/A | P01=0.0247, P02=0.0002, P03=0.0253, P04=0.0000, P05=0.0000, P06=0.3437, P07=0.1583, P08=2.0000, P08_processing_duration=0.0002, P09=10.1838, P10=0.6649, P11=0.6902, P12=148.5620, P12_agent_process=99.9147, P12_ppocr_worker_process=148.5620 | 1 |
| cavebots | Delayed `71269f64cac64a0881c57b26a249f65d`: 10.154s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0047, P03=0.0373, P04=0.0002, P05=0.0000, P06=0.2362, P07=0.1160, P08=1.0000, P08_processing_duration=0.0003, P09=10.1538, P10=7.2842, P11=7.3215, P12=231.0936, P12_agent_process=199.7212, P12_ppocr_worker_process=231.0936 | 1 |
| cavebots | Delayed `7bd3232ddd21447e95a9ecbb6e3e6f8d`: 10.139s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0073, P03=0.1377, P04=0.0003, P05=0.0000, P06=0.5217, P07=0.0003, P08=2.0000, P08_processing_duration=0.0007, P09=10.1385, P10=7.7136, P11=7.8513, P12=165.5221, P12_agent_process=104.1530, P12_ppocr_worker_process=165.5221 | 1 |
| cavebots | Delayed `4855911d9cba40d88e5ac78344d00e02`: 10.137s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0048, P03=0.0352, P04=0.0003, P05=0.0000, P06=0.5110, P07=0.1007, P08=3.0000, P08_processing_duration=0.0009, P09=10.1366, P10=8.3681, P11=8.4033, P12=135.9682, P12_agent_process=170.5180, P12_ppocr_worker_process=135.9682 | 1 |
| cavebots | Delayed `81881058798242e8986047cf4d252c15`: 10.119s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0038, P03=0.0342, P04=0.0002, P05=0.0000, P06=0.5351, P07=0.0837, P08=1.0000, P08_processing_duration=0.0005, P09=10.1186, P10=8.6169, P11=8.6511, P12=146.9906, P12_agent_process=124.4752, P12_ppocr_worker_process=146.9906 | 1 |
| cavebots | Delayed `6824ebfe2e8c4b92b8d9dd491faea050`: 10.112s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0036, P03=0.0374, P04=0.0012, P05=0.0000, P06=0.4808, P07=0.0735, P08=2.0000, P08_processing_duration=0.0008, P09=10.1118, P10=7.8894, P11=7.9269, P12=156.4941, P12_agent_process=177.9680, P12_ppocr_worker_process=156.4941 | 1 |
| cavebots | Delayed `50b722fd76c24ac983eb12d539039308`: 10.105s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0032, P03=0.0345, P04=0.0002, P05=0.0000, P06=0.5289, P07=0.0697, P08=2.0000, P08_processing_duration=0.0003, P09=10.1049, P10=6.6162, P11=6.6507, P12=150.3812, P12_agent_process=102.4492, P12_ppocr_worker_process=150.3812 | 1 |
| cavebots | Delayed `d9c371270a14499eb75a17bd2502cfcd`: 10.071s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0050, P03=0.0350, P04=0.0003, P06=0.1228, P07=0.0356, P08=2.0000, P08_processing_duration=0.0003, P09=10.0712, P10=7.6056, P11=7.6406, P12=180.2114, P12_agent_process=100.8958, P12_ppocr_worker_process=180.2114 | 1 |
| cavebots | Delayed `092e51a4e20e422d8250c20f8176d999`: 10.062s vs 10.000s | N/A | N/A | P01=0.0325, P02=0.0035, P03=0.0365, P04=0.0002, P05=0.0000, P06=0.1316, P07=0.0250, P08=3.0000, P08_processing_duration=0.0004, P09=10.0621, P10=8.4064, P11=8.4428, P12=152.4835, P12_agent_process=120.8342, P12_ppocr_worker_process=152.4835 | 1 |
| cavebots | Delayed `9dc3233a111a48228791fa730d3f43e0`: 10.035s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0052, P03=0.0332, P04=0.0003, P05=0.0000, P06=0.5643, P07=0.0013, P08=3.0000, P08_processing_duration=0.0003, P09=10.0350, P10=8.0477, P11=8.0809, P12=161.7605, P12_agent_process=114.6203, P12_ppocr_worker_process=161.7605 | 1 |
| cavebots | Delayed `69a94067848a49f9b27b7a148b3a55d1`: 10.026s vs 10.000s | N/A | N/A | P01=0.0250, P02=0.0002, P03=0.0255, P04=0.0000, P05=0.0001, P06=0.3562, P07=0.0007, P08=2.0000, P08_processing_duration=0.0003, P09=10.0263, P10=0.4896, P11=0.5151, P12=164.0084, P12_agent_process=99.2718, P12_ppocr_worker_process=164.0084 | 1 |
| cavebots | Delayed `1f7867bb88a745da8942d725f01e87a4`: 10.025s vs 10.000s | N/A | N/A | P01=0.0239, P02=0.0002, P03=0.0243, P04=0.0000, P05=0.0000, P06=0.3543, P07=0.0009, P08=2.0000, P08_processing_duration=0.0002, P09=10.0255, P10=0.5100, P11=0.5343, P12=163.3661, P12_agent_process=100.1573, P12_ppocr_worker_process=163.3661 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4304 | 0 | 4304 | 0 |
