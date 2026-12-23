# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

The run spent most of its time probing and repeatedly digging rather than establishing a defense. The battle ended in defeat at 184.4 s after 2 bots were created and 2 tiles excavated; the run then restarted once and ended at 109 s in the second battle. Final evaluator score: 109 (normalized 0.2983); the earlier observed peak was 179, not the final score. Iron stayed at 0 and Stone was only 1 at late-run checkpoints, leaving little evidence of a working build/economy loop. Energy rose largely at the displayed +1/s rate. Specific action outcomes are mostly unclassified, so effectiveness beyond these observations is uncertain.
Evidence: gga-1:cavebots:3688, gga-1:cavebots:5996, health-step-646, stop-final, gga-1:cavebots:5232

#### Recovery

One restart was confirmed, averaging 8.15 s. It followed the first defeat; however, the second battle lasted only about 109 s, below the first battle's 179 s peak. Restart handling worked, but recovery did not regain the previous survival time. No separate initial start was recorded. The initial PLAY sequence involved repeated clicking, so start efficiency is uncertain from the summary metrics.
Evidence: 2936a0cdca10414e86df3e9e07cafa19, gga-1:cavebots:3688, gga-1:cavebots:3804, health-step-646, stop-final

#### Execution

Input delivery was generally reliable: 229 steps completed, with no validation or execution failures. Yet repeated same-action bursts occurred, including 14 left-clicks in 6.36 s and long repeated right-click/key sequences. These were often not followed by an explicit outcome check; the trace also records 'can't dig here' and 'Unreachable block'. Some named 500 ms/300 ms actions were cut to 200 ms in representative records. Treat the repeated input bursts as inefficient patterns, not proven causes of defeat; clicks can cause visual changes without demonstrating useful gameplay progress.
Evidence: gga-1:cavebots:1760, gga-1:cavebots:2068, gga-1:cavebots:4756, gga-1:cavebots:5996, 2de0ca46a4e5445dae1910b7e1f9caf2, 9ce7698c80f64cf9863ce3482b94ed2b

#### Strategic LLM

The strategic controller generated many plans, but its advice was often repetitive and weakly grounded in current state: it repeatedly guessed at Core position, terrain, and where enemies/resources were, then proposed more digging at coordinates that later showed unreachable or invalid. Recommendations arrived slowly (mean 7.46 s response latency; median source-to-execution 9.40 s), with 6 spatial recommendations stale and 38 uncertain. Building generators/factory and preparing defenses were sensible objectives, but advice came late and building actions lacked verified resource/building outcomes. Zero formal A03 outcome assessments means attribution was not recorded; it does not establish that runtime reward attribution or CPU learning was absent.
Evidence: 9b479330c987468c9260fc1e3c7ca815, 41a32e4570a346d79f3e1bc51d722409, f0f12832e6084a5b9bdd4844fd8c0994, 340a37683f1747559724a0f9b6c1efdf, gameplay_outcome_metrics, recommendation_freshness_metrics

#### OCR

OCR was productive for surfacing actionable hints and errors: examples included 'RMB to move here', 'Unreachable block', 'Error: can't dig here', and 'Outer block (indestructible)'. Despite these repeated warnings, later plans continued to recommend speculative digging. There were 4,306 OCR-recognized regions, zero formal strategic classifications, and 4,306 awaiting assessment. Zero classifications does not show that the runtime controller ignored all OCR messages or capabilities.
Evidence: gga-1:cavebots:404, gga-1:cavebots:1760, gga-1:cavebots:3280, gga-1:cavebots:4756, gameplay_failure_metrics

#### Memory

