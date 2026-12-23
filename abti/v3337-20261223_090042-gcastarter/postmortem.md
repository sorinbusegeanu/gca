# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

The run spent most of its time repeatedly digging and repositioning around the cave/outer-wall boundary rather than establishing an economy or defenses. Iron remained 0; Stone ended at 7. The evaluator's final score was 71 (normalized 0.3683), after an observed peak of 221 before a restart reset the battle score. Benchmark best score was not supplied. Formal A03 outcome assessments were 0/238; this is missing classification, not proof that reward attribution or learning was absent. [gga-1:cavebots:5988] [gga-1:cavebots:stop-final]
Evidence: gga-1:cavebots:5988, health-step-781

#### Recovery

One restart was confirmed, averaging 5.37 s. Score reached 221 at 224.2 s, then fell to 6 by 234.8 s, consistent with the battle restarting; the next sampled battle score rose to 71 by run end. This recovered play but discarded the higher observed score, so restart effectiveness was mixed. No recorded failure-message count does not mean no in-game failures: OCR captured “Error: can't dig here,” “Unreachable block,” and “Outer block (indestructible).” [gga-1:cavebots:4] [gga-1:cavebots:4208]
Evidence: health-step-781, health-step-816, gga-1:cavebots:96, gga-1:cavebots:460, gga-1:cavebots:4208

#### Execution

Input delivery was generally reliable: 240 verified steps completed, none partial, mismatched, or failed; 1 remained unverified. Effective patterns included digging confirmed reachable adjacent blocks and building attempts only when a valid site/resource was identified. Ineffective patterns included repeated clicks on fixed coordinates after no progress, digging boundary/remote blocks, and repeated right-click move orders; these commonly coincided with explicit unreachable/can't-dig messages. Pixel changes alone do not establish action success. [gga-1:cavebots:96] [gga-1:cavebots:460] [gga-1:cavebots:5988]
Evidence: gga-1:cavebots:96, gga-1:cavebots:460, gga-1:cavebots:5988

#### Strategic LLM

The model produced many relevant high-level ideas (mine resources, build a harvester/generator/turrets, move Core, dig toward the east), but strategic contribution was weak: 37 requests, 34 responses, mean latency 7.53 s; 35 requests were delayed beyond the 10 s interval. Recommendations often reused stale/uncertain spatial context (14 stale, 28 uncertain), generated long sequences, and repeated boundary-dig plans despite known indestructibility. Only a harvester build was concretely attempted; no evidenced defensive build or successful resource production. [08b7fc951cfa4b39a571ab63704c09d5] [a5240adac5ce4bccb0d3224d87b95731] [de22ba9b7aa5473291b7b6ff71964867]
Evidence: 08b7fc951cfa4b39a571ab63704c09d5, a5240adac5ce4bccb0d3224d87b95731, de22ba9b7aa5473291b7b6ff71964867

#### OCR

OCR recognized tutorial/control hints and useful state such as Energy/Stone, “RMB to move here,” “Unreachable block,” “Error: can't dig here,” and “Outer block (indestructible).” There were 4,193 OCR regions and 0 classified failure messages; 4,193 regions remained awaiting strategic assessment. Zero strategically classified regions does not show that runtime ignored OCR. [gga-1:cavebots:96] [gga-1:cavebots:460] [gga-1:cavebots:4208]
Evidence: gga-1:cavebots:96, gga-1:cavebots:460, gga-1:cavebots:4208

#### Memory

Retained findings did capture useful constraints—especially unreachable blocks and indestructible outer blocks—and later shifted targets. However, memory was not reliably applied: plans continued to target the boundary and repeated coordinates, while the Core position and map interpretation fluctuated. Some claims (e.g. visible enemy positions or likely resource identity) were uncertain rather than verified. [cdfa4473e6cd406c8f9d7d642c92184f] [a5240adac5ce4bccb0d3224d87b95731] [bb1efeb01f55494f8bf599023b48154a]
Evidence: cdfa4473e6cd406c8f9d7d642c92184f, a5240adac5ce4bccb0d3224d87b95731, bb1efeb01f55494f8bf599023b48154a

#### Prioritized recommendations

