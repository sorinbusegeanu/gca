# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score: 296/600 (normalized 0.4933); observed peak was also 296, and no separate benchmark best was supplied. The run spent 300 s in one active episode but made little strategic progress: energy rose passively from 20 to 45, stone remained 2, iron 0, and screenshots show no sustained build-out. Repeatedly digging at guessed coordinates despite “Unreachable block” / “Error: can't dig here” consumed the run; no confirmed restart was recorded. Core movement orders and digging sometimes produced visible changes, but pixel changes alone do not establish success. No formal A03 outcome assessments were recorded, so action effectiveness and reward attribution remain unclassified. [Image 1] shows the initial tunnel; [Image 6–8] show later blocked attempts.
Evidence: stop-final, gga-1:cavebots:5988, gga-1:cavebots:4, gga-1:cavebots:5740, gga-1:cavebots:5996, gga-1:cavebots:5288, gga-1:cavebots:5304

#### Recovery

No start or restart opportunities were recorded (start_count=0, restart_count=0); therefore effectiveness cannot be evaluated. The trace confirms execution of many inputs, but does not provide a confirmed PLAY/restart action. One scroll execution was partial/unconfirmed; otherwise script execution validation and failure counts were clean. After repeated blocked-dig messages, recovery did not establish a clearly reachable target or return to a verified working state. [Image 1] shows a small initial tunnel; later frames show blocked targets rather than recovery progress.
Evidence: start_restart_metrics, scroll_right, gga-1:cavebots:96, gga-1:cavebots:764, gga-1:cavebots:4692, gga-1:cavebots:5996

#### Execution

Confirmed patterns: repeated left-click dig attempts at changing and sometimes repeated coordinates; repeated right-click move orders; camera scrolling; a few build-key attempts. No rejected scripts or execution failures were counted, but successful physical input is not proof of useful gameplay outcome. Explicit failures include OCR “Unreachable block” and “Error: can't dig here”; repeated matching attempts without adapting their target geometry were ineffective. The intended turret input (W) was physically executed, but there is no verified evidence a turret was built. The initial repeated clicks at fixed coordinates and long sequences of movement/scrolling lacked outcome checks. [Image 1] shows the small tunnel; [Image 6–8] show blocked targets.
Evidence: step_status_counts, validation_failure_count, execution_failure_count, gga-1:cavebots:96, gga-1:cavebots:764, gga-1:cavebots:4692, f1d2eac7b68f4534aeec9e6a99352172, f0399c8dd99d45fa9f66aff449886803

#### Strategic LLM

37 requests produced 36 responses, with one unanswered; mean latency was 7.68 s. Recommendations recognized the objective (gather resources, build generators/turrets/factories, defend east) but repeatedly relied on uncertain or stale spatial assumptions. They often proposed more digging after unreachable/can't-dig feedback, misidentified Core location, and deferred defenses despite the visible threat. At least one turret recommendation was generated late, and its build result is unverified. Source-to-execution latency (median 9.61 s) plus stale/uncertain spatial status in 37 of 41 correlated executions reduced confidence in coordinate recommendations. A zero formal outcome-assessment count does not show that runtime score reward attribution or CPU learning was absent.
Evidence: strategic_llm, 27c01810b2db448386ad5fd0577f15ea, recommendation_freshness_metrics, d0671a5783384a97983910d4acf90472, gameplay_outcome_metrics

#### OCR

OCR captured 4,042 regions, including useful gameplay instructions and failure feedback: “RMB to move here,” “Order: move here,” “Unreachable block,” and “Error: can't dig here.” Yet 0 regions were strategically classified; all 4,042 remain awaiting assessment. This is missing postmortem classification, not evidence that the runtime controller ignored OCR. OCR also repeatedly identified Energy, Stone, and Iron; the resource record supports energy accumulation while stone remained 2 and iron 0.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:764, gga-1:cavebots:4692, gga-1:cavebots:5988

#### Memory