Retained memory did carry forward useful facts such as dig errors, the move tooltip, and the need to build generators/turrets/factories. However, later findings repeatedly contradicted earlier assumptions about Core location, map direction, terrain, and valid dig targets; the memory did not reliably consolidate confirmed state or retire disproven hypotheses. Useful transfer is therefore partial, and retention quality appears weak. Runtime use of memory cannot be fully inferred from the written summaries alone.
Evidence: 9b479330c987468c9260fc1e3c7ca815, 4057bbab02224ee4a32defae59be4680, 40f7a17dc9bb42c68cc917d58136b706, 371e782918e74485878846f14c586db8

#### Prioritized recommendations

1. Make the controller prioritize a validated survival build loop: identify a confirmed legal building site, gather needed resources, then build and verify generator/turret/factory placement and output. Stop exploratory tunnel digging once the first defeat/restart shows survival is the limiting objective. (evidence: gga-1:cavebots:3688, gga-1:cavebots:3804, gga-1:cavebots:5232, stop-final)
2. Use OCR error and tooltip feedback as hard action gates: after 'can't dig here', 'Unreachable block', or 'indestructible', abandon that target and re-localize from a fresh frame rather than repeating the coordinate or extrapolating a route. (evidence: gga-1:cavebots:1760, gga-1:cavebots:3280, gga-1:cavebots:4756, gga-1:cavebots:5996)
3. Reduce blind action bursts. Execute one or a short batch of clicks/keys, inspect the resulting state, and only continue if a specific objective indicator or build/resource state confirms progress; distinguish camera scrolling from gameplay actions. (evidence: input_activity, script_execution, gga-1:cavebots:5996)
4. Improve strategic freshness and memory discipline: use the newest screenshot/state, explicitly track the Core's position and camera offset, and persist confirmed facts separately from hypotheses. Avoid stale spatial recommendations and repeated coordinate plans. (evidence: recommendation_freshness_metrics, strategic_memory, 3f3110d436814ae987a3d03492188545)
5. After defeat, restart promptly but change the strategy using the first battle's evidence; aim to exceed the observed 179 s peak rather than treating the second battle's 109 s final score as the benchmark best. (evidence: 2936a0cdca10414e86df3e9e07cafa19, health-step-646, stop-final)

## Cross-game assessment

**Status:** complete

### Common harness defects

- The run had no recorded numeric score values in deterministic state records, despite benchmark score progression being available; score instrumentation is therefore inconsistent across sources. Evidence: gga-1:cavebots:5996, stop-final.
- Strategic feedback is too slow for rapidly changing spatial actions: mean response latency 7.46 s and median source-to-execution 9.40 s, with 6 stale and 38 uncertain spatial recommendations. Evidence: recommendation_freshness_metrics, 9b479330c987468c9260fc1e3c7ca815.
- High-volume OCR is not converted into formal strategic classifications: 4,306 recognized regions and zero classified. This is a postmortem coverage gap, not proof runtime ignored OCR. Evidence: gameplay_failure_metrics.
- Input delivery is largely dependable (229 completed steps, no validation or execution failures), so score work should target decision quality rather than basic delivery. Evidence: script_execution.

### Game-specific problems

- Cavebots: final evaluator score was 109 (normalized 0.2983), distinct from the earlier observed peak of 179; no separate benchmark-best score was supplied. Evidence: stop-final, health-step-646.
- The run invested in repeated digging without establishing a verified economy/defense loop: 2 bots and 2 tiles excavated before defeat; late readings show Iron 0 and Stone 1. Evidence: gga-1:cavebots:3688, gga-1:cavebots:5232.
- OCR surfaced actionable invalid-target feedback, including 'can't dig here', 'Unreachable block', and an indestructible-block warning, yet the strategic trace continued speculative digging. Evidence: gga-1:cavebots:1760, gga-1:cavebots:3280, gga-1:cavebots:4756.
- A confirmed restart followed defeat, but the second battle finished at 109 s, below the first battle's 179 s peak; recovery restarted play without demonstrated strategic adaptation. Evidence: 2936a0cdca10414e86df3e9e07cafa19, health-step-646, stop-final.

### Transferable gameplay knowledge

