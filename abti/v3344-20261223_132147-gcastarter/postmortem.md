# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Three 300-s runs ended with final evaluator scores 98 (normalized 0.275), 63 (0.2567), and 152 (0.2533); these are distinct from observed peaks of 165, 154, and 152. Each run had a score reset after an apparent defeat/restart, and none reached the 600-second win condition. Gameplay spent many actions on repeated digging, movement, and camera scrolling; resource/build progress was limited. Physical actions were mostly confirmed, but action outcomes were not formally assessed, so specific action effectiveness remains uncertain. The third-run screenshots show Core/tunnel position changing and the Core out in the green area late in the run, but pixels alone do not prove which actions caused that movement.
Evidence: v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots, gga-1:cavebots:4, gga-1:cavebots:2060, gga-1:cavebots:3676, gga-1:cavebots:5992, gga-1:cavebots:5988

#### Recovery

Start count is zero in all runs; each has two confirmed restarts in runs 1–2 and one in run 3, averaging about 3.5–3.9 seconds. Restarting was operationally effective at resuming play, but not at preserving the prior best battle: score restarted from zero/low values and the overall evaluator score stayed at the run’s best. The traces do not provide confirmed start-duration data. Likely opportunity: avoid premature resets and resume promptly after defeat, but exact defeat timing/cause is uncertain.
Evidence: v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots

#### Execution

Execution reliability was generally high: runs 1–2 report 246/250 completed verified steps and run 3 reports 238 completed, with no validation or execution failures. Repeated fixed-position left-click digging and right-click movement/camera actions recur, including long repeated-action bursts; these patterns were often followed by OCR such as “Unreachable block,” “Outer block (indestructible),” or “Error: can't dig here.” Those messages support ineffective targeting in at least some instances, but do not classify every repeated action. There were also long idle/low-input intervals. One positive trace: run 3 records Energy increasing and a Harvester collecting iron, but resource and score attribution to individual actions is not established.
Evidence: v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots, gga-1:cavebots:1376, gga-1:cavebots:5292, gga-1:cavebots:5996, gga-1:cavebots:3920

#### Strategic LLM

Runs 1–2 had only two strategic requests each and no findings; run 2 also had one HTTP 502 failure. Run 3 produced 29 responses/findings from 31 requests, but response latency averaged about 5 seconds and correlated executions followed source observations by a median 8.36 seconds; 12 spatial recommendations were marked stale and 58 uncertain. Recommendations repeatedly tried to dig at guessed coordinates and often followed “Unreachable block” or “can't dig here” messages, indicating weak position/state grounding. Run 3 did eventually recommend a generator, turret, factory and Core movement, but these occurred late (about 218–260 seconds), with no demonstrated survival benefit. Contribution to score is unproven.
Evidence: v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots, gga-1:cavebots:1376, gga-1:cavebots:5292, gga-1:cavebots:3920, gga-1:cavebots:5196

#### OCR

OCR recognized 3,079–3,976 text regions per run, but zero failure messages were detected by the failure classifier and zero regions were strategically classified. This does not establish that runtime control ignored OCR. Supplied OCR includes actionable “Unreachable block,” “Outer block (indestructible),” “Error: can't dig here,” “Core [HP:43%],” and “Harvester / Collects iron resources” text. These cues were not consistently reflected in later plans; uncertainty remains because OCR classification coverage is incomplete and errors may be transient.
Evidence: v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots, gga-1:cavebots:2076, gga-1:cavebots:1376, gga-1:cavebots:5292, gga-1:cavebots:5996, gga-1:cavebots:3920

#### Memory

Run 3 retained a sequence of prior findings and execution history, including repeated unreachable/indestructible-block failures and resource counts. However, findings repeatedly mislocalized the Core and proposed similar guessed dig coordinates; memory did not reliably prevent repeating failed targeting. Run 1 memory noted the need for adjacent blocks, but no confirmed persistent strategic memory is supplied for runs 1–2. Useful retained memory existed, yet its operational value was limited; whether runtime learning occurred is unknown.
Evidence: v3344-20261223_132147-gcastarter_r03_01_cavebots, gga-1:cavebots:1376, gga-1:cavebots:5996, gga-1:cavebots:3920

#### Prioritized recommendations

