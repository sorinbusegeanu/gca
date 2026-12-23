# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score was 45 s (normalized 0.3233); observed peak was 194 s, not the final score. A defeat/reset is followed by a second run reaching 45 s, then the trace ends on a Credits screen. The main gameplay failure was prolonged excavation/movement without establishing an economy or defenses: Iron and Stone remained at 0 in sampled states, and no generator/turret/factory construction is evidenced. Repeated clicks at unchanged coordinates and many unverified/pending actions consumed time. Pixel changes alone do not establish action success.
Evidence: score_progression, score_semantics, gga-1:cavebots:3900, gga-1:cavebots:5104, gga-1:cavebots:5988, gga-1:cavebots:1168, gga-1:cavebots:3232, gameplay_outcome_metrics, script_execution

#### Recovery

One restart was confirmed, averaging 7.89 s; a second restart opportunity was marked started but unconfirmed. Restart recovered from the first defeat, but the restarted battle only reached 45 s by the end, far below the 194 s peak. Restart effectiveness was therefore partial; the cause of the lower second-run survival is uncertain.
Evidence: start_restart_metrics, score_progression, gga-1:cavebots:3900, gga-1:cavebots:5104

#### Execution

Script validation and execution-failure counts were zero, and 223 steps were marked completed, but completion does not establish gameplay effect. Some physical inputs were pending/unconfirmed; several strategic dig actions were repeated at fixed coordinates, including dig_right_of_core, while resource readings stayed at zero. Movement and scrolling also recurred without a verified strategic payoff. Deterministic trace metrics do not classify individual actions effective/ineffective: zero of 185 eligible executions were formally assessed. Some tooltips did identify valid dig targets, but there is not enough outcome evidence to assign reliable action-level causality.
Evidence: script_execution, gameplay_outcome_metrics, gga-1:cavebots:320, gga-1:cavebots:692, gga-1:cavebots:1944, gga-1:cavebots:3232, gga-1:cavebots:3728, gga-1:cavebots:5988

#### Strategic LLM

The strategic agent made 36 requests (35 responses; no request failures), but response latency averaged 6.85 s and source-to-execution delay averaged 9.38 s. Advice repeatedly emphasized digging east/moving the Core and gathering resources, yet did not reliably pivot to a verified economy/defense build despite repeated zero-resource readings. Some plans were poorly grounded or stale: spatial recommendation status was uncertain for 21 correlations and stale for 5; several source screenshots were unavailable. One recommendation correctly recognized a diggable iron target, but subsequent execution did not show a resource increase. Overall strategic contribution appears limited; execution causality remains uncertain.
Evidence: strategic_llm, recommendation_freshness_metrics, 7ed925c4d7cd47dda6f224848ff5d2ad, 627c277e2ec14892868786c7d2f51406, gga-1:cavebots:3232, gga-1:cavebots:3728

#### OCR

OCR captured useful controls and state hints: “LMB to dig here,” “Unreachable block,” “Forest area,” and Energy values. The “Defeat!” message is visible at observation 3900, and the end screen reports a 45-second game duration and “Tiles excavated”/“Bots created” fields at observation 5104. No failure-message detector counts were recorded. Although 4,144 OCR regions were recognized, zero were strategically classified; this does not show that the runtime controller ignored OCR.
Evidence: gameplay_failure_metrics, gga-1:cavebots:3728, gga-1:cavebots:3900, gga-1:cavebots:5104, gga-1:cavebots:1168

#### Memory

Strategic memory retained several useful observations—controls, a diggable iron target, zero Iron/Stone, and the need for generators and defenses—but it also repeated uncertain assumptions (e.g. interpreting green ground as a route to resources) and did not consistently incorporate repeated lack of resource gain or unavailable/stale frames. No formal gameplay outcome assessments were recorded; that does not establish that runtime reward attribution or CPU learning was absent.
Evidence: strategic_memory, 7ed925c4d7cd47dda6f224848ff5d2ad, 627c277e2ec14892868786c7d2f51406, recommendation_freshness_metrics, gameplay_outcome_metrics

#### Prioritized recommendations