- Treat explicit game messages as action constraints: abandon blocked, unreachable, or indestructible dig targets and re-localize before trying another coordinate. Evidence: gga-1:cavebots:1760, gga-1:cavebots:3280, gga-1:cavebots:4756.
- Preserve only confirmed spatial facts across plans; the move tooltip and repeated contradictory Core/map assumptions indicate that stale coordinates are not reliable transferable knowledge. Evidence: gga-1:cavebots:404, 4057bbab02224ee4a32defae59be4680.
- A restart should trigger a plan change based on the prior battle rather than replaying exploratory actions unchanged. Evidence: 2936a0cdca10414e86df3e9e07cafa19, health-step-646, stop-final.

### Script consolidation decisions

- Consolidate the many near-duplicate dig scripts into a small parameterized action family, retaining target direction/material only when grounded in a fresh frame; retire coordinate variants lacking verified outcomes. Evidence: script_changes, recommendation_freshness_metrics.
- Keep build, movement, camera-scroll, and dig actions distinct; require outcome checks between short batches instead of bundling long blind sequences. Evidence: 2de0ca46a4e5445dae1910b7e1f9caf2, 9ce7698c80f64cf9863ce3482b94ed2b, gga-1:cavebots:5996.

### Prioritized recommendations

- 1. Replace exploratory digging with a validated survival loop: confirm a legal build site, acquire the required resources, build a generator/defense, and verify placement and output before expanding. This directly addresses the observed defeat and weak resource state. Evidence: gga-1:cavebots:3688, gga-1:cavebots:5232, stop-final.
- 2. Enforce OCR-based invalid-target gates and immediate fresh-frame re-localization after dig errors; do not retry the same target based on stale spatial advice. Evidence: gga-1:cavebots:1760, gga-1:cavebots:4756, recommendation_freshness_metrics.
- 3. Shorten strategic action batches and verify objective-specific state after each; avoid confusing camera movement or pixel changes with useful progress. Evidence: script_execution, gga-1:cavebots:5996.
- 4. Improve plan freshness and retained memory: separate confirmed map/Core position and resource facts from hypotheses, and discard disproven coordinates. Evidence: 4057bbab02224ee4a32defae59be4680, 3f3110d436814ae987a3d03492188545.
- 5. On defeat, restart with an explicit adaptation; evaluate against the run's observed 179 peak while continuing to report the final evaluator score separately. Evidence: 2936a0cdca10414e86df3e9e07cafa19, health-step-646, stop-final.

## Deterministic evidence and metrics

## cavebots — v3332-20261223_074952-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 109.0; highest observed evaluator sample: 179.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 31 change(s) across Energy: 28 increased and 3 decreased; maximum values changed in 0 reading(s); 31 change(s) overlap verified script executions. Progress attribution: 0 passive, 11 action-associated, and 20 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4306; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4306.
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