1. Replace guessed/repeated dig coordinates with a closed-loop action policy: re-localize Core and tunnel from current frame, hover for contextual hint, click only a confirmed diggable adjacent block, then verify the tooltip/resource/state before repeating. Stop immediately on unreachable, indestructible, or can't-dig feedback. (evidence: gga-1:cavebots:1376, gga-1:cavebots:5292, gga-1:cavebots:5996, v3344-20261223_132147-gcastarter_r03_01_cavebots)
2. Prioritize an early economy-and-defense sequence once reachable resources/build sites are verified: build generators, then turrets and bot factories; avoid spending most of the battle on exploratory digging or camera movement. The current traces do not prove which build order is optimal, so validate alternatives across runs. (evidence: v3344-20261223_132147-gcastarter_r03_01_cavebots, gga-1:cavebots:3920, gga-1:cavebots:5196)
3. Make strategic responses more timely and state-grounded: use current screenshots rather than stale frames, act on high-confidence critical OCR, and avoid chaining multiple scripts from uncertain coordinates. Investigate the run-2 502 and run-3 response/execution delay before increasing recommendation frequency. (evidence: v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots)
4. Add outcome review for representative actions and restart decisions: assess confirmed physical execution alongside score, Core health, resource deltas, and before/after frames. Current zero formal outcome assessments prevent dependable ranking of action scripts; this is an evidence gap, not proof that runtime reward attribution or learning was absent. (evidence: v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Score observability is incomplete: all episodes report zero score-value records even though the benchmark evaluator supplies score progressions. Add a unified score stream so decisions can be tied to reward changes (CaveBots benchmark scoring records; deterministic metrics).
- Outcome/OCR assessment is not operationalized: zero formal A03 outcome classifications and thousands of OCR regions awaiting strategic assessment leave the postmortem blind to action success and critical feedback. This does not prove runtime reward attribution, learning, or OCR use was absent (CaveBots deterministic metrics; assessment evidence v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots).
- The harness allowed stale, uncertain spatial advice to execute: among correlated recommendations, only 3/73 were marked not-spatial, 12 stale, and 58 uncertain; source-to-execution median was 8.36 s. Require fresh-frame validation before spatial scripts (CaveBots deterministic metrics).
- Strategic scheduling has long-tail delays and occasional missed/failed work: two episodes had severe request intervals of 28.3 s and 74.7 s, and another had an unanswered request plus an HTTP 502. Add bounded retries, deadline-aware cancellation, and latency/error reporting (CaveBots deterministic metrics).

### Game-specific problems

- CaveBots scores plateaued well below the 600-second win condition: final evaluator scores were 98/0.275, 63/0.2567, and 152/0.2533; observed peaks were 165, 154, and 152 respectively. Do not treat peaks or finals as a benchmark best, which was not supplied (benchmark_results; assessment evidence v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots).
- Repeated fixed-coordinate digging and guessed Core-relative targets produced OCR feedback including unreachable, indestructible, and can't-dig messages; the controller did not reliably incorporate these into later plans. This supports targeting failures, not a conclusion that every repeated action failed (assessment evidence gga-1:cavebots:1376, gga-1:cavebots:5292, gga-1:cavebots:5996, gga-1:cavebots:3920).
- Runs 1–2 restarted after score resets and run 3 also restarted; restarts resumed play in about 3.5–3.9 seconds but did not preserve the pre-reset score. Their exact trigger/cause is uncertain (benchmark_results; assessment evidence v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots).
- Economy and defense development was limited, with generator/turret/factory recommendations arriving late and no demonstrated survival benefit. Run 3 shows some Energy and iron collection, but action-to-resource causality is unproven (assessment evidence gga-1:cavebots:3920, gga-1:cavebots:5196).

### Transferable gameplay knowledge

- Keep physical-input reliability separate from gameplay effectiveness: most actions were confirmed and verified, yet score outcomes and action-level effects remain uncertain (CaveBots deterministic metrics).
- Use contextual UI text as an actionable affordance: the trace includes instructions such as “RMB to move here,” area/resource labels, and “Harvester / Collects iron resources.” Test these cues against subsequent state changes rather than assuming a click worked (assessment evidence gga-1:cavebots:2076, gga-1:cavebots:3920).
- Resource/health indicators and short before/after checks can guide closed-loop play; energy rose in some intervals, but indicators alone do not establish which action caused the increase (assessment evidence gga-1:cavebots:5992, gga-1:cavebots:5988).

### Script consolidation decisions

- Consolidate the many near-duplicate dig scripts into a small parameterized, state-aware dig primitive; do not promote coordinate variants based on selection count alone. The registered set contained 96 proposals, including multiple near-identical targets, while selected counts varied and did not certify success (CaveBots deterministic metrics).
- Keep distinct primitives for verified movement, resource interaction, and construction; sequence them only with fresh visual preconditions and post-action checks. Retire or quarantine scripts that repeat targets after unreachable/indestructible feedback (assessment evidence gga-1:cavebots:1376, gga-1:cavebots:5292, gga-1:cavebots:5996).

### Prioritized recommendations

- P1 — Improve CaveBots score via a closed-loop target policy: relocalize Core/tunnel, confirm an adjacent diggable tile from current visual/contextual evidence, execute once, verify, and blacklist or re-evaluate failed targets. This directly addresses repeated unreachable/indestructible feedback (assessment evidence gga-1:cavebots:1376, gga-1:cavebots:5292, gga-1:cavebots:5996).
- P2 — Test an early economy/defense build sequence after verifying reachable sites and resources; compare alternatives across runs rather than assuming a generator-first order is optimal. The current runs spent substantial time on exploratory digging and late construction, without evidence that the proposed builds improved survival (assessment evidence gga-1:cavebots:3920, gga-1:cavebots:5196).
- P3 — Gate spatial scripts on current-frame freshness and confidence, and shorten recommendation-to-action delay. Stale/uncertain recommendations and an 8.36-second median source-to-execution delay make guessed coordinates especially risky (CaveBots deterministic metrics).
- P4 — Add evidence instrumentation and outcome review: join evaluator score, health/resources, OCR feedback, and before/after screenshots to representative verified actions and restart decisions. Treat zero formal A03 classifications as a measurement gap, not proof runtime learning or reward attribution was absent (CaveBots deterministic metrics; assessment evidence v3344-20261223_132147-gcastarter_r01_01_cavebots, v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots).
- P5 — Harden strategic request scheduling with deadlines, bounded retries, and 502 recovery; prioritize current-state tactical feedback over low-confidence delayed plans (CaveBots deterministic metrics; assessment evidence v3344-20261223_132147-gcastarter_r02_01_cavebots, v3344-20261223_132147-gcastarter_r03_01_cavebots).

## Deterministic evidence and metrics

## cavebots — v3344-20261223_132147-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 98.0; highest observed evaluator sample: 165.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 29 change(s) across Energy, Stone: 28 increased and 1 decreased; maximum values changed in 0 reading(s); 29 change(s) overlap verified script executions. Progress attribution: 1 passive, 13 action-associated, and 15 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 3096; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 3096.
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

- Average findings length: unavailable across 0 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3344-20261223_132147-gcastarter_r02_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 63.0; highest observed evaluator sample: 154.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 33 change(s) across Energy, Iron, Stone: 30 increased and 3 decreased; maximum values changed in 0 reading(s); 33 change(s) overlap verified script executions. Progress attribution: 0 passive, 14 action-associated, and 19 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 3079; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 3079.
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

- Average findings length: unavailable across 0 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3344-20261223_132147-gcastarter_r03_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 152.0; highest observed evaluator sample: 152.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 31 change(s) across Energy, Iron: 30 increased and 1 decreased; maximum values changed in 0 reading(s); 29 change(s) overlap verified script executions. Progress attribution: 2 passive, 16 action-associated, and 13 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 3976; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 3976.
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

- Average findings length: 80.0 words across 29 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 3.70s | 3.70s | 5 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 1495 | 0 | 2846 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/706 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 717/732 (98.0%) | 706/732 (96.4%) | 0/732 (0.0%) | 674/732 (92.1%) | 528/732 (72.1%) | 314/732 (42.9%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 706 | 0 | 0 | 0 | 0 | 0 | 0/706 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 73 | 6.26s / 9.05s | 1.75s / 4.57s | 8.36s / 10.61s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 12 | 58 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2267 | 0.2585 | 0.2611 | 35 |
| cavebots | Strategic prompt construction (P02) | 0.0038 | 0.0057 | 0.0060 | 35 |
| cavebots | Scheduled to inference submission (P03) | 0.2334 | 0.6223 | 0.6262 | 35 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0019 | 0.0056 | 1495 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 33 |
| cavebots | Gameplay callback duration (P06) | 0.2227 | 0.6157 | 0.8439 | 1495 |
| cavebots | Event loop scheduling delay (P07) | 0.0014 | 0.5076 | 0.5193 | 35 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 1495 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0015 | 0.0057 | 1495 |
| cavebots | Strategic request interval (P09) | 10.4075 | 28.3027 | 74.7409 | 32 |
| cavebots | Strategic inference duration (P10) | 4.9962 | 7.3253 | 7.8469 | 34 |
| cavebots | Total strategic request duration (P11) | 5.2045 | 7.5826 | 8.1049 | 34 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 160.8942 | 202.7893 | 269.9016 | 2924 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.6022 | 196.4286 | 269.9016 | 1495 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 177.0170 | 210.0828 | 255.0709 | 1429 |
| cavebots | Delayed strategic requests | N/A | N/A | 32 | 32 |
| cavebots | Delayed `b26787d5240c4a7283f388363cf53e93`: 28.303s vs 10.000s | N/A | N/A | P01=0.0241, P02=0.0003, P03=0.0256, P04=0.0000, P05=0.0000, P06=0.1303, P07=0.0000, P08=2.0000, P08_processing_duration=0.0001, P09=28.3027, P10=1.0467, P11=1.0722, P12=166.8425, P12_agent_process=100.7848, P12_ppocr_worker_process=166.8425 | 1 |
| cavebots | Delayed `bdde7a15dd74459bae23bbf7466a4af6`: 74.741s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0001, P03=0.0274, P04=0.0000, P05=0.0000, P06=0.1445, P07=0.0000, P08=2.0000, P08_processing_duration=0.0002, P09=74.7409, P10=0.7494, P11=0.7767, P12=158.3885, P12_agent_process=100.5260, P12_ppocr_worker_process=158.3885 | 1 |
| cavebots | Delayed `91890de19d364faa977e5765c1740568`: 11.699s vs 10.000s | N/A | N/A | P01=0.1446, P02=0.0017, P03=0.1490, P04=0.0003, P05=0.0001, P06=0.1151, P07=0.0009, P08=3.0000, P08_processing_duration=0.0009, P09=11.6987, P10=5.0596, P11=5.2086, P12=190.4923, P12_agent_process=120.0835, P12_ppocr_worker_process=190.4923 | 1 |
| cavebots | Delayed `b23d77d93ee84ea39a7709899bdb2205`: 10.773s vs 10.000s | N/A | N/A | P01=0.2480, P02=0.0041, P03=0.2526, P04=0.0003, P05=0.0000, P06=0.5614, P07=0.5193, P08=1.0000, P08_processing_duration=0.0008, P09=10.7728, P10=3.6210, P11=3.8737, P12=178.6868, P12_agent_process=120.1824, P12_ppocr_worker_process=178.6868 | 1 |
| cavebots | Delayed `4b52263c00034254b7f17ad45006584f`: 10.753s vs 10.000s | N/A | N/A | P01=0.2387, P02=0.0056, P03=0.2449, P04=0.0003, P05=0.0000, P06=0.6230, P07=0.5076, P08=3.0000, P08_processing_duration=0.0009, P09=10.7530, P10=4.4069, P11=4.6517, P12=152.4587, P12_agent_process=161.0883, P12_ppocr_worker_process=152.4587 | 1 |
| cavebots | Delayed `959ae5f8bc9c4aceac76a918f086a90b`: 10.730s vs 10.000s | N/A | N/A | P01=0.2420, P02=0.0024, P03=0.2448, P04=0.0012, P05=0.0001, P06=0.5012, P07=0.4846, P08=2.0000, P08_processing_duration=0.0003, P09=10.7300, P10=5.4281, P11=5.6729, P12=166.1686, P12_agent_process=102.2452, P12_ppocr_worker_process=166.1686 | 1 |
| cavebots | Delayed `6a2da120004a42d581132331ccfb63e8`: 10.672s vs 10.000s | N/A | N/A | P01=0.2248, P02=0.0057, P03=0.2308, P04=0.0003, P05=0.0000, P06=0.5800, P07=0.4409, P08=3.0000, P08_processing_duration=0.0013, P09=10.6724, P10=4.6005, P11=4.8313, P12=170.5436, P12_agent_process=118.3678, P12_ppocr_worker_process=170.5436 | 1 |
| cavebots | Delayed `8064f7295d474202b5059c1e0100479a`: 10.628s vs 10.000s | N/A | N/A | P01=0.2354, P02=0.0050, P03=0.6262, P04=0.0003, P05=0.0000, P06=0.1321, P07=0.0009, P08=2.0000, P08_processing_duration=0.0003, P09=10.6277, P10=5.9893, P11=6.6155, P12=167.6106, P12_agent_process=133.4984, P12_ppocr_worker_process=167.6106 | 1 |
| cavebots | Delayed `99b25540262640cfa80e699fe839e5e2`: 10.625s vs 10.000s | N/A | N/A | P01=0.2319, P02=0.0042, P03=0.6223, P04=0.0003, P05=0.0001, P06=0.1175, P07=0.0022, P08=2.0000, P08_processing_duration=0.0004, P09=10.6253, P10=5.1013, P11=5.7236, P12=189.4889, P12_agent_process=101.1441, P12_ppocr_worker_process=189.4889 | 1 |
| cavebots | Delayed `a76e782dd6ce4f328b62e1ac118b22e9`: 10.613s vs 10.000s | N/A | N/A | P01=0.2267, P02=0.0049, P03=0.2320, P04=0.0003, P05=0.0001, P06=0.4776, P07=0.3810, P08=2.0000, P08_processing_duration=0.0018, P09=10.6135, P10=5.1442, P11=5.3762, P12=189.1940, P12_agent_process=102.3170, P12_ppocr_worker_process=189.1940 | 1 |
| cavebots | Delayed `4cfd58680ce74b13aa0523859e2094f3`: 10.611s vs 10.000s | N/A | N/A | P01=0.1976, P02=0.0040, P03=0.2020, P04=0.0014, P05=0.0000, P06=0.6247, P07=0.4080, P08=2.0000, P08_processing_duration=0.0002, P09=10.6107, P10=4.4866, P11=4.6886, P12=176.3561, P12_agent_process=170.3917, P12_ppocr_worker_process=176.3561 | 1 |
| cavebots | Delayed `46d07124d6654e488065b2507bd1a1d5`: 10.596s vs 10.000s | N/A | N/A | P01=0.2523, P02=0.0044, P03=0.2572, P04=0.0013, P05=0.0001, P06=0.5742, P07=0.3377, P08=3.0000, P08_processing_duration=0.0011, P09=10.5959, P10=7.3253, P11=7.5826, P12=155.4321, P12_agent_process=118.6430, P12_ppocr_worker_process=155.4321 | 1 |
| cavebots | Delayed `89efc8de4e3b4ffbb4e50f73f101358e`: 10.572s vs 10.000s | N/A | N/A | P01=0.2560, P02=0.0029, P03=0.2609, P04=0.0003, P05=0.0001, P06=0.4716, P07=0.3106, P08=2.0000, P08_processing_duration=0.0007, P09=10.5724, P10=5.4307, P11=5.6916, P12=172.4754, P12_agent_process=102.4871, P12_ppocr_worker_process=172.4754 | 1 |
| cavebots | Delayed `914b1883c24246dfa5fa15125e25355b`: 10.547s vs 10.000s | N/A | N/A | P01=0.2243, P02=0.0037, P03=0.2284, P04=0.0003, P05=0.0001, P06=0.5758, P07=0.3178, P08=2.0000, P08_processing_duration=0.0007, P09=10.5470, P10=4.0824, P11=4.3108, P12=172.4829, P12_agent_process=103.2643, P12_ppocr_worker_process=172.4829 | 1 |
| cavebots | Delayed `5eeed92887c841d6ae8a656fc1ac9ee1`: 10.435s vs 10.000s | N/A | N/A | P01=0.2243, P02=0.0038, P03=0.2288, P04=0.0003, P05=0.0000, P06=0.5736, P07=0.2027, P08=1.0000, P08_processing_duration=0.0008, P09=10.4345, P10=6.0542, P11=6.2830, P12=176.6966, P12_agent_process=102.6962, P12_ppocr_worker_process=176.6966 | 1 |
| cavebots | Delayed `ed192af224c74cc6a64a316eab7755c3`: 10.414s vs 10.000s | N/A | N/A | P01=0.1911, P02=0.0033, P03=0.1948, P04=0.0002, P05=0.0000, P06=0.6079, P07=0.2179, P08=2.0000, P08_processing_duration=0.0003, P09=10.4136, P10=5.9942, P11=6.1890, P12=183.4292, P12_agent_process=173.1687, P12_ppocr_worker_process=183.4292 | 1 |
| cavebots | Delayed `6cac2bd8f0234b7584e20c5a2c94643e`: 10.401s vs 10.000s | N/A | N/A | P01=0.2175, P02=0.0039, P03=0.2219, P04=0.0019, P05=0.0000, P06=0.5730, P07=0.1784, P08=3.0000, P08_processing_duration=0.0009, P09=10.4014, P10=5.4968, P11=5.7187, P12=161.0242, P12_agent_process=160.2759, P12_ppocr_worker_process=161.0242 | 1 |
| cavebots | Delayed `e219ea423e8a49f9b80bff8343398333`: 10.353s vs 10.000s | N/A | N/A | P01=0.2505, P02=0.0048, P03=0.2557, P04=0.0003, P05=0.0000, P06=0.6162, P07=0.0968, P08=1.0000, P08_processing_duration=0.0003, P09=10.3532, P10=5.7766, P11=6.0322, P12=181.2015, P12_agent_process=116.0391, P12_ppocr_worker_process=181.2015 | 1 |
| cavebots | Delayed `7b7240c78b934431b6ccdf088715c7cc`: 10.293s vs 10.000s | N/A | N/A | P01=0.2611, P02=0.0051, P03=0.2667, P04=0.0003, P06=0.1356, P07=0.0255, P08=1.0000, P08_processing_duration=0.0005, P09=10.2928, P10=5.2403, P11=5.5070, P12=167.7445, P12_agent_process=153.9836, P12_ppocr_worker_process=167.7445 | 1 |
| cavebots | Delayed `7524d402857c433a9360dcfe9f5d7fae`: 10.282s vs 10.000s | N/A | N/A | P01=0.2074, P02=0.0026, P03=0.2105, P04=0.0015, P05=0.0001, P06=0.2052, P07=0.0704, P08=3.0000, P08_processing_duration=0.0007, P09=10.2816, P10=5.0157, P11=5.2261, P12=152.8354, P12_agent_process=111.1006, P12_ppocr_worker_process=152.8354 | 1 |
| cavebots | Delayed `aa18b3516db14944b843b07dc356121b`: 10.275s vs 10.000s | N/A | N/A | P01=0.2416, P02=0.0047, P03=0.2466, P04=0.0002, P05=0.0000, P06=0.1192, P07=0.0276, P08=3.0000, P08_processing_duration=0.0008, P09=10.2746, P10=5.6335, P11=5.8801, P12=148.9155, P12_agent_process=100.3755, P12_ppocr_worker_process=148.9155 | 1 |
| cavebots | Delayed `37b4c63413a641e2aabf1d8fdf47ed18`: 10.260s vs 10.000s | N/A | N/A | P01=0.2144, P02=0.0043, P03=0.2580, P04=0.0003, P05=0.0000, P06=0.1767, P07=0.0013, P08=2.0000, P08_processing_duration=0.0015, P09=10.2598, P10=7.8469, P11=8.1049, P12=187.9045, P12_agent_process=98.4927, P12_ppocr_worker_process=187.9045 | 1 |
| cavebots | Delayed `b67f0234ba0549c0b1411638e8447b68`: 10.260s vs 10.000s | N/A | N/A | P01=0.2506, P02=0.0060, P03=0.2573, P04=0.0003, P05=0.0001, P06=0.6323, P07=0.0014, P08=2.0000, P08_processing_duration=0.0007, P09=10.2596, P10=4.7122, P11=4.9695, P12=166.6790, P12_agent_process=116.8058, P12_ppocr_worker_process=166.6790 | 1 |
| cavebots | Delayed `73cd5d4db56c4d5494bae7221013b8f6`: 10.249s vs 10.000s | N/A | N/A | P01=0.2452, P02=0.0026, P03=0.2482, P04=0.0003, P05=0.0001, P06=0.4413, P07=0.0005, P08=1.0000, P08_processing_duration=0.0009, P09=10.2491, P10=4.9523, P11=5.2005, P12=185.3664, P12_agent_process=128.7867, P12_ppocr_worker_process=185.3664 | 1 |
| cavebots | Delayed `a4b73254432f4ad798b015b61cf1ff05`: 10.243s vs 10.000s | N/A | N/A | P01=0.2385, P02=0.0036, P03=0.2425, P04=0.0003, P05=0.0000, P06=0.1826, P07=0.0003, P08=2.0000, P08_processing_duration=0.0004, P09=10.2434, P10=5.5725, P11=5.8150, P12=196.3683, P12_agent_process=100.5846, P12_ppocr_worker_process=196.3683 | 1 |
| cavebots | Delayed `f58751db10824af08f54c10804c96070`: 10.238s vs 10.000s | N/A | N/A | P01=0.2343, P02=0.0018, P03=0.2363, P04=0.0012, P05=0.0000, P06=0.5836, P07=0.0011, P08=2.0000, P08_processing_duration=0.0007, P09=10.2378, P10=4.5797, P11=4.8160, P12=148.2595, P12_agent_process=174.0984, P12_ppocr_worker_process=148.2595 | 1 |
| cavebots | Delayed `4dddc28431834c919dade9ebe0607e17`: 10.237s vs 10.000s | N/A | N/A | P01=0.2332, P02=0.0018, P03=0.2354, P04=0.0003, P05=0.0000, P06=0.6033, P07=0.0008, P08=3.0000, P08_processing_duration=0.0002, P09=10.2368, P10=3.8441, P11=4.0795, P12=166.9282, P12_agent_process=115.8554, P12_ppocr_worker_process=166.9282 | 1 |
| cavebots | Delayed `94668ccb6b8c4fd88608ea035d7ef7fc`: 10.235s vs 10.000s | N/A | N/A | P01=0.2281, P02=0.0049, P03=0.2334, P04=0.0003, P05=0.0001, P06=0.0919, P07=0.0014, P08=1.0000, P08_processing_duration=0.0015, P09=10.2354, P10=3.8745, P11=4.1079, P12=183.9326, P12_agent_process=102.1062, P12_ppocr_worker_process=183.9326 | 1 |
| cavebots | Delayed `5a46bb6d9b49456091b1a319af26808f`: 10.232s vs 10.000s | N/A | N/A | P01=0.2238, P02=0.0056, P03=0.2302, P04=0.0010, P06=0.6164, P07=0.0010, P08=2.0000, P08_processing_duration=0.0005, P09=10.2318, P12=173.7902, P12_agent_process=116.4264, P12_ppocr_worker_process=173.7902 | 1 |
| cavebots | Delayed `597d7a0812c84dfaa5bd784b04b0f4a6`: 10.223s vs 10.000s | N/A | N/A | P01=0.2180, P02=0.0043, P03=0.2227, P04=0.0003, P05=0.0001, P06=0.1691, P07=0.0003, P08=2.0000, P08_processing_duration=0.0001, P09=10.2235, P10=4.0678, P11=4.2905, P12=199.1261, P12_agent_process=144.0096, P12_ppocr_worker_process=199.1261 | 1 |
| cavebots | Delayed `3d79526027dc49c589e01b09b6b042c4`: 10.219s vs 10.000s | N/A | N/A | P01=0.2141, P02=0.0033, P03=0.2177, P04=0.0013, P05=0.0001, P06=0.5821, P07=0.0006, P08=3.0000, P08_processing_duration=0.0007, P09=10.2187, P10=4.9767, P11=5.1944, P12=178.7820, P12_agent_process=103.7805, P12_ppocr_worker_process=178.7820 | 1 |
| cavebots | Delayed `840208f02148449d84113d76f484f531`: 10.207s vs 10.000s | N/A | N/A | P01=0.2024, P02=0.0032, P03=0.2059, P04=0.0012, P05=0.0001, P06=0.4810, P07=0.0008, P08=3.0000, P08_processing_duration=0.0003, P09=10.2072, P10=4.6395, P11=4.8454, P12=160.0327, P12_agent_process=103.5720, P12_ppocr_worker_process=160.0327 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 10151 | 0 | 10151 | 0 |
