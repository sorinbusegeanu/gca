# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Across three 300 s runs, play largely remained focused on digging and moving the Core; the supplied traces show no confirmed defensive build sequence or mutant-base win. Score outcomes were inconsistent: run 1 finished at 146 (normalized 0.2433), run 2 at 71 (0.1933), and run 3 at 59 (0.3867). Run 3's evaluator peak was 232, not its final score. These scores indicate limited and unstable survival progress; the traces do not establish why each battle ended.
Evidence: v3345-20261223_133943-gcastarter_r01_01_cavebots, v3345-20261223_133943-gcastarter_r02_01_cavebots, v3345-20261223_133943-gcastarter_r03_01_cavebots

#### Recovery

No initial starts were recorded; confirmed restarts took about 3.66–3.72 s (one in runs 1 and 3, two in run 2). Restart handling was reliable when triggered, but repeated resets cost time and run 2's final evaluator score was below its observed peak of 116. Restart events alone do not show the cause of defeat.
Evidence: v3345-20261223_133943-gcastarter_r01_01_cavebots, v3345-20261223_133943-gcastarter_r02_01_cavebots, v3345-20261223_133943-gcastarter_r03_01_cavebots

#### Execution

The executor was mechanically reliable: 228–243 verified steps completed per run, with no validation or execution failures. The main weakness is action selection/verification, not input delivery: long repeated clicks and key holds occurred, and sampled dig attempts produced no resource change (e.g. run 1 dig-block-1; run 2 dig-up-1). Conversely, resource increases are observed around digging: run 3 stone rose 4→5 after a dig action, and screenshots show expanded excavated areas and resources. These correlations do not prove individual action causality. Repeatedly targeting unreachable blocks, moving the Core to inaccessible positions, and late repeated digging were ineffective patterns; confirmed effective action class is not formally assessed.
Evidence: v3345-20261223_133943-gcastarter_r01_01_cavebots, v3345-20261223_133943-gcastarter_r02_01_cavebots, v3345-20261223_133943-gcastarter_r03_01_cavebots, gga-1:cavebots:1424, gga-1:cavebots:2940, gga-1:cavebots:4368, gga-1:cavebots:5992

#### Strategic LLM

Strategic requests completed without reported service errors, but recommendations were slow relative to the roughly 10 s observation cadence: median source-to-execution was about 8.7–9.3 s and p95 about 11.2–15.9 s. Many spatial recommendations were uncertain or stale. The plan repeatedly recognized the adjacency rule and resource/defense needs, yet continued producing speculative dig targets and often failed to transition into verified defenses. Build-generator and turret attempts are present in run 1, but physical confirmation is pending, so contribution is unknown. No formal outcome assessments were recorded; this does not establish that runtime score reward attribution or CPU learning was absent.
Evidence: v3345-20261223_133943-gcastarter_r01_01_cavebots, v3345-20261223_133943-gcastarter_r02_01_cavebots, v3345-20261223_133943-gcastarter_r03_01_cavebots, 4bb2f72b46ab2463e833fdc9d4a2b59c5, bbd8641f17c14d4dbc6c18cbd38cf872

#### OCR

OCR supplied useful actionable instructions/messages including “Unreachable block,” “Diggable block,” “Hard terrain (can build here),” “RMB to move here,” and “Mutant warrior (hostile).” These should have driven adjacency-aware targeting, careful Core movement, and earlier defense. Across runs, 0 failure messages were formally detected and 0 OCR regions strategically classified despite thousands recognized/awaiting assessment; this means no postmortem classifications were recorded, not that runtime ignored OCR.
Evidence: gga-1:cavebots:1424, gga-1:cavebots:4292, gga-1:cavebots:1488, gga-1:cavebots:4368, v3345-20261223_133943-gcastarter_r01_01_cavebots, v3345-20261223_133943-gcastarter_r02_01_cavebots, v3345-20261223_133943-gcastarter_r03_01_cavebots

#### Memory

Strategic memory retained useful rules: dig only adjacent to connected open tunnel, track Core position/resources, and prioritize generators then defenses. However, later findings contradicted themselves about Core position and whether it had moved, and repeatedly revisited unreachable-target attempts. Memory appears useful but insufficiently grounded in verified action results; retained memory did not reliably prevent repeated mistakes. Whether runtime memory affected CPU learning cannot be determined from these metrics.
Evidence: d1f50459c0ae439e8159467e2c76822f, 9a56563238a34ed1b2049c2ec517f90f, 21514df4c0f24a469dbe3d885ae2ec13, 5890e2b4017d4eed9915bf02362280af, 693ba537ed7f4e989b3a9cd1cafcbf4b

#### Prioritized recommendations

1. Use a verified adjacency loop: identify the Core and connected open tunnel in the current frame, click one adjacent diggable tile, then verify resource/tile change before continuing. Stop retrying a tile after an “Unreachable block” response; re-localize instead. (evidence: gga-1:cavebots:1424, gga-1:cavebots:2940, gga-1:cavebots:4368, v3345-20261223_133943-gcastarter_r01_01_cavebots)
2. Make the opening a build-and-defense plan, not open-ended excavation: obtain required resources, build/verify generators and turrets (and factory/harvester where useful), then protect the Core against the east-side approach. Avoid assuming a build succeeded without confirmation. (evidence: gga-1:cavebots:1424, gga-1:cavebots:5996, 4bb2f72b46ab2463e833fdc9d4a2b59c5, bbd8641f17c14d4dbc6c18cbd38cf872)
3. Reduce stale spatial actions: shorten recommendation-to-execution delay, refresh screenshots after camera scroll/Core movement, and discard queued coordinates when the view or Core position changes. (evidence: v3345-20261223_133943-gcastarter_r01_01_cavebots, v3345-20261223_133943-gcastarter_r02_01_cavebots, v3345-20261223_133943-gcastarter_r03_01_cavebots)
4. Add outcome bookkeeping for representative actions—physical confirmation plus before/after tile, resource, health, and score checks—so retained memory distinguishes verified success from speculation. Do not treat pixel change alone as proof of gameplay effect. (evidence: v3345-20261223_133943-gcastarter_r01_01_cavebots, v3345-20261223_133943-gcastarter_r02_01_cavebots, v3345-20261223_133943-gcastarter_r03_01_cavebots)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Score sampling is materially incomplete and inconsistent: two runs recorded zero score-value samples, while the third had only 142; one run also had only 27% score-change coverage. The evaluator still supplies final scores, but trace-level score attribution and action-outcome learning are weak.
- The 10-second strategic cadence slipped in every run (29, 28, and 29 delayed requests); median source-to-execution was about 8.7–9.3 seconds, with many spatial actions based on uncertain or stale information.
- Thousands of OCR regions were recognized but none formally strategically classified. This is a postmortem classification gap—not evidence that runtime ignored OCR. Likewise, zero A03 outcome assessments do not establish that runtime reward attribution or CPU learning was absent.
- Input delivery itself was reliable (228–243 verified steps; no execution failures), but a small number of requested 300 ms actions were only executed for 200 ms and left unconfirmed/pending. Treat these as confirmation/accounting gaps, not broad executor failure.