1. Replace open-loop repeated digging with a short verify-and-branch loop: hover for tooltip, dig one confirmed reachable block, inspect the next state/resource counters, and stop repeating if no progress is verified. Re-localize after camera movement. (evidence: gga-1:cavebots:3728, gga-1:cavebots:320, gga-1:cavebots:3232, input_activity, gameplay_outcome_metrics)
2. Prioritize an early build sequence—secure required resources, then build an energy generator and defensive turret/bot factory—rather than spending most of the battle tunneling. Confirm each build through UI/state evidence before continuing; exact costs and feasibility are uncertain from this trace. (evidence: game_context, gga-1:cavebots:5104, gga-1:cavebots:3232, strategic_memory, score_progression)
3. Reduce strategic latency and stale-plan reuse: make recommendations concise/actionable, refresh spatial evidence before execution, and explicitly check whether the prior action changed resources or position before issuing another batch. (evidence: strategic_llm, recommendation_freshness_metrics, strategic_memory)
4. After defeat, verify the post-defeat screen, click OK, start a fresh battle promptly, and ensure the restart is confirmed; the recorded second restart opportunity was unconfirmed. (evidence: start_restart_metrics, gga-1:cavebots:3900, gga-1:cavebots:5104)
5. Classify OCR messages and execution outcomes after the run so tooltip warnings, defeat screens, and genuine action effects can drive reliable learning; do not treat unclassified OCR or absent A03 assessments as proof the runtime ignored those signals. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Postmortem instrumentation has substantial blind spots: no score_value samples despite evaluator scoring records, 59/231 before-after screenshots, and zero formal outcome assessments for 185 eligible executions. Improve action-to-state attribution and screenshot sampling before using trace classifications to guide learning. [score_semantics; measurement_coverage; gameplay_outcome_metrics]
- OCR was captured extensively but no regions received strategic classification; prioritize useful-message triage while avoiding the unsupported conclusion that runtime control ignored OCR. [gameplay_failure_metrics]
- Strategic requests are slow relative to the 10-second cadence (6.85 s mean response; 9.38 s median source-to-execution) and frequently rely on uncertain or stale spatial evidence. Add freshness checks and drop/refresh expired plans. [strategic_request_counts; strategic_latency_and_scheduling; recommendation_freshness_metrics]

### Game-specific problems

- Cavebots’ final evaluator score is 45 s (normalized 0.3233), distinct from the observed 194 s peak; no separate benchmark best was supplied. Score reset after the peak and the later run stalled at 45 s, indicating recovery did not restore the earlier performance. [score_semantics; score_progression; start_restart_metrics]
- Gameplay over-invested in excavation and movement without verified resource accumulation or construction. Sampled Iron/Stone remained zero, and there is no evidence of a functioning generator, turret, or factory; however, absent action-level outcome data prevents attributing the score decline to specific clicks. [gga-1:cavebots:3232; gga-1:cavebots:5104; gameplay_outcome_metrics]

### Transferable gameplay knowledge

- Use short closed-loop actions: verify a target, act once, inspect counters/position, then branch; re-localize after camera movement. Cavebots tooltips exposed reachable/unreachable targets and resource state. [gga-1:cavebots:3728; gga-1:cavebots:1168; gga-1:cavebots:3232]
- In resource/build games, convert repeated resource checks into a hard pivot: if verified gathering does not increase resources, change target/route rather than repeating excavation; build economy and defenses only after prerequisites are confirmed. [gga-1:cavebots:3232; strategic_memory; gga-1:cavebots:5104]
- Treat screen changes and script completion as observations, not proof of strategic success; require counters, state, or outcome evidence to confirm effects. [script_execution; gameplay_outcome_metrics]

### Script consolidation decisions

- Replace the many near-duplicate coordinate-specific dig/move scripts with a small parameterized set (target type, current viewport-relative location, duration) guarded by fresh localization and a post-action progress check. 122/126 proposals registered, yet many variants had zero selections and repeated fixed-coordinate excavation lacked verified payoff. [script_changes; recommendation_freshness_metrics; script_execution]
- Retain separately named, explicit lifecycle actions for start/restart and a distinct camera-relocalization action; do not merge these with gameplay clicks because they require different confirmation conditions. [start_restart_metrics; script_execution]

### Prioritized recommendations