1. Make gameplay progress-gated: after one dig or move, inspect the next state and stop/replan on no verified change or an error; never repeat the same target without fresh evidence. Explicitly blacklist “Outer block (indestructible)” and unreachable coordinates. (evidence: gga-1:cavebots:96, gga-1:cavebots:4208, gga-1:cavebots:5988)
2. Prioritize an actionable economy loop—locate and verify an iron deposit, dig it from an adjacent reachable tile, then confirm Iron changes before attempting harvester/generator/turret builds. Iron stayed at 0 and the attempted build had no verified resource change. (evidence: gga-1:cavebots:1532, gga-1:cavebots:5988, 08b7fc951cfa4b39a571ab63704c09d5)
3. Reduce strategic latency and stale spatial plans: use short scripts, refresh the screenshot/state before each spatial action, and cap recommendation age; 35 delayed requests and all 42 correlated spatial recommendations were stale or uncertain. (evidence: 92d8e6b6b3904f15b3cb54b92a543113, a5240adac5ce4bccb0d3224d87b95731)
4. Treat restart as score-risking recovery: preserve the current best battle when viable and restart only after a diagnosed terminal/unsalvageable state; record score before and after so the 221 peak is not lost without cause. (evidence: health-step-781, health-step-816, e49686ddf7cc4dbb9b948b93dddfe4cd)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Decision-quality telemetry is incomplete: 0 recorded score-change executions and 0/238 formal A03 outcome assessments prevent reliable attribution of action-to-score effects; this does not establish that runtime reward attribution or learning was absent. [gga-1:cavebots:5988]
- OCR postmortem classification is unharvested: all 4,193 regions await assessment despite OCR surfacing actionable constraints. This does not prove the controller ignored OCR at runtime. [gga-1:cavebots:96] [gga-1:cavebots:4208]
- Spatial recommendations often outlive their observations: 14 classified stale and 28 uncertain; late executions need freshness checks and replanning. [92d8e6b6b3904f15b3cb54b92a543113] [a5240adac5ce4bccb0d3224d87b95731]

### Game-specific problems

- CaveBots scored 71 final (normalized 0.3683), despite an observed peak of 221; benchmark best score was not supplied. The fall coincides with a confirmed restart, so preserve these as distinct score facts rather than treating the peak as final. [stop-final] [health-step-781] [health-step-816]
- Play remained dig/reposition-heavy: Iron stayed at 0 and Stone ended at 7, with no evidenced successful economy or defensive build. [gga-1:cavebots:5988]
- Plans targeted unreachable or indestructible boundary blocks and repeated fixed coordinates despite OCR warnings; verified input delivery therefore did not imply useful game progress. [gga-1:cavebots:96] [gga-1:cavebots:460] [gga-1:cavebots:4208]

### Transferable gameplay knowledge

- Input execution was reliable (240 verified completed steps, no failed/mismatched/partial steps); the limiting issue is choosing and validating effective actions, not basic delivery. [gga-1:cavebots:5988]
- Use game feedback as hard constraints: stop repeating targets after “can't dig,” “unreachable,” or “indestructible”; verify adjacency and resource changes before chaining actions. [gga-1:cavebots:96] [gga-1:cavebots:460] [gga-1:cavebots:4208]
- When spatial state is uncertain or delayed, refresh observation before acting; shorter scripts are safer than long sequences based on stale screenshots. [cdfa4473e6cd406c8f9d7d642c92184f] [92d8e6b6b3904f15b3cb54b92a543113]

### Script consolidation decisions

- Consolidate the many near-duplicate directional dig scripts into a small parameterized adjacent-target action; require fresh reachability/progress confirmation before reusing it. [script changes] [gga-1:cavebots:96]
- Keep distinct scripts for materially different controls (dig, move Core, build, restart), but make build scripts conditional on verified site and required resources. Do not promote zero-selection proposals or repeated coordinate variants as reusable behaviors. [script changes] [gga-1:cavebots:5988]

### Prioritized recommendations

- P1: Add a progress gate: execute one spatial action, observe outcome, and stop/replan on no verified progress or an error; blacklist known unreachable/indestructible targets. [gga-1:cavebots:96] [gga-1:cavebots:4208]
- P2: Establish economy before more exploration: locate verified iron, mine from an adjacent reachable tile, confirm Iron rises, then attempt a resource-valid harvester/build. [gga-1:cavebots:1532] [gga-1:cavebots:5988]
- P3: Reduce stale-plan exposure with fresh-state checks, shorter action batches, and recommendation expiry; 35 requests exceeded the 10-second interval and mean model latency was 7.53 s. [92d8e6b6b3904f15b3cb54b92a543113]
- P4: Make restart score-aware: restart only on diagnosed unsalvageable state and compare current battle score before/after, to avoid discarding a viable run’s peak. [health-step-781] [health-step-816] [e49686ddf7cc4dbb9b948b93dddfe4cd]

