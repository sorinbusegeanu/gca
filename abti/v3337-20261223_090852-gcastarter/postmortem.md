# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score was 167 (normalized 0.2783); this is not a separate benchmark best. The first battle reached 124 s before defeat, then the restarted battle advanced to 167 s by run end. Gameplay focused on digging and repeated Core relocation, but no generator, turret, or bot factory construction was observed; Iron stayed at 0 and Stone generally at 0–2. Thus the core survival/defense objective was not achieved. Effective actions are uncertain because no formal per-execution outcome assessments were recorded. Deterministic trace shows 229 completed script steps and no validation or execution failures, but physical completion alone does not establish gameplay benefit. Repeated clicking at fixed coordinates and repeated movement commands were common; many correlated digs had unchanged resource readings, while only some digs coincided with resource changes. Pixel changes alone do not establish action causality.
Evidence: gga-1:cavebots:2608, gga-1:cavebots:5996, health-step-446, stop-final, gga-1:cavebots:1892, gga-1:cavebots:2528, gga-1:cavebots:3172, gga-1:cavebots:4284, gga-1:cavebots:5140, gga-1:cavebots:5836

#### Recovery

One restart was confirmed, taking about 3.8 s. The trace therefore shows successful restart execution, but the second battle only reached 167 s by the 300 s run cutoff; restart did not produce a full-episode survival or win. A rapid, intentional restart after defeat is useful, but the restarted strategy repeated the same resource and defense bottlenecks. No separate initial start was counted, so start effectiveness is unknown.
Evidence: 15ed6edf39304db6857b458b4a1518fc, gga-1:cavebots:2608, health-step-516, stop-final

#### Execution

Physical action delivery was generally reliable: 229 completed steps, zero validation failures, zero execution failures. However, delivery reliability did not imply strategic effectiveness: repeated digs/moves continued without verified construction or resource stockpiles. Two listed actions were pending/unconfirmed, including the final action. One attempted camera scroll was pending/unconfirmed and shorter than requested. Overall outcome assessments were 0/231, so individual action effectiveness cannot be formally classified.
Evidence: 02677d07027743398e08facc7ab1558e, 3218b5b9e6164218a8ce91f4485177bb, 5478ac2a3e474cfe980eeb492e7d037d, c7557e6c29d64effa0ab3296951aa844, gameplay_outcome_metrics, 98da1409634349fc9c8d87967f5b21cd

#### Strategic LLM

The strategic model produced 35 responses from 37 requests, with 36 terminal and one unanswered; mean response latency was 7.56 s (p95 8.23 s). Recommendations often correctly recalled the need to dig adjacent to open ground, collect Iron/Stone, then build defenses, but execution did not converge: findings repeatedly proposed digging or moving the Core, with stale/uncertain spatial context and no observed defenses. Of 45 correlated recommendations, spatial status was stale for 10 and uncertain for 34; source-to-execution median delay was 9.35 s. Recommendations therefore arrived too slowly and often relied on outdated positions, limiting contribution. No formal outcome labels exist to quantify strategic contribution.
Evidence: strategic_llm, recommendation_freshness_metrics, 0640f7b3501e4ebfaa84714fce575e9c, 7baeeb6b4eaf43af9387395b2a1c420f, 298136f7a4e74d08a6f21fc5b56c7df1, 894a280fbf6143369218825d2a96c3ed

#### OCR

OCR recognized 4,151 regions, including significant instructions/errors: “LMB to dig here,” “RMB to move here,” “Unreachable block,” “Error: can't dig here,” and “Outer block (indestructible).” These messages were useful for diagnosing illegal/unreachable targets and the indestructible boundary, but the trace shows repeated attempts at similar locations afterward. Zero strategically classified OCR regions means no formal postmortem classifications were recorded; it does not show that runtime control ignored OCR. Failure-message counters report zero detections despite OCR examples, indicating classification coverage is incomplete or inconsistent.
Evidence: gga-1:cavebots:3600, gga-1:cavebots:4252, gga-1:cavebots:3188, gga-1:cavebots:2416, gga-1:cavebots:2608, gga-1:cavebots:5996, gameplay_failure_metrics