- 1. Implement verified dig-and-branch with a no-progress cutoff and fresh localization. This directly addresses repeated excavation without confirmed resource gain. [gga-1:cavebots:3232; gga-1:cavebots:3728; gameplay_outcome_metrics]
- 2. Test an early resource-to-economy/defense build plan, confirming each prerequisite and build from UI/state evidence before proceeding. This targets the apparent strategic gap, while exact costs remain unestablished. [strategic_memory; gga-1:cavebots:5104; gga-1:cavebots:3232]
- 3. Reduce stale advice: shorten strategic turn latency, refresh spatial context before execution, and cancel recommendations whose source frame is stale or unavailable. [strategic_request_counts; recommendation_freshness_metrics]
- 4. Make restart handling transactional: verify defeat screen, restart action, and new-battle state; the second restart opportunity was started but unconfirmed. [start_restart_metrics; gga-1:cavebots:3900; gga-1:cavebots:5104]
- 5. Improve post-run evidence quality with score sampling and outcome/OCR classification so future tuning can distinguish execution from effect; zero recorded A03 assessments or classified OCR regions does not establish absence of runtime attribution or OCR use. [measurement_coverage; gameplay_outcome_metrics; gameplay_failure_metrics]

## Deterministic evidence and metrics

## cavebots — v3332-20261223_075923-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 45.0; highest observed evaluator sample: 194.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 24 change(s) across Energy: 23 increased and 1 decreased; maximum values changed in 0 reading(s); 23 change(s) overlap verified script executions. Progress attribution: 1 passive, 11 action-associated, and 12 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4144; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4144.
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