### Game-specific problems

- CaveBots remained excavation/Core-movement heavy without a confirmed defensive build sequence or win. Final evaluator scores were 146/0.2433, 71/0.1933, and 59/0.3867 normalized; run 2 peaked at 116 and run 3 at 232, both above their final scores. Benchmark best is not supplied.
- Repeatedly speculative or unreachable dig targets and stale coordinates wasted actions; OCR explicitly included “Unreachable block,” while many spatial recommendations were uncertain/stale. Core movement and dig attempts were not consistently followed by verified state checks.
- Resource and survival progress varied across runs, and repeated restarts occurred (one, two, one; about 3.7 s each). They were confirmed, but the evidence does not identify why a restart was needed or prove restart causality for score loss.
- Build actions such as generator/turret attempts lack reliable physical confirmation, so their contribution is unknown. The evidence supports improving verification and defense execution, not asserting that a particular build failed.

### Transferable gameplay knowledge

- For CaveBots, use the adjacency constraint as a hard action precondition: target only a currently visible tile connected to open tunnel, and stop retrying after an “Unreachable block” message.
- Treat Core position, camera position, and resource counts as state that must be refreshed after movement or scrolling; do not replay old coordinates against a changed view.
- Prioritize a resource-to-generator-to-defense progression over indefinite excavation, but require confirmation of each build before treating the plan as complete.
- Retain only verified action outcomes in memory. Pixel changes alone are insufficient; combine physical execution confirmation with tile/resource/health/score evidence.

### Script consolidation decisions

- Replace the many near-duplicate coordinate-named dig scripts with a small parameterized, observation-grounded dig primitive (direction/adjacent tile), guarded by current-frame adjacency and reachability checks.
- Keep distinct, reusable primitives for Core movement, camera scrolling, resource/build selection, and defense construction; use explicit preconditions and post-action confirmation rather than fixed coordinates.
- Retire or quarantine zero-selection and unverified coordinate variants; do not promote scripts based solely on registration or selection counts. Preserve only variants with repeatable verified outcomes.

### Prioritized recommendations

- 1. Highest score leverage: implement a verified adjacency loop—refresh current frame/Core/tunnel, dig one reachable adjacent tile, check resource/tile outcome, then continue or re-localize. Stop immediately on unreachable feedback.
- 2. Establish an early build-and-defense sequence: gather required resources, construct and verify generators, then defenses against the observed hostile approach; avoid assuming a keypress or click completed a build.
- 3. Reduce stale spatial actions by shortening response-to-execution delay, discarding queued coordinates after scroll/Core movement, and requesting fresh observations before spatial actions.
- 4. Repair evaluation/learning observability: improve score sampling and action-linked before/after checks for score, health, resources, and tiles; classify representative OCR strategically. Keep final evaluator score distinct from observed peak and do not invent a benchmark best.
- 5. Consolidate scripts around guarded primitives and measure each change with matched runs; prioritize score and survival improvement over increasing script count or raw input throughput.

## Deterministic evidence and metrics

## cavebots — v3345-20261223_133943-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 146.0; highest observed evaluator sample: 146.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 50 change(s) across Energy, Iron, Stone: 40 increased and 10 decreased; maximum values changed in 0 reading(s); 45 change(s) overlap verified script executions. Progress attribution: 8 passive, 28 action-associated, and 14 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4345; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4345.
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

- Average findings length: 79.9 words across 30 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3345-20261223_133943-gcastarter_r02_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 71.0; highest observed evaluator sample: 116.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 34 change(s) across Energy, Stone, stone: 30 increased and 4 decreased; maximum values changed in 0 reading(s); 34 change(s) overlap verified script executions. Progress attribution: 0 passive, 17 action-associated, and 17 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4691; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4691.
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

- Average findings length: 78.7 words across 29 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3345-20261223_133943-gcastarter_r03_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 59.0; highest observed evaluator sample: 232.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 39 change(s) across Energy, Iron, Stone, stone: 27 increased and 12 decreased; maximum values changed in 0 reading(s); 38 change(s) overlap verified script executions. Progress attribution: 1 passive, 19 action-associated, and 19 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4472; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4472.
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