#### Memory

Strategic memory retained a valid rule that digging requires a target adjacent to open ground and noted prior “can't dig here”/“Unreachable block” failures. It also repeatedly retained the resource bottleneck and intended build sequence. But the same uncertain spatial assumptions and dig-toward-wall plan recurred, and memory updates did not prevent repeated unproductive targeting. Useful knowledge was retained, but its application was weak. Five memory records were omitted from the supplied sample, so conclusions about the entire memory history are limited.
Evidence: 0640f7b3501e4ebfaa84714fce575e9c, 795ed6f052d14321bba317dde92c759a, 22448783b435419f88a142eab542336a, gameplay_outcome_metrics

#### Prioritized recommendations

1. Replace repeated blind digging with a short feedback loop: inspect current view, identify the Core and confirmed reachable adjacent target, issue one dig, then verify resource change or explicit success/error before selecting the next tile. On “can't dig here,” “Unreachable block,” or indestructible-boundary messages, blacklist that target and re-localize rather than retrying nearby coordinates from stale screenshots. (evidence: gga-1:cavebots:48, gga-1:cavebots:2416, gga-1:cavebots:3188, gga-1:cavebots:4252, gga-1:cavebots:5996, recommendation_freshness_metrics)
2. Use an explicit economy-to-defense build plan: prioritize reachable Iron and Stone, then build the required generator(s) and defensive turret/bot production before advancing toward the mutant base. Verify each building through state/UI feedback; do not spend the episode mostly relocating the Core or digging without confirming resource gains. (evidence: gga-1:cavebots:872, gga-1:cavebots:2020, gga-1:cavebots:5020, gga-1:cavebots:5800, gga-1:cavebots:5996, gameplay_failure_metrics)
3. Reduce strategic latency and stale spatial plans: shorten requests/findings, re-observe after camera or Core movement, and avoid batching long sequences of coordinate-specific actions from one screenshot. The current ~9.35 s median source-to-execution delay is costly in a live defense game. (evidence: strategic_llm, recommendation_freshness_metrics, cd29f406871840f4a890351279475d75, 894a280fbf6143369218825d2a96c3ed)
4. Make restart recovery conditional on the cause of defeat: restart promptly, but reset into an improved opening policy rather than repeating the same dig/move loop. Preserve the confirmed ~3.8 s restart effectiveness while changing the post-restart plan. (evidence: 15ed6edf39304db6857b458b4a1518fc, gga-1:cavebots:2608, health-step-516)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Evidence is too thin for reliable attribution: 0/231 outcome assessments and no score-change readings; completed physical steps cannot validate gameplay benefit. [gameplay_outcome_metrics]
- OCR classification is incomplete: 4,151 recognized regions await assessment while detected failures remain zero, despite visible failure/instruction text. This is a postmortem coverage gap, not proof runtime ignored OCR. [gameplay_failure_metrics]
- Spatial recommendations frequently lack fresh context: 44/45 are stale or uncertain, with 9.35 s median source-to-execution delay. [recommendation_freshness_metrics]

### Game-specific problems

- Cavebots ended at evaluator score 167 / normalized 0.2783; the highest observed evaluator score is also 167, and no separate benchmark best was supplied. The run reached 124 before defeat, restarted, then finished at 167 without completing the objective. [stop-final, health-step-446, gga-1:cavebots:2608]
- Strategy over-invested in digging and Core movement without converging on resources or defenses: Iron remained 0, Stone was generally 0–2, and no generator, turret, or bot factory construction was observed. [gga-1:cavebots:872, gga-1:cavebots:5996]
- Illegal/unreachable and indestructible targets were followed by repeated similar targeting; intended economy-to-defense actions were not verified. [gga-1:cavebots:2416, gga-1:cavebots:3188, gga-1:cavebots:1892]

### Transferable gameplay knowledge