Strategic memory retained useful observations across requests—Core/tunnel position estimates, resource levels, tooltips, failure feedback, and the dig-adjacency constraint. However, later findings often repeated contradicted guesses (Core position, whether blocks were reachable, and which terrain held resources) instead of promoting verified state and suppressing failed targets. Recommendation memory was available, but there is no evidence of durable learned improvement; 0 formal outcome assessments were recorded.
Evidence: 16e5c2d123cf49b6993be0f0e658a10d5, 97324561740c4eb1bddfb3d633cc4184, 558af62df0354171848df8ca30957e75, strategic_memory, gameplay_outcome_metrics

#### Prioritized recommendations

1. Make failure-driven spatial recovery the first priority: parse “Unreachable block” and “can't dig here,” locate the Core/open tunnel from the current frame, and test one adjacent tile at a time. Stop repeating a target after failure; verify the resulting state before issuing the next dig. (evidence: gga-1:cavebots:96, gga-1:cavebots:764, gga-1:cavebots:4692, gga-1:cavebots:5996)
2. Replace speculative mining loops with a verified build path: track resource deltas, identify a reachable resource tile, and only issue generator/turret/factory actions when prerequisites and placement are confirmed. Do not infer a build from W/Q input or pixel changes alone. (evidence: gga-1:cavebots:5988, f1d2eac7b68f4534aeec9e6a99352172, objective_indicator_metrics, gameplay_outcome_metrics)
3. Reduce strategic latency and stale spatial plans: use the latest observation for coordinates, shorten multi-step plans, and interrupt/replan after meaningful state or OCR changes. Current median source-to-execution is 9.61 s, with stale/uncertain spatial information on most correlated actions. (evidence: recommendation_freshness_metrics, strategic_performance_metrics, 27c01810b2db448386ad5fd0577f15ea)
4. Improve evaluation instrumentation: assess eligible executions with verified pre/post state and classify OCR regions. This will distinguish genuinely effective actions from incidental screen changes and make future score optimization evidence-led. (evidence: gameplay_outcome_metrics, gameplay_failure_metrics, objective_indicator_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Assessment coverage is inadequate: 0/237 executions have score-change records, 0 formal A03 outcomes, and 4,042 OCR regions await strategic classification. This blocks reliable action-effectiveness learning, but does not prove runtime reward attribution or OCR use was absent. [gameplay_outcome_metrics, gameplay_failure_metrics, strategic_memory]
- Strategic feedback is too slow for spatial control: median source-to-execution delay is 9.61 s, and spatial status was stale or uncertain for 37/41 correlated executions. Treat this as a harness/controller freshness defect, not proof that latency alone caused the low score. [recommendation_freshness_metrics, strategic_performance_metrics]
- One of 37 strategic requests was unanswered. The 36 responses averaged 7.68 s; use deadlines and cancellation so old plans cannot queue behind newer observations. [strategic_llm, strategic_request_counts]

### Game-specific problems

- Cavebots finished at evaluator score 296/600 (0.4933 normalized); the observed peak was also 296. No separate benchmark-best measurement was supplied. [stop-final]
- Play remained resource- and construction-poor: latest recorded Energy was 45 and Stone 0; the assessment reports Iron 0 and no sustained build-out. [gga-1:cavebots:5988, gameplay_outcome_metrics]
- Repeated speculative digging persisted despite “Unreachable block” / “can't dig here”; no start or restart opportunity was recorded, and the run did not establish a verified recovery or build path. [gga-1:cavebots:96, gga-1:cavebots:764, gga-1:cavebots:4692, start_restart_metrics]

### Transferable gameplay knowledge

- Use explicit failure feedback to invalidate a target and nearby assumptions; re-localize from the current frame, test one adjacent tile, and verify before continuing. [gga-1:cavebots:96, gga-1:cavebots:764, gga-1:cavebots:4692]
- Separate confirmed input execution from gameplay success: clicks, movement, and build-key inputs were mostly executed, but execution confirmation does not establish successful mining, placement, or score reward. [step_status_counts, f1d2eac7b68f4534aeec9e6a99352172, gameplay_outcome_metrics]
- Make progress measurable through resource deltas and verified objective state; only then expand into resource gathering and construction. [gga-1:cavebots:5988, objective_indicator_metrics]

### Script consolidation decisions

- Replace the many coordinate-named dig variants with a small parameterized, observation-grounded dig routine: current-frame localization, adjacency validation, one action, then outcome check. Avoid retaining guessed coordinates as reusable scripts. [script_changes, recommendation_freshness_metrics]
- Keep camera-scroll and core-movement actions distinct from mining, but require fresh observations before reusing their coordinates; scrolling was sometimes delayed and one execution was partial/unconfirmed. [scroll_right, recommendation_freshness_metrics]
- Do not promote the turret/build scripts as proven macros: the intended input was executed, but placement and benefit were unverified. Require prerequisite and post-action checks first. [f1d2eac7b68f4534aeec9e6a99352172, gameplay_outcome_metrics]

### Prioritized recommendations

- P1 — Stop repeating failed digs. Parse failure OCR as a target invalidation, relocalize from the latest frame, probe adjacent reachable tiles one at a time, and verify each result. [gga-1:cavebots:96, gga-1:cavebots:764, gga-1:cavebots:4692]
- P2 — Convert mining into a verified resource-to-build loop: identify reachable resource, confirm resource delta, check prerequisites, place one structure, and verify placement before proceeding. This directly targets the observed lack of resource and construction progress. [gga-1:cavebots:5988, objective_indicator_metrics, gameplay_outcome_metrics]
- P3 — Reduce stale-plan execution: cancel superseded requests, shorten spatial plans, and bind coordinates to the newest observation. [recommendation_freshness_metrics, strategic_performance_metrics]
- P4 — Repair outcome instrumentation: classify OCR and assess executions against verified pre/post state and score/resource changes, enabling evidence-based policy updates without conflating missing classifications with missing runtime learning. [gameplay_outcome_metrics, gameplay_failure_metrics, strategic_memory]

## Deterministic evidence and metrics

## cavebots — v3332-20261223_074139-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 296.0; highest observed evaluator sample: 296.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 27 change(s) across Energy: 24 increased and 3 decreased; maximum values changed in 0 reading(s); 25 change(s) overlap verified script executions. Progress attribution: 2 passive, 14 action-associated, and 11 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4042; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4042.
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

- Average findings length: 98.5 words across 36 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | N/A | N/A | 0 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 489 | 0 | 913 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/233 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 226/237 (95.4%) | 233/237 (98.3%) | 0/237 (0.0%) | 224/237 (94.5%) | 215/237 (90.7%) | 69/237 (29.1%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 233 | 0 | 0 | 0 | 0 | 0 | 0/233 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 41 | 8.71s / 9.57s | 0.81s / 6.91s | 9.61s / 15.47s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 8 | 29 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0293 | 0.0347 | 0.0353 | 37 |
| cavebots | Strategic prompt construction (P02) | 0.0072 | 0.0152 | 0.0153 | 37 |
| cavebots | Scheduled to inference submission (P03) | 0.0378 | 0.5279 | 0.5441 | 37 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0005 | 0.0028 | 0.0064 | 489 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 36 |
| cavebots | Gameplay callback duration (P06) | 0.2417 | 0.8582 | 0.9552 | 489 |
| cavebots | Event loop scheduling delay (P07) | 0.0022 | 0.5185 | 0.5315 | 37 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 489 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0019 | 0.0071 | 489 |
| cavebots | Strategic request interval (P09) | 10.0428 | 10.5578 | 10.5726 | 36 |
| cavebots | Strategic inference duration (P10) | 7.7806 | 9.0465 | 9.2012 | 36 |
| cavebots | Total strategic request duration (P11) | 7.8674 | 9.0794 | 9.2428 | 36 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 145.5135 | 192.2532 | 228.6795 | 956 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.9433 | 196.6611 | 201.5345 | 489 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 157.7333 | 187.8694 | 228.6795 | 467 |
| cavebots | Delayed strategic requests | N/A | N/A | 36 | 36 |
| cavebots | Delayed `27c01810b2db448386ad5fd0577f15ea`: 10.573s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0081, P03=0.0402, P04=0.0003, P05=0.0000, P06=0.5463, P07=0.5315, P08=3.0000, P08_processing_duration=0.0008, P09=10.5726, P10=7.7828, P11=7.8229, P12=163.6124, P12_agent_process=118.7729, P12_ppocr_worker_process=163.6124 | 1 |
| cavebots | Delayed `928fe3eff2a94706ba51dc62de2e3449`: 10.558s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0068, P03=0.0386, P04=0.0003, P05=0.0000, P06=0.5728, P07=0.5185, P08=2.0000, P08_processing_duration=0.0005, P09=10.5578, P10=8.2512, P11=8.2898, P12=136.3981, P12_agent_process=117.7246, P12_ppocr_worker_process=136.3981 | 1 |
| cavebots | Delayed `abce5ee7f65c4fdcbb2c1db8fc351dc2`: 10.546s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0093, P03=0.0416, P04=0.0003, P05=0.0000, P06=0.5111, P07=0.5042, P08=3.0000, P08_processing_duration=0.0005, P09=10.5464, P10=9.2012, P11=9.2428, P12=183.3815, P12_agent_process=103.5368, P12_ppocr_worker_process=183.3815 | 1 |
| cavebots | Delayed `ff128bf72fa447f08fa23d9e0121ef9c`: 10.545s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0090, P03=0.5441, P04=0.0003, P05=0.0000, P06=0.5244, P07=0.0008, P08=3.0000, P08_processing_duration=0.0010, P09=10.5454, P10=7.6043, P11=8.1485, P12=179.0694, P12_agent_process=108.3438, P12_ppocr_worker_process=179.0694 | 1 |
| cavebots | Delayed `558af62df0354171848df8ca30957e75`: 10.531s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0106, P03=0.5279, P04=0.0004, P05=0.0000, P06=0.1361, P07=0.0026, P08=2.0000, P08_processing_duration=0.0008, P09=10.5310, P10=7.6481, P11=8.1759, P12=178.5393, P12_agent_process=101.3084, P12_ppocr_worker_process=178.5393 | 1 |
| cavebots | Delayed `8d2117aa04ff4e53b5e8735cd6f3ee56`: 10.522s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0049, P03=0.0333, P04=0.0016, P05=0.0000, P06=0.5100, P07=0.4878, P08=1.0000, P08_processing_duration=0.0005, P09=10.5216, P10=8.0938, P11=8.1271, P12=141.1947, P12_agent_process=104.2279, P12_ppocr_worker_process=141.1947 | 1 |
| cavebots | Delayed `bf19fe0fe43748ba8958df114bcb6332`: 10.342s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0085, P03=0.0386, P04=0.0005, P05=0.0000, P06=0.5699, P07=0.3031, P08=2.0000, P08_processing_duration=0.0010, P09=10.3421, P10=7.6424, P11=7.6809, P12=155.1925, P12_agent_process=102.3667, P12_ppocr_worker_process=155.1925 | 1 |
| cavebots | Delayed `0e1e284191854b0086bb11374d3f38c8`: 10.326s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0064, P03=0.0384, P04=0.0003, P05=0.0000, P06=0.5436, P07=0.2868, P08=3.0000, P08_processing_duration=0.0007, P09=10.3258, P10=7.8855, P11=7.9239, P12=164.3945, P12_agent_process=121.3096, P12_ppocr_worker_process=164.3945 | 1 |
| cavebots | Delayed `ac32aad92551490192eb84fef5a7d5f2`: 10.298s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0153, P03=0.0422, P04=0.0005, P05=0.0000, P06=0.5653, P07=0.2556, P08=4.0000, P08_processing_duration=0.0004, P09=10.2982, P10=7.6927, P11=7.7349, P12=187.5517, P12_agent_process=122.6675, P12_ppocr_worker_process=187.5517 | 1 |
| cavebots | Delayed `3d067e97a385417c888cd962bba4fb03`: 10.227s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0152, P03=0.0434, P04=0.0003, P05=0.0000, P06=0.5417, P07=0.1832, P08=3.0000, P08_processing_duration=0.0003, P09=10.2271, P10=8.1235, P11=8.1670, P12=160.2934, P12_agent_process=103.1404, P12_ppocr_worker_process=160.2934 | 1 |
| cavebots | Delayed `07bc054a4dc4438081c0d95da47a6ead`: 10.217s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0101, P03=0.0411, P04=0.0004, P05=0.0000, P06=0.5277, P07=0.1721, P08=1.0000, P08_processing_duration=0.0007, P09=10.2165, P10=7.2343, P11=7.2755, P12=197.1104, P12_agent_process=103.4832, P12_ppocr_worker_process=197.1104 | 1 |
| cavebots | Delayed `552bd6c90e1d416b8a39bfc36bdd266e`: 10.203s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0046, P03=0.0365, P04=0.0017, P05=0.0000, P06=0.5074, P07=0.1661, P08=1.0000, P08_processing_duration=0.0004, P09=10.2030, P10=6.8889, P11=6.9254, P12=176.4726, P12_agent_process=103.1285, P12_ppocr_worker_process=176.4726 | 1 |
| cavebots | Delayed `2cb3def8500942f3a2a9314dbc41d37c`: 10.134s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0082, P03=0.0386, P04=0.0006, P05=0.0000, P06=0.5511, P07=0.0945, P08=2.0000, P08_processing_duration=0.0002, P09=10.1337, P10=7.7028, P11=7.7414, P12=179.6757, P12_agent_process=102.4300, P12_ppocr_worker_process=179.6757 | 1 |
| cavebots | Delayed `1ff0c798ca4d41f6a82afda83bab43ac`: 10.115s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0093, P03=0.0444, P04=0.0019, P05=0.0000, P06=0.1213, P07=0.0705, P08=2.0000, P08_processing_duration=0.0003, P09=10.1154, P10=8.6642, P11=8.7086, P12=167.6337, P12_agent_process=98.7556, P12_ppocr_worker_process=167.6337 | 1 |
| cavebots | Delayed `754edafff36644c8977edb7d9633d21b`: 10.107s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0091, P03=0.0410, P04=0.0010, P05=0.0000, P06=0.4645, P07=0.0652, P08=3.0000, P08_processing_duration=0.0012, P09=10.1068, P10=6.7996, P11=6.8406, P12=185.0615, P12_agent_process=103.9009, P12_ppocr_worker_process=185.0615 | 1 |
| cavebots | Delayed `f5e3095b7d8c4c19a9edf0df14f7d785`: 10.085s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0059, P03=0.0349, P04=0.0004, P05=0.0000, P06=0.5396, P07=0.0494, P08=4.0000, P08_processing_duration=0.0004, P09=10.0850, P10=7.8294, P11=7.8642, P12=228.6795, P12_agent_process=176.4834, P12_ppocr_worker_process=228.6795 | 1 |
| cavebots | Delayed `c650e76dbbe54e208d3d07d0763ca71a`: 10.063s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0049, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.5275, P07=0.0278, P08=3.0000, P08_processing_duration=0.0005, P09=10.0633, P10=7.2301, P11=7.2650, P12=195.5083, P12_agent_process=121.0470, P12_ppocr_worker_process=195.5083 | 1 |
| cavebots | Delayed `f2f05066b3e0444a932a9c8ed323c090`: 10.043s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0107, P03=0.0403, P04=0.0006, P05=0.0000, P06=0.1181, P07=0.0022, P08=1.0000, P08_processing_duration=0.0010, P09=10.0430, P10=8.0529, P11=8.0932, P12=186.7673, P12_agent_process=102.7921, P12_ppocr_worker_process=186.7673 | 1 |
| cavebots | Delayed `57e9979e34184c269be917523de49441`: 10.043s vs 10.000s | N/A | N/A | P01=0.0265, P02=0.0144, P03=0.0413, P04=0.0005, P05=0.0000, P06=0.5186, P07=0.0005, P08=2.0000, P08_processing_duration=0.0008, P09=10.0426, P10=8.9250, P11=8.9663, P12=176.0894, P12_agent_process=102.9278, P12_ppocr_worker_process=176.0894 | 1 |
| cavebots | Delayed `32adcde42d914fe181904fcd4be2db7c`: 10.040s vs 10.000s | N/A | N/A | P01=0.0256, P02=0.0116, P03=0.0378, P04=0.0008, P06=0.5537, P07=0.0009, P08=3.0000, P08_processing_duration=0.0006, P09=10.0402, P12=179.7688, P12_agent_process=115.7031, P12_ppocr_worker_process=179.7688 | 1 |
| cavebots | Delayed `601616e2de1d420ab2b619d852cd7b5a`: 10.040s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0083, P03=0.0382, P04=0.0003, P05=0.0000, P06=0.5597, P07=0.0009, P08=3.0000, P08_processing_duration=0.0007, P09=10.0399, P10=7.8440, P11=7.8823, P12=148.9393, P12_agent_process=114.3318, P12_ppocr_worker_process=148.9393 | 1 |
| cavebots | Delayed `71f29eeec2004721a29e830d4cde42b0`: 10.040s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0031, P03=0.0384, P04=0.0002, P05=0.0000, P06=0.5392, P07=0.0008, P08=3.0000, P08_processing_duration=0.0007, P09=10.0397, P10=7.3801, P11=7.4185, P12=162.2520, P12_agent_process=119.3097, P12_ppocr_worker_process=162.2520 | 1 |
| cavebots | Delayed `879e309870ed40f18b2580afac4c7a6f`: 10.039s vs 10.000s | N/A | N/A | P01=0.0277, P02=0.0084, P03=0.0366, P04=0.0005, P05=0.0000, P06=0.5344, P07=0.0020, P08=1.0000, P08_processing_duration=0.0007, P09=10.0392, P10=8.4207, P11=8.4572, P12=168.1625, P12_agent_process=103.0004, P12_ppocr_worker_process=168.1625 | 1 |
| cavebots | Delayed `d0671a5783384a97983910d4acf90472`: 10.039s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0054, P03=0.0375, P04=0.0003, P05=0.0000, P06=0.1336, P07=0.0008, P08=1.0000, P08_processing_duration=0.0008, P09=10.0390, P10=8.5009, P11=8.5384, P12=168.3629, P12_agent_process=102.6519, P12_ppocr_worker_process=168.3629 | 1 |
| cavebots | Delayed `2050a402072345658e532ddfd4e41007`: 10.039s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0079, P03=0.0374, P04=0.0004, P05=0.0000, P06=0.1650, P07=0.0009, P08=1.0000, P08_processing_duration=0.0004, P09=10.0388, P10=6.0727, P11=6.1101, P12=174.0265, P12_agent_process=102.5921, P12_ppocr_worker_process=174.0265 | 1 |
| cavebots | Delayed `dee5435dddea4cfa87ae8b924d84158a`: 10.038s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0054, P03=0.0367, P04=0.0006, P05=0.0000, P06=0.1180, P07=0.0009, P08=1.0000, P08_processing_duration=0.0012, P09=10.0384, P10=7.4085, P11=7.4452, P12=161.9544, P12_agent_process=104.0406, P12_ppocr_worker_process=161.9544 | 1 |
| cavebots | Delayed `52218d57d44348a7a7ecbbeb7225b59a`: 10.038s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0074, P03=0.0370, P04=0.0004, P05=0.0000, P06=0.5385, P07=0.0004, P08=2.0000, P08_processing_duration=0.0009, P09=10.0379, P10=7.4506, P11=7.4877, P12=158.5290, P12_agent_process=166.0047, P12_ppocr_worker_process=158.5290 | 1 |
| cavebots | Delayed `070c71c510ae42b88e9d4f1962653d1f`: 10.038s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0059, P03=0.0368, P04=0.0003, P05=0.0000, P06=0.5155, P07=0.0003, P08=3.0000, P08_processing_duration=0.0012, P09=10.0375, P10=7.5735, P11=7.6103, P12=163.8771, P12_agent_process=103.8297, P12_ppocr_worker_process=163.8771 | 1 |
| cavebots | Delayed `5415032af2be462aa06a9755e7079fe3`: 10.037s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0070, P03=0.0362, P04=0.0014, P05=0.0000, P06=0.1191, P07=0.0006, P08=2.0000, P08_processing_duration=0.0008, P09=10.0373, P10=7.6701, P11=7.7063, P12=167.1284, P12_agent_process=101.0411, P12_ppocr_worker_process=167.1284 | 1 |
| cavebots | Delayed `7674e4b920c844088b0e1ba11c0e9a33`: 10.037s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0042, P03=0.0334, P04=0.0013, P05=0.0000, P06=0.4694, P07=0.0022, P08=1.0000, P08_processing_duration=0.0008, P09=10.0371, P10=8.1727, P11=8.2060, P12=179.5436, P12_agent_process=182.6509, P12_ppocr_worker_process=179.5436 | 1 |
| cavebots | Delayed `ca043d18fadc4765abd40a912d4e7a4c`: 10.037s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0048, P03=0.0354, P04=0.0003, P05=0.0000, P06=0.5391, P07=0.0003, P08=4.0000, P08_processing_duration=0.0006, P09=10.0366, P10=7.7090, P11=7.7445, P12=179.9909, P12_agent_process=120.7251, P12_ppocr_worker_process=179.9909 | 1 |
| cavebots | Delayed `a2cf72ee3bab4550947528b04a2d543d`: 10.036s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0072, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.1466, P07=0.0005, P08=3.0000, P08_processing_duration=0.0002, P09=10.0362, P10=7.8353, P11=7.8706, P12=177.6413, P12_agent_process=130.5830, P12_ppocr_worker_process=177.6413 | 1 |
| cavebots | Delayed `97324561740c4eb1bddfb3d633cc4184`: 10.036s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0052, P03=0.0344, P04=0.0012, P05=0.0000, P06=0.1390, P07=0.0009, P08=1.0000, P08_processing_duration=0.0009, P09=10.0361, P10=7.7784, P11=7.8128, P12=163.5248, P12_agent_process=144.4407, P12_ppocr_worker_process=163.5248 | 1 |
| cavebots | Delayed `a2d65dc8298045e685e31fecf0d2c8b2`: 10.036s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0041, P03=0.0347, P04=0.0002, P05=0.0000, P06=0.4894, P07=0.0007, P08=1.0000, P08_processing_duration=0.0007, P09=10.0360, P10=7.8885, P11=7.9232, P12=197.1801, P12_agent_process=120.1270, P12_ppocr_worker_process=197.1801 | 1 |
| cavebots | Delayed `a1e1825f08634decb6ed6231df2af951`: 10.036s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0045, P03=0.0329, P04=0.0003, P05=0.0000, P06=0.5285, P07=0.0023, P08=3.0000, P08_processing_duration=0.0009, P09=10.0359, P10=9.0465, P11=9.0794, P12=163.9083, P12_agent_process=103.7616, P12_ppocr_worker_process=163.9083 | 1 |
| cavebots | Delayed `1aab42f28ead46058a74546ebc278233`: 10.034s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0059, P03=0.0323, P04=0.0013, P05=0.0000, P06=0.1869, P07=0.0005, P08=3.0000, P08_processing_duration=0.0003, P09=10.0335, P10=7.8451, P11=7.8775, P12=172.9341, P12_agent_process=142.1837, P12_ppocr_worker_process=172.9341 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4042 | 0 | 4042 | 0 |