- Average findings length: 73.2 words across 30 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 3.70s | 3.70s | 4 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 1513 | 142 | 2772 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/708 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 14 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 698/729 (95.7%) | 708/729 (97.1%) | 67/729 (9.2%) | 667/729 (91.5%) | 478/729 (65.6%) | 281/729 (38.5%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 708 | 0 | 0 | 0 | 0 | 0 | 0/708 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 269 | 6.46s / 7.89s | 2.55s / 8.51s | 9.01s / 15.12s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 20 | 177 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2226 | 0.2672 | 0.2965 | 94 |
| cavebots | Strategic prompt construction (P02) | 0.0039 | 0.0092 | 0.0118 | 94 |
| cavebots | Scheduled to inference submission (P03) | 0.2386 | 0.7961 | 0.8567 | 94 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0020 | 0.0054 | 1513 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0004 | 92 |
| cavebots | Gameplay callback duration (P06) | 0.2195 | 0.6674 | 0.9467 | 1513 |
| cavebots | Event loop scheduling delay (P07) | 0.0020 | 0.4297 | 0.5897 | 94 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 1513 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0017 | 0.0073 | 1513 |
| cavebots | Strategic request interval (P09) | 10.3533 | 10.9650 | 11.2699 | 91 |
| cavebots | Strategic inference duration (P10) | 5.3078 | 6.2992 | 7.4425 | 94 |
| cavebots | Total strategic request duration (P11) | 5.6225 | 6.8229 | 7.6283 | 94 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 150.8280 | 187.8172 | 277.7284 | 2960 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 105.8398 | 194.1815 | 277.7284 | 1513 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 162.3712 | 187.1125 | 249.4395 | 1447 |
| cavebots | Delayed strategic requests | N/A | N/A | 86 | 86 |
| cavebots | Delayed `1f56d008306947aabaf66ac7b2e283f0`: 11.255s vs 10.000s | N/A | N/A | P01=0.2303, P02=0.0054, P03=0.8267, P04=0.0004, P05=0.0001, P06=0.5788, P07=0.4276, P08=1.0000, P08_processing_duration=0.0011, P09=11.2550, P10=5.1495, P11=5.9762, P12=162.1237, P12_agent_process=102.5592, P12_ppocr_worker_process=162.1237 | 1 |
| cavebots | Delayed `a9c9d1a2757f4e66a96b9bb33f32845f`: 11.056s vs 10.000s | N/A | N/A | P01=0.2359, P02=0.0104, P03=0.8567, P04=0.0013, P05=0.0001, P06=0.5951, P07=0.1991, P08=3.0000, P08_processing_duration=0.0004, P09=11.0563, P10=5.4267, P11=6.2833, P12=143.8118, P12_agent_process=157.6632, P12_ppocr_worker_process=143.8118 | 1 |
| cavebots | Delayed `02a72fd4705548cb97df6e66ce79fb99`: 10.794s vs 10.000s | N/A | N/A | P01=0.2163, P02=0.0031, P03=0.7919, P04=0.0002, P05=0.0000, P06=0.1335, P07=0.0012, P08=1.0000, P08_processing_duration=0.0003, P09=10.7936, P10=4.1598, P11=4.9517, P12=167.6961, P12_agent_process=100.9951, P12_ppocr_worker_process=167.6961 | 1 |
| cavebots | Delayed `f3338fefb2484b42ac665d5d10831113`: 10.697s vs 10.000s | N/A | N/A | P01=0.2716, P02=0.0043, P03=0.6948, P04=0.0004, P05=0.0000, P06=0.1371, P07=0.0012, P08=1.0000, P08_processing_duration=0.0002, P09=10.6968, P10=5.9936, P11=6.6884, P12=147.1515, P12_agent_process=114.2324, P12_ppocr_worker_process=147.1515 | 1 |
| cavebots | Delayed `486f3909a99146edbd35073c5e176a63`: 10.691s vs 10.000s | N/A | N/A | P01=0.2366, P02=0.0028, P03=0.6897, P04=0.0012, P05=0.0001, P06=0.1177, P07=0.0005, P08=2.0000, P08_processing_duration=0.0003, P09=10.6906, P10=4.0110, P11=4.7006, P12=179.7648, P12_agent_process=137.4930, P12_ppocr_worker_process=179.7648 | 1 |
| cavebots | Delayed `83a66b21fba54c6eb0cc1354a05103d9`: 10.654s vs 10.000s | N/A | N/A | P01=0.2404, P02=0.0042, P03=0.6526, P04=0.0003, P05=0.0001, P06=0.1133, P07=0.0014, P08=1.0000, P08_processing_duration=0.0005, P09=10.6544, P10=5.6221, P11=6.2746, P12=186.9985, P12_agent_process=114.0479, P12_ppocr_worker_process=186.9985 | 1 |
| cavebots | Delayed `ec8c70c6aacc4f4fa63e0c99376e22e8`: 10.646s vs 10.000s | N/A | N/A | P01=0.2004, P02=0.0032, P03=0.6443, P04=0.0014, P05=0.0000, P06=0.1050, P07=0.0012, P08=1.0000, P08_processing_duration=0.0004, P09=10.6462, P10=4.0263, P11=4.6706, P12=176.2187, P12_agent_process=101.2970, P12_ppocr_worker_process=176.2187 | 1 |
| cavebots | Delayed `dc30027f4ebb4f4b9a8359164a2882d8`: 10.644s vs 10.000s | N/A | N/A | P01=0.2299, P02=0.0021, P03=0.3329, P04=0.0012, P05=0.0000, P06=0.5734, P07=0.3094, P08=3.0000, P08_processing_duration=0.0009, P09=10.6438, P10=3.9246, P11=4.2575, P12=155.5250, P12_agent_process=103.7250, P12_ppocr_worker_process=155.5250 | 1 |
| cavebots | Delayed `5eb454ed711f4caa95cf9c440934843e`: 10.619s vs 10.000s | N/A | N/A | P01=0.2235, P02=0.0038, P03=0.2305, P04=0.0008, P05=0.0000, P06=0.5757, P07=0.3866, P08=2.0000, P08_processing_duration=0.0003, P09=10.6191, P10=3.7566, P11=3.9871, P12=167.2625, P12_agent_process=102.0592, P12_ppocr_worker_process=167.2625 | 1 |
| cavebots | Delayed `fd0e2a8db6fc44dd9ef399410a377f28`: 10.609s vs 10.000s | N/A | N/A | P01=0.1938, P02=0.0061, P03=0.6079, P04=0.0013, P05=0.0001, P06=0.5448, P07=0.0007, P08=3.0000, P08_processing_duration=0.0002, P09=10.6091, P10=3.9039, P11=4.5118, P12=163.4102, P12_agent_process=168.6580, P12_ppocr_worker_process=163.4102 | 1 |
| cavebots | Delayed `a08fc3ee4a9e4306a640a69581924815`: 10.607s vs 10.000s | N/A | N/A | P01=0.2346, P02=0.0036, P03=0.6056, P04=0.0002, P05=0.0000, P06=0.1086, P07=0.0011, P08=2.0000, P08_processing_duration=0.0004, P09=10.6072, P10=4.3003, P11=4.9059, P12=211.3544, P12_agent_process=101.4097, P12_ppocr_worker_process=211.3544 | 1 |
| cavebots | Delayed `9a56563238a34ed1b2049c2ec517f90f`: 10.567s vs 10.000s | N/A | N/A | P01=0.2213, P02=0.0038, P03=0.2256, P04=0.0013, P05=0.0001, P06=0.5662, P07=0.3388, P08=3.0000, P08_processing_duration=0.0012, P09=10.5665, P10=4.2628, P11=4.4884, P12=165.3308, P12_agent_process=164.7641, P12_ppocr_worker_process=165.3308 | 1 |
| cavebots | Delayed `621aa151f4e948a3ae4d487994d41ff1`: 10.555s vs 10.000s | N/A | N/A | P01=0.2328, P02=0.0033, P03=0.2375, P04=0.0002, P05=0.0001, P06=0.5732, P07=0.3166, P08=3.0000, P08_processing_duration=0.0012, P09=10.5545, P10=4.1551, P11=4.3926, P12=179.1723, P12_agent_process=103.0643, P12_ppocr_worker_process=179.1723 | 1 |
| cavebots | Delayed `bcc816e53b0b44fcb9fe049f5b40c778`: 10.526s vs 10.000s | N/A | N/A | P01=0.1957, P02=0.0031, P03=0.5241, P04=0.0003, P05=0.0001, P06=0.5869, P07=0.0008, P08=1.0000, P08_processing_duration=0.0008, P09=10.5256, P10=7.0172, P11=7.5413, P12=184.6179, P12_agent_process=115.8566, P12_ppocr_worker_process=184.6179 | 1 |
| cavebots | Delayed `4484fed2a00f43cd84904b35170dc990`: 10.519s vs 10.000s | N/A | N/A | P01=0.2714, P02=0.0090, P03=0.2808, P04=0.0005, P05=0.0001, P06=0.6494, P07=0.2376, P08=1.0000, P08_processing_duration=0.0001, P09=10.5189, P10=5.9612, P11=6.2420, P12=162.8039, P12_agent_process=120.5276, P12_ppocr_worker_process=162.8039 | 1 |
| cavebots | Delayed `587e2e09a0214815911838d7f4300f22`: 10.374s vs 10.000s | N/A | N/A | P01=0.2532, P02=0.0037, P03=0.3721, P04=0.0003, P05=0.0001, P06=0.1332, P07=0.0011, P08=2.0000, P08_processing_duration=0.0003, P09=10.3738, P10=5.6597, P11=6.0318, P12=161.7095, P12_agent_process=100.5774, P12_ppocr_worker_process=161.7095 | 1 |
| cavebots | Delayed `04b1f69a9e5a4aaea94d04af4094d4a6`: 10.342s vs 10.000s | N/A | N/A | P01=0.2035, P02=0.0050, P03=0.2092, P04=0.0003, P05=0.0001, P06=0.5600, P07=0.1318, P08=2.0000, P08_processing_duration=0.0009, P09=10.3416, P10=4.9485, P11=5.1577, P12=169.7285, P12_agent_process=109.9103, P12_ppocr_worker_process=169.7285 | 1 |
| cavebots | Delayed `9728b1926b69418eb7be7b52aed54dc9`: 10.339s vs 10.000s | N/A | N/A | P01=0.2597, P02=0.0041, P03=0.3380, P04=0.0019, P05=0.0001, P06=0.1170, P07=0.0006, P08=2.0000, P08_processing_duration=0.0006, P09=10.3391, P10=5.5165, P11=5.8545, P12=172.4764, P12_agent_process=121.3794, P12_ppocr_worker_process=172.4764 | 1 |
| cavebots | Delayed `21514df4c0f24a469dbe3d885ae2ec13`: 10.287s vs 10.000s | N/A | N/A | P01=0.2201, P02=0.0053, P03=0.2856, P04=0.0013, P05=0.0001, P06=0.4783, P07=0.0010, P08=3.0000, P08_processing_duration=0.0008, P09=10.2873, P10=4.2618, P11=4.5474, P12=174.0653, P12_agent_process=101.8312, P12_ppocr_worker_process=174.0653 | 1 |
| cavebots | Delayed `5e2b8c4a25bb4e03a27e227176c5b90c`: 10.277s vs 10.000s | N/A | N/A | P01=0.2664, P02=0.0062, P03=0.2732, P04=0.0013, P05=0.0001, P06=0.5706, P07=0.0012, P08=2.0000, P08_processing_duration=0.0013, P09=10.2770, P10=4.9521, P11=5.2253, P12=178.7047, P12_agent_process=104.2939, P12_ppocr_worker_process=178.7047 | 1 |
| cavebots | Delayed `bb2c35f6802b44979b534901955010cd`: 10.276s vs 10.000s | N/A | N/A | P01=0.1980, P02=0.0058, P03=0.2042, P04=0.0004, P05=0.0000, P06=0.5589, P07=0.0706, P08=2.0000, P08_processing_duration=0.0003, P09=10.2756, P10=3.9885, P11=4.1926, P12=189.4889, P12_agent_process=166.7995, P12_ppocr_worker_process=189.4889 | 1 |
| cavebots | Delayed `6fe6b4cba0624b0d938ba24fa9a068b2`: 10.266s vs 10.000s | N/A | N/A | P01=0.2339, P02=0.0027, P03=0.2644, P04=0.0016, P05=0.0000, P06=0.1034, P07=0.0008, P08=2.0000, P08_processing_duration=0.0008, P09=10.2659, P10=4.1675, P11=4.4319, P12=178.3399, P12_agent_process=101.3363, P12_ppocr_worker_process=178.3399 | 1 |
| cavebots | Delayed `4bbf72b46ab2463e833fdc9d4a2b59c5`: 10.258s vs 10.000s | N/A | N/A | P01=0.1975, P02=0.0061, P03=0.2042, P04=0.0018, P05=0.0000, P06=0.1566, P07=0.0530, P08=2.0000, P08_processing_duration=0.0002, P09=10.2577, P10=6.6188, P11=6.8229, P12=174.7844, P12_agent_process=129.5611, P12_ppocr_worker_process=174.7844 | 1 |
| cavebots | Delayed `4d644cb29c7a4fba82f1c991cf0da5d0`: 10.256s vs 10.000s | N/A | N/A | P01=0.2259, P02=0.0036, P03=0.2298, P04=0.0012, P05=0.0001, P06=0.1340, P07=0.0250, P08=2.0000, P08_processing_duration=0.0003, P09=10.2555, P10=5.7972, P11=6.0271, P12=163.0106, P12_agent_process=112.5750, P12_ppocr_worker_process=163.0106 | 1 |
| cavebots | Delayed `0a2b7235e6aa49cbbcfc1610c7c13b0d`: 10.246s vs 10.000s | N/A | N/A | P01=0.2391, P02=0.0051, P03=0.2447, P04=0.0003, P05=0.0000, P06=0.1716, P07=0.0010, P08=1.0000, P08_processing_duration=0.0003, P09=10.2462, P10=5.7649, P11=6.0096, P12=162.0257, P12_agent_process=109.4353, P12_ppocr_worker_process=162.0257 | 1 |
| cavebots | Delayed `6200ea25f1074a6692cbd86e83e4d7b3`: 10.235s vs 10.000s | N/A | N/A | P01=0.2258, P02=0.0075, P03=0.2337, P04=0.0014, P05=0.0000, P06=0.1084, P07=0.0008, P08=2.0000, P08_processing_duration=0.0010, P09=10.2350, P10=5.5428, P11=5.7765, P12=173.9665, P12_agent_process=100.7857, P12_ppocr_worker_process=173.9665 | 1 |
| cavebots | Delayed `56cc4d92277c4a698979b04c4c68f9a6`: 10.220s vs 10.000s | N/A | N/A | P01=0.2156, P02=0.0027, P03=0.2187, P04=0.0013, P05=0.0000, P06=0.1447, P07=0.0003, P08=0.0000, P08_processing_duration=0.0001, P09=10.2198, P10=5.4707, P11=5.6894, P12=177.5194, P12_agent_process=147.0499, P12_ppocr_worker_process=177.5194 | 1 |
| cavebots | Delayed `5e22e8f8e10e4a0fb27af3de842fa9f6`: 10.210s vs 10.000s | N/A | N/A | P01=0.1918, P02=0.0062, P03=0.1983, P04=0.0003, P05=0.0000, P06=0.5789, P07=0.0113, P08=2.0000, P08_processing_duration=0.0008, P09=10.2101, P10=5.1544, P11=5.3527, P12=189.5363, P12_agent_process=115.6091, P12_ppocr_worker_process=189.5363 | 1 |
| cavebots | Delayed `5a5d33b5aa2847098a6d29505ba0514d`: 10.146s vs 10.000s | N/A | N/A | P01=0.1755, P02=0.0017, P03=0.1775, P04=0.0002, P05=0.0000, P06=0.3117, P07=0.0017, P08=2.0000, P08_processing_duration=0.0004, P09=10.1461, P10=5.6954, P11=5.8729, P12=184.3835, P12_agent_process=125.9633, P12_ppocr_worker_process=184.3835 | 1 |
| cavebots | Delayed `72fac2dddf6b420eb07917e04945c52f`: 11.270s vs 10.000s | N/A | N/A | P01=0.2341, P02=0.0031, P03=0.8468, P04=0.0003, P05=0.0000, P06=0.5715, P07=0.4223, P08=3.0000, P08_processing_duration=0.0007, P09=11.2699, P10=6.0812, P11=6.9279, P12=146.7644, P12_agent_process=163.9869, P12_ppocr_worker_process=146.7644 | 1 |
| cavebots | Delayed `0a5e77f089ad4196840a35d879bd9ecb`: 11.084s vs 10.000s | N/A | N/A | P01=0.2642, P02=0.0036, P03=0.8048, P04=0.0021, P05=0.0001, P06=0.6030, P07=0.2778, P08=2.0000, P08_processing_duration=0.0004, P09=11.0838, P10=4.8312, P11=5.6360, P12=167.3784, P12_agent_process=163.7698, P12_ppocr_worker_process=167.3784 | 1 |
| cavebots | Delayed `1d513927f4fd41c2b128b9d78182436d`: 10.965s vs 10.000s | N/A | N/A | P01=0.2346, P02=0.0092, P03=0.3746, P04=0.0013, P05=0.0000, P06=0.5904, P07=0.5897, P08=3.0000, P08_processing_duration=0.0004, P09=10.9650, P10=5.5888, P11=5.9634, P12=159.9493, P12_agent_process=116.8211, P12_ppocr_worker_process=159.9493 | 1 |
| cavebots | Delayed `7a9f8a7c06ed432d9871bbf32bd9ec81`: 10.798s vs 10.000s | N/A | N/A | P01=0.2223, P02=0.0042, P03=0.7961, P04=0.0003, P05=0.0000, P06=0.5295, P07=0.0006, P08=2.0000, P08_processing_duration=0.0008, P09=10.7978, P10=4.8618, P11=5.6579, P12=170.3758, P12_agent_process=102.8890, P12_ppocr_worker_process=170.3758 | 1 |
| cavebots | Delayed `14206be2e45940a8af6855b041cc77d4`: 10.741s vs 10.000s | N/A | N/A | P01=0.2188, P02=0.0037, P03=0.7388, P04=0.0003, P05=0.0000, P06=0.5406, P07=0.0020, P08=4.0000, P08_processing_duration=0.0008, P09=10.7415, P10=5.3961, P11=6.1349, P12=159.6741, P12_agent_process=103.1060, P12_ppocr_worker_process=159.6741 | 1 |
| cavebots | Delayed `db7aa7967695419bbca48017e5ed141b`: 10.691s vs 10.000s | N/A | N/A | P01=0.2562, P02=0.0042, P03=0.2609, P04=0.0003, P05=0.0000, P06=0.4870, P07=0.4297, P08=3.0000, P08_processing_duration=0.0009, P09=10.6912, P10=4.7634, P11=5.0243, P12=169.6677, P12_agent_process=104.0316, P12_ppocr_worker_process=169.6677 | 1 |
| cavebots | Delayed `d69505beb3c94edbac5da3e5722e3ced`: 10.651s vs 10.000s | N/A | N/A | P01=0.2401, P02=0.0023, P03=0.6482, P04=0.0014, P05=0.0001, P06=0.1468, P07=0.0019, P08=1.0000, P08_processing_duration=0.0017, P09=10.6506, P10=5.9609, P11=6.6091, P12=149.7845, P12_agent_process=123.0558, P12_ppocr_worker_process=149.7845 | 1 |
| cavebots | Delayed `04d23caff7b44f95a5234ee43c83cfe1`: 10.573s vs 10.000s | N/A | N/A | P01=0.1970, P02=0.0040, P03=0.2016, P04=0.0006, P05=0.0001, P06=0.5145, P07=0.3712, P08=2.0000, P08_processing_duration=0.0006, P09=10.5732, P10=3.7846, P11=3.9862, P12=163.7301, P12_agent_process=174.5749, P12_ppocr_worker_process=163.7301 | 1 |
| cavebots | Delayed `a12757e3866b48cd907b7e57a5d393b7`: 10.529s vs 10.000s | N/A | N/A | P01=0.1748, P02=0.0016, P03=0.1768, P04=0.0010, P05=0.0000, P06=0.4529, P07=0.3847, P08=3.0000, P08_processing_duration=0.0009, P09=10.5285, P10=5.7670, P11=5.9438, P12=164.3230, P12_agent_process=104.3335, P12_ppocr_worker_process=164.3230 | 1 |
| cavebots | Delayed `7728e69416f842a7a74fc0de25ef304c`: 10.467s vs 10.000s | N/A | N/A | P01=0.2180, P02=0.0030, P03=0.2231, P04=0.0013, P05=0.0001, P06=0.5050, P07=0.2434, P08=2.0000, P08_processing_duration=0.0005, P09=10.4675, P10=3.5708, P11=3.7939, P12=152.6562, P12_agent_process=117.2378, P12_ppocr_worker_process=152.6562 | 1 |
| cavebots | Delayed `419568b1fd84474eac13a356dca53955`: 10.445s vs 10.000s | N/A | N/A | P01=0.1551, P02=0.0021, P03=0.4757, P04=0.0002, P05=0.0001, P06=0.4564, P07=0.0011, P08=3.0000, P08_processing_duration=0.0004, P09=10.4450, P10=6.8693, P11=7.3450, P12=178.1520, P12_agent_process=124.0356, P12_ppocr_worker_process=178.1520 | 1 |
| cavebots | Delayed `2199f39f21c24e3cafe6ad7c7f5fda9e`: 10.420s vs 10.000s | N/A | N/A | P01=0.2354, P02=0.0032, P03=0.4193, P04=0.0003, P05=0.0000, P06=0.2576, P07=0.0005, P08=3.0000, P08_processing_duration=0.0004, P09=10.4204, P10=5.6282, P11=6.0474, P12=178.7614, P12_agent_process=100.4851, P12_ppocr_worker_process=178.7614 | 1 |
| cavebots | Delayed `aa85e75756be4888a0fc36a7bd63a580`: 10.391s vs 10.000s | N/A | N/A | P01=0.2045, P02=0.0034, P03=0.2085, P04=0.0013, P05=0.0000, P06=0.5743, P07=0.1819, P08=3.0000, P08_processing_duration=0.0004, P09=10.3913, P10=5.3847, P11=5.5932, P12=153.6683, P12_agent_process=101.9830, P12_ppocr_worker_process=153.6683 | 1 |
| cavebots | Delayed `693ba537ed7f4e989b3a9cd1cafcbf4b`: 10.341s vs 10.000s | N/A | N/A | P01=0.1983, P02=0.0047, P03=0.3385, P04=0.0002, P05=0.0000, P06=0.5878, P07=0.0020, P08=3.0000, P08_processing_duration=0.0007, P09=10.3411, P10=3.5766, P11=3.9151, P12=161.3538, P12_agent_process=172.8493, P12_ppocr_worker_process=161.3538 | 1 |
| cavebots | Delayed `2335ba6c868b40c2a46a38c8f801fd48`: 10.336s vs 10.000s | N/A | N/A | P01=0.2440, P02=0.0081, P03=0.3337, P04=0.0013, P05=0.0001, P06=0.1414, P07=0.0011, P08=1.0000, P08_processing_duration=0.0008, P09=10.3357, P10=5.5099, P11=5.8436, P12=170.6942, P12_agent_process=98.4851, P12_ppocr_worker_process=170.6942 | 1 |
| cavebots | Delayed `b98b2b97cd4a4b039abab86c69b4622c`: 10.331s vs 10.000s | N/A | N/A | P01=0.2393, P02=0.0047, P03=0.3294, P04=0.0002, P05=0.0000, P06=0.1405, P07=0.0005, P08=2.0000, P08_processing_duration=0.0003, P09=10.3305, P10=4.2796, P11=4.6090, P12=164.7820, P12_agent_process=146.1301, P12_ppocr_worker_process=164.7820 | 1 |
| cavebots | Delayed `03174de823134d52a4aeec0fee0a06ee`: 10.330s vs 10.000s | N/A | N/A | P01=0.2268, P02=0.0035, P03=0.2314, P04=0.0003, P05=0.0000, P06=0.1446, P07=0.0976, P08=2.0000, P08_processing_duration=0.0004, P09=10.3299, P10=4.0651, P11=4.2966, P12=181.7385, P12_agent_process=100.0455, P12_ppocr_worker_process=181.7385 | 1 |
| cavebots | Delayed `c4a0d8078f3b4f27b3b3ab3d0d7b1911`: 10.323s vs 10.000s | N/A | N/A | P01=0.2515, P02=0.0059, P03=0.2581, P04=0.0014, P05=0.0000, P06=0.1383, P07=0.0633, P08=2.0000, P08_processing_duration=0.0007, P09=10.3231, P10=4.9814, P11=5.2395, P12=170.0810, P12_agent_process=99.2180, P12_ppocr_worker_process=170.0810 | 1 |
| cavebots | Delayed `751dff570e4b4e048830078a6c9a66b3`: 10.317s vs 10.000s | N/A | N/A | P01=0.2369, P02=0.0031, P03=0.2406, P04=0.0003, P05=0.0001, P06=0.1539, P07=0.0755, P08=2.0000, P08_processing_duration=0.0007, P09=10.3166, P10=5.4906, P11=5.7311, P12=158.1726, P12_agent_process=132.9711, P12_ppocr_worker_process=158.1726 | 1 |
| cavebots | Delayed `e198c119c2bf4e96b52c3eaa01f3df9d`: 10.314s vs 10.000s | N/A | N/A | P01=0.2044, P02=0.0062, P03=0.2109, P04=0.0012, P05=0.0001, P06=0.1475, P07=0.1026, P08=3.0000, P08_processing_duration=0.0007, P09=10.3140, P10=5.5359, P11=5.7467, P12=168.9597, P12_agent_process=127.8151, P12_ppocr_worker_process=168.9597 | 1 |
| cavebots | Delayed `e8a1851fe4e047adbed171efe804e93f`: 10.241s vs 10.000s | N/A | N/A | P01=0.2037, P02=0.0023, P03=0.2073, P04=0.0002, P05=0.0001, P06=0.1464, P07=0.0330, P08=3.0000, P08_processing_duration=0.0007, P09=10.2410, P10=5.7652, P11=5.9725, P12=166.2183, P12_agent_process=109.3858, P12_ppocr_worker_process=166.2183 | 1 |
| cavebots | Delayed `723a8d59730f43d48fd92971f31a660e`: 10.241s vs 10.000s | N/A | N/A | P01=0.2372, P02=0.0019, P03=0.2394, P04=0.0010, P05=0.0000, P06=0.5963, P07=0.0008, P08=3.0000, P08_processing_duration=0.0011, P09=10.2407, P10=4.2613, P11=4.5006, P12=158.5105, P12_agent_process=103.7946, P12_ppocr_worker_process=158.5105 | 1 |
| cavebots | Delayed `ccf93b57b7fc469ca409b34a81ffface`: 10.239s vs 10.000s | N/A | N/A | P01=0.2326, P02=0.0045, P03=0.2376, P04=0.0004, P05=0.0001, P06=0.3332, P07=0.0012, P08=2.0000, P08_processing_duration=0.0008, P09=10.2394, P10=4.3923, P11=4.6299, P12=164.4522, P12_agent_process=171.9064, P12_ppocr_worker_process=164.4522 | 1 |
| cavebots | Delayed `20ffc8e7254749df82d5bc7d8870212b`: 10.228s vs 10.000s | N/A | N/A | P01=0.2196, P02=0.0053, P03=0.2254, P04=0.0015, P05=0.0000, P06=0.1247, P07=0.0025, P08=1.0000, P08_processing_duration=0.0009, P09=10.2285, P10=5.0770, P11=5.3023, P12=181.2074, P12_agent_process=113.4196, P12_ppocr_worker_process=181.2074 | 1 |
| cavebots | Delayed `bbd8641f17c14d4dbc6c18cbd38cf872`: 10.225s vs 10.000s | N/A | N/A | P01=0.2190, P02=0.0037, P03=0.2231, P04=0.0018, P05=0.0000, P06=0.1700, P07=0.0013, P08=2.0000, P08_processing_duration=0.0008, P09=10.2250, P10=5.6576, P11=5.8808, P12=170.8759, P12_agent_process=144.4518, P12_ppocr_worker_process=170.8759 | 1 |
| cavebots | Delayed `dba4329639f04ed3aa57f4a9a8372eda`: 10.219s vs 10.000s | N/A | N/A | P01=0.2151, P02=0.0021, P03=0.2174, P04=0.0011, P05=0.0001, P06=0.1184, P07=0.0011, P08=2.0000, P08_processing_duration=0.0008, P09=10.2194, P10=4.9310, P11=5.1484, P12=183.7849, P12_agent_process=100.8568, P12_ppocr_worker_process=183.7849 | 1 |
| cavebots | Delayed `b6d0321c24ba4236a03a982c21387f16`: 10.218s vs 10.000s | N/A | N/A | P01=0.2130, P02=0.0031, P03=0.2164, P04=0.0007, P05=0.0000, P06=0.1937, P07=0.0006, P08=3.0000, P08_processing_duration=0.0023, P09=10.2176, P10=4.1187, P11=4.3351, P12=149.4864, P12_agent_process=99.9764, P12_ppocr_worker_process=149.4864 | 1 |
| cavebots | Delayed `fb99cd9e52fb4dc2ac54c1316a6d06f6`: 10.187s vs 10.000s | N/A | N/A | P01=0.1827, P02=0.0028, P03=0.1858, P04=0.0012, P05=0.0000, P06=0.1248, P07=0.0003, P08=2.0000, P08_processing_duration=0.0007, P09=10.1868, P10=7.4425, P11=7.6283, P12=160.7186, P12_agent_process=101.0261, P12_ppocr_worker_process=160.7186 | 1 |
| cavebots | Delayed `2e78ef3324a949efa54858c922d803dc`: 10.759s vs 10.000s | N/A | N/A | P01=0.2656, P02=0.0023, P03=0.2690, P04=0.0019, P05=0.0000, P06=0.6457, P07=0.4894, P08=1.0000, P08_processing_duration=0.0001, P09=10.7590, P10=5.4323, P11=5.7013, P12=130.6528, P12_agent_process=162.4144, P12_ppocr_worker_process=130.6528 | 1 |
| cavebots | Delayed `ffb86239e2ed4d528725a01127db7583`: 10.722s vs 10.000s | N/A | N/A | P01=0.1995, P02=0.0043, P03=0.2042, P04=0.0003, P05=0.0000, P06=0.5222, P07=0.5176, P08=1.0000, P08_processing_duration=0.0008, P09=10.7223, P10=5.7477, P11=5.9519, P12=172.4381, P12_agent_process=118.6515, P12_ppocr_worker_process=172.4381 | 1 |
| cavebots | Delayed `5c28b9e35e4641c1976f6ed785089baf`: 10.657s vs 10.000s | N/A | N/A | P01=0.2265, P02=0.0062, P03=0.2330, P04=0.0004, P05=0.0000, P06=0.5617, P07=0.4220, P08=2.0000, P08_processing_duration=0.0004, P09=10.6570, P10=5.5995, P11=5.8326, P12=160.7493, P12_agent_process=161.9052, P12_ppocr_worker_process=160.7493 | 1 |
| cavebots | Delayed `431b2ae729474928a099663631b9d9e2`: 10.657s vs 10.000s | N/A | N/A | P01=0.2065, P02=0.0060, P03=0.2136, P04=0.0014, P05=0.0001, P06=0.5478, P07=0.4428, P08=1.0000, P08_processing_duration=0.0001, P09=10.6569, P10=6.1733, P11=6.3869, P12=158.0051, P12_agent_process=167.0130, P12_ppocr_worker_process=158.0051 | 1 |
| cavebots | Delayed `ff4c2443d4664c2e9349ac657d0066a8`: 10.649s vs 10.000s | N/A | N/A | P01=0.2310, P02=0.0021, P03=0.2335, P04=0.0011, P05=0.0001, P06=0.5312, P07=0.4141, P08=3.0000, P08_processing_duration=0.0007, P09=10.6487, P10=5.6855, P11=5.9190, P12=156.1971, P12_agent_process=102.6487, P12_ppocr_worker_process=156.1971 | 1 |
| cavebots | Delayed `5476863a9d9f42599102bdd44122cd38`: 10.634s vs 10.000s | N/A | N/A | P01=0.2296, P02=0.0069, P03=0.6328, P04=0.0004, P05=0.0001, P06=0.1109, P07=0.0005, P08=2.0000, P08_processing_duration=0.0004, P09=10.6337, P10=3.7909, P11=4.4238, P12=166.7294, P12_agent_process=100.9737, P12_ppocr_worker_process=166.7294 | 1 |
| cavebots | Delayed `b7be191827bd478b8cd3fe493589daf2`: 10.626s vs 10.000s | N/A | N/A | P01=0.2062, P02=0.0050, P03=0.6251, P04=0.0003, P05=0.0001, P06=0.5339, P07=0.0006, P08=2.0000, P08_processing_duration=0.0003, P09=10.6263, P10=5.5838, P11=6.2089, P12=171.4243, P12_agent_process=115.6807, P12_ppocr_worker_process=171.4243 | 1 |
| cavebots | Delayed `5c5b69e2f99846f6a22ef1d35161f9b2`: 10.559s vs 10.000s | N/A | N/A | P01=0.2529, P02=0.0035, P03=0.2569, P04=0.0003, P05=0.0000, P06=0.6599, P07=0.3016, P08=2.0000, P08_processing_duration=0.0008, P09=10.5592, P10=5.8429, P11=6.0998, P12=163.9991, P12_agent_process=119.7843, P12_ppocr_worker_process=163.9991 | 1 |
| cavebots | Delayed `5890e2b4017d4eed9915bf02362280af`: 10.553s vs 10.000s | N/A | N/A | P01=0.2201, P02=0.0042, P03=0.5513, P04=0.0003, P05=0.0000, P06=0.3262, P07=0.0015, P08=3.0000, P08_processing_duration=0.0007, P09=10.5534, P10=3.9123, P11=4.4636, P12=162.6143, P12_agent_process=122.7720, P12_ppocr_worker_process=162.6143 | 1 |
| cavebots | Delayed `369fe1b6bec546d3a580576020ae4720`: 10.499s vs 10.000s | N/A | N/A | P01=0.2635, P02=0.0030, P03=0.2668, P04=0.0026, P05=0.0000, P06=0.4621, P07=0.2310, P08=2.0000, P08_processing_duration=0.0025, P09=10.4986, P10=5.8120, P11=6.0789, P12=154.2336, P12_agent_process=181.4621, P12_ppocr_worker_process=154.2336 | 1 |
| cavebots | Delayed `bfbd631cd6b647f69383b201e7274e04`: 10.496s vs 10.000s | N/A | N/A | P01=0.2313, P02=0.0049, P03=0.4954, P04=0.0003, P05=0.0001, P06=0.4292, P07=0.0005, P08=3.0000, P08_processing_duration=0.0007, P09=10.4965, P10=5.2963, P11=5.7918, P12=181.6882, P12_agent_process=103.6558, P12_ppocr_worker_process=181.6882 | 1 |
| cavebots | Delayed `08bf36c42e0943d2b99f19d29ad9b654`: 10.485s vs 10.000s | N/A | N/A | P01=0.2180, P02=0.0090, P03=0.2275, P04=0.0004, P05=0.0001, P06=0.5559, P07=0.2556, P08=3.0000, P08_processing_duration=0.0004, P09=10.4846, P10=5.5843, P11=5.8118, P12=168.2531, P12_agent_process=115.6953, P12_ppocr_worker_process=168.2531 | 1 |
| cavebots | Delayed `ab3cec8a1046485aaa20b9d1c15864ec`: 10.481s vs 10.000s | N/A | N/A | P01=0.2315, P02=0.0043, P03=0.2362, P04=0.0004, P05=0.0001, P06=0.5135, P07=0.2446, P08=2.0000, P08_processing_duration=0.0008, P09=10.4813, P10=5.3192, P11=5.5554, P12=154.3755, P12_agent_process=109.6669, P12_ppocr_worker_process=154.3755 | 1 |
| cavebots | Delayed `e3b8ee63db514c3f8186b31d3be0c9c2`: 10.454s vs 10.000s | N/A | N/A | P01=0.2608, P02=0.0018, P03=0.2633, P04=0.0014, P05=0.0000, P06=0.4924, P07=0.1892, P08=1.0000, P08_processing_duration=0.0001, P09=10.4536, P10=6.2992, P11=6.5626, P12=152.9203, P12_agent_process=109.9770, P12_ppocr_worker_process=152.9203 | 1 |
| cavebots | Delayed `26afa5edc59740899ec49a586642c2dc`: 10.363s vs 10.000s | N/A | N/A | P01=0.2043, P02=0.0052, P03=0.2099, P04=0.0003, P05=0.0000, P06=0.5646, P07=0.1526, P08=2.0000, P08_processing_duration=0.0009, P09=10.3629, P10=5.1042, P11=5.3141, P12=149.2269, P12_agent_process=102.4376, P12_ppocr_worker_process=149.2269 | 1 |
| cavebots | Delayed `8e257a3089cb4b8cac9927ecfd975d18`: 10.361s vs 10.000s | N/A | N/A | P01=0.1963, P02=0.0085, P03=0.2052, P04=0.0003, P05=0.0001, P06=0.5865, P07=0.1548, P08=3.0000, P08_processing_duration=0.0008, P09=10.3609, P10=5.4727, P11=5.6779, P12=156.8589, P12_agent_process=160.4074, P12_ppocr_worker_process=156.8589 | 1 |
| cavebots | Delayed `151c78a4a8fc43ae9a04d832e5cdbd34`: 10.353s vs 10.000s | N/A | N/A | P01=0.2210, P02=0.0032, P03=0.2246, P04=0.0006, P05=0.0001, P06=0.5648, P07=0.1278, P08=2.0000, P08_processing_duration=0.0025, P09=10.3533, P10=5.1887, P11=5.4133, P12=157.4105, P12_agent_process=103.2031, P12_ppocr_worker_process=157.4105 | 1 |
| cavebots | Delayed `43e09a8325c1417a90220e290c55bbe6`: 10.315s vs 10.000s | N/A | N/A | P01=0.2349, P02=0.0025, P03=0.2378, P04=0.0013, P05=0.0001, P06=0.4901, P07=0.0767, P08=3.0000, P08_processing_duration=0.0003, P09=10.3151, P10=5.3299, P11=5.5678, P12=149.8425, P12_agent_process=118.9605, P12_ppocr_worker_process=149.8425 | 1 |
| cavebots | Delayed `c4c2e72558874ea0a6958683ce511790`: 10.279s vs 10.000s | N/A | N/A | P01=0.2258, P02=0.0118, P03=0.2775, P04=0.0004, P05=0.0001, P06=0.2241, P07=0.0007, P08=1.0000, P08_processing_duration=0.0007, P09=10.2787, P10=5.1924, P11=5.4699, P12=180.9035, P12_agent_process=101.4952, P12_ppocr_worker_process=180.9035 | 1 |
| cavebots | Delayed `91130c1bb90349bd9d82ff3addf135e9`: 10.263s vs 10.000s | N/A | N/A | P01=0.2540, P02=0.0060, P03=0.2603, P04=0.0006, P05=0.0001, P06=0.4847, P07=0.0020, P08=2.0000, P08_processing_duration=0.0007, P09=10.2628, P10=5.9044, P11=6.1647, P12=162.3712, P12_agent_process=182.3266, P12_ppocr_worker_process=162.3712 | 1 |
| cavebots | Delayed `79299886315847b0bb648ddb26813d1b`: 10.243s vs 10.000s | N/A | N/A | P01=0.2343, P02=0.0073, P03=0.2420, P04=0.0004, P05=0.0000, P06=0.4459, P07=0.0003, P08=1.0000, P08_processing_duration=0.0008, P09=10.2431, P10=6.1425, P11=6.3845, P12=168.7218, P12_agent_process=104.1030, P12_ppocr_worker_process=168.7218 | 1 |
| cavebots | Delayed `f6563be705dd4bdf85f968fc48f4ed58`: 10.240s vs 10.000s | N/A | N/A | P01=0.2226, P02=0.0066, P03=0.2298, P04=0.0003, P05=0.0004, P06=0.5258, P07=0.0091, P08=3.0000, P08_processing_duration=0.0008, P09=10.2395, P10=5.2256, P11=5.4555, P12=179.3689, P12_agent_process=103.7838, P12_ppocr_worker_process=179.3689 | 1 |
| cavebots | Delayed `ddf6911006d54d0e965bea77cffc8e4a`: 10.236s vs 10.000s | N/A | N/A | P01=0.2226, P02=0.0104, P03=0.2338, P04=0.0003, P05=0.0001, P06=0.5475, P07=0.0015, P08=2.0000, P08_processing_duration=0.0005, P09=10.2359, P10=3.8810, P11=4.1147, P12=178.4131, P12_agent_process=160.1695, P12_ppocr_worker_process=178.4131 | 1 |
| cavebots | Delayed `97ab6b77bc8d4fbc8ed72c6a2e730a1f`: 10.235s vs 10.000s | N/A | N/A | P01=0.1929, P02=0.0070, P03=0.2003, P04=0.0018, P05=0.0001, P06=0.3226, P07=0.0345, P08=3.0000, P08_processing_duration=0.0007, P09=10.2354, P10=5.4087, P11=5.6091, P12=175.4621, P12_agent_process=100.7003, P12_ppocr_worker_process=175.4621 | 1 |
| cavebots | Delayed `0514fd09c297400a97b0181a5156defd`: 10.234s vs 10.000s | N/A | N/A | P01=0.2206, P02=0.0115, P03=0.2326, P04=0.0004, P06=0.2139, P07=0.0011, P08=1.0000, P08_processing_duration=0.0004, P09=10.2342, P10=3.4403, P11=3.6729, P12=147.8033, P12_agent_process=100.6330, P12_ppocr_worker_process=147.8033 | 1 |
| cavebots | Delayed `73790b093384419abeb5c62b7d4e4794`: 10.225s vs 10.000s | N/A | N/A | P01=0.2197, P02=0.0040, P03=0.2240, P04=0.0003, P05=0.0001, P06=0.1137, P07=0.0003, P08=2.0000, P08_processing_duration=0.0008, P09=10.2247, P10=5.1907, P11=5.4147, P12=172.8517, P12_agent_process=98.1446, P12_ppocr_worker_process=172.8517 | 1 |
| cavebots | Delayed `747f766c348c46cd9541f49fe164bf42`: 10.208s vs 10.000s | N/A | N/A | P01=0.2025, P02=0.0032, P03=0.2065, P04=0.0015, P05=0.0001, P06=0.6729, P07=0.0011, P08=0.0000, P08_processing_duration=0.0001, P09=10.2080, P10=3.4771, P11=3.6836, P12=166.5261, P12_agent_process=118.0877, P12_ppocr_worker_process=166.5261 | 1 |
| cavebots | Delayed `7717f68b80404cae86682d451bc784e8`: 10.205s vs 10.000s | N/A | N/A | P01=0.2003, P02=0.0038, P03=0.2044, P04=0.0019, P05=0.0000, P06=0.6655, P07=0.0006, P08=2.0000, P08_processing_duration=0.0013, P09=10.2054, P10=6.2752, P11=6.4796, P12=150.0993, P12_agent_process=169.2620, P12_ppocr_worker_process=150.0993 | 1 |
| cavebots | Delayed `a1faee5ddcf94f04a5d169899e4262db`: 10.201s vs 10.000s | N/A | N/A | P01=0.1949, P02=0.0044, P03=0.1997, P04=0.0015, P05=0.0000, P06=0.5225, P07=0.0004, P08=2.0000, P08_processing_duration=0.0006, P09=10.2009, P10=3.6682, P11=3.8678, P12=164.7609, P12_agent_process=176.1367, P12_ppocr_worker_process=164.7609 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 13508 | 0 | 13508 | 0 |