- For Cavebots, dig only confirmed reachable tiles adjacent to open ground; blacklist targets after “can't dig here,” “Unreachable block,” or indestructible-boundary feedback. [gga-1:cavebots:2416, gga-1:cavebots:3188]
- Use a resource-confirmed economy-to-defense sequence before advancing: collect Iron/Stone, then build required generation and defenses, verifying each step through UI/state feedback. [gga-1:cavebots:872, gga-1:cavebots:5996]
- A fast restart is operationally useful (confirmed in about 3.8 s), but must reset into a materially improved opening rather than repeat the failed loop. [15ed6edf39304db6857b458b4a1518fc, gga-1:cavebots:2608]

### Script consolidation decisions

- Replace the many coordinate-named dig variants with a small parameterized, observation-grounded dig action; keep coordinates ephemeral and require fresh localization before execution. [script_changes, recommendation_freshness_metrics]
- Consolidate repeated Core relocation and generic CPU clicks into explicit, state-checked primitives; preserve validated input-delivery mechanics, not unverified gameplay macros. [script_execution_counts, script_changes]
- Drop or repair long multi-target dig sequences that execute from one stale view; use one action followed by resource/error verification. [dig_tunnel_east, recommendation_freshness_metrics]

### Prioritized recommendations

- 1. Highest expected score gain: implement a short closed-loop dig policy—re-observe, choose a confirmed reachable adjacent target, dig once, verify resource/error, and blacklist failed targets. [gga-1:cavebots:2416, gga-1:cavebots:3188, gga-1:cavebots:5996]
- 2. Enforce economy-to-defense milestones and stop unproductive Core moves; verify resource stockpiles and each building before proceeding. [gga-1:cavebots:872, gga-1:cavebots:5996]
- 3. Reduce stale-plan exposure by shortening strategic responses, refreshing after movement/camera changes, and avoiding coordinate batches; median recommendation age at execution is about 9.35 s. [recommendation_freshness_metrics, cd29f406871840f4a890351279475d75]
- 4. Improve harness outcome instrumentation: classify OCR failure messages and attach verified per-action outcome/resource deltas, so future score changes can be attributed rather than inferred from pixels. [gameplay_outcome_metrics, gameplay_failure_metrics]
- 5. Make restart trigger a revised opening policy while retaining the confirmed rapid recovery path. [15ed6edf39304db6857b458b4a1518fc, health-step-516]

## Deterministic evidence and metrics

## cavebots — v3337-20261223_090852-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 167.0; highest observed evaluator sample: 167.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 31 change(s) across Energy, StONE: 29 increased and 2 decreased; maximum values changed in 0 reading(s); 31 change(s) overlap verified script executions. Progress attribution: 0 passive, 22 action-associated, and 9 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4151; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4151.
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

