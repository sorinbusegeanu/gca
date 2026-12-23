# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score: 191 s (normalized 0.3183), also the highest observed evaluator score in this run; benchmark best is not supplied. Score rose roughly with elapsed battle time, but a defeat/reset is visible in the score trace: it fell from 97 to 8 around 117 s, then rose again. Main gameplay failure was prolonged exploration and repeated digging at unreachable blocks: Energy accumulated, but Iron remained 0 and Stone only 3, with no demonstrated defensive build or mutant-base win. Outcome assessments were absent, so individual actions cannot be formally labeled effective/ineffective; traces nevertheless show recurring failure messages and no resource progress beyond small Stone gain.
Evidence: score_semantics, score_progression, gga-1:cavebots:220, gga-1:cavebots:5988, gga-1:cavebots:5892, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:cavebots:4

#### Recovery

One restart was confirmed, averaging 7.86 s; no separate start opportunity was recorded. The score reset from 97 to 8 between 107–117 s, consistent with the new battle clock after defeat, and the run later reached 191 s. Restart worked, but the second attempt repeated the same tunnel/resource bottleneck. The metrics do not establish whether other recoveries were attempted or whether restarting itself caused the later score gain.
Evidence: start_restart_metrics, score_progression

#### Execution

Execution plumbing was mostly reliable: 209 steps completed, with no validation or execution failures. However, 162 scripts were proposed and 147 registered, while execution frequently repeated fixed-position clicks and camera scrolling. Numerous repeated click/action bursts lack outcome verification; camera movement sometimes remained pending or had shorter-than-requested holds. Repetition without checking reachability or resource changes wasted a large share of the run. Confirmed input means the input was delivered, not that the intended in-game effect occurred.
Evidence: script_execution, script_changes, input_activity, representative_screenshots, executions

#### Strategic LLM

The LLM generally recognized the survival objective and suggested digging, generators, turrets, and resource acquisition, but recommendations often relied on stale/uncertain spatial context and did not adapt effectively to repeated unreachable-block feedback. Source-to-execution delay was median 9.70 s; 34 of 37 requests were delayed, one failed with HTTP 502, and one was unanswered. Generator suggestions arrived late and were not followed by verified resource/build progress. Zero formal execution assessments means contribution cannot be scored, not that runtime reward attribution or CPU learning was absent.
Evidence: strategic_performance_metrics, recommendation_freshness_metrics, 1c8e721dd3774df687a95f117c7b50e5, b923d98fb5cb400a8a3b98927a9e4697, 54bed4e3d4c94ffea2d9b5df37d7cd3a, gameplay_outcome_metrics

#### OCR

OCR exposed actionable instructions and errors, including “Unreachable block,” “Error: can't dig here,” “LMB to dig here,” “RMB to move here,” and “Mutant warlord (hostile).” These should have driven a reachability-aware correction and defense priority. OCR reported 4,135 regions/messages, but zero were strategically classified; this does not show that runtime control ignored all OCR.
Evidence: gga-1:cavebots:220, gga-1:cavebots:2444, gga-1:cavebots:5988, gga-1:cavebots:4, gameplay_failure_metrics

#### Memory

Strategic memory retained useful observations such as Energy/resource state, Core location uncertainty, and repeated dig failures; however, findings repeatedly recycled the same uncertain hypotheses and did not reliably encode a tested successful dig/build sequence. The runtime contribution of memory is uncertain; the supplied records show valid memory responses but no assessed downstream outcomes.
Evidence: strategic_memory, gga-1:cavebots:220, gga-1:cavebots:5892, gameplay_outcome_metrics

#### Prioritized recommendations

