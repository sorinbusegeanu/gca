# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score: 116 s (normalized 0.1967); observed peak was 118 s, not the final score. The 600 s win condition was not reached. Gameplay was dominated by repeated tunnel digging and Core move attempts, while Iron stayed at 0 and no confirmed building or defense progress is shown. A long camera-scroll detour and two battle restarts also consumed run time. Causal impact of individual actions on score is not formally assessed.
Evidence: score_semantics, score_progression, gga-1:cavebots:3472, gga-1:cavebots:5988, gameplay_outcome_metrics, objective_indicator_metrics

#### Recovery

Two of two restart opportunities were confirmed, averaging 6.87 s; no start opportunities were recorded. Score rose to 118 s, then reset to 8 s around 137.6 s, and later to 4 s around 187.8 s, consistent with two new battles after defeats. Restarting worked, but the subsequent battle survival remained short. Exact defeat causes are uncertain; no failure messages were detected.
Evidence: start_restart_metrics, score_progression, current_state_metrics, gameplay_failure_metrics

#### Execution

Execution plumbing was reliable: 218 verified steps completed with no validation or execution failures. However, repeated fixed-coordinate digging/moving often produced no recorded resource change; OCR explicitly reports “Unreachable block” and “Error: can't dig here.” Repeated actions and camera scrolling were not consistently followed by verification and replanning. A build-turret key sequence was attempted repeatedly, but successful construction is not established. The late representative frame shows the Core out in the forest, yet this visual change alone does not prove the preceding move caused it.
Evidence: script_execution, objective_indicator_metrics, gga-1:cavebots:1100, gga-1:cavebots:1800, gga-1:cavebots:2728, gga-1:cavebots:3472, gga-1:cavebots:5988

#### Strategic LLM

Strategic responses were mostly valid and generated many action scripts, but their usefulness was undermined by stale/uncertain spatial grounding (33 correlated executions: 9 stale, 24 uncertain), repeated speculative dig-coordinate plans, and delayed advice (median source-to-execution 9.65 s; p95 18.28 s). Some recommendations correctly identified the need to build generators/turrets and respond to blocked or unreachable targets, but there is no confirmed strategic building outcome. Zero formal A03 outcome assessments means no formal classifications were recorded; it does not show that runtime reward attribution or CPU learning was absent.
Evidence: strategic_llm, recommendation_freshness_metrics, strategic_requests, gameplay_outcome_metrics, runtime_score_reward_metrics

#### OCR

OCR supplied potentially actionable cues: “Unreachable block,” “can't dig here,” “Diggable block,” “Forest area / RMB to move here,” and resource labels. Yet 3,993 recognized text regions had zero strategic classifications and all were awaiting assessment. That is a postmortem classification gap, not proof that runtime ignored OCR. Resource OCR is noisy, but trace indicators consistently show Iron at 0 and Stone usually 0–2.
Evidence: gameplay_failure_metrics, gga-1:cavebots:1100, gga-1:cavebots:1800, gga-1:cavebots:4312, gga-1:cavebots:5484, objective_indicator_metrics

#### Memory

Strategic memory retained useful facts such as low/no Iron, the +1 Energy rate, and explicit unreachable/can't-dig feedback. But findings often repeated uncertain or contradictory Core locations and plans, and did not reliably prevent further speculative clicks or long scroll loops. Retention and downstream utility beyond this episode are unknown.
Evidence: strategic_memory, gga-1:cavebots:1100, gga-1:cavebots:1800, gga-1:cavebots:3472, gga-1:cavebots:5988

#### Prioritized recommendations

