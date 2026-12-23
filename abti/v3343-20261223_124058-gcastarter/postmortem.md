# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Three 300 s episodes scored 184 (0.3067), 13 (0.2317), and 62 (0.2467) final evaluator points. Only episode 1's final score equals its observed peak; episode 2 peaked at 139 and episode 3 at 148. Thus survival/restarts produced volatile outcomes, not a consistent improvement. Common failure: extensive digging and Core movement without establishing a reliable economy or defenses; the supplied late states show no Iron and very little Stone. Physical actions were executed, but deterministic metrics recorded zero formal A03 outcome assessments, so action effectiveness cannot be classified formally. Correlated observations support some digging/resource changes, but not causal attribution for every action.
Evidence: v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots, gga-1:cavebots:5980, gga-1:cavebots:5988, gga-1:cavebots:5996, gga-1:cavebots:1592, gga-1:cavebots:2596

#### Recovery

No initial start was recorded; confirmed restarts were 1, 2, and 2 across episodes, averaging about 4.0 s, 3.6 s, and 5.4 s. Restart execution was therefore reliable and fairly quick. It did not secure a durable battle: episodes 2 and 3 ended below their own peaks after another score reset. The final states still show active lifecycle, so exact terminal timing/state is uncertain.
Evidence: v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots

#### Execution

Tool/script execution was operationally clean: zero validation or execution failures and completed verified steps in the supplied representative traces. The gameplay pattern was inefficient: many repeated clicks, repeated Q/R/W key presses, long idle intervals, and extensive camera scrolling. These should be followed by state checks; repeated physical execution alone does not show that digging, building, or movement succeeded. The run records confirmed restarts, but no confirmed initial start.
Evidence: v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots, gga-1:cavebots:5980, gga-1:cavebots:5988, gga-1:cavebots:5996

#### Strategic LLM

The strategic agent generated many scripts and sometimes identified relevant goals—dig reachable blocks, gather stone/iron, then build generators and defenses. However, recommendations often contradicted prior findings (e.g., treating the indestructible boundary as diggable, or changing direction without confirming Core position), and frequently reused stale or uncertain spatial context. Median source-to-execution delay was roughly 9–10 s, with most spatial recommendations classified uncertain and some stale; that lag matters in a survival game. Recommendations to build were late and not shown to result in a confirmed structure. Strategic contribution to score is therefore uncertain, not established.
Evidence: v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots, gga-1:cavebots:948, gga-1:cavebots:1896, gga-1:cavebots:3996, gga-1:cavebots:5216, gga-1:cavebots:5980

#### OCR

OCR captured actionable text including “Unreachable block,” “Outer block (indestructible),” “Error: can't dig here,” and “RMB to move here,” plus resource labels and values. These are strong signals to reject invalid targets and reacquire the Core before issuing spatial actions. Deterministic counts report zero detected failure messages and zero strategically classified OCR regions, with 3,705–4,360 regions awaiting assessment per episode. That means no formal postmortem classifications were recorded; it does not establish that runtime OCR was ignored.
Evidence: gga-1:cavebots:1896, gga-1:cavebots:2048, gga-1:cavebots:2200, gga-1:cavebots:4864, gga-1:cavebots:5216, gga-1:cavebots:5996

#### Memory

Strategic memory retained useful observations—resource levels, Core/tunnel estimates, unreachable/indestructible warnings, and plans for generators/defenses—but these findings repeatedly drifted or conflicted as camera position changed. It did not reliably preserve a verified world-coordinate map or distinguish camera scrolling from Core movement. Memory usefulness is therefore partial; no persistent cross-episode learning or retention outcome is demonstrated by this evidence.
Evidence: gga-1:cavebots:392, gga-1:cavebots:1896, gga-1:cavebots:2112, gga-1:cavebots:3516, gga-1:cavebots:4484, gga-1:cavebots:5980

#### Prioritized recommendations

1. Build a closed-loop spatial action policy: locate the Core and current camera transform, target only a tile verified adjacent/reachable, execute one dig or move, then check tooltip/resource/tile state. Stop repeating after “Unreachable block,” “can't dig here,” or indestructible warnings; update the map and retarget. (evidence: gga-1:cavebots:1896, gga-1:cavebots:2048, gga-1:cavebots:2200, gga-1:cavebots:4864, gga-1:cavebots:5216)
2. Use an early economy-to-defense build order. Accumulate the specific costs, confirm a valid build spot, select it, press the mapped build key once, and verify the structure before continuing. Do not spend most of the battle tunneling or moving while the enemy approaches; prioritize a generator and at least one defensive structure, then expand only when the defense/economy is confirmed. (evidence: gga-1:cavebots:1580, gga-1:cavebots:2048, gga-1:cavebots:5272, gga-1:cavebots:5980, gga-1:cavebots:5988)
3. Reduce controller churn and stale recommendations: avoid repeated identical clicks/keys and long idle/scroll sequences; request fresh spatial evidence after camera movement, and favor short action batches with immediate verification. This should improve the chance that strategic advice is still valid when executed. (evidence: v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots)
4. Instrument outcome assessment and OCR classification. Record per-action observed effect (resource/build/Core position) and classify significant instructions/errors so future runs can distinguish effective actions from mere execution and assess whether recommendations contributed to score. (evidence: v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome observability is inadequate: all three episodes report zero score-value records and zero formal A03 outcome assessments despite evaluator score progression and many physical executions, leaving action-to-score attribution unavailable. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]
- The strategic/OCR postmortem pipeline left thousands of recognized OCR regions per episode awaiting assessment (zero strategically classified); treat this as missing classification, not evidence runtime ignored OCR. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]
- Strategic responses were slow relative to the 10-second request cadence: median response latency was about 4.6–5.3 s and source-to-execution delay about 9–10 s, with some delays exceeding 15 s. This leaves spatial recommendations vulnerable to staleness. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]
- Trace execution was mostly clean, so the primary bottleneck is not basic input delivery: representative verified steps completed without validation/execution failures, while gameplay outcomes remained weak and inconsistent. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]

### Game-specific problems

- CaveBots final evaluator scores were 184 (0.3067), 13 (0.2317), and 62 (0.2467); episodes two and three ended well below their observed peaks of 139 and 148. This indicates volatile run outcomes, not a reliable sustained strategy; no separate benchmark-best score was supplied. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]
- The runs spent substantial effort on repeated digging, Core movement, camera scrolling, and idle actions, without demonstrated reliable economy/defense. Late episode states include low Stone and/or zero Iron, and proposed build actions lack confirmed structure outcomes. [gga-1:cavebots:5980, gga-1:cavebots:5988, gga-1:cavebots:5996]
- Spatial targeting was often uncertain or stale, and OCR explicitly included unreachable/indestructible blocks and 'can't dig here'; the controller continued to generate many location-specific variants rather than reliably rejecting failed targets and refreshing its map. [gga-1:cavebots:1896, gga-1:cavebots:2048, gga-1:cavebots:2200, gga-1:cavebots:5216]
- Confirmed restarts were quick (roughly 3.6–5.4 s average per episode), but did not prevent low final scores or preserve peak performance. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]