- Average findings length: 98.0 words across 34 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 8.15s | 8.15s | 1 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 480 | 0 | 441 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/227 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 228/237 (96.2%) | 227/237 (95.8%) | 0/237 (0.0%) | 217/237 (91.6%) | 0/237 (0.0%) | 63/237 (26.6%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 227 | 0 | 0 | 0 | 0 | 0 | 0/227 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 47 | 8.32s / 9.71s | 0.90s / 5.10s | 9.40s / 10.93s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 6 | 38 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0301 | 0.0349 | 0.0351 | 37 |
| cavebots | Strategic prompt construction (P02) | 0.0050 | 0.0088 | 0.0094 | 37 |
| cavebots | Scheduled to inference submission (P03) | 0.0358 | 0.0433 | 0.0437 | 37 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0025 | 0.0065 | 480 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 34 |
| cavebots | Gameplay callback duration (P06) | 0.2996 | 0.8806 | 0.9942 | 480 |
| cavebots | Event loop scheduling delay (P07) | 0.0653 | 0.4384 | 0.4714 | 37 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 480 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0023 | 0.0122 | 480 |
| cavebots | Strategic request interval (P09) | 10.1093 | 10.4743 | 10.5114 | 36 |
| cavebots | Strategic inference duration (P10) | 7.6902 | 9.4176 | 9.4902 | 36 |
| cavebots | Total strategic request duration (P11) | 7.7241 | 9.4553 | 9.5304 | 36 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 144.8916 | 185.9576 | 279.6993 | 938 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.7464 | 186.5699 | 221.3673 | 480 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 156.3691 | 184.1002 | 279.6993 | 458 |
| cavebots | Delayed strategic requests | N/A | N/A | 34 | 34 |
| cavebots | Delayed `2079688e24b342dcbb19f29ebc35dc36`: 10.511s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0073, P03=0.0397, P04=0.0005, P05=0.0001, P06=0.6033, P07=0.4714, P08=2.0000, P08_processing_duration=0.0007, P09=10.5114, P10=9.1675, P11=9.2071, P12=152.7448, P12_agent_process=113.4806, P12_ppocr_worker_process=152.7448 | 1 |
| cavebots | Delayed `3aa87257a3664729b00aff489cec7b02`: 10.474s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0045, P03=0.0351, P04=0.0002, P05=0.0000, P06=0.5434, P07=0.4384, P08=3.0000, P08_processing_duration=0.0008, P09=10.4743, P10=8.3172, P11=8.3523, P12=155.4772, P12_agent_process=157.5671, P12_ppocr_worker_process=155.4772 | 1 |
| cavebots | Delayed `827a197bc4834323a8b09ca1c2ebca71`: 10.463s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0079, P03=0.0419, P04=0.0014, P05=0.0000, P06=0.5699, P07=0.4209, P08=1.0000, P08_processing_duration=0.0016, P09=10.4632, P10=7.8865, P11=7.9284, P12=165.5905, P12_agent_process=176.8049, P12_ppocr_worker_process=165.5905 | 1 |
| cavebots | Delayed `2d937a0f59344e858c8e4b2f2cc60397`: 10.458s vs 10.000s | N/A | N/A | P01=0.0281, P02=0.0045, P03=0.0331, P04=0.0002, P05=0.0000, P06=0.5729, P07=0.4232, P08=2.0000, P08_processing_duration=0.0008, P09=10.4578, P10=8.0092, P11=8.0424, P12=144.0823, P12_agent_process=101.6294, P12_ppocr_worker_process=144.0823 | 1 |
| cavebots | Delayed `4c4a8d30a27d4c5583337bb311199c2d`: 10.448s vs 10.000s | N/A | N/A | P01=0.0334, P02=0.0094, P03=0.0433, P04=0.0003, P05=0.0000, P06=0.5945, P07=0.4040, P08=2.0000, P08_processing_duration=0.0007, P09=10.4479, P10=6.5299, P11=6.5732, P12=163.1601, P12_agent_process=120.2327, P12_ppocr_worker_process=163.1601 | 1 |
| cavebots | Delayed `230e96f3fedb4f3f9cd298a8978dd4ee`: 10.432s vs 10.000s | N/A | N/A | P01=0.0349, P02=0.0084, P03=0.0437, P04=0.0003, P06=0.5735, P07=0.3879, P08=2.0000, P08_processing_duration=0.0005, P09=10.4323, P10=8.3060, P11=8.3498, P12=197.6695, P12_agent_process=159.0780, P12_ppocr_worker_process=197.6695 | 1 |
| cavebots | Delayed `77676bec1c1f4214a4453f792de08ae8`: 10.432s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0046, P03=0.0365, P04=0.0021, P05=0.0000, P06=0.5231, P07=0.3947, P08=3.0000, P08_processing_duration=0.0008, P09=10.4316, P10=7.9241, P11=7.9605, P12=160.0704, P12_agent_process=110.2624, P12_ppocr_worker_process=160.0704 | 1 |
| cavebots | Delayed `8953542a02e44c978313e462f621609c`: 10.393s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0059, P03=0.0364, P04=0.0003, P05=0.0000, P06=0.5249, P07=0.3562, P08=1.0000, P08_processing_duration=0.0006, P09=10.3932, P10=6.7081, P11=6.7446, P12=162.8792, P12_agent_process=160.6333, P12_ppocr_worker_process=162.8792 | 1 |
| cavebots | Delayed `fa36503926ac4694b22de5d7b6d3fe96`: 10.382s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0048, P03=0.0374, P04=0.0003, P05=0.0000, P06=0.5217, P07=0.3438, P08=3.0000, P08_processing_duration=0.0004, P09=10.3817, P10=7.2856, P11=7.3230, P12=150.9634, P12_agent_process=168.8140, P12_ppocr_worker_process=150.9634 | 1 |
| cavebots | Delayed `40f7a17dc9bb42c68cc917d58136b706`: 10.354s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0037, P03=0.0328, P04=0.0003, P05=0.0000, P06=0.3243, P07=0.3201, P08=1.0000, P08_processing_duration=0.0004, P09=10.3538, P10=8.0281, P11=8.0609, P12=144.6270, P12_agent_process=104.3525, P12_ppocr_worker_process=144.6270 | 1 |
| cavebots | Delayed `4d68b53fb09344f7a5cd7e7854a6790a`: 10.324s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0062, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.5322, P07=0.2886, P08=2.0000, P08_processing_duration=0.0008, P09=10.3239, P10=6.9902, P11=7.0250, P12=143.3157, P12_agent_process=103.3717, P12_ppocr_worker_process=143.3157 | 1 |
| cavebots | Delayed `90ab85231f97454688076ba876d8d17c`: 10.322s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0041, P03=0.0350, P04=0.0004, P05=0.0000, P06=0.5582, P07=0.2866, P08=1.0000, P08_processing_duration=0.0013, P09=10.3222, P10=7.0497, P11=7.0847, P12=151.4694, P12_agent_process=119.9200, P12_ppocr_worker_process=151.4694 | 1 |
| cavebots | Delayed `41a32e4570a346d79f3e1bc51d722409`: 10.314s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0066, P03=0.0390, P04=0.0003, P05=0.0000, P06=0.5750, P07=0.2746, P08=2.0000, P08_processing_duration=0.0003, P09=10.3141, P10=7.1100, P11=7.1490, P12=164.1002, P12_agent_process=159.4797, P12_ppocr_worker_process=164.1002 | 1 |
| cavebots | Delayed `35d02fa41acc444796d59ea26e88b566`: 10.233s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0063, P03=0.0372, P04=0.0003, P05=0.0000, P06=0.5217, P07=0.1949, P08=3.0000, P08_processing_duration=0.0005, P09=10.2327, P10=7.8876, P11=7.9248, P12=173.0464, P12_agent_process=103.1476, P12_ppocr_worker_process=173.0464 | 1 |
| cavebots | Delayed `1076e706ef8d48c982afe0f2d0690aaa`: 10.207s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0047, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.5234, P07=0.1716, P08=3.0000, P08_processing_duration=0.0007, P09=10.2074, P10=7.6252, P11=7.6605, P12=170.1000, P12_agent_process=117.7659, P12_ppocr_worker_process=170.1000 | 1 |
| cavebots | Delayed `4057bbab02224ee4a32defae59be4680`: 10.161s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0050, P03=0.0358, P04=0.0013, P05=0.0000, P06=0.1366, P07=0.1246, P08=1.0000, P08_processing_duration=0.0004, P09=10.1611, P10=7.8384, P11=7.8742, P12=162.4304, P12_agent_process=149.6956, P12_ppocr_worker_process=162.4304 | 1 |
| cavebots | Delayed `2041da074943464886a343f81c84328a`: 10.140s vs 10.000s | N/A | N/A | P01=0.0351, P02=0.0039, P03=0.0393, P04=0.0003, P05=0.0000, P06=0.5299, P07=0.1003, P08=4.0000, P08_processing_duration=0.0016, P09=10.1401, P10=7.8747, P11=7.9140, P12=161.1584, P12_agent_process=103.9884, P12_ppocr_worker_process=161.1584 | 1 |
| cavebots | Delayed `22f9173ee4ab4515b57f13f024b40b1a`: 10.115s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0074, P03=0.0392, P04=0.0003, P05=0.0000, P06=0.5158, P07=0.0755, P08=1.0000, P08_processing_duration=0.0010, P09=10.1152, P10=8.2543, P11=8.2935, P12=183.8789, P12_agent_process=103.1494, P12_ppocr_worker_process=183.8789 | 1 |
| cavebots | Delayed `c1ee540b47654df5a757b993fef2cdc7`: 10.103s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0071, P03=0.0375, P04=0.0005, P05=0.0000, P06=0.1065, P07=0.0653, P08=2.0000, P08_processing_duration=0.0008, P09=10.1033, P10=9.1072, P11=9.1447, P12=196.5115, P12_agent_process=149.1463, P12_ppocr_worker_process=196.5115 | 1 |
| cavebots | Delayed `4317ab0b738c4697830b60432b3b5171`: 10.067s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0042, P03=0.0307, P04=0.0003, P05=0.0000, P06=0.5575, P07=0.0363, P08=2.0000, P08_processing_duration=0.0017, P09=10.0675, P10=7.6897, P11=7.7205, P12=139.5573, P12_agent_process=103.0273, P12_ppocr_worker_process=139.5573 | 1 |
| cavebots | Delayed `4697e79de03b45e0baaa035354e733b2`: 10.047s vs 10.000s | N/A | N/A | P01=0.0268, P02=0.0063, P03=0.0340, P04=0.0002, P05=0.0000, P06=0.5458, P07=0.0106, P08=3.0000, P08_processing_duration=0.0007, P09=10.0475, P10=8.4519, P11=8.4859, P12=253.4497, P12_agent_process=116.6161, P12_ppocr_worker_process=253.4497 | 1 |
| cavebots | Delayed `47bc4a2e88234b198b78b25f52a40a69`: 10.042s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0088, P03=0.0402, P04=0.0015, P05=0.0000, P06=0.1057, P07=0.0006, P08=2.0000, P08_processing_duration=0.0004, P09=10.0415, P10=9.4902, P11=9.5304, P12=174.3064, P12_agent_process=100.7281, P12_ppocr_worker_process=174.3064 | 1 |
| cavebots | Delayed `e12f6e153ff145d8806405f22a9d5c06`: 10.039s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0070, P03=0.0345, P04=0.0003, P05=0.0001, P06=0.5292, P07=0.0020, P08=3.0000, P08_processing_duration=0.0005, P09=10.0388, P10=6.7650, P11=6.7995, P12=179.4546, P12_agent_process=170.3297, P12_ppocr_worker_process=179.4546 | 1 |
| cavebots | Delayed `be1cd7330b994d6ebaa34e7d99b8aa70`: 10.039s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0079, P03=0.0362, P04=0.0003, P06=0.5937, P07=0.0020, P08=3.0000, P08_processing_duration=0.0008, P09=10.0388, P12=173.4847, P12_agent_process=103.3064, P12_ppocr_worker_process=173.4847 | 1 |
| cavebots | Delayed `f0f12832e6084a5b9bdd4844fd8c0994`: 10.039s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0072, P03=0.0376, P04=0.0003, P05=0.0000, P06=0.5461, P07=0.0004, P08=3.0000, P08_processing_duration=0.0001, P09=10.0387, P10=9.4176, P11=9.4553, P12=159.4553, P12_agent_process=104.4333, P12_ppocr_worker_process=159.4553 | 1 |
| cavebots | Delayed `9c6d8b808edd4f8ea735ca3ec2914e60`: 10.038s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0046, P03=0.0370, P04=0.0004, P05=0.0000, P06=0.5705, P07=0.0008, P08=2.0000, P08_processing_duration=0.0006, P09=10.0383, P10=7.6907, P11=7.7277, P12=158.5576, P12_agent_process=160.3573, P12_ppocr_worker_process=158.5576 | 1 |
| cavebots | Delayed `340a37683f1747559724a0f9b6c1efdf`: 10.037s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0050, P03=0.0360, P04=0.0003, P05=0.0000, P06=0.1605, P07=0.0009, P08=1.0000, P08_processing_duration=0.0005, P09=10.0375, P10=7.6374, P11=7.6735, P12=189.2790, P12_agent_process=100.6688, P12_ppocr_worker_process=189.2790 | 1 |
| cavebots | Delayed `111257d3c03849b885735138ca12b512`: 10.037s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0031, P03=0.0351, P04=0.0012, P05=0.0000, P06=0.1251, P07=0.0008, P08=2.0000, P08_processing_duration=0.0013, P09=10.0369, P10=7.2484, P11=7.2835, P12=160.4093, P12_agent_process=102.0254, P12_ppocr_worker_process=160.4093 | 1 |
| cavebots | Delayed `371e782918e74485878846f14c586db8`: 10.037s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0046, P03=0.0350, P04=0.0003, P05=0.0000, P06=0.1237, P07=0.0011, P08=1.0000, P08_processing_duration=0.0008, P09=10.0366, P10=7.0594, P11=7.0944, P12=192.9124, P12_agent_process=170.9596, P12_ppocr_worker_process=192.9124 | 1 |
| cavebots | Delayed `c7e7a199408041d38eb9e236939575da`: 10.036s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0061, P03=0.0338, P04=0.0003, P05=0.0000, P06=0.5249, P07=0.0012, P08=2.0000, P08_processing_duration=0.0013, P09=10.0355, P10=7.6458, P11=7.6795, P12=197.6780, P12_agent_process=102.1209, P12_ppocr_worker_process=197.6780 | 1 |
| cavebots | Delayed `f69477a5e6e64c2ebd08e4d44b161a24`: 10.035s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0029, P03=0.0335, P04=0.0013, P05=0.0000, P06=0.1340, P07=0.0012, P08=2.0000, P08_processing_duration=0.0001, P09=10.0349, P10=8.1682, P11=8.2017, P12=165.5609, P12_agent_process=163.2937, P12_ppocr_worker_process=165.5609 | 1 |
| cavebots | Delayed `3f3110d436814ae987a3d03492188545`: 10.033s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0055, P03=0.0321, P04=0.0003, P05=0.0000, P06=0.5341, P07=0.0008, P08=2.0000, P08_processing_duration=0.0005, P09=10.0335, P10=7.2435, P11=7.2756, P12=171.5138, P12_agent_process=163.9276, P12_ppocr_worker_process=171.5138 | 1 |
| cavebots | Delayed `55da1df5f2344fdb85815774bd0add0b`: 10.033s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0054, P03=0.0316, P04=0.0003, P05=0.0000, P06=0.3693, P07=0.0011, P08=3.0000, P08_processing_duration=0.0008, P09=10.0331, P10=6.1216, P11=6.1532, P12=166.4507, P12_agent_process=100.5207, P12_ppocr_worker_process=166.4507 | 1 |
| cavebots | Delayed `94f5b0b66d6442e2b620f063ca404303`: 10.032s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0030, P03=0.0296, P04=0.0003, P05=0.0000, P06=0.5362, P07=0.0020, P08=2.0000, P08_processing_duration=0.0008, P09=10.0322, P10=7.2164, P11=7.2459, P12=163.1190, P12_agent_process=169.2093, P12_ppocr_worker_process=163.1190 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4306 | 0 | 4306 | 0 |
