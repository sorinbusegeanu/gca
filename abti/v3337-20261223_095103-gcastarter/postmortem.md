# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

All three 300-second episodes spent most of their active play probing and repositioning around the cave/outer boundary rather than establishing a resource-to-defense loop. The score traces show repeated battle resets: episode 1 reached an observed peak of 261 s but ended at evaluator raw score 29; episode 2 peaked at 203 s and ended at 87; episode 3 ended at and peaked at 112 s. These are not benchmark best scores. Excavation/resource indicators stayed poor: episode 1 showed Iron and Stone at 0 in repeated states; episode 2 did briefly show Stone 2, then 0 by 238.2 s; episode 3 ended with Iron/Stone 0. No confirmed generator, turret, or factory build outcome is evidenced. Actions physically executed without script/execution failures, but strategic effectiveness is largely unclassified: 0 assessed outcomes per episode. Evidence IDs cite episode-1/2/3: score_progression, gameplay_outcome_metrics, current_state_metrics, representative OCR IDs gga-1:cavebots:4160, gga-1:cavebots:5984, gga-1:cavebots:4764, and representative screenshots gga-1:cavebots:2780, gga-1:cavebots:5984.
Evidence: gga-1:cavebots:4160, gga-1:cavebots:5984, gga-1:cavebots:4764, gga-1:cavebots:2780

#### Recovery

Restarts were confirmed but did not recover a durable best battle: episode 1 had 1 restart averaging 5.86 s; episode 2 had 1 averaging 5.46 s; episode 3 had 2 averaging 5.33 s. Episode 3 score resets at 84.4 s and 194.2 s, and episode 2 at 220 s; episode 1's sampled score resets at 274.8 s. Since score is the best single battle's survival, those later short battles do not replace the earlier observed peaks, but final evaluator scores are respectively 29, 87, and 112. Starting opportunities were 0 recorded in all runs; only restart effectiveness is measured. Evidence IDs cite start_restart_metrics and score_progression per episode.
Evidence: 73c3fa19881a4f4d81abc20c71a286e5, 9777f69f70d3420e95adab77175e2044, 17d80c1904a6488d961e6b32359c7c08, 89d0a7903e99438cb755370b4640d09d, health-step-936, health-step-771, health-step-291

#### Execution

The executor itself was reliable: each run reports zero validation/rejection/execution failures and 231–232 completed verified steps. Ineffective-looking patterns are repeated identical clicks and key holds (e.g., 14–15 repeated clicks early, plus repeated right-click/arrow movement) with no objective resource gain evidence; treat these as unproductive-looking, not formally classified outcomes. OCR supplies explicit failure feedback: “Error: can't dig here,” “Unreachable block,” and “Outer block (indestructible).” Digging at such targets should stop and trigger target re-localization. Some right-click “move here” interactions were advised, but many repeated clicks were apparently issued without clearing/confirming the order. Evidence IDs cite repeated_action_candidates, verified_steps, and OCR observation IDs.
Evidence: gga-1:cavebots:4952, gga-1:cavebots:4160, gga-1:cavebots:5984, gga-1:cavebots:3284, gga-1:cavebots:2780

#### Strategic LLM

The strategic model correctly recognized the objective, resource shortage, and basic controls, and repeatedly proposed digging, moving the Core, and building generators/turrets. Contribution appears weak: responses repeatedly mislocated the Core, contradicted prior state, and kept proposing near-identical cardinal digs despite recurring unreachable/can't-dig feedback and the indestructible outer boundary. Recommendations arrived about 8.4–8.5 s after source observation (median), with source-to-execution around 9.2–9.4 s; spatial recommendations were overwhelmingly uncertain or stale. Therefore advice was often late and not sufficiently conditioned on fresh game state. Runtime attribution/learning cannot be concluded: 0 recorded formal outcome assessments does not establish absent reward attribution or CPU learning. Evidence IDs cite freshness metrics, memory findings, and representative failure OCR.
Evidence: gga-1:cavebots:192, gga-1:cavebots:2780, gga-1:cavebots:5984, gga-1:cavebots:4952, gga-1:cavebots:4160

#### OCR

OCR captured actionable instructions and errors: “RMB to move here” / “Order: move here,” “Unreachable block,” “Error: can't dig here,” and “Outer block (indestructible).” However 4,196–4,282 OCR regions per run had zero strategically classified messages; this indicates missing postmortem classification, not that the runtime controller ignored OCR. Resource labels were often noisy (for example Iron/Stone readings), while final screenshots/recognized text still indicate scarce or zero Iron/Stone. Evidence IDs cite the OCR observations and screenshot observation IDs.
Evidence: gga-1:cavebots:468, gga-1:cavebots:2780, gga-1:cavebots:5984, gga-1:cavebots:4160, gga-1:cavebots:4764

#### Memory

Retained strategic memory contains useful general facts—dig only adjacent to open ground, use right-click to move, gather resources before building, and build defenses—but it did not reliably retain or apply the critical run-specific lesson that repeated target coordinates were invalid or that the outer block was indestructible. Later findings continued to assert contradictory Core locations and propose more similar digs. Memory entries also included execution history, but repeated unproductive patterns were not clearly converted into a stop/replan rule. Evidence IDs cite representative strategic-memory response IDs and associated OCR feedback.
Evidence: fe4e82940a6f4db6b486450f9e24e4c4, 22be995557b54638af6a07352090c091, b3d0b5e7aaef476faa27fc2f510a5baa, 03d205c75bb347d08b3680dbc413a50d, 752c8515669c4252aeaf4b621adbdeb9

#### Prioritized recommendations

1. Make game-start handling explicit and fast: verify PLAY opens a battle, then preserve the strongest battle and avoid unnecessary restarts. Track the best battle timer separately from current-battle time and final evaluator score. (evidence: 73c3fa19881a4f4d81abc20c71a286e5, 9777f69f70d3420e95adab77175e2044, 17d80c1904a6488d961e6b32359c7c08, health-step-936, health-step-771)
2. Add an OCR-driven dig guard: after “can't dig here,” “Unreachable block,” or “Outer block (indestructible),” blacklist that target/edge and re-localize the Core and adjacent open tiles before another dig. Do not repeat a failed coordinate without new visual confirmation. (evidence: gga-1:cavebots:4952, gga-1:cavebots:4160, gga-1:cavebots:5984, gga-1:cavebots:2780)
3. Use a short, verified economy sequence: mine a confirmed reachable resource tile, check resource delta, then build a generator and verify placement/output; proceed to turret/factory only after requirements are met. Current runs show no durable Iron/Stone accumulation or verified defense build. (evidence: gga-1:cavebots:468, gga-1:cavebots:4764, gga-1:cavebots:5984, gga-1:cavebots:5308)
4. Reduce strategic latency and stale spatial actions. Refresh the screenshot immediately before spatial commands, shorten recommendation cadence or use a fast local policy for repeated low-level actions, and reject recommendations whose source frame no longer matches the board. (evidence: fe4e82940a6f4db6b486450f9e24e4c4, 54f464315fae4801b229ebbfb6cf7d78, becc4d834898434eb788572a637c2d77)
5. Turn outcome monitoring on for this game: assess action success using tile/resource changes and explicit OCR feedback; record effective/ineffective/uncertain outcomes rather than relying on pixel-change alone. Preserve the distinction between observed peak and final evaluator score in reporting. (evidence: gga-1:cavebots:4952, gga-1:cavebots:5984, health-step-936, health-step-771)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome telemetry is too thin to guide improvement: zero A03 classifications and no resource-delta score records leave many executed actions strategically unverified. This is a postmortem classification gap, not evidence that runtime reward attribution or CPU learning was absent.
- Strategic requests arrive too slowly for spatial play: roughly 7.4–7.5 s mean response latency and about 9.2–9.4 s source-to-execution, often on stale or uncertain frames. Reduce the loop latency and gate spatial actions on a fresh observation.
- Script registration is noisy: 119–129 scripts were registered per episode, often near-duplicate coordinates/durations and many with no selection. Consolidate by intent and parameterize target/duration rather than accumulating one-offs.
- Action delivery is mostly reliable (zero execution failures, 231–232 completed steps per run), so score improvement should focus on policy and feedback loops rather than executor reliability. A small number of long movement requests were only partially held/unverified.