- Average findings length: 97.0 words across 35 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 3.80s | 3.80s | 1 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 480 | 0 | 651 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/231 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 228/237 (96.2%) | 231/237 (97.5%) | 0/237 (0.0%) | 221/237 (93.2%) | 101/237 (42.6%) | 68/237 (28.7%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 231 | 0 | 0 | 0 | 0 | 0 | 0/231 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 45 | 8.56s / 9.54s | 0.56s / 2.97s | 9.35s / 10.59s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 10 | 34 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0296 | 0.0360 | 0.0374 | 37 |
| cavebots | Strategic prompt construction (P02) | 0.0052 | 0.0074 | 0.0083 | 37 |
| cavebots | Scheduled to inference submission (P03) | 0.0354 | 0.0423 | 0.0436 | 37 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0005 | 0.0028 | 0.0053 | 480 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 35 |
| cavebots | Gameplay callback duration (P06) | 0.2896 | 0.9584 | 1.0783 | 480 |
| cavebots | Event loop scheduling delay (P07) | 0.0020 | 0.5742 | 0.6336 | 37 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 480 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0020 | 0.0066 | 480 |
| cavebots | Strategic request interval (P09) | 10.0402 | 10.6778 | 12.6352 | 36 |
| cavebots | Strategic inference duration (P10) | 7.6661 | 8.8297 | 9.2296 | 36 |
| cavebots | Total strategic request duration (P11) | 7.7047 | 8.8683 | 9.2665 | 36 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 147.4544 | 185.8257 | 210.7365 | 938 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 110.7660 | 193.9791 | 200.7532 | 480 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.3291 | 185.2426 | 210.7365 | 458 |
| cavebots | Delayed strategic requests | N/A | N/A | 36 | 36 |
| cavebots | Delayed `68b3591194824885aaf30e0e71327ddc`: 12.635s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0026, P03=0.0350, P04=0.0003, P05=0.0000, P06=0.1416, P07=0.0015, P08=3.0000, P08_processing_duration=0.0007, P09=12.6352, P10=7.4262, P11=7.4612, P12=176.9476, P12_agent_process=179.9710, P12_ppocr_worker_process=176.9476 | 1 |
| cavebots | Delayed `9f2dfa266bcf4cc08a3fba1f1e7d4fab`: 10.678s vs 10.000s | N/A | N/A | P01=0.0360, P02=0.0070, P03=0.0436, P04=0.0006, P05=0.0000, P06=0.6583, P07=0.6336, P08=2.0000, P08_processing_duration=0.0006, P09=10.6778, P10=7.2196, P11=7.2633, P12=155.9813, P12_agent_process=151.0340, P12_ppocr_worker_process=155.9813 | 1 |
| cavebots | Delayed `7f2eb630faa04addb16b00cdbca107f9`: 10.611s vs 10.000s | N/A | N/A | P01=0.0287, P02=0.0055, P03=0.0368, P04=0.0003, P05=0.0000, P06=0.6559, P07=0.5742, P08=3.0000, P08_processing_duration=0.0004, P09=10.6115, P10=9.2296, P11=9.2665, P12=138.6729, P12_agent_process=116.0180, P12_ppocr_worker_process=138.6729 | 1 |
| cavebots | Delayed `8e027f90192b473a91e467bf6647fa62`: 10.534s vs 10.000s | N/A | N/A | P01=0.0374, P02=0.0035, P03=0.0413, P04=0.0003, P05=0.0000, P06=0.5880, P07=0.4926, P08=2.0000, P08_processing_duration=0.0003, P09=10.5343, P10=7.6727, P11=7.7139, P12=151.2794, P12_agent_process=102.7908, P12_ppocr_worker_process=151.2794 | 1 |
| cavebots | Delayed `6410adcbc4d74a8995e8f8cb1022d778`: 10.453s vs 10.000s | N/A | N/A | P01=0.0299, P02=0.0083, P03=0.0386, P04=0.0002, P05=0.0000, P06=0.6848, P07=0.4135, P08=3.0000, P08_processing_duration=0.0007, P09=10.4525, P10=8.8297, P11=8.8683, P12=198.5430, P12_agent_process=115.8011, P12_ppocr_worker_process=198.5430 | 1 |
| cavebots | Delayed `3fe5e666261846b1b6e02e94b87f58d5`: 10.444s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0054, P03=0.0380, P04=0.0014, P05=0.0000, P06=0.5912, P07=0.4051, P08=2.0000, P08_processing_duration=0.0008, P09=10.4437, P10=7.3558, P11=7.3938, P12=168.9826, P12_agent_process=102.6746, P12_ppocr_worker_process=168.9826 | 1 |
| cavebots | Delayed `60c63c937249430881a0f4a366a13868`: 10.435s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0036, P03=0.0320, P04=0.0004, P05=0.0000, P06=0.6228, P07=0.4028, P08=4.0000, P08_processing_duration=0.0010, P09=10.4354, P10=7.6091, P11=7.6410, P12=158.1170, P12_agent_process=170.6731, P12_ppocr_worker_process=158.1170 | 1 |
| cavebots | Delayed `bec693d3faaa4c03b10f191a2102c9a4`: 10.407s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0044, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.6121, P07=0.3713, P08=2.0000, P08_processing_duration=0.0005, P09=10.4073, P10=8.0476, P11=8.0832, P12=171.7774, P12_agent_process=171.9573, P12_ppocr_worker_process=171.7774 | 1 |
| cavebots | Delayed `696fef20421f4c179d75cfdc63e315bd`: 10.406s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0031, P03=0.0358, P04=0.0019, P05=0.0000, P06=0.4886, P07=0.3689, P08=3.0000, P08_processing_duration=0.0010, P09=10.4055, P10=7.7969, P11=7.8326, P12=151.7669, P12_agent_process=109.0334, P12_ppocr_worker_process=151.7669 | 1 |
| cavebots | Delayed `0e024fc9c4c74cc8b42457d094ce2501`: 10.398s vs 10.000s | N/A | N/A | P01=0.0271, P02=0.0055, P03=0.0339, P04=0.0003, P05=0.0000, P06=0.4953, P07=0.3638, P08=3.0000, P08_processing_duration=0.0004, P09=10.3982, P10=7.4887, P11=7.5226, P12=174.1622, P12_agent_process=102.9978, P12_ppocr_worker_process=174.1622 | 1 |
| cavebots | Delayed `298136f7a4e74d08a6f21fc5b56c7df1`: 10.385s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0049, P03=0.0374, P04=0.0003, P05=0.0000, P06=0.5297, P07=0.3467, P08=3.0000, P08_processing_duration=0.0005, P09=10.3845, P10=5.8626, P11=5.9000, P12=169.8057, P12_agent_process=122.6412, P12_ppocr_worker_process=169.8057 | 1 |
| cavebots | Delayed `1556da9a6ebf41a9a28ea7c6775daef0`: 10.368s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0059, P03=0.0333, P04=0.0002, P05=0.0000, P06=0.6567, P07=0.3338, P08=3.0000, P08_processing_duration=0.0004, P09=10.3675, P10=7.9051, P11=7.9384, P12=176.3828, P12_agent_process=104.2578, P12_ppocr_worker_process=176.3828 | 1 |
| cavebots | Delayed `c68d970bfac74d3b94fb61d07ce0cf8e`: 10.323s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0047, P03=0.0353, P04=0.0003, P05=0.0000, P06=0.5703, P07=0.2870, P08=3.0000, P08_processing_duration=0.0004, P09=10.3227, P10=7.6520, P11=7.6873, P12=178.8168, P12_agent_process=103.4976, P12_ppocr_worker_process=178.8168 | 1 |
| cavebots | Delayed `6f3c287ee7504307808d6a1e1c8a06ca`: 10.304s vs 10.000s | N/A | N/A | P01=0.0285, P02=0.0037, P03=0.0325, P04=0.0002, P05=0.0000, P06=0.4952, P07=0.2705, P08=3.0000, P08_processing_duration=0.0008, P09=10.3036, P10=5.9076, P11=5.9402, P12=153.7070, P12_agent_process=117.6948, P12_ppocr_worker_process=153.7070 | 1 |
| cavebots | Delayed `fe4b2323c2a84d1c85c539d5991ae25b`: 10.303s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0031, P03=0.0307, P04=0.0002, P05=0.0000, P06=0.6422, P07=0.2714, P08=4.0000, P08_processing_duration=0.0008, P09=10.3026, P10=8.0964, P11=8.1271, P12=158.7769, P12_agent_process=104.8169, P12_ppocr_worker_process=158.7769 | 1 |
| cavebots | Delayed `42eb826ad93a44bf99089442a9ee2d65`: 10.107s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0050, P03=0.0338, P04=0.0052, P05=0.0001, P06=0.4900, P07=0.0725, P08=3.0000, P08_processing_duration=0.0003, P09=10.1069, P10=7.9670, P11=8.0008, P12=152.1983, P12_agent_process=175.8554, P12_ppocr_worker_process=152.1983 | 1 |
| cavebots | Delayed `9c4f3c59340d407f9655d82ba4f57c03`: 10.044s vs 10.000s | N/A | N/A | P01=0.0349, P02=0.0069, P03=0.0423, P04=0.0007, P06=0.6563, P07=0.0014, P08=3.0000, P08_processing_duration=0.0006, P09=10.0443, P12=162.0284, P12_agent_process=168.2106, P12_ppocr_worker_process=162.0284 | 1 |
| cavebots | Delayed `2134f35830184e698df71d2ae5b0d5a9`: 10.042s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0072, P03=0.0379, P04=0.0003, P06=0.1364, P07=0.0020, P08=1.0000, P08_processing_duration=0.0007, P09=10.0417, P10=7.2833, P11=7.3212, P12=175.3903, P12_agent_process=157.5564, P12_ppocr_worker_process=175.3903 | 1 |
| cavebots | Delayed `a5b65748bfd74052a4d6f14c0975924a`: 10.039s vs 10.000s | N/A | N/A | P01=0.0306, P02=0.0059, P03=0.0370, P04=0.0003, P05=0.0000, P06=0.1393, P07=0.0011, P08=1.0000, P08_processing_duration=0.0009, P09=10.0387, P10=7.6542, P11=7.6912, P12=170.1502, P12_agent_process=111.0590, P12_ppocr_worker_process=170.1502 | 1 |
| cavebots | Delayed `989cae8a47884ed7b4df08663f565c29`: 10.039s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0060, P03=0.0378, P04=0.0003, P05=0.0000, P06=0.5966, P07=0.0005, P08=2.0000, P08_processing_duration=0.0012, P09=10.0387, P10=7.7667, P11=7.8045, P12=163.4661, P12_agent_process=102.3479, P12_ppocr_worker_process=163.4661 | 1 |
| cavebots | Delayed `bc9842c4fef94cd2815750e106ae23fb`: 10.038s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0069, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.2789, P07=0.0031, P08=2.0000, P08_processing_duration=0.0010, P09=10.0384, P10=7.0748, P11=7.1096, P12=161.6126, P12_agent_process=111.3288, P12_ppocr_worker_process=161.6126 | 1 |
| cavebots | Delayed `cd29f406871840f4a890351279475d75`: 10.038s vs 10.000s | N/A | N/A | P01=0.0264, P02=0.0074, P03=0.0359, P04=0.0014, P05=0.0000, P06=0.6614, P07=0.0012, P08=2.0000, P08_processing_duration=0.0015, P09=10.0382, P10=7.6595, P11=7.6954, P12=154.4732, P12_agent_process=167.7269, P12_ppocr_worker_process=154.4732 | 1 |
| cavebots | Delayed `d3a62d63ff884dc1999ad4f4346dc72a`: 10.038s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0052, P03=0.0366, P04=0.0002, P05=0.0000, P06=0.1364, P07=0.0009, P08=2.0000, P08_processing_duration=0.0003, P09=10.0382, P10=7.6142, P11=7.6507, P12=183.0552, P12_agent_process=112.9249, P12_ppocr_worker_process=183.0552 | 1 |
| cavebots | Delayed `0ffd5a6d5be94d679da62a8f0394a683`: 10.038s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0062, P03=0.0364, P04=0.0003, P05=0.0000, P06=0.6345, P07=0.0005, P08=3.0000, P08_processing_duration=0.0002, P09=10.0377, P10=7.7192, P11=7.7555, P12=189.5655, P12_agent_process=168.0370, P12_ppocr_worker_process=189.5655 | 1 |
| cavebots | Delayed `9f2afa94977244d38011d27a1d795863`: 10.038s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0068, P03=0.0366, P04=0.0010, P05=0.0001, P06=0.1041, P07=0.0005, P08=3.0000, P08_processing_duration=0.0017, P09=10.0376, P10=7.9345, P11=7.9711, P12=181.3608, P12_agent_process=171.9809, P12_ppocr_worker_process=181.3608 | 1 |
| cavebots | Delayed `a66a626f42134e1a821fc05ba668d568`: 10.037s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0060, P03=0.0360, P04=0.0003, P05=0.0000, P06=0.5263, P07=0.0010, P08=2.0000, P08_processing_duration=0.0006, P09=10.0375, P10=8.1995, P11=8.2355, P12=173.2865, P12_agent_process=127.0342, P12_ppocr_worker_process=173.2865 | 1 |
| cavebots | Delayed `894a280fbf6143369218825d2a96c3ed`: 10.037s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0046, P03=0.0354, P04=0.0013, P05=0.0000, P06=0.6586, P07=0.0000, P08=4.0000, P08_processing_duration=0.0007, P09=10.0367, P10=8.2414, P11=8.2768, P12=151.9206, P12_agent_process=168.1128, P12_ppocr_worker_process=151.9206 | 1 |
| cavebots | Delayed `c1427009e3c24d6aa152773f2a1c9621`: 10.037s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0048, P03=0.0347, P04=0.0003, P05=0.0000, P06=0.1068, P07=0.0010, P08=1.0000, P08_processing_duration=0.0008, P09=10.0365, P10=7.0148, P11=7.0494, P12=181.1960, P12_agent_process=157.0046, P12_ppocr_worker_process=181.1960 | 1 |
| cavebots | Delayed `7baeeb6b4eaf43af9387395b2a1c420f`: 10.036s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0042, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.4695, P07=0.0007, P08=3.0000, P08_processing_duration=0.0006, P09=10.0361, P10=7.5198, P11=7.5545, P12=196.9449, P12_agent_process=177.7419, P12_ppocr_worker_process=196.9449 | 1 |
| cavebots | Delayed `22448783b435419f88a142eab542336a`: 10.036s vs 10.000s | N/A | N/A | P01=0.0292, P02=0.0053, P03=0.0349, P04=0.0012, P05=0.0000, P06=0.5392, P07=0.0006, P08=3.0000, P08_processing_duration=0.0010, P09=10.0361, P10=7.8136, P11=7.8486, P12=186.3894, P12_agent_process=102.3441, P12_ppocr_worker_process=186.3894 | 1 |
| cavebots | Delayed `661b39d35808459e90d5eb5bd3108493`: 10.036s vs 10.000s | N/A | N/A | P01=0.0265, P02=0.0065, P03=0.0343, P04=0.0003, P05=0.0000, P06=0.3729, P07=0.0009, P08=3.0000, P08_processing_duration=0.0012, P09=10.0359, P10=7.1547, P11=7.1890, P12=174.3609, P12_agent_process=101.4878, P12_ppocr_worker_process=174.3609 | 1 |
| cavebots | Delayed `6e93c4dddfde47b5bba8b5c000fd37c3`: 10.036s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0070, P03=0.0337, P04=0.0013, P05=0.0000, P06=0.1389, P07=0.0015, P08=2.0000, P08_processing_duration=0.0008, P09=10.0357, P10=7.9675, P11=8.0012, P12=151.6826, P12_agent_process=151.4605, P12_ppocr_worker_process=151.6826 | 1 |
| cavebots | Delayed `835ef3e6504a49f397b88de1204a4c7a`: 10.034s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0045, P03=0.0308, P04=0.0003, P05=0.0000, P06=0.6443, P07=0.0009, P08=1.0000, P08_processing_duration=0.0003, P09=10.0342, P10=7.6254, P11=7.6562, P12=182.4901, P12_agent_process=104.2097, P12_ppocr_worker_process=182.4901 | 1 |
| cavebots | Delayed `795ed6f052d14321bba317dde92c759a`: 10.034s vs 10.000s | N/A | N/A | P01=0.0247, P02=0.0045, P03=0.0297, P04=0.0002, P05=0.0000, P06=0.5049, P07=0.0024, P08=3.0000, P08_processing_duration=0.0005, P09=10.0341, P10=7.7812, P11=7.8109, P12=150.5435, P12_agent_process=116.0166, P12_ppocr_worker_process=150.5435 | 1 |
| cavebots | Delayed `415e9d65cb7b46a3838bfb1f3496dff5`: 10.033s vs 10.000s | N/A | N/A | P01=0.0260, P02=0.0045, P03=0.0308, P04=0.0014, P05=0.0000, P06=0.1152, P07=0.0009, P08=3.0000, P08_processing_duration=0.0008, P09=10.0327, P10=7.8277, P11=7.8584, P12=167.2591, P12_agent_process=167.8141, P12_ppocr_worker_process=167.2591 | 1 |
| cavebots | Delayed `5955938f1a054a9d8d5f81a1201785bf`: 10.033s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0048, P03=0.0314, P04=0.0003, P05=0.0000, P06=0.5150, P07=0.0006, P08=3.0000, P08_processing_duration=0.0006, P09=10.0326, P10=8.2669, P11=8.2983, P12=151.0986, P12_agent_process=103.3157, P12_ppocr_worker_process=151.0986 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4151 | 0 | 4151 | 0 |