1. Replace blind repeated digging with a short feedback loop: inspect current tooltip and Core position, click one verified adjacent diggable block, then check whether resources or map state changed; abandon coordinates after an unreachable/can't-dig cue. (evidence: gameplay_failure_metrics, objective_indicator_metrics, gga-1:cavebots:1100, gga-1:cavebots:4312, gga-1:cavebots:5484)
2. Turn resource acquisition into a prerequisite-gated build plan. Confirm Iron/Stone costs and actual inventory, mine the needed deposits, then verify generator/turret/factory placement rather than repeatedly pressing build keys without evidence of success. (evidence: objective_indicator_metrics, strategic_requests, gga-1:cavebots:5988, script_changes)
3. Use fresh spatial evidence for every move/dig recommendation, and shorten or cancel stale plans; prioritize reaching defensible infrastructure before expanding toward mutants. (evidence: recommendation_freshness_metrics, strategic_requests, game_context)
4. Remove broad repeated camera-scroll actions; use bounded scrolls with visual confirmation, then resume gameplay actions. Preserve restart capability, but adjust the opening after each defeat instead of replaying the same weak setup. (evidence: input_activity, strategic_requests, start_restart_metrics, score_progression)
5. Classify and act on OCR feedback in the runtime loop, especially unreachable/can't-dig messages and resource totals; add outcome assessment coverage so effective versus ineffective patterns can be learned from evidence. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, runtime_score_reward_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Control execution and benchmark sampling appear operational: 218 verified steps completed without validation/execution failures, while the evaluator score stream is sparse in raw indicator records (score_value_count 0) despite score progression being available. Improve score/indicator instrumentation consistency and keep final evaluator score separate from observed peak.
- Strategic feedback is too slow for spatial actions: median source-to-execution 9.65 s, p95 18.28 s; 33 linked actions had uncertain or stale spatial context. Add freshness checks and cancel/replan stale sequences.
- Outcome-learning telemetry is incomplete: zero formal A03 assessments and zero strategically classified OCR regions. These are classification gaps, not evidence that runtime reward attribution or OCR use was absent. Capture explicit action outcomes and classify high-value OCR cues.
- OCR worker/process timings are high (P12 median 148 s across recorded measurements), and 33 requests exceeded the expected 10 s interval. Profile and reduce inference/worker bottlenecks before adding strategic complexity.

### Game-specific problems

- CaveBots ended at evaluator raw score 116 (normalized 0.1967), below the observed peak 118; neither is a benchmark best score, which was not supplied. The 600 s win condition was not reached.
- Repeated fixed-coordinate digging/moving did not reliably advance resources; OCR included “Unreachable block” and “can't dig here.” Inventory indicators show Iron at 0 and Stone usually 0–2, with no confirmed infrastructure progress.
- Two confirmed restarts followed score resets; each restart worked, but the repeated setup did not prevent another defeat. Exact defeat causes are not established.
- A long camera-scroll detour and multiple speculative Core movement/dig scripts consumed time; the late Core-in-forest image does not establish that a particular move caused it.

### Transferable gameplay knowledge

- Treat “unreachable” and “can't dig here” as immediate stop/replan signals; do not repeat the same target coordinates without fresh confirmation.
- Gate construction on verified resources and placement feedback. Resource acquisition and infrastructure confirmation should precede speculative expansion.
- For spatial recommendations, refresh the frame before execution and prefer short action-observe-replan cycles over multi-step plans built on uncertain positions.
- Keep recovery available, but change the opening strategy after a defeat rather than replaying an unverified setup.

### Script consolidation decisions

- Consolidate near-duplicate coordinate-specific digging scripts into a small set of parameterized, state-checked actions (adjacent dig, directional tunnel, blocked-target escape); retire variants with no evidence of selection or verified benefit.
- Retain bounded camera scrolling only as a navigation primitive with an explicit stop condition and post-scroll visual confirmation; eliminate repeated broad scroll loops.
- Keep build actions as separate prerequisite-gated routines, with a verification step for inventory, placement, and resulting state; do not treat a key press as proof of construction.
- Preserve the restart primitive, but pair it with a changed, evidence-based opening policy.

### Prioritized recommendations

- 1. Replace blind repeated digging with a fast feedback loop: inspect tooltip/Core position, try one confirmed adjacent diggable block, then verify map/resource change and abandon targets on failure cues.
- 2. Build an inventory-gated economy/defense plan: verify costs, mine required Iron/Stone, then confirm generator/turret placement before expanding.
- 3. Cut strategic action latency and enforce spatial freshness: prioritize local/reactive rules for blocked targets, expire stale scripts, and reobserve before every move or dig.
- 4. Bound camera movement and remove repeated scroll detours; verify the view changed before resuming gameplay.
- 5. Add explicit OCR/outcome classification and action-to-result attribution for learning and diagnostics, while treating current zero classification counts as missing postmortem assessments rather than proof of absent runtime behavior.

## Deterministic evidence and metrics