1. Make dig selection reachability-aware: locate the Core and current open tunnel, target a tooltip-confirmed diggable adjacent block, then inspect the next state; stop or relocate after an unreachable/can't-dig message instead of repeating the coordinate. (evidence: gga-1:cavebots:220, gga-1:cavebots:5892, representative_screenshots, script_changes)
2. Prioritize resource access and verify each build: obtain Iron/Stone from confirmed resource blocks, then build a generator and immediately verify the structure/resource or energy-rate change; follow with turrets/factories rather than repeated generator attempts without confirmation. (evidence: objective_indicator_metrics, gga-1:cavebots:3728, gga-1:cavebots:4952, gga-1:cavebots:5988, gameplay_context)
3. Use an early survival plan centered on the eastern mutant threat: establish a defensible Core position and deploy turrets/bots as soon as prerequisites permit; avoid treating camera scrolling or movement-order attempts as progress absent verified state change. (evidence: gameplay_context, gga-1:cavebots:5988, gga-1:cavebots:5080, recommendation_freshness_metrics)
4. Reduce strategic latency and improve feedback loops: prioritize fast, current observations and actionable short plans; retry failed LLM requests, avoid executing spatial scripts against stale frames, and assess outcomes for high-impact actions. (evidence: strategic_performance_metrics, recommendation_freshness_metrics, gameplay_outcome_metrics)
5. After a defeat, reuse a compact tested opening and distinguish the restarted battle clock from episode time; the only confirmed restart took about 7.9 s and the subsequent run repeated the same resource/digging stall. (evidence: start_restart_metrics, score_progression, strategic_memory)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Cavebots only was supplied, so no cross-game defect can be established. Within this run, formal outcome assessment is missing (0 classified outcomes) and strategic OCR classification is missing (0 classified regions); these are measurement/feedback gaps, not proof that runtime reward attribution, learning, or OCR use was absent. [gameplay_outcome_metrics] [failure_messages_and_repeated_actions]

### Game-specific problems

- Cavebots stalled on reachability and resource acquisition: OCR includes “Unreachable block,” resources remained at Energy 37, Iron 0, Stone 3, and no defensive build or win was demonstrated. [gga-1:cavebots:220] [gga-1:cavebots:5988] [objective_indicator_metrics]
- The run ended at evaluator raw 191 / normalized 0.3183, also its observed peak; benchmark best is not supplied. A score reset from 97 to 8 followed a confirmed restart, but the restart did not prevent recurrence of the resource/digging stall. [score_semantics] [score_progression] [start_restart_metrics]
- Execution inputs mostly completed, but the large script churn (162 proposed, 147 registered) and repeated fixed-position actions were not paired with reliable effect checks. One scroll request was pending and shorter than requested; delivery confirmation is not proof of gameplay effect. [script_changes] [script_execution]

### Transferable gameplay knowledge

- Use OCR failure text as a decision signal: after unreachable/can’t-dig feedback, change target or camera/context rather than repeat the same coordinate; confirm progress through resource/state changes. [gga-1:cavebots:220] [gga-1:cavebots:5892]
- Separate input delivery from effect verification. Reuse only actions whose in-game result is observed; treat stale or uncertain spatial recommendations as requiring a fresh view before execution. [script_execution] [recommendation_freshness_metrics]

### Script consolidation decisions

- Replace near-duplicate directional dig scripts and one-off coordinate variants with a small parameterized dig routine: select a tooltip-confirmed reachable adjacent block, execute once, then verify; invalidate target after failure or relevant view change. [script_changes] [gga-1:cavebots:220]
- Keep discrete strategic actions (resource access, generator, defense, restart) as explicit guarded routines with precondition and postcondition checks; do not merge them into blind long sequences. [script_changes] [objective_indicator_metrics]

### Prioritized recommendations

- 1. Highest score leverage: build a reachability-aware dig/resource loop that exits or relocates on failure and confirms actual Iron/Stone gain. [gga-1:cavebots:220] [objective_indicator_metrics]
- 2. Once prerequisites are verified, prioritize an early defensible Core and generator/turret plan; verify each build before continuing, rather than assuming a click or recommendation succeeded. [gameplay_context] [gga-1:cavebots:5988]
- 3. Reduce stale spatial execution and strategic delay: refresh context before spatial actions, shorten plans, and retry failed/unanswered requests. Median source-to-execution delay was 9.70 s; 34/37 requests were delayed. [recommendation_freshness_metrics] [strategic_request_counts]
- 4. Add outcome and OCR classification so future runs can distinguish action success, failure, and resource reward instead of leaving 4,135 OCR messages awaiting assessment. This improves diagnosis; score benefit is indirect. [failure_messages_and_repeated_actions] [gameplay_outcome_metrics]

## Deterministic evidence and metrics

## cavebots — v3331-20261223_072805-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 191.0; highest observed evaluator sample: 191.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 29 change(s) across Energy: 28 increased and 1 decreased; maximum values changed in 0 reading(s); 27 change(s) overlap verified script executions. Progress attribution: 2 passive, 18 action-associated, and 9 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4135; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4135.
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