## Deterministic evidence and metrics

## cavebots — v3337-20261223_090042-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 71.0; highest observed evaluator sample: 221.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 38 change(s) across Energy, Stone: 33 increased and 5 decreased; maximum values changed in 0 reading(s); 38 change(s) overlap verified script executions. Progress attribution: 0 passive, 19 action-associated, and 19 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4193; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4193.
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

- Average findings length: 98.4 words across 34 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 5.37s | 5.37s | 1 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 489 | 0 | 822 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/238 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 239/244 (98.0%) | 238/244 (97.5%) | 0/244 (0.0%) | 228/244 (93.4%) | 181/244 (74.2%) | 76/244 (31.1%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 238 | 0 | 0 | 0 | 0 | 0 | 0/238 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 42 | 8.72s / 9.76s | 0.90s / 5.68s | 9.37s / 10.42s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 14 | 28 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0300 | 0.0362 | 0.0376 | 37 |
| cavebots | Strategic prompt construction (P02) | 0.0058 | 0.0122 | 0.0125 | 37 |
| cavebots | Scheduled to inference submission (P03) | 0.0377 | 0.5294 | 0.5430 | 37 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0006 | 0.0024 | 0.0067 | 489 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0002 | 34 |
| cavebots | Gameplay callback duration (P06) | 0.3692 | 0.8795 | 1.0774 | 489 |
| cavebots | Event loop scheduling delay (P07) | 0.0735 | 0.3961 | 0.4769 | 37 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 489 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0021 | 0.0050 | 489 |
| cavebots | Strategic request interval (P09) | 10.1197 | 10.5313 | 10.5439 | 36 |
| cavebots | Strategic inference duration (P10) | 7.8139 | 8.7050 | 9.3856 | 36 |
| cavebots | Total strategic request duration (P11) | 7.8505 | 8.8552 | 9.9150 | 36 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 148.4943 | 186.9869 | 212.2384 | 956 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.3093 | 189.7794 | 202.0391 | 489 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 157.4826 | 184.7625 | 212.2384 | 467 |
| cavebots | Delayed strategic requests | N/A | N/A | 35 | 35 |
| cavebots | Delayed `008b9e3d16ae433bb59e7f7686a6d310`: 10.544s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0125, P03=0.5430, P04=0.0004, P05=0.0000, P06=0.5211, P07=0.0004, P08=2.0000, P08_processing_duration=0.0007, P09=10.5439, P10=8.3122, P11=8.8552, P12=177.5933, P12_agent_process=102.8550, P12_ppocr_worker_process=177.5933 | 1 |
| cavebots | Delayed `4cf78da2f3124c639748111defbe2c74`: 10.531s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0043, P03=0.5294, P04=0.0023, P05=0.0000, P06=0.4674, P07=0.0012, P08=1.0000, P08_processing_duration=0.0002, P09=10.5313, P10=9.3856, P11=9.9150, P12=170.8505, P12_agent_process=179.9680, P12_ppocr_worker_process=170.8505 | 1 |
| cavebots | Delayed `92d8e6b6b3904f15b3cb54b92a543113`: 10.517s vs 10.000s | N/A | N/A | P01=0.0376, P02=0.0034, P03=0.5147, P04=0.0003, P05=0.0000, P06=0.5130, P07=0.0023, P08=3.0000, P08_processing_duration=0.0009, P09=10.5173, P10=7.9458, P11=8.4604, P12=153.6252, P12_agent_process=116.6978, P12_ppocr_worker_process=153.6252 | 1 |
| cavebots | Delayed `fd6c0d4d09cf43dd8cd6c9dd8a365a0f`: 10.512s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0058, P03=0.0342, P04=0.0006, P06=0.5709, P07=0.4769, P08=3.0000, P08_processing_duration=0.0008, P09=10.5115, P12=191.8728, P12_agent_process=103.1437, P12_ppocr_worker_process=191.8728 | 1 |
| cavebots | Delayed `62a56b2585234949848a6f40c26492e4`: 10.438s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0071, P03=0.0413, P04=0.0009, P05=0.0000, P06=0.4662, P07=0.3961, P08=1.0000, P08_processing_duration=0.0005, P09=10.4379, P10=8.7050, P11=8.7462, P12=175.5148, P12_agent_process=192.8184, P12_ppocr_worker_process=175.5148 | 1 |
| cavebots | Delayed `9d4b6a7c30f94313be379cbd23d2dc3a`: 10.428s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0044, P03=0.0368, P04=0.0003, P05=0.0000, P06=0.4766, P07=0.3911, P08=2.0000, P08_processing_duration=0.0008, P09=10.4283, P10=7.5800, P11=7.6168, P12=167.8449, P12_agent_process=178.0285, P12_ppocr_worker_process=167.8449 | 1 |
| cavebots | Delayed `08b7fc951cfa4b39a571ab63704c09d5`: 10.408s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0078, P03=0.0358, P04=0.0003, P05=0.0000, P06=0.5208, P07=0.3715, P08=2.0000, P08_processing_duration=0.0009, P09=10.4078, P10=7.6458, P11=7.6815, P12=154.2259, P12_agent_process=158.7479, P12_ppocr_worker_process=154.2259 | 1 |
| cavebots | Delayed `34fe76f7faf9441fbd0fa2962827a98c`: 10.382s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0036, P03=0.0332, P04=0.0002, P05=0.0000, P06=0.4881, P07=0.3483, P08=2.0000, P08_processing_duration=0.0008, P09=10.3821, P10=7.4971, P11=7.5303, P12=178.3793, P12_agent_process=102.1528, P12_ppocr_worker_process=178.3793 | 1 |
| cavebots | Delayed `978a0b789f9f40e4a597f07210c8e121`: 10.379s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0057, P03=0.0381, P04=0.0002, P05=0.0000, P06=0.5966, P07=0.3406, P08=2.0000, P08_processing_duration=0.0004, P09=10.3794, P10=8.1260, P11=8.1641, P12=162.0267, P12_agent_process=159.9230, P12_ppocr_worker_process=162.0267 | 1 |
| cavebots | Delayed `27e3bf182e38439ab4b5f27eb1610ff1`: 10.336s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0053, P03=0.0377, P04=0.0013, P05=0.0000, P06=0.4827, P07=0.2977, P08=4.0000, P08_processing_duration=0.0008, P09=10.3361, P10=7.8184, P11=7.8560, P12=160.4997, P12_agent_process=104.2056, P12_ppocr_worker_process=160.4997 | 1 |
| cavebots | Delayed `f2e8ea7f99c4445ab4d923ee257732cb`: 10.336s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0103, P03=0.0377, P04=0.0004, P05=0.0000, P06=0.5077, P07=0.2974, P08=1.0000, P08_processing_duration=0.0008, P09=10.3356, P10=7.9173, P11=7.9551, P12=184.7625, P12_agent_process=104.4085, P12_ppocr_worker_process=184.7625 | 1 |
| cavebots | Delayed `994ac6ad49fe4ba5a76bb8a431c81e6b`: 10.323s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0064, P03=0.0337, P04=0.0007, P05=0.0000, P06=0.5451, P07=0.2880, P08=2.0000, P08_processing_duration=0.0005, P09=10.3231, P10=8.1213, P11=8.1551, P12=168.5580, P12_agent_process=102.7076, P12_ppocr_worker_process=168.5580 | 1 |
| cavebots | Delayed `b913d2e9100e4fc79a7f6a6909776175`: 10.287s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0076, P03=0.0394, P04=0.0004, P05=0.0000, P06=0.5311, P07=0.2465, P08=2.0000, P08_processing_duration=0.0004, P09=10.2866, P10=8.0299, P11=8.0693, P12=201.5995, P12_agent_process=101.4677, P12_ppocr_worker_process=201.5995 | 1 |
| cavebots | Delayed `365b1a4443b74b0b9d78c0c5889d67f2`: 10.284s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0049, P03=0.0376, P04=0.0012, P05=0.0000, P06=0.5133, P07=0.2457, P08=3.0000, P08_processing_duration=0.0007, P09=10.2840, P10=8.0747, P11=8.1123, P12=157.7014, P12_agent_process=120.2252, P12_ppocr_worker_process=157.7014 | 1 |
| cavebots | Delayed `d3216c66328249c487f2e1250136b07d`: 10.254s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0078, P03=0.0387, P04=0.0006, P05=0.0000, P06=0.4974, P07=0.2146, P08=1.0000, P08_processing_duration=0.0012, P09=10.2539, P10=7.9771, P11=8.0159, P12=153.4162, P12_agent_process=158.2486, P12_ppocr_worker_process=153.4162 | 1 |
| cavebots | Delayed `9550cc1a9f414a09846d0bdbe03ea5c0`: 10.245s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0064, P03=0.0378, P04=0.0005, P05=0.0000, P06=0.5327, P07=0.2064, P08=2.0000, P08_processing_duration=0.0008, P09=10.2449, P10=8.3484, P11=8.3862, P12=193.2455, P12_agent_process=119.2664, P12_ppocr_worker_process=193.2455 | 1 |
| cavebots | Delayed `f5f839901c5447c8bae6874928b313da`: 10.219s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0045, P03=0.0344, P04=0.0003, P05=0.0000, P06=0.4802, P07=0.1846, P08=2.0000, P08_processing_duration=0.0004, P09=10.2194, P10=7.9764, P11=8.0107, P12=168.5303, P12_agent_process=163.8229, P12_ppocr_worker_process=168.5303 | 1 |
| cavebots | Delayed `23200ca5bc8b489fae6f1ca2dd4a3b8d`: 10.121s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0056, P03=0.0360, P04=0.0004, P05=0.0000, P06=0.3522, P07=0.0846, P08=3.0000, P08_processing_duration=0.0005, P09=10.1214, P10=7.5948, P11=7.6308, P12=171.4561, P12_agent_process=128.8324, P12_ppocr_worker_process=171.4561 | 1 |
| cavebots | Delayed `402d9d77b3f04861893cee550e7487ab`: 10.118s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0040, P03=0.1161, P04=0.0012, P05=0.0000, P06=0.4921, P07=0.0010, P08=3.0000, P08_processing_duration=0.0008, P09=10.1181, P10=7.2750, P11=7.3911, P12=165.9681, P12_agent_process=103.0955, P12_ppocr_worker_process=165.9681 | 1 |
| cavebots | Delayed `de22ba9b7aa5473291b7b6ff71964867`: 10.116s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0040, P03=0.0391, P04=0.0014, P05=0.0000, P06=0.3268, P07=0.0767, P08=2.0000, P08_processing_duration=0.0001, P09=10.1162, P10=7.4078, P11=7.4469, P12=164.9681, P12_agent_process=100.4662, P12_ppocr_worker_process=164.9681 | 1 |
| cavebots | Delayed `7fc6fd9b6b0d468cacc191532232ca8a`: 10.112s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0062, P03=0.0379, P04=0.0003, P05=0.0000, P06=0.5174, P07=0.0738, P08=3.0000, P08_processing_duration=0.0012, P09=10.1122, P10=8.0537, P11=8.0916, P12=192.1097, P12_agent_process=185.1995, P12_ppocr_worker_process=192.1097 | 1 |
| cavebots | Delayed `5129b866d3524abbad481a18cf4aea09`: 10.110s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0080, P03=0.0363, P04=0.0028, P05=0.0000, P06=0.4969, P07=0.0735, P08=2.0000, P08_processing_duration=0.0008, P09=10.1103, P10=6.6349, P11=6.6712, P12=162.5801, P12_agent_process=118.7465, P12_ppocr_worker_process=162.5801 | 1 |
| cavebots | Delayed `0ef3f0c656dd4f48b5950ae1af1cbc4c`: 10.098s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0066, P03=0.0363, P04=0.0019, P05=0.0000, P06=0.5313, P07=0.0606, P08=4.0000, P08_processing_duration=0.0002, P09=10.0976, P10=7.2815, P11=7.3178, P12=212.2384, P12_agent_process=168.7634, P12_ppocr_worker_process=212.2384 | 1 |
| cavebots | Delayed `3358e41b2395484d8d5917729a3f1c1a`: 10.088s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0074, P03=0.0387, P04=0.0017, P05=0.0000, P06=0.5245, P07=0.0487, P08=3.0000, P08_processing_duration=0.0004, P09=10.0880, P10=8.3275, P11=8.3662, P12=153.4382, P12_agent_process=169.9295, P12_ppocr_worker_process=153.4382 | 1 |
| cavebots | Delayed `2dd6613826cd465b810953e8d9caf96b`: 10.082s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0040, P03=0.0313, P04=0.0002, P05=0.0001, P06=0.1419, P07=0.0887, P08=0.0000, P08_processing_duration=0.0002, P09=10.0824, P10=8.3430, P11=8.3743, P12=167.1931, P12_agent_process=100.8171, P12_ppocr_worker_process=167.1931 | 1 |
| cavebots | Delayed `34fcaf9f737f4aa495b06e3f035a0a9d`: 10.072s vs 10.000s | N/A | N/A | P01=0.0345, P02=0.0046, P03=0.0396, P04=0.0002, P05=0.0000, P06=0.5577, P07=0.0319, P08=3.0000, P08_processing_duration=0.0008, P09=10.0724, P10=7.4457, P11=7.4853, P12=140.2776, P12_agent_process=103.2930, P12_ppocr_worker_process=140.2776 | 1 |
| cavebots | Delayed `bb1efeb01f55494f8bf599023b48154a`: 10.047s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0061, P03=0.0354, P04=0.0003, P05=0.0001, P06=0.1114, P07=0.0109, P08=1.0000, P08_processing_duration=0.0005, P09=10.0469, P10=7.8095, P11=7.8449, P12=160.7003, P12_agent_process=119.1720, P12_ppocr_worker_process=160.7003 | 1 |
| cavebots | Delayed `f77098ce137244a59e48da0623ddde95`: 10.041s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0083, P03=0.0402, P04=0.0005, P06=0.5145, P07=0.0003, P08=3.0000, P08_processing_duration=0.0007, P09=10.0409, P10=7.7090, P11=7.7491, P12=165.4158, P12_agent_process=103.5086, P12_ppocr_worker_process=165.4158 | 1 |
| cavebots | Delayed `aa23b78f77534d478433b007b9bd1ae2`: 10.040s vs 10.000s | N/A | N/A | P01=0.0251, P02=0.0122, P03=0.0377, P04=0.0004, P05=0.0000, P06=0.5243, P07=0.0020, P08=4.0000, P08_processing_duration=0.0003, P09=10.0403, P10=7.4132, P11=7.4509, P12=170.2090, P12_agent_process=102.3629, P12_ppocr_worker_process=170.2090 | 1 |
| cavebots | Delayed `211a55e1078b4d9399f9ad28c6971afc`: 10.040s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0109, P03=0.0385, P04=0.0004, P05=0.0000, P06=0.4784, P07=0.0009, P08=3.0000, P08_processing_duration=0.0007, P09=10.0400, P10=7.1623, P11=7.2008, P12=169.6186, P12_agent_process=103.9036, P12_ppocr_worker_process=169.6186 | 1 |
| cavebots | Delayed `cc0077d2a8d14a408cff7ba962ef1e29`: 10.039s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0058, P03=0.0365, P04=0.0004, P05=0.0000, P06=0.5662, P07=0.0017, P08=2.0000, P08_processing_duration=0.0012, P09=10.0388, P10=7.7754, P11=7.8119, P12=168.6735, P12_agent_process=102.9202, P12_ppocr_worker_process=168.6735 | 1 |
| cavebots | Delayed `b400b9c558504625bf337e0177b1bf64`: 10.038s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0052, P03=0.0371, P04=0.0003, P05=0.0000, P06=0.2351, P07=0.0006, P08=3.0000, P08_processing_duration=0.0004, P09=10.0382, P10=8.2348, P11=8.2719, P12=179.5937, P12_agent_process=106.1630, P12_ppocr_worker_process=179.5937 | 1 |
| cavebots | Delayed `2dc3eef8238643f38cd0c897bf9ff6f3`: 10.037s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0075, P03=0.0363, P04=0.0009, P05=0.0002, P06=0.1089, P07=0.0004, P08=1.0000, P08_processing_duration=0.0005, P09=10.0371, P10=7.7778, P11=7.8141, P12=179.6358, P12_agent_process=128.2001, P12_ppocr_worker_process=179.6358 | 1 |
| cavebots | Delayed `a5240adac5ce4bccb0d3224d87b95731`: 10.037s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0068, P03=0.0360, P04=0.0002, P05=0.0000, P06=0.6042, P07=0.0002, P08=2.0000, P08_processing_duration=0.0003, P09=10.0368, P10=6.5428, P11=6.5788, P12=182.2656, P12_agent_process=159.3860, P12_ppocr_worker_process=182.2656 | 1 |
| cavebots | Delayed `7eee4f2d8e644062bdaab6d54c883449`: 10.033s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0035, P03=0.0319, P04=0.0003, P05=0.0000, P06=0.6353, P07=0.0008, P08=2.0000, P08_processing_duration=0.0001, P09=10.0334, P10=8.0847, P11=8.1166, P12=163.9611, P12_agent_process=171.3794, P12_ppocr_worker_process=163.9611 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4193 | 0 | 4193 | 0 |