### Transferable gameplay knowledge

- Use OCR tooltips and resource labels as actionable state: reject unreachable or indestructible targets, treat 'can't dig here' as a failed target, and use 'RMB to move here' to distinguish movement from digging. [gga-1:cavebots:1896, gga-1:cavebots:2048, gga-1:cavebots:4864, gga-1:cavebots:5216]
- A robust survival-game loop should verify current position and camera transform, make one reachable action, then check a changed tile/resource/build state before acting again; physical completion alone does not verify gameplay success. [gga-1:cavebots:5980, gga-1:cavebots:5988, gga-1:cavebots:5996]
- A resource-to-defense sequence is a promising reusable principle: acquire the needed materials, confirm a valid placement, build economy/defense early, and verify the structure before expanding. In these runs, however, it was not shown to succeed, so it remains a recommendation rather than established winning behavior. [gga-1:cavebots:1580, gga-1:cavebots:2048, gga-1:cavebots:5272]

### Script consolidation decisions

- Consolidate the many near-duplicate dig/move scripts into parameterized, state-checked primitives (dig reachable tile, move Core, scroll/reacquire view); generate coordinates from a current map/transform rather than registering many hard-coded variants. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]
- Keep a small set of reusable action primitives for verified movement, excavation, camera navigation, and build-key input, but require an observable postcondition before reuse; discard or quarantine variants associated with unreachable/invalid targets. [gga-1:cavebots:1896, gga-1:cavebots:2048, gga-1:cavebots:5216]
- Do not treat script registration or physical execution as evidence of effectiveness: registered scripts were numerous, while outcome fields were absent and repeated associations were not formally recorded. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]

### Prioritized recommendations

- 1. Replace open-loop spatial churn with a closed loop: reacquire Core/camera state, target only verified reachable tiles, take one action, and confirm tile/resource/Core change. Immediately invalidate targets on unreachable, indestructible, or can't-dig feedback. [gga-1:cavebots:1896, gga-1:cavebots:2048, gga-1:cavebots:2200, gga-1:cavebots:5216]
- 2. Test an early economy-to-defense build order, with explicit resource thresholds and placement/action confirmation; stop tunneling or moving when the build prerequisites are met and verify a generator/defense before spending more time expanding. [gga-1:cavebots:1580, gga-1:cavebots:5272, gga-1:cavebots:5980, gga-1:cavebots:5988]
- 3. Reduce recommendation delay and stale execution: shorten the strategic loop, use fresh spatial evidence after camera/Core movement, and avoid queued duplicate actions or long idle/scroll sequences. [v3343-20261223_124058-gcastarter_r01_01_cavebots, v3343-20261223_124058-gcastarter_r02_01_cavebots, v3343-20261223_124058-gcastarter_r03_01_cavebots]
- 4. Add post-action outcome and OCR classification instrumentation so future score tuning can distinguish confirmed excavation, movement, resource gain, build success, and failures from mere input execution. [gga-1:cavebots:5980, gga-1:cavebots:5988, gga-1:cavebots:5996]

## Deterministic evidence and metrics

## cavebots — v3343-20261223_124058-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 184.0; highest observed evaluator sample: 184.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 33 change(s) across Energy, stone: 27 increased and 6 decreased; maximum values changed in 0 reading(s); 33 change(s) overlap verified script executions. Progress attribution: 4 passive, 9 action-associated, and 20 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 3705; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 3705.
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

- Average findings length: 73.7 words across 28 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3343-20261223_124058-gcastarter_r02_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 13.0; highest observed evaluator sample: 139.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 44 change(s) across Energy, Iron, stone: 39 increased and 5 decreased; maximum values changed in 0 reading(s); 44 change(s) overlap verified script executions. Progress attribution: 2 passive, 18 action-associated, and 24 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4107; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4107.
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

- Average findings length: 79.7 words across 25 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3343-20261223_124058-gcastarter_r03_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 62.0; highest observed evaluator sample: 148.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 32 change(s) across Energy, stone: 28 increased and 4 decreased; maximum values changed in 0 reading(s); 31 change(s) overlap verified script executions. Progress attribution: 3 passive, 18 action-associated, and 11 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4360; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4360.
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