### Game-specific problems

- Cavebots’ main failure is not establishing a repeatable resource-to-defense cycle: Iron/Stone remained scarce or zero, and no generator/turret/factory outcome was verified. Repeated digging and repositioning therefore did not produce a durable score strategy.
- Repeated OCR warnings—“can’t dig here,” “Unreachable block,” and “Outer block (indestructible)”—were not converted into a stop/re-localize rule; continuing to target such tiles wastes actions.
- Battle survival was inconsistent. Final evaluator scores were 29/0.435, 87/0.3383, and 112/0.1867 normalized/raw as supplied per run; observed peaks were 261, 203, and 112. Do not treat those peaks as final scores or as benchmark bests. Unnecessary restarts and weak preservation of the strongest battle are plausible contributors, not proven causes.
- OCR frequently exposed resource labels, movement prompts, and errors, but none of the thousands of regions received strategic classification. This prevents reliable learning about which targets and scripts worked.

### Transferable gameplay knowledge

- Treat explicit action feedback as a state transition signal: after an unreachable/invalid/indestructible target, blacklist it and re-localize before retrying.
- Use short closed-loop sequences: confirm a reachable resource tile, dig, verify the resource change, then build and verify. Do not infer success from pixel changes alone.
- Keep best-battle survival, current-battle timer, final evaluator score, and benchmark best as separate quantities; the benchmark best is not supplied here.
- Right-click is the move/order interaction and digging requires reachable adjacent ground, but the controller should validate current geometry before applying these general rules.

### Script consolidation decisions

- Replace proliferating coordinate-specific dig scripts with a small set of parameterized actions: dig-adjacent-resource, move-core-to-confirmed-tile, build-generator, and build-defense, each requiring fresh-state validation.
- Retain the small, verified primitives for keypresses/clicks and the executor’s input normalization; merge duplicate cardinal-dig and movement variants, and retire scripts with no selections or repeated invalid outcomes.
- Add a common feedback contract to every gameplay script: record target/frame, expected state delta, observed result, and explicit OCR error; stop or replan on mismatch.

### Prioritized recommendations

- P0 — Build a fast feedback policy for Cavebots: refresh board state immediately before each spatial action, reject stale recommendations, and use OCR error prompts to blacklist targets. This directly addresses repeated invalid excavation and delayed spatial commands.
- P0 — Establish a verified economy loop and defense milestone: mine only confirmed reachable resources, check inventory change, build a generator, verify it, then build defenses. Prioritize survival-producing actions over exploratory digging.
- P1 — Preserve the strongest battle: make start/restart decisions explicit and restart only when current state warrants it; track best battle separately and avoid sacrificing it for unverified experiments.
- P1 — Reduce strategic latency through local/simple rules for repeated low-level actions and fewer blocking model calls; use the slower strategic model for planning, not frame-sensitive target selection.
- P2 — Instrument outcome assessment and consolidate scripts. Classify action outcomes from resource/tile changes and OCR, then retain only reusable primitives supported by observed success; evaluate score changes across repeated runs.

## Deterministic evidence and metrics

## cavebots — v3337-20261223_095103-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 29.0; highest observed evaluator sample: 261.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 28 change(s) across Energy: 28 increased and 0 decreased; maximum values changed in 0 reading(s); 27 change(s) overlap verified script executions. Progress attribution: 1 passive, 17 action-associated, and 10 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4196; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4196.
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

- Average findings length: 97.2 words across 35 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3337-20261223_095103-gcastarter_r02_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 87.0; highest observed evaluator sample: 203.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 30 change(s) across Energy, stone: 28 increased and 2 decreased; maximum values changed in 0 reading(s); 30 change(s) overlap verified script executions. Progress attribution: 0 passive, 12 action-associated, and 18 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4201; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4201.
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

- Average findings length: 99.4 words across 35 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3337-20261223_095103-gcastarter_r03_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 112.0; highest observed evaluator sample: 112.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 28 change(s) across Energy: 27 increased and 1 decreased; maximum values changed in 0 reading(s); 28 change(s) overlap verified script executions. Progress attribution: 1 passive, 10 action-associated, and 17 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4282; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4282.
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