- Average findings length: 99.0 words across 34 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 7.86s | 7.86s | 1 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 478 | 0 | 449 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/210 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 209/219 (95.4%) | 210/219 (95.9%) | 0/219 (0.0%) | 205/219 (93.6%) | 0/219 (0.0%) | 56/219 (25.6%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 210 | 0 | 0 | 0 | 0 | 0 | 0/210 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 43 | 8.79s / 10.52s | 0.84s / 7.23s | 9.70s / 16.54s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 9 | 28 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0300 | 0.0356 | 0.0374 | 37 |
| cavebots | Strategic prompt construction (P02) | 0.0049 | 0.0106 | 0.0143 | 37 |
| cavebots | Scheduled to inference submission (P03) | 0.0365 | 0.0428 | 0.3883 | 37 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0005 | 0.0031 | 0.0064 | 478 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 35 |
| cavebots | Gameplay callback duration (P06) | 0.2776 | 0.9170 | 1.0391 | 478 |
| cavebots | Event loop scheduling delay (P07) | 0.1159 | 0.5375 | 0.6326 | 37 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 478 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0019 | 0.0058 | 478 |
| cavebots | Strategic request interval (P09) | 10.1580 | 10.5747 | 10.6715 | 36 |
| cavebots | Strategic inference duration (P10) | 7.7781 | 9.4832 | 9.5159 | 36 |
| cavebots | Total strategic request duration (P11) | 7.8121 | 9.5176 | 9.5587 | 36 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 145.2198 | 186.6971 | 219.7691 | 944 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 105.9581 | 191.1637 | 201.0847 | 478 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 156.6881 | 186.6503 | 219.7691 | 466 |
| cavebots | Delayed strategic requests | N/A | N/A | 34 | 34 |
| cavebots | Delayed `1a4a5c7f8bd942f792043d80c03701f9`: 10.672s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0091, P03=0.0384, P04=0.0003, P05=0.0000, P06=0.6469, P07=0.6326, P08=3.0000, P08_processing_duration=0.0009, P09=10.6715, P10=7.4619, P11=7.5003, P12=208.1098, P12_agent_process=120.1788, P12_ppocr_worker_process=208.1098 | 1 |
| cavebots | Delayed `61eaaee556ec47ad83582045d5768c62`: 10.575s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0064, P03=0.0365, P04=0.0003, P05=0.0001, P06=0.5722, P07=0.5375, P08=2.0000, P08_processing_duration=0.0012, P09=10.5747, P10=9.3916, P11=9.4281, P12=164.6833, P12_agent_process=102.3810, P12_ppocr_worker_process=164.6833 | 1 |
| cavebots | Delayed `5f896787ffbb41c2a312b38d42b393b0`: 10.537s vs 10.000s | N/A | N/A | P01=0.0356, P02=0.0057, P03=0.0420, P04=0.0015, P05=0.0000, P06=0.5614, P07=0.4946, P08=1.0000, P08_processing_duration=0.0004, P09=10.5370, P10=7.4367, P11=7.4787, P12=180.0138, P12_agent_process=103.0805, P12_ppocr_worker_process=180.0138 | 1 |
| cavebots | Delayed `df1da3c4f3c24b5299030278867e06a4`: 10.466s vs 10.000s | N/A | N/A | P01=0.0346, P02=0.0074, P03=0.0424, P04=0.0003, P05=0.0000, P06=0.5997, P07=0.4229, P08=4.0000, P08_processing_duration=0.0004, P09=10.4658, P10=7.1780, P11=7.2204, P12=186.5384, P12_agent_process=167.4811, P12_ppocr_worker_process=186.5384 | 1 |
| cavebots | Delayed `cef1e08c28e94f9fa685c84ba8d58b41`: 10.394s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0046, P03=0.0343, P04=0.0013, P05=0.0000, P06=0.6226, P07=0.3593, P08=1.0000, P08_processing_duration=0.0009, P09=10.3943, P10=9.4832, P11=9.5176, P12=165.9288, P12_agent_process=174.1934, P12_ppocr_worker_process=165.9288 | 1 |
| cavebots | Delayed `926f2d33bbaa49869b1ccd61c56e0cfa`: 10.390s vs 10.000s | N/A | N/A | P01=0.0299, P02=0.0054, P03=0.3883, P04=0.0003, P06=0.3270, P07=0.0010, P08=2.0000, P08_processing_duration=0.0006, P09=10.3896, P10=7.8543, P11=8.2426, P12=170.0733, P12_agent_process=100.5975, P12_ppocr_worker_process=170.0733 | 1 |
| cavebots | Delayed `b25622f9fd564683b742f662d254eb51`: 10.305s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0053, P03=0.0386, P04=0.0003, P05=0.0001, P06=0.5543, P07=0.2658, P08=3.0000, P08_processing_duration=0.0011, P09=10.3051, P10=7.6134, P11=7.6520, P12=166.8878, P12_agent_process=101.8889, P12_ppocr_worker_process=166.8878 | 1 |
| cavebots | Delayed `5ede5052f4094ef8a2122c17e8dd729b`: 10.296s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0045, P03=0.0310, P04=0.0024, P05=0.0000, P06=0.5454, P07=0.2643, P08=2.0000, P08_processing_duration=0.0015, P09=10.2961, P10=7.6081, P11=7.6391, P12=177.1009, P12_agent_process=102.2622, P12_ppocr_worker_process=177.1009 | 1 |
| cavebots | Delayed `919d54c00e50434eafec85aa3ecc0bca`: 10.294s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0052, P03=0.0394, P04=0.0017, P05=0.0000, P06=0.5508, P07=0.2542, P08=2.0000, P08_processing_duration=0.0009, P09=10.2941, P10=7.3726, P11=7.4120, P12=168.1169, P12_agent_process=103.0627, P12_ppocr_worker_process=168.1169 | 1 |
| cavebots | Delayed `a348367e4b2f4b7a8f153f6cd39e5dae`: 10.287s vs 10.000s | N/A | N/A | P01=0.0374, P02=0.0042, P03=0.0423, P04=0.0004, P05=0.0000, P06=0.5205, P07=0.2435, P08=2.0000, P08_processing_duration=0.0009, P09=10.2867, P10=8.1678, P11=8.2102, P12=193.2940, P12_agent_process=103.2166, P12_ppocr_worker_process=193.2940 | 1 |
| cavebots | Delayed `1d5d6f86b5544a3fabf3766f6c0c2e08`: 10.259s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0077, P03=0.0391, P04=0.0003, P05=0.0000, P06=0.6252, P07=0.2191, P08=1.0000, P08_processing_duration=0.0005, P09=10.2588, P10=7.7727, P11=7.8118, P12=178.7191, P12_agent_process=119.5903, P12_ppocr_worker_process=178.7191 | 1 |
| cavebots | Delayed `1ac6cb4f447d458a83176fc087540931`: 10.256s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0087, P03=0.0367, P04=0.0014, P05=0.0000, P06=0.6450, P07=0.2190, P08=1.0000, P08_processing_duration=0.0053, P09=10.2562, P10=7.8187, P11=7.8554, P12=161.3370, P12_agent_process=115.3985, P12_ppocr_worker_process=161.3370 | 1 |
| cavebots | Delayed `4712cab2c9a54a07b6a0904a9fcbb61c`: 10.251s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0059, P03=0.0330, P04=0.0003, P05=0.0000, P06=0.5497, P07=0.2172, P08=2.0000, P08_processing_duration=0.0029, P09=10.2507, P10=8.2106, P11=8.2436, P12=145.4091, P12_agent_process=102.6777, P12_ppocr_worker_process=145.4091 | 1 |
| cavebots | Delayed `a34d922dab304264b20ff8f0de9fb679`: 10.250s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0076, P03=0.0395, P04=0.0003, P05=0.0000, P06=0.2787, P07=0.2099, P08=2.0000, P08_processing_duration=0.0008, P09=10.2498, P10=7.0038, P11=7.0433, P12=177.7638, P12_agent_process=191.1637, P12_ppocr_worker_process=177.7638 | 1 |
| cavebots | Delayed `9d4acd5bae384f37a1ea2cf8bec00c68`: 10.247s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0143, P03=0.0428, P04=0.0004, P05=0.0000, P06=0.5877, P07=0.2040, P08=3.0000, P08_processing_duration=0.0002, P09=10.2472, P10=9.5159, P11=9.5587, P12=180.5147, P12_agent_process=174.8231, P12_ppocr_worker_process=180.5147 | 1 |
| cavebots | Delayed `b77e95ad71ba44a1949d2e851c04039e`: 10.240s vs 10.000s | N/A | N/A | P01=0.0299, P02=0.0062, P03=0.0369, P04=0.0005, P05=0.0000, P06=0.5939, P07=0.2028, P08=3.0000, P08_processing_duration=0.0007, P09=10.2402, P10=7.7707, P11=7.8076, P12=138.9473, P12_agent_process=155.0443, P12_ppocr_worker_process=138.9473 | 1 |
| cavebots | Delayed `14c3f98be5ad462eab1729ad81dc8e58`: 10.199s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0042, P03=0.0324, P04=0.0021, P05=0.0000, P06=0.4988, P07=0.1659, P08=3.0000, P08_processing_duration=0.0006, P09=10.1989, P10=8.3000, P11=8.3324, P12=176.0466, P12_agent_process=103.2988, P12_ppocr_worker_process=176.0466 | 1 |
| cavebots | Delayed `414c24ef783442c1b732eff666df9d6a`: 10.164s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0097, P03=0.0419, P04=0.0025, P05=0.0000, P06=0.5571, P07=0.1211, P08=3.0000, P08_processing_duration=0.0012, P09=10.1637, P10=6.8832, P11=6.9251, P12=163.1556, P12_agent_process=102.6829, P12_ppocr_worker_process=163.1556 | 1 |
| cavebots | Delayed `8530b0b8e6a8476892a2eb6315822385`: 10.152s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0049, P03=0.0359, P04=0.0002, P05=0.0000, P06=0.5473, P07=0.1159, P08=4.0000, P08_processing_duration=0.0007, P09=10.1523, P10=8.0042, P11=8.0401, P12=168.4378, P12_agent_process=123.0787, P12_ppocr_worker_process=168.4378 | 1 |
| cavebots | Delayed `5c6a541c99544ec8b8340c8601b5e3c4`: 10.151s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0058, P03=0.0332, P04=0.0003, P05=0.0000, P06=0.6038, P07=0.1166, P08=4.0000, P08_processing_duration=0.0004, P09=10.1506, P10=7.8630, P11=7.8962, P12=147.9749, P12_agent_process=164.6951, P12_ppocr_worker_process=147.9749 | 1 |
| cavebots | Delayed `16331f938317454fb9d87a111e0887cc`: 10.137s vs 10.000s | N/A | N/A | P01=0.0319, P02=0.0049, P03=0.0371, P04=0.0016, P05=0.0000, P06=0.5284, P07=0.0989, P08=1.0000, P08_processing_duration=0.0003, P09=10.1367, P10=9.2277, P11=9.2648, P12=178.3447, P12_agent_process=103.2969, P12_ppocr_worker_process=178.3447 | 1 |
| cavebots | Delayed `54bed4e3d4c94ffea2d9b5df37d7cd3a`: 10.123s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0106, P03=0.0423, P04=0.0003, P05=0.0000, P06=0.6067, P07=0.0801, P08=1.0000, P08_processing_duration=0.0003, P09=10.1232, P10=7.6244, P11=7.6667, P12=194.0260, P12_agent_process=119.1834, P12_ppocr_worker_process=194.0260 | 1 |
| cavebots | Delayed `d10cb9cd55b742d18543e1d8c458d5fc`: 10.039s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0046, P03=0.0373, P04=0.0002, P05=0.0000, P06=0.5426, P07=0.0013, P08=3.0000, P08_processing_duration=0.0007, P09=10.0391, P10=7.6245, P11=7.6617, P12=170.0479, P12_agent_process=103.8584, P12_ppocr_worker_process=170.0479 | 1 |
| cavebots | Delayed `5cb62f7673a446b9bc98dad9dca739be`: 10.038s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0047, P03=0.0365, P04=0.0013, P05=0.0000, P06=0.5277, P07=0.0010, P08=1.0000, P08_processing_duration=0.0009, P09=10.0381, P10=7.8634, P11=7.8999, P12=184.9721, P12_agent_process=182.9814, P12_ppocr_worker_process=184.9721 | 1 |
| cavebots | Delayed `0fa33e43daf54b858e2d7e627e961c2f`: 10.037s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0074, P03=0.0351, P04=0.0020, P05=0.0000, P06=0.5164, P07=0.0015, P08=1.0000, P08_processing_duration=0.0004, P09=10.0371, P10=7.6245, P11=7.6596, P12=150.8492, P12_agent_process=183.3139, P12_ppocr_worker_process=150.8492 | 1 |
| cavebots | Delayed `3c52cd834e2b47d980ef8fdc14ae845f`: 10.037s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0038, P03=0.0357, P04=0.0002, P05=0.0000, P06=0.1743, P07=0.0007, P08=1.0000, P08_processing_duration=0.0008, P09=10.0371, P10=9.4146, P11=9.4503, P12=184.1842, P12_agent_process=138.6616, P12_ppocr_worker_process=184.1842 | 1 |
| cavebots | Delayed `455839d8fc53402795094b7e543232f0`: 10.037s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0042, P03=0.0359, P04=0.0014, P05=0.0000, P06=0.4189, P07=0.0004, P08=2.0000, P08_processing_duration=0.0003, P09=10.0370, P10=9.4212, P11=9.4572, P12=140.9742, P12_agent_process=119.8924, P12_ppocr_worker_process=140.9742 | 1 |
| cavebots | Delayed `514107b564d04c07af034a72653a2efa`: 10.037s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0049, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.6348, P07=0.0011, P08=3.0000, P08_processing_duration=0.0004, P09=10.0369, P10=7.9301, P11=7.9653, P12=175.0511, P12_agent_process=118.4078, P12_ppocr_worker_process=175.0511 | 1 |
| cavebots | Delayed `609edeb521404025913e071cd0460cb1`: 10.036s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0031, P03=0.0342, P04=0.0002, P05=0.0000, P06=0.6031, P07=0.0010, P08=2.0000, P08_processing_duration=0.0004, P09=10.0358, P10=7.6356, P11=7.6698, P12=167.4814, P12_agent_process=171.8291, P12_ppocr_worker_process=167.4814 | 1 |
| cavebots | Delayed `b923d98fb5cb400a8a3b98927a9e4697`: 10.035s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0060, P03=0.0343, P04=0.0003, P06=0.1399, P07=0.0006, P08=4.0000, P08_processing_duration=0.0004, P09=10.0355, P12=192.2551, P12_agent_process=164.4490, P12_ppocr_worker_process=192.2551 | 1 |
| cavebots | Delayed `281102cc2f2a48a89137b4aea27ebb55`: 10.035s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0043, P03=0.0341, P04=0.0002, P05=0.0000, P06=0.5225, P07=0.0007, P08=2.0000, P08_processing_duration=0.0012, P09=10.0354, P10=7.4167, P11=7.4508, P12=160.1724, P12_agent_process=103.9184, P12_ppocr_worker_process=160.1724 | 1 |
| cavebots | Delayed `5ab56e6e08444b8a91568638c8530e46`: 10.032s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0043, P03=0.0304, P04=0.0013, P05=0.0000, P06=0.5274, P07=0.0007, P08=3.0000, P08_processing_duration=0.0004, P09=10.0316, P10=7.6611, P11=7.6916, P12=168.7590, P12_agent_process=103.8848, P12_ppocr_worker_process=168.7590 | 1 |
| cavebots | Delayed `ff97b2f4bfa94eb5b9445caf1da72409`: 10.030s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0026, P03=0.0288, P04=0.0003, P05=0.0000, P06=0.6006, P07=0.0009, P08=1.0000, P08_processing_duration=0.0011, P09=10.0302, P10=7.8457, P11=7.8745, P12=172.7702, P12_agent_process=117.4494, P12_ppocr_worker_process=172.7702 | 1 |
| cavebots | Delayed `1e34b178ff0145919660f8b935e42093`: 10.030s vs 10.000s | N/A | N/A | P01=0.0250, P02=0.0037, P03=0.0289, P04=0.0002, P05=0.0001, P06=0.5359, P07=0.0004, P08=3.0000, P08_processing_duration=0.0008, P09=10.0298, P10=7.7835, P11=7.8124, P12=159.6069, P12_agent_process=103.2085, P12_ppocr_worker_process=159.6069 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4135 | 0 | 4135 | 0 |