- Average findings length: 81.0 words across 27 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 4.42s | 4.42s | 5 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 1465 | 0 | 3045 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/684 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 703/713 (98.6%) | 684/713 (95.9%) | 0/713 (0.0%) | 652/713 (91.4%) | 495/713 (69.4%) | 258/713 (36.2%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 684 | 0 | 0 | 0 | 0 | 0 | 0/684 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 297 | 6.26s / 7.91s | 2.81s / 9.97s | 9.27s / 15.97s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 18 | 160 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2194 | 0.2613 | 0.2741 | 89 |
| cavebots | Strategic prompt construction (P02) | 0.0034 | 0.0071 | 0.0089 | 89 |
| cavebots | Scheduled to inference submission (P03) | 0.2362 | 0.7689 | 0.8507 | 89 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0020 | 0.0060 | 1465 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0003 | 83 |
| cavebots | Gameplay callback duration (P06) | 0.2722 | 0.6609 | 0.8746 | 1465 |
| cavebots | Event loop scheduling delay (P07) | 0.0230 | 0.4474 | 0.5833 | 89 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 1465 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0015 | 0.0074 | 1465 |
| cavebots | Strategic request interval (P09) | 10.3932 | 10.9336 | 20.3875 | 86 |
| cavebots | Strategic inference duration (P10) | 5.1150 | 7.2121 | 7.6820 | 88 |
| cavebots | Total strategic request duration (P11) | 5.4496 | 7.5459 | 8.0515 | 88 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 153.7418 | 191.1381 | 292.4344 | 2864 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 105.7048 | 189.7358 | 292.4344 | 1465 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 166.1285 | 191.2895 | 222.9410 | 1399 |
| cavebots | Delayed strategic requests | N/A | N/A | 81 | 81 |
| cavebots | Delayed `ee15edd68d4a4802951b2cdb39c8fc0f`: 11.264s vs 10.000s | N/A | N/A | P01=0.2525, P02=0.0069, P03=0.7703, P04=0.0013, P05=0.0001, P06=0.6088, P07=0.4935, P08=1.0000, P08_processing_duration=0.0004, P09=11.2644, P10=4.4087, P11=5.1790, P12=166.8561, P12_agent_process=119.8155, P12_ppocr_worker_process=166.8561 | 1 |
| cavebots | Delayed `dc6c63bc2d1b4cfdb966d1b0fe303a2c`: 10.853s vs 10.000s | N/A | N/A | P01=0.2294, P02=0.0089, P03=0.8507, P04=0.0005, P05=0.0001, P06=0.1504, P07=0.0014, P08=1.0000, P08_processing_duration=0.0002, P09=10.8526, P10=5.8566, P11=6.7074, P12=171.5826, P12_agent_process=113.0352, P12_ppocr_worker_process=171.5826 | 1 |
| cavebots | Delayed `8da7465f6e5e4f66a5b6cd68eb8b888e`: 10.657s vs 10.000s | N/A | N/A | P01=0.2000, P02=0.0021, P03=0.6542, P04=0.0003, P05=0.0001, P06=0.4841, P07=0.0020, P08=2.0000, P08_processing_duration=0.0012, P09=10.6567, P10=7.3974, P11=8.0515, P12=145.4673, P12_agent_process=102.4805, P12_ppocr_worker_process=145.4673 | 1 |
| cavebots | Delayed `5b0c6b595fa54e10a4006fddaaaeb8f7`: 10.652s vs 10.000s | N/A | N/A | P01=0.1756, P02=0.0040, P03=0.1801, P04=0.0038, P05=0.0001, P06=0.6231, P07=0.4713, P08=3.0000, P08_processing_duration=0.0001, P09=10.6524, P10=4.2952, P11=4.4753, P12=176.1298, P12_agent_process=121.2385, P12_ppocr_worker_process=176.1298 | 1 |
| cavebots | Delayed `4768676825574cf4baf8e542c4b6a521`: 10.646s vs 10.000s | N/A | N/A | P01=0.1949, P02=0.0028, P03=0.1982, P04=0.0004, P05=0.0000, P06=0.6326, P07=0.4474, P08=2.0000, P08_processing_duration=0.0008, P09=10.6463, P10=6.2762, P11=6.4744, P12=190.2121, P12_agent_process=121.8193, P12_ppocr_worker_process=190.2121 | 1 |
| cavebots | Delayed `abc4efdf53014c53b1abc246bb0e84eb`: 10.641s vs 10.000s | N/A | N/A | P01=0.2375, P02=0.0022, P03=0.6392, P04=0.0002, P05=0.0000, P06=0.6234, P07=0.0010, P08=2.0000, P08_processing_duration=0.0004, P09=10.6410, P10=3.7818, P11=4.4211, P12=194.2378, P12_agent_process=171.4691, P12_ppocr_worker_process=194.2378 | 1 |
| cavebots | Delayed `d4028d1cbc054952801463eced029bb5`: 10.639s vs 10.000s | N/A | N/A | P01=0.2004, P02=0.0068, P03=0.2081, P04=0.0014, P05=0.0000, P06=0.6109, P07=0.4301, P08=2.0000, P08_processing_duration=0.0020, P09=10.6388, P10=4.9879, P11=5.1960, P12=181.7786, P12_agent_process=170.0235, P12_ppocr_worker_process=181.7786 | 1 |
| cavebots | Delayed `5ea312abdd8642ba893a05d6e5ae4ac8`: 10.618s vs 10.000s | N/A | N/A | P01=0.2017, P02=0.0079, P03=0.2102, P04=0.0003, P05=0.0000, P06=0.4916, P07=0.4069, P08=3.0000, P08_processing_duration=0.0007, P09=10.6177, P10=3.8807, P11=4.0909, P12=167.8298, P12_agent_process=103.1215, P12_ppocr_worker_process=167.8298 | 1 |
| cavebots | Delayed `d1e6b62a19be4fbb898a407caaa4235a`: 10.598s vs 10.000s | N/A | N/A | P01=0.2302, P02=0.0065, P03=0.2374, P04=0.0029, P05=0.0000, P06=0.5556, P07=0.3604, P08=1.0000, P08_processing_duration=0.0006, P09=10.5984, P10=3.6884, P11=3.9258, P12=159.6979, P12_agent_process=102.4960, P12_ppocr_worker_process=159.6979 | 1 |
| cavebots | Delayed `3e719c8f37e84d8183756e276b1fa849`: 10.592s vs 10.000s | N/A | N/A | P01=0.2389, P02=0.0033, P03=0.5881, P04=0.0012, P05=0.0001, P06=0.5431, P07=0.0021, P08=2.0000, P08_processing_duration=0.0003, P09=10.5916, P10=3.7633, P11=4.3515, P12=167.4802, P12_agent_process=173.5658, P12_ppocr_worker_process=167.4802 | 1 |
| cavebots | Delayed `e6107a6e2834401ab5caa0f915ef1def`: 10.581s vs 10.000s | N/A | N/A | P01=0.2060, P02=0.0027, P03=0.2091, P04=0.0003, P05=0.0001, P06=0.4586, P07=0.3719, P08=3.0000, P08_processing_duration=0.0008, P09=10.5815, P10=3.6788, P11=3.8879, P12=165.3791, P12_agent_process=103.5050, P12_ppocr_worker_process=165.3791 | 1 |
| cavebots | Delayed `903544564b6944e29ec3c3e61c7218a3`: 10.573s vs 10.000s | N/A | N/A | P01=0.1682, P02=0.0065, P03=0.1751, P04=0.0013, P06=0.5175, P07=0.3973, P08=2.0000, P08_processing_duration=0.0009, P09=10.5729, P10=6.0471, P11=6.2222, P12=166.1328, P12_agent_process=103.5735, P12_ppocr_worker_process=166.1328 | 1 |
| cavebots | Delayed `55ad4be9498646448a674afa8f073077`: 10.549s vs 10.000s | N/A | N/A | P01=0.2016, P02=0.0034, P03=0.2053, P04=0.0002, P05=0.0000, P06=0.5801, P07=0.3436, P08=3.0000, P08_processing_duration=0.0011, P09=10.5495, P10=6.2445, P11=6.4498, P12=153.7468, P12_agent_process=103.8042, P12_ppocr_worker_process=153.7468 | 1 |
| cavebots | Delayed `1003aa8947a14792a26da4a5cbc97712`: 10.514s vs 10.000s | N/A | N/A | P01=0.2334, P02=0.0033, P03=0.2374, P04=0.0013, P05=0.0001, P06=0.4656, P07=0.2748, P08=3.0000, P08_processing_duration=0.0004, P09=10.5136, P10=4.5524, P11=4.7898, P12=178.4504, P12_agent_process=103.2536, P12_ppocr_worker_process=178.4504 | 1 |
| cavebots | Delayed `76e768b1d39745ddaaab614d01d12895`: 10.494s vs 10.000s | N/A | N/A | P01=0.1990, P02=0.0052, P03=0.2046, P04=0.0017, P05=0.0000, P06=0.6093, P07=0.2885, P08=1.0000, P08_processing_duration=0.0014, P09=10.4936, P10=4.2804, P11=4.4849, P12=187.5119, P12_agent_process=124.2203, P12_ppocr_worker_process=187.5119 | 1 |
| cavebots | Delayed `918530e5264d4ba88de9676cff40be85`: 10.464s vs 10.000s | N/A | N/A | P01=0.1678, P02=0.0042, P03=0.1732, P04=0.0015, P05=0.0000, P06=0.5815, P07=0.2901, P08=3.0000, P08_processing_duration=0.0003, P09=10.4642, P10=3.5810, P11=3.7541, P12=162.7917, P12_agent_process=113.3446, P12_ppocr_worker_process=162.7917 | 1 |
| cavebots | Delayed `13e8de9ba5444d74b7a1c423d5d5e6bb`: 10.420s vs 10.000s | N/A | N/A | P01=0.2048, P02=0.0060, P03=0.2113, P04=0.0014, P05=0.0000, P06=0.6141, P07=0.2086, P08=1.0000, P08_processing_duration=0.0004, P09=10.4203, P10=6.0268, P11=6.2381, P12=176.5895, P12_agent_process=173.6594, P12_ppocr_worker_process=176.5895 | 1 |
| cavebots | Delayed `f54d532e290c4dbfa65484af14054762`: 10.335s vs 10.000s | N/A | N/A | P01=0.2137, P02=0.0025, P03=0.3338, P04=0.0003, P05=0.0000, P06=0.2570, P07=0.0005, P08=2.0000, P08_processing_duration=0.0014, P09=10.3349, P10=7.2121, P11=7.5459, P12=194.1373, P12_agent_process=123.5781, P12_ppocr_worker_process=194.1373 | 1 |
| cavebots | Delayed `a27841c3b880490688e25cf2f338ee25`: 10.331s vs 10.000s | N/A | N/A | P01=0.2179, P02=0.0037, P03=0.2220, P04=0.0014, P05=0.0001, P06=0.6101, P07=0.1086, P08=3.0000, P08_processing_duration=0.0003, P09=10.3311, P10=7.1036, P11=7.3256, P12=172.6307, P12_agent_process=127.8358, P12_ppocr_worker_process=172.6307 | 1 |
| cavebots | Delayed `4c69b78d98674f63b9e36e3c04ac646c`: 10.320s vs 10.000s | N/A | N/A | P01=0.2313, P02=0.0064, P03=0.3184, P04=0.0013, P05=0.0000, P06=0.1345, P07=0.0009, P08=2.0000, P08_processing_duration=0.0003, P09=10.3203, P10=4.1948, P11=4.5132, P12=175.9887, P12_agent_process=100.9953, P12_ppocr_worker_process=175.9887 | 1 |
| cavebots | Delayed `c0ebf0408c81425fbe9897909cbfcda8`: 10.299s vs 10.000s | N/A | N/A | P01=0.1971, P02=0.0050, P03=0.2025, P04=0.0016, P05=0.0001, P06=0.1673, P07=0.0955, P08=1.0000, P08_processing_duration=0.0004, P09=10.2987, P10=3.5402, P11=3.7427, P12=167.1509, P12_agent_process=100.6844, P12_ppocr_worker_process=167.1509 | 1 |
| cavebots | Delayed `55168ddfbe844da2961577e842d66487`: 10.293s vs 10.000s | N/A | N/A | P01=0.2088, P02=0.0064, P03=0.2162, P04=0.0004, P05=0.0001, P06=0.4921, P07=0.0758, P08=3.0000, P08_processing_duration=0.0007, P09=10.2925, P10=4.5883, P11=4.8045, P12=146.5967, P12_agent_process=103.4315, P12_ppocr_worker_process=146.5967 | 1 |
| cavebots | Delayed `31cecabdb5e244559894d5db15d4545e`: 10.272s vs 10.000s | N/A | N/A | P01=0.2206, P02=0.0032, P03=0.2244, P04=0.0020, P05=0.0000, P06=0.5823, P07=0.0468, P08=1.0000, P08_processing_duration=0.0005, P09=10.2720, P10=6.9227, P11=7.1471, P12=172.6087, P12_agent_process=123.7668, P12_ppocr_worker_process=172.6087 | 1 |
| cavebots | Delayed `d6a7ab961be04262a319830c22f559e9`: 10.256s vs 10.000s | N/A | N/A | P01=0.1936, P02=0.0038, P03=0.1979, P04=0.0005, P05=0.0001, P06=0.1690, P07=0.0554, P08=3.0000, P08_processing_duration=0.0009, P09=10.2556, P10=4.5273, P11=4.7252, P12=204.8602, P12_agent_process=100.3258, P12_ppocr_worker_process=204.8602 | 1 |
| cavebots | Delayed `fd54c37910ba4f69891859d5671cb316`: 10.238s vs 10.000s | N/A | N/A | P01=0.2315, P02=0.0047, P03=0.2367, P04=0.0013, P05=0.0000, P06=0.1330, P07=0.0011, P08=2.0000, P08_processing_duration=0.0009, P09=10.2384, P10=5.9635, P11=6.2002, P12=176.9230, P12_agent_process=112.9609, P12_ppocr_worker_process=176.9230 | 1 |
| cavebots | Delayed `74a5efb75a01461ea7e6bc59786adf95`: 10.204s vs 10.000s | N/A | N/A | P01=0.1963, P02=0.0057, P03=0.2025, P04=0.0012, P05=0.0001, P06=0.6262, P07=0.0010, P08=3.0000, P08_processing_duration=0.0003, P09=10.2041, P10=4.1392, P11=4.3417, P12=166.4230, P12_agent_process=104.2035, P12_ppocr_worker_process=166.4230 | 1 |
| cavebots | Delayed `534b504d1dce47aa9057533ea570ad24`: 10.199s vs 10.000s | N/A | N/A | P01=0.1958, P02=0.0017, P03=0.1978, P04=0.0002, P05=0.0000, P06=0.2353, P07=0.0007, P08=2.0000, P08_processing_duration=0.0004, P09=10.1990, P10=7.3998, P11=7.5976, P12=187.8161, P12_agent_process=133.4745, P12_ppocr_worker_process=187.8161 | 1 |
| cavebots | Delayed `59506fcf49d040d8a35d12575f6c52b6`: 20.387s vs 10.000s | N/A | N/A | P01=0.2667, P02=0.0032, P03=0.2704, P04=0.0003, P05=0.0001, P06=0.1737, P07=0.0007, P08=3.0000, P08_processing_duration=0.0003, P09=20.3875, P10=6.3242, P11=6.5947, P12=168.2576, P12_agent_process=100.9440, P12_ppocr_worker_process=168.2576 | 1 |
| cavebots | Delayed `290e746d325448a8acd28cd1819f5478`: 20.274s vs 10.000s | N/A | N/A | P01=0.2613, P02=0.0052, P03=0.2673, P04=0.0003, P06=0.4995, P07=0.0012, P08=3.0000, P08_processing_duration=0.0003, P09=20.2745, P10=5.4797, P11=5.7470, P12=204.8925, P12_agent_process=102.7434, P12_ppocr_worker_process=204.8925 | 1 |
| cavebots | Delayed `d5f8bf32a8de46a2979e52ed97880b04`: 10.934s vs 10.000s | N/A | N/A | P01=0.1976, P02=0.0024, P03=0.8435, P04=0.0013, P05=0.0000, P06=0.6121, P07=0.0893, P08=1.0000, P08_processing_duration=0.0030, P09=10.9336, P10=4.6107, P11=5.4542, P12=173.8492, P12_agent_process=172.5225, P12_ppocr_worker_process=173.8492 | 1 |
| cavebots | Delayed `7a1a5b963cb745a1b19c98dadb03e432`: 10.780s vs 10.000s | N/A | N/A | P01=0.2244, P02=0.0027, P03=0.7793, P04=0.0003, P05=0.0000, P06=0.6297, P07=0.0005, P08=2.0000, P08_processing_duration=0.0008, P09=10.7801, P10=5.1866, P11=5.9659, P12=167.5191, P12_agent_process=117.7659, P12_ppocr_worker_process=167.5191 | 1 |
| cavebots | Delayed `5cb9e371286b4a2ba3c9f18cf3c793b5`: 10.675s vs 10.000s | N/A | N/A | P01=0.2694, P02=0.0027, P03=0.2725, P04=0.0013, P05=0.0001, P06=0.4330, P07=0.4020, P08=2.0000, P08_processing_duration=0.0006, P09=10.6753, P10=5.8570, P11=6.1295, P12=164.7953, P12_agent_process=102.8947, P12_ppocr_worker_process=164.7953 | 1 |
| cavebots | Delayed `ab72c4a4cb0e45db98274faff78eac80`: 10.668s vs 10.000s | N/A | N/A | P01=0.2266, P02=0.0041, P03=0.2311, P04=0.0003, P05=0.0001, P06=0.6265, P07=0.4363, P08=3.0000, P08_processing_duration=0.0007, P09=10.6681, P10=4.4644, P11=4.6955, P12=172.4904, P12_agent_process=164.5825, P12_ppocr_worker_process=172.4904 | 1 |
| cavebots | Delayed `20d7ab13ae0e4aab88938904bbe97d0b`: 10.637s vs 10.000s | N/A | N/A | P01=0.2041, P02=0.0040, P03=0.6365, P04=0.0003, P05=0.0001, P06=0.1220, P07=0.0005, P08=1.0000, P08_processing_duration=0.0009, P09=10.6374, P10=4.3105, P11=4.9470, P12=154.5454, P12_agent_process=151.6338, P12_ppocr_worker_process=154.5454 | 1 |
| cavebots | Delayed `49f7df05e58742109794edc1c6c0b789`: 10.634s vs 10.000s | N/A | N/A | P01=0.2507, P02=0.0043, P03=0.2554, P04=0.0003, P05=0.0001, P06=0.4634, P07=0.3783, P08=2.0000, P08_processing_duration=0.0015, P09=10.6344, P10=5.8046, P11=6.0600, P12=196.4792, P12_agent_process=125.2733, P12_ppocr_worker_process=196.4792 | 1 |
| cavebots | Delayed `2dba38f7f25441c3ba7d05533241b3ff`: 10.620s vs 10.000s | N/A | N/A | P01=0.2181, P02=0.0046, P03=0.6185, P04=0.0010, P05=0.0002, P06=0.1410, P07=0.0011, P08=1.0000, P08_processing_duration=0.0019, P09=10.6200, P10=5.8896, P11=6.5081, P12=168.6884, P12_agent_process=101.6826, P12_ppocr_worker_process=168.6884 | 1 |
| cavebots | Delayed `164cc99cb9884b34b211d6bf2e15a592`: 10.559s vs 10.000s | N/A | N/A | P01=0.2322, P02=0.0046, P03=0.5571, P04=0.0003, P05=0.0000, P06=0.3559, P07=0.0012, P08=3.0000, P08_processing_duration=0.0008, P09=10.5590, P10=5.5311, P11=6.0882, P12=172.7409, P12_agent_process=107.8039, P12_ppocr_worker_process=172.7409 | 1 |
| cavebots | Delayed `3904fc7329bb457d855f97a4e5e81a3b`: 10.543s vs 10.000s | N/A | N/A | P01=0.2022, P02=0.0030, P03=0.2055, P04=0.0003, P05=0.0000, P06=0.5777, P07=0.3362, P08=2.0000, P08_processing_duration=0.0008, P09=10.5426, P10=4.5513, P11=4.7568, P12=188.6191, P12_agent_process=101.4576, P12_ppocr_worker_process=188.6191 | 1 |
| cavebots | Delayed `d1c10a5105b4477e969f62ba16897938`: 10.392s vs 10.000s | N/A | N/A | P01=0.1955, P02=0.0030, P03=0.1989, P04=0.0022, P05=0.0001, P06=0.4730, P07=0.1926, P08=3.0000, P08_processing_duration=0.0004, P09=10.3919, P10=5.4463, P11=5.6451, P12=185.1988, P12_agent_process=177.7030, P12_ppocr_worker_process=185.1988 | 1 |
| cavebots | Delayed `e8e0c334e43e4acfaf26c467eeb374c4`: 10.332s vs 10.000s | N/A | N/A | P01=0.2202, P02=0.0019, P03=0.2233, P04=0.0008, P05=0.0001, P06=0.4962, P07=0.1082, P08=3.0000, P08_processing_duration=0.0013, P09=10.3320, P10=3.8612, P11=4.0844, P12=159.2645, P12_agent_process=103.4491, P12_ppocr_worker_process=159.2645 | 1 |
| cavebots | Delayed `3faace9ef1b041a1bbb1107f091733c1`: 10.327s vs 10.000s | N/A | N/A | P01=0.2527, P02=0.0047, P03=0.2577, P04=0.0003, P05=0.0001, P06=0.2160, P07=0.0677, P08=2.0000, P08_processing_duration=0.0008, P09=10.3272, P10=5.5643, P11=5.8221, P12=190.5652, P12_agent_process=165.6879, P12_ppocr_worker_process=190.5652 | 1 |
| cavebots | Delayed `48d101294e0748c39a0f41dc9cad82cc`: 10.316s vs 10.000s | N/A | N/A | P01=0.2545, P02=0.0071, P03=0.2621, P04=0.0003, P05=0.0001, P06=0.1408, P07=0.0528, P08=2.0000, P08_processing_duration=0.0005, P09=10.3156, P10=5.5576, P11=5.8197, P12=161.1717, P12_agent_process=100.7642, P12_ppocr_worker_process=161.1717 | 1 |
| cavebots | Delayed `efcd657c72f3478f9cf43f49d0828945`: 10.298s vs 10.000s | N/A | N/A | P01=0.1945, P02=0.0022, P03=0.2957, P04=0.0013, P05=0.0001, P06=0.1316, P07=0.0016, P08=2.0000, P08_processing_duration=0.0003, P09=10.2978, P10=3.9499, P11=4.2456, P12=169.8149, P12_agent_process=187.5820, P12_ppocr_worker_process=169.8149 | 1 |
| cavebots | Delayed `db2d056c419d41548606616226f10b07`: 10.293s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0006, P03=0.0294, P04=0.0000, P05=0.0000, P06=0.1072, P07=0.0000, P08=1.0000, P08_processing_duration=0.0002, P09=10.2929, P10=1.0474, P11=1.0769, P12=157.7884, P12_agent_process=215.7610, P12_ppocr_worker_process=157.7884 | 1 |
| cavebots | Delayed `7b66598bf5f246be951f056a090917ce`: 10.262s vs 10.000s | N/A | N/A | P01=0.2512, P02=0.0056, P03=0.2583, P04=0.0014, P05=0.0001, P06=0.1391, P07=0.0032, P08=2.0000, P08_processing_duration=0.0009, P09=10.2620, P10=3.9042, P11=4.1624, P12=158.7203, P12_agent_process=100.9432, P12_ppocr_worker_process=158.7203 | 1 |
| cavebots | Delayed `feec274365c84d23bf81a2c20b96ec90`: 10.255s vs 10.000s | N/A | N/A | P01=0.2260, P02=0.0044, P03=0.2309, P04=0.0002, P05=0.0000, P06=0.4920, P07=0.0230, P08=3.0000, P08_processing_duration=0.0003, P09=10.2546, P10=4.4685, P11=4.6995, P12=166.4064, P12_agent_process=102.6108, P12_ppocr_worker_process=166.4064 | 1 |
| cavebots | Delayed `b2101bfc540f4ef6bb10f2a7e7b65e2a`: 10.250s vs 10.000s | N/A | N/A | P01=0.2350, P02=0.0037, P03=0.2392, P04=0.0003, P05=0.0001, P06=0.6319, P07=0.0085, P08=2.0000, P08_processing_duration=0.0007, P09=10.2501, P10=4.7725, P11=5.0117, P12=152.7943, P12_agent_process=154.5241, P12_ppocr_worker_process=152.7943 | 1 |
| cavebots | Delayed `aaa41838c88446d58f7e8dd1fdea3c57`: 10.250s vs 10.000s | N/A | N/A | P01=0.2283, P02=0.0036, P03=0.2457, P04=0.0006, P05=0.0000, P06=0.1443, P07=0.0032, P08=2.0000, P08_processing_duration=0.0004, P09=10.2497, P10=3.9946, P11=4.2404, P12=170.4854, P12_agent_process=100.8670, P12_ppocr_worker_process=170.4854 | 1 |
| cavebots | Delayed `5efd4f1f40174db0aa32229f6fdee99a`: 10.234s vs 10.000s | N/A | N/A | P01=0.2254, P02=0.0066, P03=0.2325, P04=0.0003, P05=0.0000, P06=0.2393, P07=0.0011, P08=1.0000, P08_processing_duration=0.0004, P09=10.2342, P10=5.7908, P11=6.0233, P12=179.1828, P12_agent_process=143.5893, P12_ppocr_worker_process=179.1828 | 1 |
| cavebots | Delayed `8c9067d14d7f4b6cb7ddef4226d82dfa`: 10.231s vs 10.000s | N/A | N/A | P01=0.2250, P02=0.0034, P03=0.2298, P04=0.0003, P05=0.0001, P06=0.5076, P07=0.0012, P08=1.0000, P08_processing_duration=0.0001, P09=10.2314, P10=3.8541, P11=4.0839, P12=142.1259, P12_agent_process=103.9533, P12_ppocr_worker_process=142.1259 | 1 |
| cavebots | Delayed `0ee2ceccfc264977a563c928d8f0b80a`: 10.209s vs 10.000s | N/A | N/A | P01=0.1997, P02=0.0049, P03=0.2051, P04=0.0004, P05=0.0001, P06=0.5047, P07=0.0025, P08=2.0000, P08_processing_duration=0.0003, P09=10.2087, P10=4.0571, P11=4.2622, P12=183.4934, P12_agent_process=173.9427, P12_ppocr_worker_process=183.4934 | 1 |
| cavebots | Delayed `5c5911e3c5fe40a5a24465629a01f7a4`: 10.167s vs 10.000s | N/A | N/A | P01=0.1672, P02=0.0017, P03=0.1695, P04=0.0010, P05=0.0000, P06=0.5519, P07=0.0326, P08=3.0000, P08_processing_duration=0.0004, P09=10.1666, P10=4.8219, P11=4.9914, P12=163.7817, P12_agent_process=114.6752, P12_ppocr_worker_process=163.7817 | 1 |
| cavebots | Delayed `2b425788166b45d6b36a154757e371e7`: 11.298s vs 10.000s | N/A | N/A | P01=0.1468, P02=0.0015, P03=0.1515, P04=0.0002, P05=0.0001, P06=0.5419, P07=0.0834, P08=3.0000, P08_processing_duration=0.0007, P09=11.2984, P10=5.7632, P11=5.9147, P12=159.5860, P12_agent_process=119.2311, P12_ppocr_worker_process=159.5860 | 1 |
| cavebots | Delayed `10187debfcb54699b834a61accad64ba`: 10.829s vs 10.000s | N/A | N/A | P01=0.2321, P02=0.0017, P03=0.6859, P04=0.0002, P05=0.0001, P06=0.3841, P07=0.1430, P08=2.0000, P08_processing_duration=0.0011, P09=10.8293, P10=4.2248, P11=4.9107, P12=154.0043, P12_agent_process=179.1524, P12_ppocr_worker_process=154.0043 | 1 |
| cavebots | Delayed `4a1d0edf82fd4cf5884fce036d75cced`: 10.809s vs 10.000s | N/A | N/A | P01=0.2222, P02=0.0033, P03=0.2257, P04=0.0002, P06=0.6444, P07=0.5833, P08=2.0000, P08_processing_duration=0.0006, P09=10.8095, P12=162.4996, P12_agent_process=119.7235, P12_ppocr_worker_process=162.4996 | 1 |
| cavebots | Delayed `73ef4e16efdb4adc882976efed74d79b`: 10.772s vs 10.000s | N/A | N/A | P01=0.2025, P02=0.0025, P03=0.7689, P04=0.0003, P05=0.0000, P06=0.5876, P07=0.0011, P08=1.0000, P08_processing_duration=0.0010, P09=10.7719, P10=5.7928, P11=6.5617, P12=160.8054, P12_agent_process=175.8836, P12_ppocr_worker_process=160.8054 | 1 |
| cavebots | Delayed `918bbf301f1c43ffa340cfc247d87f68`: 10.744s vs 10.000s | N/A | N/A | P01=0.2243, P02=0.0058, P03=0.7420, P04=0.0016, P05=0.0001, P06=0.5340, P07=0.0011, P08=1.0000, P08_processing_duration=0.0008, P09=10.7437, P10=4.5738, P11=5.3158, P12=162.9503, P12_agent_process=168.3080, P12_ppocr_worker_process=162.9503 | 1 |
| cavebots | Delayed `4f097923cfa54e49853e3925a84303ca`: 10.685s vs 10.000s | N/A | N/A | P01=0.2109, P02=0.0070, P03=0.2184, P04=0.0014, P05=0.0000, P06=0.5311, P07=0.4664, P08=1.0000, P08_processing_duration=0.0005, P09=10.6855, P10=5.4691, P11=5.6875, P12=156.3025, P12_agent_process=114.1551, P12_ppocr_worker_process=156.3025 | 1 |
| cavebots | Delayed `b237d51ed30d4817b3bb4aeea167f63f`: 10.675s vs 10.000s | N/A | N/A | P01=0.1948, P02=0.0042, P03=0.6730, P04=0.0012, P05=0.0001, P06=0.5317, P07=0.0012, P08=3.0000, P08_processing_duration=0.0004, P09=10.6746, P10=4.0579, P11=4.7309, P12=160.9064, P12_agent_process=124.5878, P12_ppocr_worker_process=160.9064 | 1 |
| cavebots | Delayed `396b9ea32522426fa5275e6b6d903419`: 10.627s vs 10.000s | N/A | N/A | P01=0.2048, P02=0.0031, P03=0.2084, P04=0.0003, P05=0.0001, P06=0.5775, P07=0.4185, P08=2.0000, P08_processing_duration=0.0011, P09=10.6274, P10=5.8788, P11=6.0872, P12=161.3741, P12_agent_process=176.1941, P12_ppocr_worker_process=161.3741 | 1 |
| cavebots | Delayed `80e635ac21c54adca990f25122e89ec6`: 10.620s vs 10.000s | N/A | N/A | P01=0.2262, P02=0.0030, P03=0.6192, P04=0.0003, P05=0.0000, P06=0.5243, P07=0.0006, P08=2.0000, P08_processing_duration=0.0007, P09=10.6204, P10=4.1431, P11=4.7623, P12=162.3016, P12_agent_process=103.8037, P12_ppocr_worker_process=162.3016 | 1 |
| cavebots | Delayed `c6f6370b25244456a8e1c20fc3e8d39e`: 10.532s vs 10.000s | N/A | N/A | P01=0.2365, P02=0.0023, P03=0.2391, P04=0.0005, P05=0.0001, P06=0.5000, P07=0.2925, P08=2.0000, P08_processing_duration=0.0020, P09=10.5321, P10=4.7427, P11=4.9818, P12=166.7677, P12_agent_process=102.8554, P12_ppocr_worker_process=166.7677 | 1 |
| cavebots | Delayed `52aa2bed08be45ae99bbf17b3fc1f2eb`: 10.493s vs 10.000s | N/A | N/A | P01=0.2603, P02=0.0032, P03=0.2640, P04=0.0003, P05=0.0001, P06=0.5072, P07=0.2276, P08=3.0000, P08_processing_duration=0.0004, P09=10.4929, P10=6.0946, P11=6.3586, P12=151.6701, P12_agent_process=136.8697, P12_ppocr_worker_process=151.6701 | 1 |
| cavebots | Delayed `195f180f5b5849efa164ae05ce230f53`: 10.457s vs 10.000s | N/A | N/A | P01=0.2494, P02=0.0036, P03=0.2535, P04=0.0004, P05=0.0001, P06=0.6414, P07=0.2036, P08=2.0000, P08_processing_duration=0.0001, P09=10.4575, P10=7.6820, P11=7.9355, P12=168.7770, P12_agent_process=117.6983, P12_ppocr_worker_process=168.7770 | 1 |
| cavebots | Delayed `0cd8cfbf85414be5b5e5dfac54edcd5d`: 10.437s vs 10.000s | N/A | N/A | P01=0.2035, P02=0.0034, P03=0.2072, P04=0.0016, P06=0.5549, P07=0.2297, P08=2.0000, P08_processing_duration=0.0002, P09=10.4374, P10=3.2102, P11=3.4174, P12=169.9757, P12_agent_process=102.7244, P12_ppocr_worker_process=169.9757 | 1 |
| cavebots | Delayed `823782030be448828878d50fcf335e19`: 10.413s vs 10.000s | N/A | N/A | P01=0.1986, P02=0.0066, P03=0.2057, P04=0.0004, P05=0.0001, P06=0.6017, P07=0.2046, P08=3.0000, P08_processing_duration=0.0009, P09=10.4134, P10=5.0771, P11=5.2829, P12=166.2594, P12_agent_process=117.7686, P12_ppocr_worker_process=166.2594 | 1 |
| cavebots | Delayed `7304174a705948d5948f2862a0ba0434`: 10.395s vs 10.000s | N/A | N/A | P01=0.2208, P02=0.0021, P03=0.3924, P04=0.0002, P05=0.0000, P06=0.1870, P07=0.0017, P08=3.0000, P08_processing_duration=0.0009, P09=10.3945, P10=5.1529, P11=5.5453, P12=192.1037, P12_agent_process=142.8024, P12_ppocr_worker_process=192.1037 | 1 |
| cavebots | Delayed `cb88984672554ad98bf0a5ff1f37433d`: 10.381s vs 10.000s | N/A | N/A | P01=0.2227, P02=0.0020, P03=0.2250, P04=0.0012, P05=0.0001, P06=0.5144, P07=0.1550, P08=2.0000, P08_processing_duration=0.0008, P09=10.3807, P10=4.0783, P11=4.3032, P12=147.8917, P12_agent_process=115.7985, P12_ppocr_worker_process=147.8917 | 1 |
| cavebots | Delayed `f77a75dd387a4c2ab75b7f4a6f2a3b4d`: 10.310s vs 10.000s | N/A | N/A | P01=0.2208, P02=0.0039, P03=0.2251, P04=0.0013, P05=0.0001, P06=0.5185, P07=0.0843, P08=3.0000, P08_processing_duration=0.0004, P09=10.3100, P10=6.2530, P11=6.4782, P12=174.2390, P12_agent_process=103.6246, P12_ppocr_worker_process=174.2390 | 1 |
| cavebots | Delayed `09f5be90723641c1bb36a67f075d44a3`: 10.309s vs 10.000s | N/A | N/A | P01=0.1941, P02=0.0033, P03=0.1977, P04=0.0003, P05=0.0001, P06=0.5910, P07=0.1112, P08=1.0000, P08_processing_duration=0.0003, P09=10.3094, P10=3.8525, P11=4.0502, P12=166.1080, P12_agent_process=176.2261, P12_ppocr_worker_process=166.1080 | 1 |
| cavebots | Delayed `98f5d658806046a6847f3e8a35a9857c`: 10.302s vs 10.000s | N/A | N/A | P01=0.2468, P02=0.0078, P03=0.2563, P04=0.0003, P05=0.0000, P06=0.1364, P07=0.0450, P08=1.0000, P08_processing_duration=0.0006, P09=10.3017, P10=5.9379, P11=6.1942, P12=161.1832, P12_agent_process=177.0190, P12_ppocr_worker_process=161.1832 | 1 |
| cavebots | Delayed `b8d90574a3c64cb082757f67cf8ad5a8`: 10.290s vs 10.000s | N/A | N/A | P01=0.1696, P02=0.0028, P03=0.2884, P04=0.0012, P05=0.0000, P06=0.1258, P07=0.0009, P08=3.0000, P08_processing_duration=0.0008, P09=10.2897, P10=7.4023, P11=7.6907, P12=167.6488, P12_agent_process=156.2532, P12_ppocr_worker_process=167.6488 | 1 |
| cavebots | Delayed `6bd00566ad8544ada28e5967df58e269`: 10.288s vs 10.000s | N/A | N/A | P01=0.2029, P02=0.0028, P03=0.2059, P04=0.0012, P05=0.0003, P06=0.5885, P07=0.0793, P08=2.0000, P08_processing_duration=0.0004, P09=10.2885, P10=6.3785, P11=6.5844, P12=162.7162, P12_agent_process=101.9807, P12_ppocr_worker_process=162.7162 | 1 |
| cavebots | Delayed `0a42ded292214c928697c0b08d456d33`: 10.276s vs 10.000s | N/A | N/A | P01=0.2374, P02=0.0019, P03=0.2737, P04=0.0003, P05=0.0000, P06=0.5962, P07=0.0017, P08=3.0000, P08_processing_duration=0.0009, P09=10.2758, P10=5.3429, P11=5.6166, P12=155.9943, P12_agent_process=137.9383, P12_ppocr_worker_process=155.9943 | 1 |
| cavebots | Delayed `d36ed8682a0d46d7832589187ada520c`: 10.268s vs 10.000s | N/A | N/A | P01=0.2641, P02=0.0021, P03=0.2667, P04=0.0012, P05=0.0001, P06=0.5166, P07=0.0004, P08=2.0000, P08_processing_duration=0.0007, P09=10.2676, P10=5.5137, P11=5.7804, P12=168.7871, P12_agent_process=102.1279, P12_ppocr_worker_process=168.7871 | 1 |
| cavebots | Delayed `27b7380b53864d4fb57dcef28db5a0eb`: 10.247s vs 10.000s | N/A | N/A | P01=0.2376, P02=0.0078, P03=0.2459, P04=0.0003, P06=0.1195, P07=0.0007, P08=3.0000, P08_processing_duration=0.0007, P09=10.2473, P10=5.8397, P11=6.0856, P12=193.4857, P12_agent_process=103.8350, P12_ppocr_worker_process=193.4857 | 1 |
| cavebots | Delayed `61bd9f4af8ec4bb7bf4a9cae7d70a96d`: 10.244s vs 10.000s | N/A | N/A | P01=0.0953, P02=0.0016, P03=0.4504, P04=0.0002, P05=0.0000, P06=0.4011, P07=0.0005, P08=2.0000, P08_processing_duration=0.0012, P09=10.2442, P10=5.8889, P11=6.3393, P12=169.7125, P12_agent_process=101.1586, P12_ppocr_worker_process=169.7125 | 1 |
| cavebots | Delayed `448f32585577446cae3702104247cc73`: 10.238s vs 10.000s | N/A | N/A | P01=0.2295, P02=0.0064, P03=0.2362, P04=0.0004, P05=0.0001, P06=0.5170, P07=0.0010, P08=3.0000, P08_processing_duration=0.0003, P09=10.2380, P10=5.5823, P11=5.8185, P12=171.5014, P12_agent_process=155.3252, P12_ppocr_worker_process=171.5014 | 1 |
| cavebots | Delayed `6f1cd5fefc1e4dc69ca52c67166217c4`: 10.238s vs 10.000s | N/A | N/A | P01=0.2313, P02=0.0054, P03=0.2371, P04=0.0003, P05=0.0000, P06=0.1050, P07=0.0004, P08=1.0000, P08_processing_duration=0.0004, P09=10.2379, P10=4.5879, P11=4.8250, P12=185.4640, P12_agent_process=100.7620, P12_ppocr_worker_process=185.4640 | 1 |
| cavebots | Delayed `b994448cfa294ee1b9f469d568d01654`: 10.225s vs 10.000s | N/A | N/A | P01=0.2194, P02=0.0032, P03=0.2230, P04=0.0014, P05=0.0001, P06=0.6323, P07=0.0016, P08=1.0000, P08_processing_duration=0.0007, P09=10.2252, P10=5.7141, P11=5.9370, P12=168.7754, P12_agent_process=116.7907, P12_ppocr_worker_process=168.7754 | 1 |
| cavebots | Delayed `26fbe407af8d4222afbe39dd9487ffe6`: 10.202s vs 10.000s | N/A | N/A | P01=0.1960, P02=0.0043, P03=0.2006, P04=0.0017, P05=0.0001, P06=0.1163, P07=0.0006, P08=1.0000, P08_processing_duration=0.0011, P09=10.2018, P10=5.4947, P11=5.6953, P12=158.5751, P12_agent_process=100.1502, P12_ppocr_worker_process=158.5751 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 12172 | 0 | 12172 | 0 |