- Average findings length: 97.3 words across 34 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 5.49s | 5.49s | 4 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 1458 | 0 | 2186 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/694 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 693/718 (96.5%) | 694/718 (96.7%) | 0/718 (0.0%) | 664/718 (92.5%) | 404/718 (56.3%) | 227/718 (31.6%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 694 | 0 | 0 | 0 | 0 | 0 | 0/694 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 133 | 8.41s / 9.69s | 0.84s / 4.23s | 9.31s / 10.52s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 27 | 103 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0297 | 0.0344 | 0.0379 | 111 |
| cavebots | Strategic prompt construction (P02) | 0.0051 | 0.0100 | 0.0168 | 111 |
| cavebots | Scheduled to inference submission (P03) | 0.0359 | 0.0459 | 0.5941 | 111 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0005 | 0.0024 | 0.0063 | 1458 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0001 | 106 |
| cavebots | Gameplay callback duration (P06) | 0.3027 | 0.8803 | 1.5672 | 1458 |
| cavebots | Event loop scheduling delay (P07) | 0.0499 | 0.5604 | 0.6288 | 111 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 1458 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0020 | 0.0068 | 1458 |
| cavebots | Strategic request interval (P09) | 10.1467 | 10.6114 | 11.4792 | 108 |
| cavebots | Strategic inference duration (P10) | 7.6039 | 8.7668 | 9.3630 | 108 |
| cavebots | Total strategic request duration (P11) | 7.6866 | 8.8004 | 9.3979 | 108 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 146.5287 | 185.2855 | 228.9674 | 2850 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.4284 | 190.4671 | 228.9674 | 1458 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 156.0069 | 183.1106 | 217.8675 | 1392 |
| cavebots | Delayed strategic requests | N/A | N/A | 106 | 106 |
| cavebots | Delayed `5595a4070b9a410cae438a08806841a5`: 10.574s vs 10.000s | N/A | N/A | P01=0.0334, P02=0.0043, P03=0.0381, P04=0.0013, P05=0.0000, P06=0.5788, P07=0.5353, P08=3.0000, P08_processing_duration=0.0003, P09=10.5740, P10=8.0698, P11=8.1078, P12=179.9713, P12_agent_process=102.8060, P12_ppocr_worker_process=179.9713 | 1 |
| cavebots | Delayed `45bec5cb1a6a4c0da18fa1cdfca117e2`: 10.545s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0085, P03=0.5429, P04=0.0004, P05=0.0000, P06=0.5151, P07=0.0013, P08=1.0000, P08_processing_duration=0.0009, P09=10.5452, P10=8.0300, P11=8.5729, P12=173.9611, P12_agent_process=103.9694, P12_ppocr_worker_process=173.9611 | 1 |
| cavebots | Delayed `b534c9d819724bb69bfad7b4046212d0`: 10.529s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0057, P03=0.5269, P04=0.0004, P05=0.0001, P06=0.4698, P07=0.0011, P08=4.0000, P08_processing_duration=0.0012, P09=10.5288, P10=7.6791, P11=8.2059, P12=173.4160, P12_agent_process=152.3289, P12_ppocr_worker_process=173.4160 | 1 |
| cavebots | Delayed `1b1e8965553a49c6930caceed0765e35`: 10.522s vs 10.000s | N/A | N/A | P01=0.0358, P02=0.0094, P03=0.0459, P04=0.0004, P05=0.0000, P06=0.5393, P07=0.4756, P08=1.0000, P08_processing_duration=0.0007, P09=10.5220, P10=7.4970, P11=7.5429, P12=164.2624, P12_agent_process=103.7837, P12_ppocr_worker_process=164.2624 | 1 |
| cavebots | Delayed `40acf63389074085906f4e2a0ff5134c`: 10.475s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0081, P03=0.0366, P04=0.0010, P05=0.0000, P06=0.5166, P07=0.4373, P08=3.0000, P08_processing_duration=0.0010, P09=10.4746, P10=7.4870, P11=7.5236, P12=158.4561, P12_agent_process=102.7126, P12_ppocr_worker_process=158.4561 | 1 |
| cavebots | Delayed `88f21cb54623454d8518a4106027c4d6`: 10.475s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0050, P03=0.0356, P04=0.0003, P05=0.0000, P06=0.4635, P07=0.4385, P08=2.0000, P08_processing_duration=0.0008, P09=10.4745, P10=6.1187, P11=6.1544, P12=163.8774, P12_agent_process=171.4870, P12_ppocr_worker_process=163.8774 | 1 |
| cavebots | Delayed `e2cf31910d734eb4a65135e09bc781bb`: 10.422s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0168, P03=0.0447, P04=0.0004, P05=0.0000, P06=0.5395, P07=0.3764, P08=3.0000, P08_processing_duration=0.0013, P09=10.4216, P10=7.9788, P11=8.0235, P12=143.3560, P12_agent_process=102.0170, P12_ppocr_worker_process=143.3560 | 1 |
| cavebots | Delayed `f9c7107c8c804f5aa28f290bd3210668`: 10.418s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0030, P03=0.0338, P04=0.0014, P05=0.0000, P06=0.4628, P07=0.4221, P08=2.0000, P08_processing_duration=0.0003, P09=10.4178, P10=7.4629, P11=7.4968, P12=163.6412, P12_agent_process=168.1460, P12_ppocr_worker_process=163.6412 | 1 |
| cavebots | Delayed `22be995557b54638af6a07352090c091`: 10.392s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0043, P03=0.0361, P04=0.0003, P05=0.0000, P06=0.4996, P07=0.3548, P08=3.0000, P08_processing_duration=0.0007, P09=10.3915, P10=7.4701, P11=7.5062, P12=168.9886, P12_agent_process=167.1459, P12_ppocr_worker_process=168.9886 | 1 |
| cavebots | Delayed `9f16c9cf835749ed8be4e38efdf87476`: 10.378s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0079, P03=0.0423, P04=0.0006, P05=0.0000, P06=0.5244, P07=0.3357, P08=2.0000, P08_processing_duration=0.0002, P09=10.3784, P10=7.8915, P11=7.9338, P12=163.7547, P12_agent_process=152.0910, P12_ppocr_worker_process=163.7547 | 1 |
| cavebots | Delayed `6da7bd8311ac4696b5d9196265283d84`: 10.318s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0125, P03=0.0460, P04=0.0019, P05=0.0000, P06=0.5008, P07=0.2714, P08=3.0000, P08_processing_duration=0.0005, P09=10.3180, P10=7.3809, P11=7.4269, P12=159.0540, P12_agent_process=113.6040, P12_ppocr_worker_process=159.0540 | 1 |
| cavebots | Delayed `d54a97b14bd048f4a4769f6a944d1b21`: 10.300s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0034, P03=0.0310, P04=0.0002, P06=0.6203, P07=0.2681, P08=3.0000, P08_processing_duration=0.0007, P09=10.2997, P12=156.1047, P12_agent_process=172.3896, P12_ppocr_worker_process=156.1047 | 1 |
| cavebots | Delayed `b4c4de3b64d34e29890007215cb22aba`: 10.277s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0089, P03=0.0420, P04=0.0004, P05=0.0000, P06=0.5038, P07=0.2348, P08=3.0000, P08_processing_duration=0.0004, P09=10.2773, P10=7.5870, P11=7.6290, P12=174.6152, P12_agent_process=167.6404, P12_ppocr_worker_process=174.6152 | 1 |
| cavebots | Delayed `5224654b59a2471083447bc67e0e2119`: 10.259s vs 10.000s | N/A | N/A | P01=0.0307, P02=0.0040, P03=0.0351, P04=0.0012, P05=0.0000, P06=0.4993, P07=0.2236, P08=2.0000, P08_processing_duration=0.0001, P09=10.2593, P10=7.5334, P11=7.5685, P12=166.7353, P12_agent_process=172.3699, P12_ppocr_worker_process=166.7353 | 1 |
| cavebots | Delayed `20bb4a89f33b4244b8c99cd8a78242bd`: 10.239s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0094, P03=0.0391, P04=0.0005, P05=0.0000, P06=0.5155, P07=0.1996, P08=3.0000, P08_processing_duration=0.0008, P09=10.2391, P10=6.1334, P11=6.1725, P12=155.2013, P12_agent_process=163.1837, P12_ppocr_worker_process=155.2013 | 1 |
| cavebots | Delayed `5b56197e82d44bf9a4ffa44ebfb0128d`: 10.186s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0070, P03=0.0399, P04=0.0003, P05=0.0000, P06=0.5225, P07=0.1453, P08=3.0000, P08_processing_duration=0.0008, P09=10.1860, P10=8.0944, P11=8.1343, P12=163.9706, P12_agent_process=116.2227, P12_ppocr_worker_process=163.9706 | 1 |
| cavebots | Delayed `6cb15d5bc28945a1b9e6f891c46a44f3`: 10.168s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0073, P03=0.0394, P04=0.0003, P05=0.0000, P06=0.5310, P07=0.1278, P08=3.0000, P08_processing_duration=0.0013, P09=10.1679, P10=7.6454, P11=7.6848, P12=181.8267, P12_agent_process=102.6808, P12_ppocr_worker_process=181.8267 | 1 |
| cavebots | Delayed `0c45a927b6d84c94aa8afb1a2bdab88f`: 10.114s vs 10.000s | N/A | N/A | P01=0.0299, P02=0.0046, P03=0.0349, P04=0.0003, P05=0.0000, P06=0.5395, P07=0.0789, P08=3.0000, P08_processing_duration=0.0004, P09=10.1144, P10=7.3429, P11=7.3778, P12=142.4701, P12_agent_process=102.0563, P12_ppocr_worker_process=142.4701 | 1 |
| cavebots | Delayed `3ea19820c6414cfa80195c3966ef900d`: 10.078s vs 10.000s | N/A | N/A | P01=0.0255, P02=0.0094, P03=0.0355, P04=0.0006, P05=0.0000, P06=0.5943, P07=0.0414, P08=4.0000, P08_processing_duration=0.0025, P09=10.0775, P10=5.8912, P11=5.9266, P12=158.6382, P12_agent_process=122.1421, P12_ppocr_worker_process=158.6382 | 1 |
| cavebots | Delayed `1b1d86e24a114ffebbf9cdf0ea03de37`: 10.069s vs 10.000s | N/A | N/A | P01=0.0265, P02=0.0162, P03=0.0434, P04=0.0004, P05=0.0000, P06=0.4992, P07=0.0251, P08=2.0000, P08_processing_duration=0.0008, P09=10.0689, P10=7.4655, P11=7.5089, P12=159.7623, P12_agent_process=102.7800, P12_ppocr_worker_process=159.7623 | 1 |
| cavebots | Delayed `023d5fdbab564b58894dbd0f904be9ed`: 10.047s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0156, P03=0.0456, P04=0.0004, P05=0.0000, P06=0.1377, P07=0.0009, P08=1.0000, P08_processing_duration=0.0002, P09=10.0470, P10=7.2523, P11=7.2979, P12=160.1891, P12_agent_process=102.5436, P12_ppocr_worker_process=160.1891 | 1 |
| cavebots | Delayed `66e6b46ee0cf4b21acd2f24f37dee5f7`: 10.043s vs 10.000s | N/A | N/A | P01=0.0344, P02=0.0066, P03=0.0415, P04=0.0004, P05=0.0000, P06=0.1306, P07=0.0012, P08=3.0000, P08_processing_duration=0.0004, P09=10.0434, P10=7.3563, P11=7.3978, P12=170.9036, P12_agent_process=100.9208, P12_ppocr_worker_process=170.9036 | 1 |
| cavebots | Delayed `affb045d99174e7494aea379d7482e97`: 10.040s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0100, P03=0.0388, P04=0.0003, P05=0.0000, P06=0.5192, P07=0.0010, P08=2.0000, P08_processing_duration=0.0007, P09=10.0403, P10=5.9302, P11=5.9690, P12=162.6700, P12_agent_process=103.2495, P12_ppocr_worker_process=162.6700 | 1 |
| cavebots | Delayed `14d9c1dabec4468b807ce3e055526562`: 10.039s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0045, P03=0.0376, P04=0.0006, P05=0.0000, P06=0.5021, P07=0.0007, P08=3.0000, P08_processing_duration=0.0007, P09=10.0391, P10=8.1513, P11=8.1889, P12=157.7364, P12_agent_process=170.5275, P12_ppocr_worker_process=157.7364 | 1 |
| cavebots | Delayed `530a5e5e7f3e411683fd997743316454`: 10.039s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0085, P03=0.0354, P04=0.0003, P05=0.0000, P06=0.1328, P07=0.0022, P08=2.0000, P08_processing_duration=0.0003, P09=10.0386, P10=7.1160, P11=7.1514, P12=193.7361, P12_agent_process=100.7076, P12_ppocr_worker_process=193.7361 | 1 |
| cavebots | Delayed `68b58e83509b4a22abb8aab28afe5d64`: 10.038s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0068, P03=0.0352, P04=0.0021, P05=0.0000, P06=0.5138, P07=0.0019, P08=2.0000, P08_processing_duration=0.0004, P09=10.0376, P10=7.2401, P11=7.2752, P12=170.5714, P12_agent_process=103.9950, P12_ppocr_worker_process=170.5714 | 1 |
| cavebots | Delayed `a59e49f199b24201aaeb1d12dd6ccb6a`: 10.037s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0071, P03=0.0355, P04=0.0005, P05=0.0000, P06=0.4995, P07=0.0006, P08=0.0000, P08_processing_duration=0.0001, P09=10.0369, P10=7.6910, P11=7.7265, P12=158.6848, P12_agent_process=102.4383, P12_ppocr_worker_process=158.6848 | 1 |
| cavebots | Delayed `e59a9437dadb499bbb838b5b8c8ff6e1`: 10.037s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0032, P03=0.0359, P04=0.0012, P05=0.0000, P06=0.4336, P07=0.0004, P08=3.0000, P08_processing_duration=0.0007, P09=10.0368, P10=8.0637, P11=8.0996, P12=170.0447, P12_agent_process=118.6130, P12_ppocr_worker_process=170.0447 | 1 |
| cavebots | Delayed `1e5f5c9d7aa246f3bc3821d701e7588b`: 10.036s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0061, P03=0.0352, P04=0.0003, P05=0.0000, P06=0.4240, P07=0.0005, P08=3.0000, P08_processing_duration=0.0008, P09=10.0361, P10=7.2243, P11=7.2595, P12=172.2934, P12_agent_process=164.5428, P12_ppocr_worker_process=172.2934 | 1 |
| cavebots | Delayed `dad472451a3a43d1920a1561685e85d9`: 10.036s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0029, P03=0.0339, P04=0.0013, P05=0.0001, P06=0.1249, P07=0.0013, P08=1.0000, P08_processing_duration=0.0004, P09=10.0359, P10=8.0043, P11=8.0382, P12=148.7659, P12_agent_process=103.2014, P12_ppocr_worker_process=148.7659 | 1 |
| cavebots | Delayed `54f464315fae4801b229ebbfb6cf7d78`: 10.034s vs 10.000s | N/A | N/A | P01=0.0265, P02=0.0061, P03=0.0332, P04=0.0003, P05=0.0000, P06=0.4749, P07=0.0008, P08=2.0000, P08_processing_duration=0.0013, P09=10.0345, P10=7.8212, P11=7.8544, P12=153.2152, P12_agent_process=103.3873, P12_ppocr_worker_process=153.2152 | 1 |
| cavebots | Delayed `1fe41e7ab05a44f6b9cdf4129b3688ac`: 10.034s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0054, P03=0.0316, P04=0.0012, P05=0.0000, P06=0.1192, P07=0.0021, P08=3.0000, P08_processing_duration=0.0003, P09=10.0342, P10=7.8449, P11=7.8765, P12=164.2234, P12_agent_process=118.3839, P12_ppocr_worker_process=164.2234 | 1 |
| cavebots | Delayed `becc4d834898434eb788572a637c2d77`: 10.034s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0055, P03=0.0317, P04=0.0015, P05=0.0000, P06=0.5577, P07=0.0013, P08=2.0000, P08_processing_duration=0.0005, P09=10.0336, P10=9.2977, P11=9.3294, P12=188.2829, P12_agent_process=120.6240, P12_ppocr_worker_process=188.2829 | 1 |
| cavebots | Delayed `d3ea248a4fed4f5b968419277e0f161f`: 10.034s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0060, P03=0.0323, P04=0.0004, P05=0.0000, P06=0.1039, P07=0.0008, P08=2.0000, P08_processing_duration=0.0008, P09=10.0336, P10=7.6924, P11=7.7247, P12=179.8658, P12_agent_process=125.7555, P12_ppocr_worker_process=179.8658 | 1 |
| cavebots | Delayed `e21fd9538555401fba12351389570d51`: 10.033s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0042, P03=0.0315, P04=0.0013, P05=0.0000, P06=0.5689, P07=0.0007, P08=1.0000, P08_processing_duration=0.0013, P09=10.0330, P10=7.7318, P11=7.7633, P12=178.9905, P12_agent_process=102.5966, P12_ppocr_worker_process=178.9905 | 1 |
| cavebots | Delayed `3584eb30f64d47a3b7cd1d17674d4344`: 10.714s vs 10.000s | N/A | N/A | P01=0.0331, P02=0.0033, P03=0.0412, P04=0.0013, P05=0.0000, P06=0.1691, P07=0.0519, P08=3.0000, P08_processing_duration=0.0003, P09=10.7140, P10=8.3412, P11=8.3824, P12=177.0559, P12_agent_process=100.9783, P12_ppocr_worker_process=177.0559 | 1 |
| cavebots | Delayed `42e709cde3124c7e8700608d9129ad99`: 10.667s vs 10.000s | N/A | N/A | P01=0.0308, P02=0.0059, P03=0.0373, P04=0.0015, P06=0.6415, P07=0.6288, P08=3.0000, P08_processing_duration=0.0016, P09=10.6666, P12=148.8351, P12_agent_process=119.3612, P12_ppocr_worker_process=148.8351 | 1 |
| cavebots | Delayed `d0716b94cdcd4bf8a38216cc8fef9cb7`: 10.625s vs 10.000s | N/A | N/A | P01=0.0270, P02=0.0048, P03=0.0326, P04=0.0002, P05=0.0000, P06=0.6317, P07=0.5914, P08=2.0000, P08_processing_duration=0.0008, P09=10.6248, P10=7.7276, P11=7.7602, P12=173.3086, P12_agent_process=171.8345, P12_ppocr_worker_process=173.3086 | 1 |
| cavebots | Delayed `2643c42cf8614120875b959827b6521b`: 10.611s vs 10.000s | N/A | N/A | P01=0.0257, P02=0.0051, P03=0.0311, P04=0.0014, P05=0.0001, P06=0.6804, P07=0.5795, P08=3.0000, P08_processing_duration=0.0002, P09=10.6114, P10=8.2750, P11=8.3061, P12=156.3531, P12_agent_process=120.7330, P12_ppocr_worker_process=156.3531 | 1 |
| cavebots | Delayed `2758c4968115446b95eba4928864e197`: 10.548s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0067, P03=0.0387, P04=0.0003, P05=0.0000, P06=0.5235, P07=0.5086, P08=3.0000, P08_processing_duration=0.0012, P09=10.5480, P10=7.6987, P11=7.7375, P12=181.8130, P12_agent_process=103.1553, P12_ppocr_worker_process=181.8130 | 1 |
| cavebots | Delayed `3cf38f0e4ab94e62aa8fee323d49b974`: 10.511s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0069, P03=0.5093, P04=0.0003, P05=0.0000, P06=0.4944, P07=0.0014, P08=3.0000, P08_processing_duration=0.0003, P09=10.5113, P10=7.4123, P11=7.9216, P12=178.5707, P12_agent_process=159.0095, P12_ppocr_worker_process=178.5707 | 1 |
| cavebots | Delayed `020f575b73dc40499ed3bd86696f67e5`: 10.434s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0077, P03=0.0397, P04=0.0014, P05=0.0000, P06=0.5052, P07=0.3934, P08=2.0000, P08_processing_duration=0.0006, P09=10.4336, P10=7.4892, P11=7.5289, P12=148.3567, P12_agent_process=111.3250, P12_ppocr_worker_process=148.3567 | 1 |
| cavebots | Delayed `7501d42b5fbb452bab311ea3a8b218b6`: 10.419s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0046, P03=0.0363, P04=0.0002, P05=0.0000, P06=0.6199, P07=0.3821, P08=1.0000, P08_processing_duration=0.0009, P09=10.4190, P10=7.9580, P11=7.9943, P12=167.4234, P12_agent_process=170.2724, P12_ppocr_worker_process=167.4234 | 1 |
| cavebots | Delayed `35e9876f566643709bd3be0aece266ef`: 10.408s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0064, P03=0.0332, P04=0.0003, P05=0.0000, P06=0.5627, P07=0.3748, P08=4.0000, P08_processing_duration=0.0008, P09=10.4085, P10=8.2976, P11=8.3307, P12=167.4795, P12_agent_process=102.4070, P12_ppocr_worker_process=167.4795 | 1 |
| cavebots | Delayed `4bc5d1dbc90b4b02b61301c35ff6e76b`: 10.307s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0068, P03=0.0363, P04=0.0003, P05=0.0000, P06=0.3242, P07=0.2706, P08=3.0000, P08_processing_duration=0.0005, P09=10.3074, P10=7.5842, P11=7.6205, P12=161.5377, P12_agent_process=177.6050, P12_ppocr_worker_process=161.5377 | 1 |
| cavebots | Delayed `dbbcef8ef53e469284d5a3e9abb6c1a4`: 10.302s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0053, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.6370, P07=0.2655, P08=2.0000, P08_processing_duration=0.0009, P09=10.3021, P10=8.1628, P11=8.1982, P12=217.8675, P12_agent_process=170.1506, P12_ppocr_worker_process=217.8675 | 1 |
| cavebots | Delayed `bc0030e13df7414196a6bf80d256eeb5`: 10.251s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0092, P03=0.0402, P04=0.0004, P05=0.0000, P06=0.4983, P07=0.2105, P08=3.0000, P08_processing_duration=0.0004, P09=10.2514, P10=6.3344, P11=6.3746, P12=179.3721, P12_agent_process=102.7578, P12_ppocr_worker_process=179.3721 | 1 |
| cavebots | Delayed `cd95de7dbcdb4b39af59349ebf1c4716`: 10.242s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0057, P03=0.0376, P04=0.0004, P05=0.0000, P06=0.5106, P07=0.2032, P08=2.0000, P08_processing_duration=0.0004, P09=10.2422, P10=8.2216, P11=8.2592, P12=151.0027, P12_agent_process=170.6807, P12_ppocr_worker_process=151.0027 | 1 |
| cavebots | Delayed `0aed968ef1f840ab9078641c55f1c4f3`: 10.227s vs 10.000s | N/A | N/A | P01=0.0230, P02=0.0097, P03=0.0333, P04=0.0004, P06=0.2109, P07=0.1927, P08=1.0000, P08_processing_duration=0.0003, P09=10.2266, P10=6.9627, P11=6.9960, P12=134.9339, P12_agent_process=154.1729, P12_ppocr_worker_process=134.9339 | 1 |
| cavebots | Delayed `2c60e56192b644e6bd431a09f37b797f`: 10.192s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0080, P03=0.0361, P04=0.0004, P05=0.0000, P06=0.5037, P07=0.1549, P08=3.0000, P08_processing_duration=0.0032, P09=10.1919, P10=7.3858, P11=7.4219, P12=161.6241, P12_agent_process=103.3673, P12_ppocr_worker_process=161.6241 | 1 |
| cavebots | Delayed `5eda005c83eb40f0b4f07488c2831827`: 10.152s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0042, P03=0.0375, P04=0.0018, P05=0.0000, P06=0.4967, P07=0.1142, P08=3.0000, P08_processing_duration=0.0013, P09=10.1522, P10=7.5057, P11=7.5432, P12=174.2122, P12_agent_process=104.0326, P12_ppocr_worker_process=174.2122 | 1 |
| cavebots | Delayed `96851eda500f4377927f1b9a89faa547`: 10.144s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0088, P03=0.0394, P04=0.0004, P05=0.0000, P06=0.4900, P07=0.1038, P08=2.0000, P08_processing_duration=0.0004, P09=10.1437, P10=6.9035, P11=6.9429, P12=170.4158, P12_agent_process=168.7548, P12_ppocr_worker_process=170.4158 | 1 |
| cavebots | Delayed `5fe17e6b64484d91a653edeb179c9112`: 10.118s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0036, P03=0.0324, P04=0.0013, P05=0.0000, P06=0.1308, P07=0.0852, P08=2.0000, P08_processing_duration=0.0004, P09=10.1180, P10=8.4598, P11=8.4922, P12=169.9575, P12_agent_process=161.6248, P12_ppocr_worker_process=169.9575 | 1 |
| cavebots | Delayed `5e9380729af543068e31e4b77c23999e`: 10.056s vs 10.000s | N/A | N/A | P01=0.0265, P02=0.0047, P03=0.0316, P04=0.0012, P05=0.0000, P06=0.4811, P07=0.0242, P08=3.0000, P08_processing_duration=0.0005, P09=10.0564, P10=7.4828, P11=7.5144, P12=152.0933, P12_agent_process=172.4332, P12_ppocr_worker_process=152.0933 | 1 |
| cavebots | Delayed `af3e8cfd0317421db4f06015c6a90a88`: 10.043s vs 10.000s | N/A | N/A | P01=0.0334, P02=0.0077, P03=0.0415, P04=0.0005, P05=0.0000, P06=0.5138, P07=0.0012, P08=2.0000, P08_processing_duration=0.0006, P09=10.0433, P10=7.1065, P11=7.1480, P12=179.2017, P12_agent_process=102.7644, P12_ppocr_worker_process=179.2017 | 1 |
| cavebots | Delayed `ba3d971bbdda4ca9909d66564403e029`: 10.041s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0051, P03=0.0354, P04=0.0003, P05=0.0000, P06=0.6567, P07=0.0022, P08=3.0000, P08_processing_duration=0.0004, P09=10.0406, P10=6.9225, P11=6.9579, P12=170.0044, P12_agent_process=168.7668, P12_ppocr_worker_process=170.0044 | 1 |
| cavebots | Delayed `c9e6c1237c214926a12212ba0ce61c6c`: 10.041s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0070, P03=0.0388, P04=0.0004, P05=0.0000, P06=0.1114, P07=0.0009, P08=2.0000, P08_processing_duration=0.0008, P09=10.0405, P10=7.4507, P11=7.4895, P12=181.5540, P12_agent_process=107.3084, P12_ppocr_worker_process=181.5540 | 1 |
| cavebots | Delayed `94d32edc8cee44e79973194b6c010d38`: 10.038s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0060, P03=0.0372, P04=0.0003, P05=0.0000, P06=0.5202, P07=0.0002, P08=1.0000, P08_processing_duration=0.0004, P09=10.0381, P10=7.1811, P11=7.2183, P12=151.0340, P12_agent_process=160.6530, P12_ppocr_worker_process=151.0340 | 1 |
| cavebots | Delayed `4e837ffe419d4ed49254c18a51c2a154`: 10.038s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0031, P03=0.0352, P04=0.0002, P05=0.0000, P06=0.4922, P07=0.0017, P08=1.0000, P08_processing_duration=0.0003, P09=10.0376, P10=8.1463, P11=8.1815, P12=181.7160, P12_agent_process=119.1114, P12_ppocr_worker_process=181.7160 | 1 |
| cavebots | Delayed `c0e3e6a2622c4c9d93ffbdabf0804232`: 10.037s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0074, P03=0.0360, P04=0.0003, P05=0.0000, P06=0.5162, P07=0.0008, P08=2.0000, P08_processing_duration=0.0055, P09=10.0373, P10=7.9049, P11=7.9409, P12=162.8785, P12_agent_process=104.2117, P12_ppocr_worker_process=162.8785 | 1 |
| cavebots | Delayed `76b050a30b9445f9a55f27772a6ac85a`: 10.037s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0052, P03=0.0361, P04=0.0004, P05=0.0000, P06=0.1091, P07=0.0006, P08=3.0000, P08_processing_duration=0.0004, P09=10.0373, P10=7.5422, P11=7.5783, P12=184.3311, P12_agent_process=134.1910, P12_ppocr_worker_process=184.3311 | 1 |
| cavebots | Delayed `66ab37c763e44b31b49d8674f424f367`: 10.037s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0062, P03=0.0357, P04=0.0003, P05=0.0000, P06=0.4957, P07=0.0009, P08=3.0000, P08_processing_duration=0.0007, P09=10.0370, P10=7.8042, P11=7.8399, P12=176.1424, P12_agent_process=103.9636, P12_ppocr_worker_process=176.1424 | 1 |
| cavebots | Delayed `43636473f4924d50a8b3115d2cf5b340`: 10.037s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0067, P03=0.0360, P04=0.0006, P05=0.0000, P06=0.5037, P07=0.0005, P08=2.0000, P08_processing_duration=0.0003, P09=10.0369, P10=7.4851, P11=7.5211, P12=179.9131, P12_agent_process=104.0197, P12_ppocr_worker_process=179.9131 | 1 |
| cavebots | Delayed `31adf8a33f8643b4baca01df140adb26`: 10.036s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0035, P03=0.0338, P04=0.0004, P05=0.0000, P06=0.1603, P07=0.0009, P08=1.0000, P08_processing_duration=0.0009, P09=10.0355, P10=8.7783, P11=8.8121, P12=179.3277, P12_agent_process=113.2922, P12_ppocr_worker_process=179.3277 | 1 |
| cavebots | Delayed `4af66a02389e4908ba3d7b09d7d9dc59`: 10.035s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0030, P03=0.0345, P04=0.0013, P05=0.0000, P06=0.4308, P07=0.0006, P08=2.0000, P08_processing_duration=0.0004, P09=10.0355, P10=8.2309, P11=8.2654, P12=169.2615, P12_agent_process=107.5160, P12_ppocr_worker_process=169.2615 | 1 |
| cavebots | Delayed `28be86b24c0e486c94a88ce57c13c7b5`: 10.035s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0038, P03=0.0330, P04=0.0015, P05=0.0000, P06=0.4443, P07=0.0012, P08=2.0000, P08_processing_duration=0.0003, P09=10.0353, P10=7.5909, P11=7.6239, P12=173.8884, P12_agent_process=102.7289, P12_ppocr_worker_process=173.8884 | 1 |
| cavebots | Delayed `d6490eff95114af78b2b7bab5ad19798`: 10.035s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0051, P03=0.0336, P04=0.0013, P05=0.0000, P06=0.4917, P07=0.0010, P08=2.0000, P08_processing_duration=0.0005, P09=10.0350, P10=8.7668, P11=8.8004, P12=152.6949, P12_agent_process=185.6683, P12_ppocr_worker_process=152.6949 | 1 |
| cavebots | Delayed `615bee2bf7784316a5508ef0d9d81c30`: 10.034s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0030, P03=0.0323, P04=0.0016, P05=0.0000, P06=0.1086, P07=0.0008, P08=3.0000, P08_processing_duration=0.0008, P09=10.0344, P10=8.0963, P11=8.1285, P12=165.6523, P12_agent_process=177.7105, P12_ppocr_worker_process=165.6523 | 1 |
| cavebots | Delayed `c5d4dcd483f248e48a97161d760e9e0b`: 10.034s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0029, P03=0.0329, P04=0.0013, P05=0.0000, P06=0.5859, P07=0.0005, P08=1.0000, P08_processing_duration=0.0007, P09=10.0343, P10=8.5704, P11=8.6034, P12=173.5110, P12_agent_process=102.3461, P12_ppocr_worker_process=173.5110 | 1 |
| cavebots | Delayed `7784488697ec450faae0424ae433bc0b`: 10.034s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0035, P03=0.0331, P04=0.0013, P05=0.0000, P06=0.4939, P07=0.0003, P08=1.0000, P08_processing_duration=0.0015, P09=10.0339, P10=7.9584, P11=7.9915, P12=177.2780, P12_agent_process=103.1742, P12_ppocr_worker_process=177.2780 | 1 |
| cavebots | Delayed `0bc09706885f4e6a9afbaae1d5dde39c`: 10.033s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0048, P03=0.0322, P04=0.0003, P05=0.0000, P06=0.5024, P07=0.0004, P08=1.0000, P08_processing_duration=0.0007, P09=10.0332, P10=8.2461, P11=8.2783, P12=182.7413, P12_agent_process=187.1984, P12_ppocr_worker_process=182.7413 | 1 |
| cavebots | Delayed `9b475a3ffee347c4929e670335c6b7ee`: 11.479s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0030, P03=0.0362, P04=0.0002, P05=0.0000, P06=0.1387, P07=0.0008, P08=1.0000, P08_processing_duration=0.0008, P09=11.4792, P10=7.1458, P11=7.1820, P12=158.3559, P12_agent_process=185.7962, P12_ppocr_worker_process=158.3559 | 1 |
| cavebots | Delayed `03d205c75bb347d08b3680dbc413a50d`: 10.612s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0043, P03=0.0342, P04=0.0003, P05=0.0000, P06=0.6361, P07=0.5756, P08=3.0000, P08_processing_duration=0.0009, P09=10.6124, P10=7.0947, P11=7.1289, P12=203.4583, P12_agent_process=119.9180, P12_ppocr_worker_process=203.4583 | 1 |
| cavebots | Delayed `fcdefdea2af746aa818836e37d6d1bc4`: 10.604s vs 10.000s | N/A | N/A | P01=0.0343, P02=0.0059, P03=0.0428, P04=0.0002, P05=0.0000, P06=0.5958, P07=0.5604, P08=3.0000, P08_processing_duration=0.0007, P09=10.6038, P10=8.4975, P11=8.5403, P12=178.3478, P12_agent_process=176.0172, P12_ppocr_worker_process=178.3478 | 1 |
| cavebots | Delayed `bcf0f3ef74c34bce80d442dc7c96cfb1`: 10.602s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0071, P03=0.0383, P04=0.0003, P05=0.0000, P06=0.5768, P07=0.5628, P08=2.0000, P08_processing_duration=0.0005, P09=10.6015, P10=7.8166, P11=7.8549, P12=166.7198, P12_agent_process=177.6141, P12_ppocr_worker_process=166.7198 | 1 |
| cavebots | Delayed `a40f82624a2a46079767310f90ada5db`: 10.596s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0053, P03=0.5941, P04=0.0003, P05=0.0000, P06=0.6370, P07=0.0006, P08=1.0000, P08_processing_duration=0.0008, P09=10.5956, P10=7.2309, P11=7.8250, P12=214.3869, P12_agent_process=116.2655, P12_ppocr_worker_process=214.3869 | 1 |
| cavebots | Delayed `6cd7f90b2d8949b1881d2c4022d0eead`: 10.527s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0061, P03=0.0363, P04=0.0003, P05=0.0000, P06=0.5483, P07=0.4899, P08=3.0000, P08_processing_duration=0.0005, P09=10.5269, P10=7.9072, P11=7.9436, P12=201.1050, P12_agent_process=103.2219, P12_ppocr_worker_process=201.1050 | 1 |
| cavebots | Delayed `840818add575471cbe86f88cdd254375`: 10.525s vs 10.000s | N/A | N/A | P01=0.0258, P02=0.0043, P03=0.0304, P04=0.0024, P05=0.0000, P06=0.4985, P07=0.4944, P08=3.0000, P08_processing_duration=0.0007, P09=10.5254, P10=7.5482, P11=7.5786, P12=154.4991, P12_agent_process=176.9629, P12_ppocr_worker_process=154.4991 | 1 |
| cavebots | Delayed `752c8515669c4252aeaf4b621adbdeb9`: 10.493s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0056, P03=0.0335, P04=0.0004, P05=0.0000, P06=0.5974, P07=0.4560, P08=2.0000, P08_processing_duration=0.0010, P09=10.4926, P10=7.2420, P11=7.2756, P12=202.8642, P12_agent_process=102.3294, P12_ppocr_worker_process=202.8642 | 1 |
| cavebots | Delayed `022fa00052af4f8488fc20c52a61b4c7`: 10.456s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0031, P03=0.0330, P04=0.0002, P05=0.0000, P06=0.5873, P07=0.4227, P08=3.0000, P08_processing_duration=0.0007, P09=10.4562, P10=6.8849, P11=6.9178, P12=130.4663, P12_agent_process=102.9263, P12_ppocr_worker_process=130.4663 | 1 |
| cavebots | Delayed `3b8381953c194319a61e762a0aab67f6`: 10.402s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0030, P03=0.0313, P04=0.0015, P05=0.0000, P06=0.5727, P07=0.3688, P08=2.0000, P08_processing_duration=0.0008, P09=10.4022, P10=8.4555, P11=8.4869, P12=156.4685, P12_agent_process=177.6615, P12_ppocr_worker_process=156.4685 | 1 |
| cavebots | Delayed `b52f975bd90144a6a9bd3137db78da9f`: 10.361s vs 10.000s | N/A | N/A | P01=0.0299, P02=0.0044, P03=0.0347, P04=0.0002, P05=0.0000, P06=0.5976, P07=0.3256, P08=3.0000, P08_processing_duration=0.0005, P09=10.3611, P10=7.9684, P11=8.0031, P12=164.8427, P12_agent_process=175.6667, P12_ppocr_worker_process=164.8427 | 1 |
| cavebots | Delayed `b0a92d57b15543ab985a399d112734d2`: 10.270s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0064, P03=0.0349, P04=0.0012, P06=0.5844, P07=0.2344, P08=4.0000, P08_processing_duration=0.0014, P09=10.2699, P10=9.3630, P11=9.3979, P12=168.9744, P12_agent_process=163.3555, P12_ppocr_worker_process=168.9744 | 1 |
| cavebots | Delayed `ce23708cf45847b7be9b4884e107215e`: 10.252s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0044, P03=0.0371, P04=0.0004, P05=0.0000, P06=0.2366, P07=0.2142, P08=2.0000, P08_processing_duration=0.0005, P09=10.2518, P10=8.7742, P11=8.8113, P12=153.5020, P12_agent_process=101.4174, P12_ppocr_worker_process=153.5020 | 1 |
| cavebots | Delayed `fb7ff85e467b4d07973fd51bf1379a35`: 10.242s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0124, P03=0.0398, P04=0.0003, P06=0.5964, P07=0.2022, P08=3.0000, P08_processing_duration=0.0005, P09=10.2424, P12=158.8104, P12_agent_process=173.7824, P12_ppocr_worker_process=158.8104 | 1 |
| cavebots | Delayed `e89ed76ce36e40068953416d1b469009`: 10.240s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0022, P03=0.0332, P04=0.0005, P05=0.0000, P06=0.4125, P07=0.2372, P08=3.0000, P08_processing_duration=0.0015, P09=10.2400, P10=7.0471, P11=7.0803, P12=154.6006, P12_agent_process=103.0269, P12_ppocr_worker_process=154.6006 | 1 |
| cavebots | Delayed `344448058f8a47e8a839131e0737067e`: 10.214s vs 10.000s | N/A | N/A | P01=0.0379, P02=0.0048, P03=0.0430, P04=0.0005, P05=0.0000, P06=0.6016, P07=0.1707, P08=2.0000, P08_processing_duration=0.0008, P09=10.2142, P10=6.7143, P11=6.7573, P12=140.7668, P12_agent_process=102.4784, P12_ppocr_worker_process=140.7668 | 1 |
| cavebots | Delayed `c994646f7c1d4e5b85d5264aa1999ed2`: 10.172s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0037, P03=0.0354, P04=0.0002, P05=0.0000, P06=0.1689, P07=0.1357, P08=1.0000, P08_processing_duration=0.0002, P09=10.1716, P10=7.3580, P11=7.3934, P12=171.1511, P12_agent_process=100.7275, P12_ppocr_worker_process=171.1511 | 1 |
| cavebots | Delayed `2943fdcc69b5414fbbf94801bf309837`: 10.164s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0031, P03=0.0331, P04=0.0002, P05=0.0000, P06=0.5758, P07=0.1281, P08=2.0000, P08_processing_duration=0.0006, P09=10.1636, P10=7.0770, P11=7.1102, P12=172.8294, P12_agent_process=175.4155, P12_ppocr_worker_process=172.8294 | 1 |
| cavebots | Delayed `f1e2ae8c663b4619b32180b99c69396c`: 10.153s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0070, P03=0.0369, P04=0.0018, P05=0.0000, P06=0.6247, P07=0.1159, P08=1.0000, P08_processing_duration=0.0002, P09=10.1534, P10=7.5991, P11=7.6360, P12=163.6321, P12_agent_process=171.5309, P12_ppocr_worker_process=163.6321 | 1 |
| cavebots | Delayed `e7b6eb76c81342ad937ee37e77278107`: 10.151s vs 10.000s | N/A | N/A | P01=0.0272, P02=0.0069, P03=0.0345, P04=0.0002, P05=0.0000, P06=0.5555, P07=0.1160, P08=2.0000, P08_processing_duration=0.0004, P09=10.1511, P10=6.8716, P11=6.9061, P12=185.7951, P12_agent_process=178.9147, P12_ppocr_worker_process=185.7951 | 1 |
| cavebots | Delayed `e3a27a57b016428f81a2711c37802b7f`: 10.150s vs 10.000s | N/A | N/A | P01=0.0333, P02=0.0035, P03=0.0372, P04=0.0012, P05=0.0000, P06=0.1268, P07=0.1117, P08=1.0000, P08_processing_duration=0.0003, P09=10.1496, P10=8.0963, P11=8.1335, P12=148.7585, P12_agent_process=102.4392, P12_ppocr_worker_process=148.7585 | 1 |
| cavebots | Delayed `b3d0b5e7aaef476faa27fc2f510a5baa`: 10.142s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0043, P03=0.0325, P04=0.0013, P05=0.0000, P06=0.1541, P07=0.1087, P08=1.0000, P08_processing_duration=0.0005, P09=10.1419, P10=7.3663, P11=7.3988, P12=162.2956, P12_agent_process=120.8397, P12_ppocr_worker_process=162.2956 | 1 |
| cavebots | Delayed `0f47172eb5d54ecda639207d77c7ca71`: 10.092s vs 10.000s | N/A | N/A | P01=0.0335, P02=0.0072, P03=0.0411, P04=0.0002, P05=0.0000, P06=0.5830, P07=0.0499, P08=2.0000, P08_processing_duration=0.0005, P09=10.0918, P10=7.8384, P11=7.8796, P12=173.4455, P12_agent_process=174.2586, P12_ppocr_worker_process=173.4455 | 1 |
| cavebots | Delayed `4cfc69b4b7cb43f19485f1623b009eb9`: 10.091s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0052, P03=0.0385, P04=0.0016, P05=0.0000, P06=0.5982, P07=0.0516, P08=4.0000, P08_processing_duration=0.0004, P09=10.0907, P10=7.6499, P11=7.6884, P12=163.6692, P12_agent_process=121.6289, P12_ppocr_worker_process=163.6692 | 1 |
| cavebots | Delayed `5841ffbc0c504fcdb4c41addfdda70fe`: 10.075s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0046, P03=0.0342, P04=0.0012, P05=0.0000, P06=0.5038, P07=0.0406, P08=3.0000, P08_processing_duration=0.0003, P09=10.0754, P10=9.0089, P11=9.0431, P12=166.1675, P12_agent_process=121.2825, P12_ppocr_worker_process=166.1675 | 1 |
| cavebots | Delayed `140f1438569b404590d1385423888852`: 10.047s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0058, P03=0.0353, P04=0.0021, P05=0.0000, P06=0.6018, P07=0.0109, P08=3.0000, P08_processing_duration=0.0010, P09=10.0468, P10=7.7711, P11=7.8064, P12=156.4330, P12_agent_process=100.7203, P12_ppocr_worker_process=156.4330 | 1 |
| cavebots | Delayed `805b64fe98c64875853703d519653454`: 10.041s vs 10.000s | N/A | N/A | P01=0.0360, P02=0.0036, P03=0.0399, P04=0.0003, P05=0.0000, P06=0.3908, P07=0.0005, P08=2.0000, P08_processing_duration=0.0004, P09=10.0409, P10=7.7984, P11=7.8382, P12=179.5187, P12_agent_process=108.2532, P12_ppocr_worker_process=179.5187 | 1 |
| cavebots | Delayed `6c0a7e684e9648e88945ccabf5f5532f`: 10.038s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0051, P03=0.0369, P04=0.0013, P05=0.0000, P06=0.5425, P07=0.0007, P08=3.0000, P08_processing_duration=0.0009, P09=10.0381, P10=7.2343, P11=7.2712, P12=170.7665, P12_agent_process=103.1569, P12_ppocr_worker_process=170.7665 | 1 |
| cavebots | Delayed `f7768128d245470f85a72d1088fc44db`: 10.037s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0042, P03=0.0340, P04=0.0009, P05=0.0000, P06=0.5238, P07=0.0011, P08=2.0000, P08_processing_duration=0.0011, P09=10.0371, P10=7.7416, P11=7.7756, P12=157.3341, P12_agent_process=102.9068, P12_ppocr_worker_process=157.3341 | 1 |
| cavebots | Delayed `9fbd58140c0049fcb3219ee2fce8a915`: 10.037s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0040, P03=0.0362, P04=0.0005, P05=0.0000, P06=0.4962, P07=0.0003, P08=3.0000, P08_processing_duration=0.0009, P09=10.0371, P10=6.3350, P11=6.3712, P12=158.3137, P12_agent_process=171.5711, P12_ppocr_worker_process=158.3137 | 1 |
| cavebots | Delayed `8e072201bf584a1584e3d973d4eed85c`: 10.036s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0035, P03=0.0348, P04=0.0002, P05=0.0000, P06=0.6388, P07=0.0004, P08=2.0000, P08_processing_duration=0.0005, P09=10.0360, P10=8.0193, P11=8.0541, P12=157.6962, P12_agent_process=121.3229, P12_ppocr_worker_process=157.6962 | 1 |
| cavebots | Delayed `7d5c1ae8c8da4742bee7324df7b54fcf`: 10.036s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0037, P03=0.0336, P04=0.0013, P05=0.0000, P06=0.4340, P07=0.0012, P08=2.0000, P08_processing_duration=0.0004, P09=10.0359, P10=7.4584, P11=7.4921, P12=175.3470, P12_agent_process=102.5501, P12_ppocr_worker_process=175.3470 | 1 |
| cavebots | Delayed `c2a826ab0d4b4a65a3708c6592e17d40`: 10.036s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0049, P03=0.0342, P04=0.0003, P05=0.0000, P06=0.2778, P07=0.0009, P08=3.0000, P08_processing_duration=0.0004, P09=10.0357, P10=7.8664, P11=7.9006, P12=157.4535, P12_agent_process=198.7936, P12_ppocr_worker_process=157.4535 | 1 |
| cavebots | Delayed `2d57b8d1e8f342d7816db3ff081b8300`: 10.035s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0045, P03=0.0335, P04=0.0013, P05=0.0000, P06=0.4930, P07=0.0010, P08=3.0000, P08_processing_duration=0.0010, P09=10.0350, P10=8.7028, P11=8.7363, P12=175.3459, P12_agent_process=116.6383, P12_ppocr_worker_process=175.3459 | 1 |
| cavebots | Delayed `ca62de1aac6943139d85ab469885c3a4`: 10.035s vs 10.000s | N/A | N/A | P01=0.0250, P02=0.0036, P03=0.0288, P04=0.0003, P05=0.0000, P06=0.6215, P07=0.0021, P08=3.0000, P08_processing_duration=0.0004, P09=10.0348, P10=7.0790, P11=7.1078, P12=149.6831, P12_agent_process=117.0861, P12_ppocr_worker_process=149.6831 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 12679 | 0 | 12679 | 0 |