- Average findings length: 99.1 words across 29 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 7.89s | 7.89s | 1 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 472 | 0 | 633 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/185 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 222/231 (96.1%) | 185/231 (80.1%) | 0/231 (0.0%) | 175/231 (75.8%) | 130/231 (56.3%) | 59/231 (25.5%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 185 | 0 | 0 | 0 | 0 | 0 | 0/185 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 28 | 8.87s / 9.87s | 0.81s / 6.38s | 9.38s / 16.31s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 5 | 21 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0291 | 0.0350 | 0.0352 | 36 |
| cavebots | Strategic prompt construction (P02) | 0.0048 | 0.0123 | 0.0136 | 36 |
| cavebots | Scheduled to inference submission (P03) | 0.0355 | 0.0440 | 0.5167 | 36 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0005 | 0.0028 | 0.0073 | 472 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0001 | 35 |
| cavebots | Gameplay callback duration (P06) | 0.4012 | 0.8690 | 1.0059 | 472 |
| cavebots | Event loop scheduling delay (P07) | 0.1211 | 0.4685 | 0.4965 | 36 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 472 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0017 | 0.0080 | 472 |
| cavebots | Strategic request interval (P09) | 10.1620 | 10.5189 | 10.5325 | 35 |
| cavebots | Strategic inference duration (P10) | 7.8737 | 9.4079 | 10.0361 | 36 |
| cavebots | Total strategic request duration (P11) | 7.9129 | 9.4473 | 10.0780 | 36 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 146.5256 | 191.3098 | 221.9629 | 922 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.9245 | 181.6434 | 221.9629 | 472 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 157.9877 | 192.8894 | 218.3939 | 450 |
| cavebots | Delayed strategic requests | N/A | N/A | 32 | 32 |
| cavebots | Delayed `64e5ceffb51245188824a0b2a55d980d`: 10.532s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0060, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.5147, P07=0.4965, P08=1.0000, P08_processing_duration=0.0009, P09=10.5325, P10=7.8394, P11=7.8748, P12=172.4808, P12_agent_process=115.5678, P12_ppocr_worker_process=172.4808 | 1 |
| cavebots | Delayed `11ce19204e7a4d1680f2759e4b35097a`: 10.519s vs 10.000s | N/A | N/A | P01=0.0285, P02=0.0082, P03=0.5167, P04=0.0002, P05=0.0000, P06=0.4871, P07=0.0016, P08=2.0000, P08_processing_duration=0.0009, P09=10.5189, P10=7.9631, P11=8.4798, P12=145.2171, P12_agent_process=102.9370, P12_ppocr_worker_process=145.2171 | 1 |
| cavebots | Delayed `312850f5b5be4c3cb76015857d965361`: 10.504s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0034, P03=0.0347, P04=0.0002, P05=0.0000, P06=0.5795, P07=0.4685, P08=3.0000, P08_processing_duration=0.0007, P09=10.5038, P10=7.9378, P11=7.9725, P12=164.2165, P12_agent_process=102.5272, P12_ppocr_worker_process=164.2165 | 1 |
| cavebots | Delayed `40cec3c237584fd18755a09b17b5a2ef`: 10.500s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0065, P03=0.0333, P04=0.0020, P05=0.0000, P06=0.5774, P07=0.4662, P08=3.0000, P08_processing_duration=0.0016, P09=10.5000, P10=8.4578, P11=8.4910, P12=162.6758, P12_agent_process=122.1840, P12_ppocr_worker_process=162.6758 | 1 |
| cavebots | Delayed `d98660eba6ca480ba7106db739674d0d`: 10.440s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0047, P03=0.0361, P04=0.0014, P05=0.0000, P06=0.6506, P07=0.4019, P08=1.0000, P08_processing_duration=0.0002, P09=10.4399, P10=7.2767, P11=7.3128, P12=208.8751, P12_agent_process=119.1010, P12_ppocr_worker_process=208.8751 | 1 |
| cavebots | Delayed `7a1a60fbed1c48508e0dd4124649dfe8`: 10.439s vs 10.000s | N/A | N/A | P01=0.0269, P02=0.0082, P03=0.0355, P04=0.0020, P05=0.0000, P06=0.5123, P07=0.4031, P08=2.0000, P08_processing_duration=0.0009, P09=10.4390, P10=7.0716, P11=7.1071, P12=163.3904, P12_agent_process=102.9112, P12_ppocr_worker_process=163.3904 | 1 |
| cavebots | Delayed `aab4c25270b44e95a9cbc8b450aa96e5`: 10.428s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0088, P03=0.0409, P04=0.0004, P05=0.0000, P06=0.5352, P07=0.3870, P08=2.0000, P08_processing_duration=0.0007, P09=10.4285, P10=8.6784, P11=8.7193, P12=170.5474, P12_agent_process=114.1920, P12_ppocr_worker_process=170.5474 | 1 |
| cavebots | Delayed `8fbe6da939c54ed1b9a0b4dd72591c7f`: 10.424s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0059, P03=0.0389, P04=0.0003, P05=0.0001, P06=0.4118, P07=0.3849, P08=3.0000, P08_processing_duration=0.0012, P09=10.4243, P10=8.1293, P11=8.1682, P12=199.1245, P12_agent_process=199.1584, P12_ppocr_worker_process=199.1245 | 1 |
| cavebots | Delayed `0bc539e41ef5414fa0ff67c7c07c6b38`: 10.359s vs 10.000s | N/A | N/A | P01=0.0221, P02=0.0003, P03=0.0227, P04=0.0000, P05=0.0000, P06=0.3874, P07=0.3337, P08=2.0000, P08_processing_duration=0.0003, P09=10.3594, P10=4.7304, P11=4.7532, P12=199.1842, P12_agent_process=99.8058, P12_ppocr_worker_process=199.1842 | 1 |
| cavebots | Delayed `97a99ef8265d4cd98fc8227292ac60aa`: 10.328s vs 10.000s | N/A | N/A | P01=0.0326, P02=0.0064, P03=0.0395, P04=0.0018, P05=0.0000, P06=0.5386, P07=0.2886, P08=2.0000, P08_processing_duration=0.0009, P09=10.3284, P10=7.7621, P11=7.8016, P12=158.0427, P12_agent_process=167.6455, P12_ppocr_worker_process=158.0427 | 1 |
| cavebots | Delayed `a70b580c7ebd4e2eb723da4f1bb3c124`: 10.321s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0074, P03=0.0419, P04=0.0015, P05=0.0000, P06=0.5336, P07=0.2790, P08=2.0000, P08_processing_duration=0.0008, P09=10.3213, P10=10.0361, P11=10.0780, P12=153.8658, P12_agent_process=116.2845, P12_ppocr_worker_process=153.8658 | 1 |
| cavebots | Delayed `7c97ef977231441688139dd6428807ef`: 10.311s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0054, P03=0.0368, P04=0.0004, P05=0.0000, P06=0.5821, P07=0.2736, P08=1.0000, P08_processing_duration=0.0010, P09=10.3109, P10=7.9242, P11=7.9610, P12=167.5724, P12_agent_process=115.8096, P12_ppocr_worker_process=167.5724 | 1 |
| cavebots | Delayed `82fe103333b04b3a9997935eaa8bb36a`: 10.260s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0049, P03=0.0343, P04=0.0002, P05=0.0000, P06=0.5445, P07=0.2255, P08=3.0000, P08_processing_duration=0.0006, P09=10.2603, P10=7.8831, P11=7.9175, P12=161.9170, P12_agent_process=156.4264, P12_ppocr_worker_process=161.9170 | 1 |
| cavebots | Delayed `d320847a6ea544c5a049584ca861c16d`: 10.183s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0002, P03=0.0268, P04=0.0000, P05=0.0000, P06=0.3406, P07=0.1546, P08=2.0000, P08_processing_duration=0.0003, P09=10.1831, P10=0.6683, P11=0.6951, P12=161.1345, P12_agent_process=100.1023, P12_ppocr_worker_process=161.1345 | 1 |
| cavebots | Delayed `bcb210322b5d42c4824d214948106e43`: 10.178s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0002, P03=0.0277, P04=0.0000, P05=0.0000, P06=0.3587, P07=0.1498, P08=2.0000, P08_processing_duration=0.0003, P09=10.1777, P10=0.6074, P11=0.6351, P12=165.8925, P12_agent_process=99.9679, P12_ppocr_worker_process=165.8925 | 1 |
| cavebots | Delayed `d1aabc031e034c8ab93b701ed210efd1`: 10.174s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0085, P03=0.0401, P04=0.0004, P05=0.0000, P06=0.5585, P07=0.1328, P08=2.0000, P08_processing_duration=0.0009, P09=10.1736, P10=7.9473, P11=7.9874, P12=187.5317, P12_agent_process=148.4967, P12_ppocr_worker_process=187.5317 | 1 |
| cavebots | Delayed `36886befc8ff4e77a353941242c5944a`: 10.167s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0136, P03=0.0399, P04=0.0014, P06=0.5531, P07=0.1263, P08=2.0000, P08_processing_duration=0.0004, P09=10.1666, P10=8.9070, P11=8.9469, P12=162.0373, P12_agent_process=120.6943, P12_ppocr_worker_process=162.0373 | 1 |
| cavebots | Delayed `df7d8fbd6d444eea9ad4e5f53c0243d8`: 10.162s vs 10.000s | N/A | N/A | P01=0.0350, P02=0.0040, P03=0.0395, P04=0.0005, P05=0.0000, P06=0.5181, P07=0.1218, P08=2.0000, P08_processing_duration=0.0012, P09=10.1620, P10=9.4079, P11=9.4473, P12=164.0878, P12_agent_process=102.7541, P12_ppocr_worker_process=164.0878 | 1 |
| cavebots | Delayed `627c277e2ec14892868786c7d2f51406`: 10.161s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0075, P03=0.0401, P04=0.0004, P05=0.0000, P06=0.5098, P07=0.1205, P08=2.0000, P08_processing_duration=0.0007, P09=10.1612, P10=6.1819, P11=6.2220, P12=160.5648, P12_agent_process=103.2309, P12_ppocr_worker_process=160.5648 | 1 |
| cavebots | Delayed `3d456c0e73034f86bbbac7ce62b41fcd`: 10.133s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0061, P03=0.0339, P04=0.0003, P05=0.0000, P06=0.5108, P07=0.0990, P08=3.0000, P08_processing_duration=0.0011, P09=10.1334, P10=7.9498, P11=7.9837, P12=195.1844, P12_agent_process=118.6504, P12_ppocr_worker_process=195.1844 | 1 |
| cavebots | Delayed `6b6613d6a25f43748556a135906ad230`: 10.117s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0105, P03=0.0440, P04=0.0004, P05=0.0000, P06=0.5287, P07=0.0727, P08=2.0000, P08_processing_duration=0.0008, P09=10.1171, P10=7.8642, P11=7.9082, P12=144.5419, P12_agent_process=109.7874, P12_ppocr_worker_process=144.5419 | 1 |
| cavebots | Delayed `5e4bf27d10dc4b32b017142a7f32401a`: 10.078s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0048, P03=0.0370, P04=0.0002, P05=0.0000, P06=0.6342, P07=0.0402, P08=3.0000, P08_processing_duration=0.0009, P09=10.0780, P10=7.7424, P11=7.7794, P12=149.5850, P12_agent_process=117.4033, P12_ppocr_worker_process=149.5850 | 1 |
| cavebots | Delayed `a384d1f7d4d04f0cb7a183e8e0ef8f5b`: 10.069s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0041, P03=0.0344, P04=0.0002, P05=0.0000, P06=0.1230, P07=0.0338, P08=1.0000, P08_processing_duration=0.0004, P09=10.0687, P10=7.7344, P11=7.7687, P12=170.9604, P12_agent_process=100.8779, P12_ppocr_worker_process=170.9604 | 1 |
| cavebots | Delayed `33f105ebbe17470987542fefd00fca60`: 10.069s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0047, P03=0.0325, P04=0.0013, P05=0.0000, P06=0.4930, P07=0.0356, P08=2.0000, P08_processing_duration=0.0029, P09=10.0686, P10=8.4496, P11=8.4820, P12=218.3939, P12_agent_process=175.6115, P12_ppocr_worker_process=218.3939 | 1 |
| cavebots | Delayed `cd0262f0c2ae475085a92a92ed09fb1a`: 10.042s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0123, P03=0.0384, P04=0.0003, P05=0.0000, P06=0.1743, P07=0.0010, P08=2.0000, P08_processing_duration=0.0008, P09=10.0418, P10=8.3875, P11=8.4260, P12=167.2323, P12_agent_process=142.9482, P12_ppocr_worker_process=167.2323 | 1 |
| cavebots | Delayed `990f6d5b8f6f4b809de650c197ad7f56`: 10.038s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0037, P03=0.0360, P04=0.0018, P05=0.0000, P06=0.5587, P07=0.0013, P08=3.0000, P08_processing_duration=0.0015, P09=10.0380, P10=8.3529, P11=8.3889, P12=150.5218, P12_agent_process=102.8824, P12_ppocr_worker_process=150.5218 | 1 |
| cavebots | Delayed `60b75859eb3a4f1eb45f08df070bba32`: 10.038s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0060, P03=0.0366, P04=0.0006, P05=0.0000, P06=0.5029, P07=0.0005, P08=2.0000, P08_processing_duration=0.0008, P09=10.0380, P10=7.6494, P11=7.6860, P12=161.3036, P12_agent_process=103.9603, P12_ppocr_worker_process=161.3036 | 1 |
| cavebots | Delayed `571a46d79b2f49a3aa489e7a6a94305e`: 10.036s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0051, P03=0.0347, P04=0.0043, P05=0.0000, P06=0.5203, P07=0.0011, P08=3.0000, P08_processing_duration=0.0002, P09=10.0364, P10=8.6028, P11=8.6375, P12=170.1693, P12_agent_process=104.0085, P12_ppocr_worker_process=170.1693 | 1 |
| cavebots | Delayed `7ed925c4d7cd47dda6f224848ff5d2ad`: 10.033s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0028, P03=0.0308, P04=0.0002, P05=0.0000, P06=0.5113, P07=0.0013, P08=2.0000, P08_processing_duration=0.0009, P09=10.0327, P10=6.4267, P11=6.4575, P12=152.9640, P12_agent_process=117.7706, P12_ppocr_worker_process=152.9640 | 1 |
| cavebots | Delayed `c4bbf861ac1e4ff582abb56696dfd307`: 10.031s vs 10.000s | N/A | N/A | P01=0.0255, P02=0.0030, P03=0.0287, P04=0.0003, P05=0.0000, P06=0.1112, P07=0.0017, P08=3.0000, P08_processing_duration=0.0009, P09=10.0311, P10=8.2703, P11=8.2990, P12=151.2779, P12_agent_process=99.9313, P12_ppocr_worker_process=151.2779 | 1 |
| cavebots | Delayed `7035a66f1ab846bf9ef10254f32c5157`: 10.031s vs 10.000s | N/A | N/A | P01=0.0248, P02=0.0041, P03=0.0292, P04=0.0004, P05=0.0000, P06=0.6299, P07=0.0009, P08=2.0000, P08_processing_duration=0.0009, P09=10.0308, P10=7.6092, P11=7.6384, P12=197.3214, P12_agent_process=116.6696, P12_ppocr_worker_process=197.3214 | 1 |
| cavebots | Delayed `69973e2570f64fa7ab2d99a7a92523c7`: 10.023s vs 10.000s | N/A | N/A | P01=0.0221, P02=0.0003, P03=0.0226, P04=0.0000, P05=0.0000, P06=0.3380, P07=0.0004, P08=2.0000, P08_processing_duration=0.0003, P09=10.0232, P10=0.5048, P11=0.5274, P12=189.0709, P12_agent_process=99.8287, P12_ppocr_worker_process=189.0709 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4144 | 0 | 4144 | 0 |