## cavebots — v3334-20261223_082002-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 116.0; highest observed evaluator sample: 118.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 32 change(s) across Energy, StONE: 28 increased and 4 decreased; maximum values changed in 0 reading(s); 30 change(s) overlap verified script executions. Progress attribution: 2 passive, 16 action-associated, and 14 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 3993; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 3993.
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

- Average findings length: 98.6 words across 33 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 6.87s | 6.87s | 2 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 462 | 0 | 580 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/213 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 217/226 (96.0%) | 213/226 (94.2%) | 0/226 (0.0%) | 202/226 (89.4%) | 82/226 (36.3%) | 47/226 (20.8%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 213 | 0 | 0 | 0 | 0 | 0 | 0/213 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 37 | 8.67s / 12.18s | 0.79s / 6.86s | 9.65s / 18.28s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 9 | 24 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0295 | 0.0334 | 0.0366 | 37 |
| cavebots | Strategic prompt construction (P02) | 0.0039 | 0.0088 | 0.0089 | 37 |
| cavebots | Scheduled to inference submission (P03) | 0.0348 | 0.5419 | 0.6261 | 37 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0028 | 0.0053 | 462 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0001 | 34 |
| cavebots | Gameplay callback duration (P06) | 0.4947 | 0.8757 | 1.0483 | 462 |
| cavebots | Event loop scheduling delay (P07) | 0.0830 | 1.1863 | 1.2162 | 37 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 462 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0020 | 0.0047 | 462 |
| cavebots | Strategic request interval (P09) | 10.1625 | 10.6791 | 11.2191 | 36 |
| cavebots | Strategic inference duration (P10) | 7.6879 | 9.9088 | 11.1866 | 36 |
| cavebots | Total strategic request duration (P11) | 7.7619 | 9.9427 | 11.2242 | 36 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 148.3903 | 183.0631 | 228.1212 | 902 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 111.1672 | 186.5401 | 228.1212 | 462 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 158.6737 | 179.9273 | 220.0048 | 440 |
| cavebots | Delayed strategic requests | N/A | N/A | 33 | 33 |
| cavebots | Delayed `c2d24264b47f490a9b63f2b637697f97`: 11.219s vs 10.000s | N/A | N/A | P01=0.0284, P02=0.0038, P03=0.0324, P04=0.0002, P05=0.0000, P06=0.1376, P07=1.1863, P08=2.0000, P08_processing_duration=0.0003, P09=11.2191, P10=6.7757, P11=6.8082, P12=165.9705, P12_agent_process=100.5862, P12_ppocr_worker_process=165.9705 | 1 |
| cavebots | Delayed `8c518d76ea344e9b9afdacc049250241`: 10.679s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0041, P03=0.0375, P04=0.0003, P05=0.0001, P06=0.6595, P07=0.6411, P08=2.0000, P08_processing_duration=0.0017, P09=10.6791, P10=11.1866, P11=11.2242, P12=160.8426, P12_agent_process=117.3248, P12_ppocr_worker_process=160.8426 | 1 |
| cavebots | Delayed `c02b8b176e064901813467a03a990254`: 10.632s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0039, P03=0.0345, P04=0.0004, P05=0.0000, P06=0.6615, P07=0.5969, P08=2.0000, P08_processing_duration=0.0013, P09=10.6318, P10=7.5454, P11=7.5799, P12=142.6306, P12_agent_process=159.3231, P12_ppocr_worker_process=142.6306 | 1 |
| cavebots | Delayed `12192180b83745e8a9ff11782f03781a`: 10.627s vs 10.000s | N/A | N/A | P01=0.0334, P02=0.0037, P03=0.6261, P04=0.0012, P05=0.0000, P06=0.5436, P07=0.0004, P08=3.0000, P08_processing_duration=0.0005, P09=10.6270, P10=8.0335, P11=8.6596, P12=165.1207, P12_agent_process=174.6730, P12_ppocr_worker_process=165.1207 | 1 |
| cavebots | Delayed `1d5dd237bc3940788b351f46dd0b0a63`: 10.557s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0058, P03=0.0324, P04=0.0003, P06=0.5539, P07=0.5229, P08=2.0000, P08_processing_duration=0.0004, P09=10.5569, P12=165.2280, P12_agent_process=117.6582, P12_ppocr_worker_process=165.2280 | 1 |
| cavebots | Delayed `50803e8bbfb14cb592bc2afd592b6a36`: 10.555s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0080, P03=0.0378, P04=0.0003, P05=0.0000, P06=0.5565, P07=0.5166, P08=2.0000, P08_processing_duration=0.0008, P09=10.5549, P10=7.8392, P11=7.8770, P12=164.4155, P12_agent_process=119.5050, P12_ppocr_worker_process=164.4155 | 1 |
| cavebots | Delayed `f75222c195604741b5b3e8f54e599231`: 10.545s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0035, P03=0.5419, P04=0.0002, P05=0.0000, P06=0.5071, P07=0.0017, P08=0.0000, P08_processing_duration=0.0001, P09=10.5447, P10=7.6446, P11=8.1865, P12=160.4812, P12_agent_process=103.9130, P12_ppocr_worker_process=160.4812 | 1 |
| cavebots | Delayed `fbcd4b3d6c4a4c6abd94125809ff846c`: 10.499s vs 10.000s | N/A | N/A | P01=0.0296, P02=0.0045, P03=0.0344, P04=0.0004, P05=0.0000, P06=0.5607, P07=0.4637, P08=1.0000, P08_processing_duration=0.0010, P09=10.4992, P10=7.1334, P11=7.1678, P12=179.4966, P12_agent_process=104.0733, P12_ppocr_worker_process=179.4966 | 1 |
| cavebots | Delayed `2fbb1bcbc4ae4cb5a1e4eac701bc6846`: 10.478s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0059, P03=0.4731, P04=0.0012, P05=0.0000, P06=0.1397, P07=0.0044, P08=1.0000, P08_processing_duration=0.0003, P09=10.4779, P10=8.4287, P11=8.9018, P12=165.9369, P12_agent_process=99.9125, P12_ppocr_worker_process=165.9369 | 1 |
| cavebots | Delayed `cc1621d4d8b842b6ad8e8d961a86ee38`: 10.453s vs 10.000s | N/A | N/A | P01=0.0326, P02=0.0038, P03=0.0366, P04=0.0002, P05=0.0000, P06=0.6546, P07=0.4158, P08=4.0000, P08_processing_duration=0.0003, P09=10.4529, P10=8.0511, P11=8.0877, P12=162.8288, P12_agent_process=167.3442, P12_ppocr_worker_process=162.8288 | 1 |
| cavebots | Delayed `fef6cb51f6d446dda3c3b96d546af609`: 10.437s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0082, P03=0.0364, P04=0.0014, P05=0.0000, P06=0.5402, P07=0.4002, P08=0.0000, P08_processing_duration=0.0002, P09=10.4371, P10=7.4879, P11=7.5243, P12=153.8623, P12_agent_process=179.7603, P12_ppocr_worker_process=153.8623 | 1 |
| cavebots | Delayed `c5962123f0084dbaafbed66b2945b761`: 10.361s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0066, P03=0.0343, P04=0.0004, P05=0.0000, P06=0.5672, P07=0.3263, P08=3.0000, P08_processing_duration=0.0004, P09=10.3613, P10=7.9737, P11=8.0080, P12=178.7896, P12_agent_process=162.4304, P12_ppocr_worker_process=178.7896 | 1 |
| cavebots | Delayed `a70784d442c249f58ad463079940022b`: 10.345s vs 10.000s | N/A | N/A | P01=0.0295, P02=0.0089, P03=0.0387, P04=0.0003, P05=0.0000, P06=0.5426, P07=0.3053, P08=2.0000, P08_processing_duration=0.0007, P09=10.3446, P10=8.0925, P11=8.1313, P12=169.7535, P12_agent_process=103.6399, P12_ppocr_worker_process=169.7535 | 1 |
| cavebots | Delayed `a22a0591710a499cb29f6f662ccccce3`: 10.309s vs 10.000s | N/A | N/A | P01=0.0327, P02=0.0051, P03=0.0385, P04=0.0003, P05=0.0000, P06=0.5280, P07=0.2697, P08=2.0000, P08_processing_duration=0.0008, P09=10.3088, P10=6.9251, P11=6.9636, P12=172.5825, P12_agent_process=102.9897, P12_ppocr_worker_process=172.5825 | 1 |
| cavebots | Delayed `e36fe3609e5243f5bf5effe61ad94562`: 10.304s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0047, P03=0.0345, P04=0.0003, P05=0.0000, P06=0.5853, P07=0.2685, P08=3.0000, P08_processing_duration=0.0004, P09=10.3036, P10=7.7841, P11=7.8186, P12=163.6429, P12_agent_process=114.3743, P12_ppocr_worker_process=163.6429 | 1 |
| cavebots | Delayed `f1ef63b497704348903a7922781fee99`: 10.266s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0036, P03=0.0315, P04=0.0003, P05=0.0000, P06=0.5057, P07=0.2335, P08=2.0000, P08_processing_duration=0.0008, P09=10.2655, P10=7.5626, P11=7.5940, P12=210.5651, P12_agent_process=103.9280, P12_ppocr_worker_process=210.5651 | 1 |
| cavebots | Delayed `eb8a25939d8e4346bb721b02fc39e2b1`: 10.210s vs 10.000s | N/A | N/A | P01=0.0293, P02=0.0058, P03=0.0357, P04=0.0003, P06=0.4875, P07=0.1740, P08=3.0000, P08_processing_duration=0.0025, P09=10.2102, P10=7.7669, P11=7.8026, P12=169.7855, P12_agent_process=103.1455, P12_ppocr_worker_process=169.7855 | 1 |
| cavebots | Delayed `567418188a5340a991860ce7810c836d`: 10.171s vs 10.000s | N/A | N/A | P01=0.0322, P02=0.0038, P03=0.0365, P04=0.0002, P05=0.0000, P06=0.5518, P07=0.1320, P08=1.0000, P08_processing_duration=0.0008, P09=10.1705, P10=9.6975, P11=9.7339, P12=176.3341, P12_agent_process=183.3689, P12_ppocr_worker_process=176.3341 | 1 |
| cavebots | Delayed `a765f04d4f3a4ea0a2571908ba3d2b24`: 10.154s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0028, P03=0.1523, P04=0.0003, P05=0.0000, P06=0.5113, P07=0.0012, P08=2.0000, P08_processing_duration=0.0008, P09=10.1544, P10=7.9248, P11=8.0771, P12=150.6963, P12_agent_process=116.9774, P12_ppocr_worker_process=150.6963 | 1 |
| cavebots | Delayed `0d9efd8c3dd8425399f358d235d7147f`: 10.142s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0047, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.1741, P07=0.1063, P08=2.0000, P08_processing_duration=0.0004, P09=10.1416, P10=7.4605, P11=7.4953, P12=166.2554, P12_agent_process=200.2164, P12_ppocr_worker_process=166.2554 | 1 |
| cavebots | Delayed `474256af8cfc40d59db30ad7351b970c`: 10.124s vs 10.000s | N/A | N/A | P01=0.0314, P02=0.0073, P03=0.0393, P04=0.0003, P05=0.0000, P06=0.4891, P07=0.0830, P08=4.0000, P08_processing_duration=0.0011, P09=10.1239, P10=7.8696, P11=7.9089, P12=154.3591, P12_agent_process=102.5480, P12_ppocr_worker_process=154.3591 | 1 |
| cavebots | Delayed `bb253cb041784d3ba5e3707d2f8ec6bf`: 10.110s vs 10.000s | N/A | N/A | P01=0.0366, P02=0.0029, P03=0.0399, P04=0.0012, P05=0.0000, P06=0.1773, P07=0.1005, P08=2.0000, P08_processing_duration=0.0004, P09=10.1100, P10=7.9445, P11=7.9844, P12=177.7834, P12_agent_process=118.3702, P12_ppocr_worker_process=177.7834 | 1 |
| cavebots | Delayed `dd844bc9e83e49048a7509301f2687fe`: 10.108s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0052, P03=0.0326, P04=0.0004, P05=0.0000, P06=0.5558, P07=0.0748, P08=1.0000, P08_processing_duration=0.0001, P09=10.1082, P10=7.3578, P11=7.3904, P12=174.3154, P12_agent_process=122.5435, P12_ppocr_worker_process=174.3154 | 1 |
| cavebots | Delayed `46baad1934924bd8bfef31cbef5ea22e`: 10.096s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0045, P03=0.0365, P04=0.0002, P05=0.0000, P06=0.5209, P07=0.0588, P08=3.0000, P08_processing_duration=0.0005, P09=10.0958, P10=8.6000, P11=8.6365, P12=162.3097, P12_agent_process=115.9037, P12_ppocr_worker_process=162.3097 | 1 |
| cavebots | Delayed `17a684cf815d4562a3e5fcceda1bff7c`: 10.042s vs 10.000s | N/A | N/A | P01=0.0315, P02=0.0058, P03=0.0376, P04=0.0003, P05=0.0000, P06=0.5743, P07=0.0018, P08=4.0000, P08_processing_duration=0.0007, P09=10.0421, P10=7.3927, P11=7.4304, P12=149.4109, P12_agent_process=122.3585, P12_ppocr_worker_process=149.4109 | 1 |
| cavebots | Delayed `a6edf177b49c47daa5e9aeec7d79694f`: 10.040s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0088, P03=0.0380, P04=0.0020, P05=0.0000, P06=0.4147, P07=0.0020, P08=2.0000, P08_processing_duration=0.0012, P09=10.0403, P10=6.3222, P11=6.3601, P12=165.0142, P12_agent_process=102.7796, P12_ppocr_worker_process=165.0142 | 1 |
| cavebots | Delayed `08227f31b54f4548966377072e7f64b4`: 10.036s vs 10.000s | N/A | N/A | P01=0.0298, P02=0.0038, P03=0.0343, P04=0.0002, P05=0.0000, P06=0.6076, P07=0.0009, P08=2.0000, P08_processing_duration=0.0005, P09=10.0359, P10=7.9333, P11=7.9675, P12=178.9846, P12_agent_process=174.1937, P12_ppocr_worker_process=178.9846 | 1 |
| cavebots | Delayed `29d9437b0c4b461b9795d750e0f6c42a`: 10.035s vs 10.000s | N/A | N/A | P01=0.0302, P02=0.0038, P03=0.0343, P04=0.0003, P05=0.0000, P06=0.5742, P07=0.0003, P08=2.0000, P08_processing_duration=0.0004, P09=10.0350, P10=7.6419, P11=7.6761, P12=184.8076, P12_agent_process=178.3627, P12_ppocr_worker_process=184.8076 | 1 |
| cavebots | Delayed `7bafd4ab54d54767a1372d2a8380943d`: 10.035s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0032, P03=0.0340, P04=0.0003, P05=0.0000, P06=0.6522, P07=0.0005, P08=1.0000, P08_processing_duration=0.0004, P09=10.0350, P10=9.9088, P11=9.9427, P12=171.7673, P12_agent_process=170.9376, P12_ppocr_worker_process=171.7673 | 1 |
| cavebots | Delayed `be568f53942b41bba3751e4f6386e54a`: 10.034s vs 10.000s | N/A | N/A | P01=0.0290, P02=0.0037, P03=0.0331, P04=0.0002, P05=0.0000, P06=0.5128, P07=0.0003, P08=2.0000, P08_processing_duration=0.0004, P09=10.0338, P10=7.8113, P11=7.8443, P12=148.2749, P12_agent_process=169.8993, P12_ppocr_worker_process=148.2749 | 1 |
| cavebots | Delayed `2ccd0fa1bc96482e9297517fdf4e7244`: 10.034s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0031, P03=0.0323, P04=0.0003, P05=0.0000, P06=0.5125, P07=0.0008, P08=2.0000, P08_processing_duration=0.0009, P09=10.0336, P10=7.5661, P11=7.5984, P12=160.5700, P12_agent_process=104.0060, P12_ppocr_worker_process=160.5700 | 1 |
| cavebots | Delayed `83bf3b3c774b442494cb52e69fb82672`: 10.032s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0033, P03=0.0312, P04=0.0003, P05=0.0000, P06=0.5202, P07=0.0006, P08=3.0000, P08_processing_duration=0.0009, P09=10.0322, P10=7.6850, P11=7.7161, P12=152.4819, P12_agent_process=119.4494, P12_ppocr_worker_process=152.4819 | 1 |
| cavebots | Delayed `8b6b4d986be04a69b0da20d484472364`: 10.032s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0028, P03=0.0304, P04=0.0012, P05=0.0000, P06=0.5327, P07=0.0008, P08=1.0000, P08_processing_duration=0.0008, P09=10.0317, P10=7.6908, P11=7.7212, P12=174.8207, P12_agent_process=103.3391, P12_ppocr_worker_process=174.8207 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 3993 | 0 | 3993 | 0 |
