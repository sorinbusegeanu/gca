# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Weak result: final evaluator score was 111 s (normalized 0.185), also the highest observed score for this run; benchmark best is not supplied. Score rose to 89 s, reset after defeat, then reached 111 s and plateaued from 215.2 s through the end. The first battle defeat screen reports 1:51 and “Defeat!” (approximately 111 s). Digging stayed a short, repeatedly targeted tunnel; Iron and Stone remained at 0, and no defenses or factories are evidenced. This leaves the stated build-and-hold objective unmet. Pixel changes alone do not prove an action caused progress.
Evidence: score_semantics, score_progression, gga-1:cavebots:4324, gga-1:cavebots:244, gga-1:cavebots:2816, gga-1:cavebots:5988

#### Recovery

One restart was confirmed, averaging 7.09 s; another restart opportunity was started but unconfirmed. The evaluator score reset from 89 to 9 after the first defeat, consistent with a new battle clock, then recovered to 111 s. Start effectiveness is uncertain: start_count is 0 despite two started opportunities, one confirmed and one unconfirmed. Repeated PLAY/OK interaction after defeat is not shown to have started another battle; later OCR remains on Credits/OK and the end screen is Credits, so recovery did not effectively resume play in this trace.
Evidence: start_restart_metrics, score_progression, gga-1:cavebots:4324, gga-1:cavebots:4488, gga-1:cavebots:5988

#### Execution

Physical execution was generally reliable (265/265 verified steps completed; no validation or execution failures), but many actions were strategically ineffective or unverified. Long repeated camera-key sequences and repeated clicks at fixed locations were common; the trace flags repeated-action bursts for visual review. Better-supported useful activity is limited to navigation toward the forest; its visual change is not causal proof. Ineffective evidence includes repeated W/Q/E inputs with energy unchanged and zero Iron/Stone, plus digging/movement based on stale or uncertain positions. One terminal action remained unverified.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, gga-1:cavebots:3828, gga-1:cavebots:5988

#### Strategic LLM

Strategic output was high-volume but poorly grounded: 35 requests, 32 responses, one HTTP 502, mean response latency 5.72 s; 31 requests were delayed beyond the 10-s interval. Recommendations repeatedly proposed moving the Core or digging at guessed coordinates, often despite uncertainty about Core position and reachability; 3 spatial recommendations were stale and 8 uncertain. Repeatedly generated scripts were mostly not selected. Strategic contribution to score is unknown: no formal outcome assessments or runtime reward-attribution records exist, which does not establish that runtime reward attribution or CPU learning was absent.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics, strategic_requests, gameplay_outcome_metrics

#### OCR

OCR recognized resource labels and actionable hints, including “Unreachable block,” “Forest area >> RMB to move here,” and “A flagman that can dig”; the early screenshot also reports “Error: can't dig here.” Yet failure-message metrics report zero detected failures and zero current failure messages. Zero strategically classified OCR regions means none were formally classified postmortem, not that the controller ignored OCR at runtime. Repeated unreachable/dig hints should have been converted into an immediate targeting correction, but whether runtime decisions used them is uncertain.
Evidence: representative_ocr_messages, gga-1:cavebots:108, gga-1:cavebots:3828, gga-1:cavebots:2452, gga-1:cavebots:4168, gameplay_failure_metrics, current_state_metrics

#### Memory

Strategic memory retained useful observations: digging requires reachable blocks adjacent to open ground, Iron/Stone were still 0, and the forest tooltip offered right-click movement. However, later findings repeated incorrect or contradictory Core-location/resource hypotheses and did not reliably turn these observations into verified actions. Thus memory retention is evidenced, but useful score contribution is not.
Evidence: strategic_memory, gga-1:cavebots:2452, gga-1:cavebots:3828, gga-1:cavebots:4168, strategic_requests

#### Prioritized recommendations

1. Replace guessed, repeated coordinates with a closed-loop dig routine: inspect current tooltip/Core location, click one reachable adjacent block, verify whether the block/tooltip/resources changed, and stop or re-localize immediately on “Unreachable block” or “can't dig here.” Build toward resources before expanding blindly. (evidence: gga-1:cavebots:108, gga-1:cavebots:3828, input_activity, gga-1:cavebots:2816)
2. Use the early window to secure economy and defense: validate how to obtain Iron/Stone, then construct generators, turrets, and bot factories rather than spending most actions on camera movement and Core relocation. Verify each build through resource or structure evidence. (evidence: game_context, gga-1:cavebots:244, gga-1:cavebots:2816, gga-1:cavebots:4168, gga-1:cavebots:4324)
3. Make defeat recovery state-aware: confirm defeat, click OK, then PLAY, and verify the new battle clock is advancing before resuming strategy; do not treat a started-but-unconfirmed restart as success. (evidence: start_restart_metrics, gga-1:cavebots:4324, gga-1:cavebots:4488, score_progression)
4. Reduce strategic latency and stale advice: shorten the control loop, refresh screenshots immediately before spatial actions, and avoid executing queued recommendations more than one observation cycle later. (evidence: strategic_performance_metrics, recommendation_freshness_metrics)
5. Classify OCR failure/tooltips and assess outcomes for a representative sample of physical actions; keep runtime reward attribution separate from postmortem classification metrics. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, representative_ocr_messages)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Physical actuation appears dependable (265/265 verified steps completed; no validation or execution failures), so prioritize policy/feedback quality over input reliability. [script_execution]
- Strategic loop is too slow for spatial control: mean response latency 5.72 s, 31 delayed requests, and advice-to-execution often near a 10 s observation cycle. [strategic_requests, strategic_performance_metrics, recommendation_freshness_metrics]
- Assessment coverage is weak: 0 score-change executions, 0 formal outcome assessments, and 0 strategically classified OCR regions. These are instrumentation gaps, not proof that runtime reward attribution, learning, or OCR use was absent. [measurement_coverage, gameplay_outcome_metrics, gameplay_failure_metrics]
- Recovery accounting is ambiguous: two restart opportunities were started but only one confirmed, while start_count is 0. Treat recovery as unverified unless the new battle state is observed. [start_restart_metrics]

### Game-specific problems

- Cavebots finished at evaluator raw score 111, normalized 0.185; this is also the run's observed peak, while a separate benchmark-best score was not supplied. Score plateaued from 215.2 s to the end. [score_semantics, score_progression]
- The run repeatedly targeted guessed or stale dig/movement coordinates; OCR reported “can't dig here” and “Unreachable block,” while Iron and Stone remained at 0. This supports correcting targeting and resource acquisition, not assuming every failed attempt was ignored at runtime. [gga-1:cavebots:108, gga-1:cavebots:3828, gga-1:cavebots:244, gga-1:cavebots:2816]
- The stated build-and-hold objective was not evidenced: no defenses or factories were observed, and the first battle ended in defeat around 111 seconds. [game_context, gga-1:cavebots:4324]
- After defeat, the later trace remains on Credits/OK rather than verified resumed gameplay; recovery therefore did not establish a successful restart. [gga-1:cavebots:4488, gga-1:cavebots:5988]
- Strategic output generated many similar movement/dig scripts, often spatially uncertain, with no measured outcome linkage; this makes repeated advice difficult to validate and risks stale actions. [recommendation_freshness_metrics, script_changes, gameplay_outcome_metrics]

### Transferable gameplay knowledge

- Use a short closed loop for spatial tasks: refresh the scene, act on one reachable target, verify a state/resource change, and re-localize immediately after unreachable/can't-dig feedback. [gga-1:cavebots:108, gga-1:cavebots:3828]
- Convert recognized tooltips into explicit mechanics: the Forest hint says right-click to move, and the flagman hint identifies a digging-capable unit. Validate these interactions before relying on them as general rules. [gga-1:cavebots:2452, gga-1:cavebots:4168]
- For build-and-hold play, establish resource acquisition and then verify construction of economy/defense rather than spending the run on repeated movement or blind digging. [game_context, gga-1:cavebots:244, gga-1:cavebots:2816, gga-1:cavebots:4324]
- On defeat, confirm the defeat screen, dismiss it, explicitly start play, and wait for evidence of an advancing battle clock before continuing strategy. [start_restart_metrics, gga-1:cavebots:4324, gga-1:cavebots:4488]

### Script consolidation decisions

- Retain a small set of parameterized primitives (move-to-visible-target, dig-adjacent-reachable-block, verify-resource/build, restart-and-confirm); consolidate near-duplicate coordinate scripts instead of registering many one-off variants. [script_changes, recommendation_freshness_metrics]
- Do not promote scripts solely because they execute physically: most proposed scripts were unselected and gameplay outcomes were not formally assessed. Require fresh spatial evidence plus a verified state delta before retaining a coordinate-specific variant. [script_execution, script_changes, gameplay_outcome_metrics]
- Keep camera/navigation actions separate from gameplay actions; repeated key holds and fixed-coordinate clicks should be bounded and stopped when expected evidence does not appear. [input_activity, gameplay_outcome_metrics]

### Prioritized recommendations

- P1 — Replace guessed coordinates with an immediate, observable dig loop: target one adjacent reachable block, inspect tooltip/state/resources, and stop or re-localize on failure. This directly addresses zero Iron/Stone and the score plateau. [gga-1:cavebots:108, gga-1:cavebots:3828, gga-1:cavebots:2816, score_progression]
- P2 — Secure the economy and defense early: validate how to obtain Iron/Stone, then build and verify generators, turrets, and bot factories before expanding. The run ended in defeat without evidence of those structures. [game_context, gga-1:cavebots:244, gga-1:cavebots:2816, gga-1:cavebots:4324]
- P3 — Reduce strategic latency and stale spatial advice: shorten the decision cycle, refresh screenshots immediately before actions, and discard recommendations whose source frame is no longer current. [strategic_performance_metrics, recommendation_freshness_metrics]
- P4 — Make restart state-aware and require confirmation that a new battle is active; do not resume from a started-but-unconfirmed opportunity. [start_restart_metrics, gga-1:cavebots:4488]
- P5 — Improve evaluation instrumentation by sampling physical actions for OCR/failure classification and before/after outcome assessment. Keep these postmortem coverage counts distinct from runtime controller use or learning. [gameplay_failure_metrics, gameplay_outcome_metrics, measurement_coverage]

## Deterministic evidence and metrics

## cavebots — v3335-20261223_083610-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 111.0; highest observed evaluator sample: 111.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 20 change(s) across Energy: 20 increased and 0 decreased; maximum values changed in 0 reading(s); 20 change(s) overlap verified script executions. Progress attribution: 1 passive, 7 action-associated, and 12 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4246; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4246.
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

- Average findings length: 99.7 words across 23 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 7.09s | 7.09s | 1 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 538 | 0 | 365 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/190 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 264/268 (98.5%) | 190/268 (70.9%) | 0/268 (0.0%) | 180/268 (67.2%) | 0/268 (0.0%) | 89/268 (33.2%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 190 | 0 | 0 | 0 | 0 | 0 | 0/190 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 11 | 8.74s / 9.98s | 0.43s / 2.06s | 9.66s / 10.36s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 3 | 8 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.0285 | 0.0342 | 0.0346 | 35 |
| cavebots | Strategic prompt construction (P02) | 0.0039 | 0.0069 | 0.0124 | 35 |
| cavebots | Scheduled to inference submission (P03) | 0.0341 | 0.3855 | 0.3878 | 35 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0015 | 0.0057 | 538 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 33 |
| cavebots | Gameplay callback duration (P06) | 0.2917 | 0.7071 | 0.9649 | 538 |
| cavebots | Event loop scheduling delay (P07) | 0.0148 | 0.4594 | 0.5497 | 35 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 538 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0016 | 0.0103 | 538 |
| cavebots | Strategic request interval (P09) | 10.1170 | 10.5070 | 10.5849 | 34 |
| cavebots | Strategic inference duration (P10) | 7.7522 | 8.8159 | 8.8595 | 35 |
| cavebots | Total strategic request duration (P11) | 7.7814 | 8.8507 | 8.8946 | 35 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 145.8560 | 186.9370 | 235.7039 | 1054 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 101.7742 | 175.9445 | 235.7039 | 538 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 163.1552 | 187.7427 | 215.2801 | 516 |
| cavebots | Delayed strategic requests | N/A | N/A | 31 | 31 |
| cavebots | Delayed `3af582d23a4b4236a0a6f460669a5db8`: 10.585s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0033, P03=0.0348, P04=0.0003, P05=0.0000, P06=0.5826, P07=0.5497, P08=2.0000, P08_processing_duration=0.0008, P09=10.5849, P10=8.8159, P11=8.8507, P12=153.2476, P12_agent_process=175.9445, P12_ppocr_worker_process=153.2476 | 1 |
| cavebots | Delayed `f95074d6c39c40f29a2fbcbaf6740deb`: 10.507s vs 10.000s | N/A | N/A | P01=0.0301, P02=0.0124, P03=0.0429, P04=0.0003, P05=0.0000, P06=0.5847, P07=0.4594, P08=2.0000, P08_processing_duration=0.0005, P09=10.5070, P10=8.0058, P11=8.0487, P12=173.6075, P12_agent_process=122.8547, P12_ppocr_worker_process=173.6075 | 1 |
| cavebots | Delayed `2aae0cbf62ae4be5a45fac4bfdef9826`: 10.446s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0049, P03=0.0318, P04=0.0009, P05=0.0000, P06=0.5657, P07=0.4138, P08=2.0000, P08_processing_duration=0.0026, P09=10.4462, P10=8.1357, P11=8.1676, P12=140.2211, P12_agent_process=176.7179, P12_ppocr_worker_process=140.2211 | 1 |
| cavebots | Delayed `452b9f3813ac4a70ba0b1e00b2a18adc`: 10.418s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0064, P03=0.0341, P04=0.0002, P05=0.0000, P06=0.3886, P07=0.3832, P08=2.0000, P08_processing_duration=0.0004, P09=10.4178, P10=7.8047, P11=7.8388, P12=160.1187, P12_agent_process=116.1195, P12_ppocr_worker_process=160.1187 | 1 |
| cavebots | Delayed `bb5bbc06c6d54e70b8c0269794cdbf25`: 10.402s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0053, P03=0.0364, P04=0.0014, P05=0.0000, P06=0.6110, P07=0.3645, P08=3.0000, P08_processing_duration=0.0006, P09=10.4016, P10=7.6406, P11=7.6769, P12=173.6903, P12_agent_process=117.6643, P12_ppocr_worker_process=173.6903 | 1 |
| cavebots | Delayed `0f51b25bc0004aa583f15bf6aef20748`: 10.390s vs 10.000s | N/A | N/A | P01=0.0266, P02=0.0003, P03=0.3878, P04=0.0000, P05=0.0000, P06=0.3523, P07=0.0024, P08=2.0000, P08_processing_duration=0.0003, P09=10.3905, P10=0.6245, P11=1.0123, P12=182.0916, P12_agent_process=100.0838, P12_ppocr_worker_process=182.0916 | 1 |
| cavebots | Delayed `16c1342f702445569109e8c270cce824`: 10.386s vs 10.000s | N/A | N/A | P01=0.0226, P02=0.0003, P03=0.3855, P04=0.0000, P05=0.0000, P06=0.3542, P07=0.0005, P08=2.0000, P08_processing_duration=0.0003, P09=10.3862, P10=0.6669, P11=1.0524, P12=167.1595, P12_agent_process=100.3144, P12_ppocr_worker_process=167.1595 | 1 |
| cavebots | Delayed `459ae95c37f94807af4ac701b8dc7f19`: 10.350s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0048, P03=0.0345, P04=0.0003, P05=0.0000, P06=0.5115, P07=0.3147, P08=1.0000, P08_processing_duration=0.0016, P09=10.3498, P10=8.0396, P11=8.0741, P12=192.8679, P12_agent_process=105.1706, P12_ppocr_worker_process=192.8679 | 1 |
| cavebots | Delayed `099587b12f5d4be8904d00e385fa0d74`: 10.253s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0003, P03=0.0311, P04=0.0000, P05=0.0000, P06=0.3370, P07=0.2196, P08=2.0000, P08_processing_duration=0.0002, P09=10.2526, P10=0.6490, P11=0.6802, P12=158.1275, P12_agent_process=99.7426, P12_ppocr_worker_process=158.1275 | 1 |
| cavebots | Delayed `c5a3b847d5514569a237d49bbf1fd645`: 10.242s vs 10.000s | N/A | N/A | P01=0.0317, P02=0.0040, P03=0.0361, P04=0.0009, P05=0.0000, P06=0.4280, P07=0.2048, P08=2.0000, P08_processing_duration=0.0008, P09=10.2415, P10=6.9385, P11=6.9746, P12=174.0964, P12_agent_process=103.6036, P12_ppocr_worker_process=174.0964 | 1 |
| cavebots | Delayed `a3f27e3eb82b489ea776dd296813917a`: 10.216s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0049, P03=0.0370, P04=0.0010, P05=0.0000, P06=0.5345, P07=0.1787, P08=2.0000, P08_processing_duration=0.0008, P09=10.2163, P10=8.2434, P11=8.2803, P12=145.8037, P12_agent_process=103.9546, P12_ppocr_worker_process=145.8037 | 1 |
| cavebots | Delayed `d301d0de83294d12b203d11873344c15`: 10.205s vs 10.000s | N/A | N/A | P01=0.0257, P02=0.0002, P03=0.0263, P04=0.0000, P05=0.0000, P06=0.3569, P07=0.1776, P08=2.0000, P08_processing_duration=0.0002, P09=10.2046, P10=0.6709, P11=0.6972, P12=162.1437, P12_agent_process=100.0839, P12_ppocr_worker_process=162.1437 | 1 |
| cavebots | Delayed `89e9330518d94bfc9ee86b55b4815a7d`: 10.199s vs 10.000s | N/A | N/A | P01=0.0238, P02=0.0002, P03=0.0243, P04=0.0001, P05=0.0000, P06=0.3696, P07=0.1746, P08=2.0000, P08_processing_duration=0.0002, P09=10.1991, P10=0.6137, P11=0.6381, P12=163.2727, P12_agent_process=100.2973, P12_ppocr_worker_process=163.2727 | 1 |
| cavebots | Delayed `c6085e19eb624df8b667159155a5cbef`: 10.193s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0003, P03=0.0285, P04=0.0000, P05=0.0000, P06=0.3598, P07=0.1643, P08=2.0000, P08_processing_duration=0.0003, P09=10.1930, P10=0.6479, P11=0.6764, P12=154.3265, P12_agent_process=100.2653, P12_ppocr_worker_process=154.3265 | 1 |
| cavebots | Delayed `3b4be5a7364b4994b8536e2c2fbf41fd`: 10.141s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0033, P03=0.0354, P04=0.0009, P05=0.0000, P06=0.1323, P07=0.1048, P08=2.0000, P08_processing_duration=0.0005, P09=10.1409, P10=7.9997, P11=8.0351, P12=162.6017, P12_agent_process=153.2387, P12_ppocr_worker_process=162.6017 | 1 |
| cavebots | Delayed `0d84cbf80fc44b59866642425c040ad6`: 10.137s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0043, P03=0.1353, P04=0.0003, P05=0.0000, P06=0.5065, P07=0.0006, P08=2.0000, P08_processing_duration=0.0001, P09=10.1365, P10=7.9425, P11=8.0779, P12=167.1930, P12_agent_process=102.4220, P12_ppocr_worker_process=167.1930 | 1 |
| cavebots | Delayed `9cd4f0d52899494083f455fda3572785`: 10.125s vs 10.000s | N/A | N/A | P01=0.0279, P02=0.0052, P03=0.1241, P04=0.0003, P06=0.1213, P07=0.0004, P08=1.0000, P08_processing_duration=0.0004, P09=10.1250, P10=7.0943, P11=7.2184, P12=173.7909, P12_agent_process=100.1506, P12_ppocr_worker_process=173.7909 | 1 |
| cavebots | Delayed `20b261b7b43d4e7fbe51fa7075be5bc1`: 10.109s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0060, P03=0.0363, P04=0.0003, P05=0.0000, P06=0.1054, P07=0.0722, P08=2.0000, P08_processing_duration=0.0018, P09=10.1091, P10=7.7718, P11=7.8080, P12=164.0703, P12_agent_process=102.9763, P12_ppocr_worker_process=164.0703 | 1 |
| cavebots | Delayed `d0cd8d42f3a741a3bdafd82551624397`: 10.101s vs 10.000s | N/A | N/A | P01=0.0254, P02=0.0034, P03=0.0292, P04=0.0009, P05=0.0000, P06=0.3833, P07=0.0716, P08=1.0000, P08_processing_duration=0.0007, P09=10.1012, P10=7.7522, P11=7.7814, P12=134.9053, P12_agent_process=166.7554, P12_ppocr_worker_process=134.9053 | 1 |
| cavebots | Delayed `6e102a9e047f4a9f82f27652ed0df8b5`: 10.085s vs 10.000s | N/A | N/A | P01=0.0262, P02=0.0040, P03=0.0306, P04=0.0003, P05=0.0000, P06=0.4911, P07=0.0530, P08=2.0000, P08_processing_duration=0.0004, P09=10.0845, P10=6.2906, P11=6.3212, P12=158.5559, P12_agent_process=173.7539, P12_ppocr_worker_process=158.5559 | 1 |
| cavebots | Delayed `1a4075f4668a473b9684be315d83be11`: 10.081s vs 10.000s | N/A | N/A | P01=0.0237, P02=0.0002, P03=0.0242, P04=0.0000, P05=0.0000, P06=0.3245, P07=0.0568, P08=2.0000, P08_processing_duration=0.0002, P09=10.0811, P10=4.7205, P11=4.7446, P12=170.7974, P12_agent_process=100.2349, P12_ppocr_worker_process=170.7974 | 1 |
| cavebots | Delayed `ebce4eb9aaa84cb592e52baf1568cc33`: 10.052s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0069, P03=0.0384, P04=0.0003, P06=0.5582, P07=0.0132, P08=2.0000, P08_processing_duration=0.0008, P09=10.0521, P10=7.9961, P11=8.0345, P12=160.3952, P12_agent_process=103.1998, P12_ppocr_worker_process=160.3952 | 1 |
| cavebots | Delayed `1c3ccede57804c46b7b161ceeda41fa3`: 10.048s vs 10.000s | N/A | N/A | P01=0.0263, P02=0.0046, P03=0.0324, P04=0.0003, P05=0.0000, P06=0.4959, P07=0.0148, P08=0.0000, P08_processing_duration=0.0001, P09=10.0478, P10=7.0115, P11=7.0440, P12=176.5971, P12_agent_process=104.5958, P12_ppocr_worker_process=176.5971 | 1 |
| cavebots | Delayed `fd24f0b4d28f4558a7b763965240f294`: 10.041s vs 10.000s | N/A | N/A | P01=0.0346, P02=0.0044, P03=0.0393, P04=0.0015, P05=0.0000, P06=0.5627, P07=0.0012, P08=4.0000, P08_processing_duration=0.0008, P09=10.0411, P10=7.8861, P11=7.9254, P12=144.3615, P12_agent_process=102.8418, P12_ppocr_worker_process=144.3615 | 1 |
| cavebots | Delayed `007cb7ac7df045b2bc9c7aa93e466608`: 10.039s vs 10.000s | N/A | N/A | P01=0.0252, P02=0.0060, P03=0.0316, P04=0.0006, P05=0.0000, P06=0.1674, P07=0.0068, P08=2.0000, P08_processing_duration=0.0004, P09=10.0389, P10=7.7869, P11=7.8185, P12=215.2801, P12_agent_process=147.9207, P12_ppocr_worker_process=215.2801 | 1 |
| cavebots | Delayed `7b47770656374aa99e5edffee7da9970`: 10.036s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0042, P03=0.0341, P04=0.0002, P05=0.0000, P06=0.4732, P07=0.0016, P08=1.0000, P08_processing_duration=0.0004, P09=10.0364, P10=8.1242, P11=8.1583, P12=167.7457, P12_agent_process=102.9634, P12_ppocr_worker_process=167.7457 | 1 |
| cavebots | Delayed `6468013ff1ac443f92dd44a342aee58f`: 10.036s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0051, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.2131, P07=0.0003, P08=3.0000, P08_processing_duration=0.0007, P09=10.0359, P10=8.8595, P11=8.8946, P12=182.9677, P12_agent_process=102.3384, P12_ppocr_worker_process=182.9677 | 1 |
| cavebots | Delayed `b36d55305b324e168c0e23a8859e5eff`: 10.035s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0031, P03=0.0337, P04=0.0003, P05=0.0000, P06=0.1018, P07=0.0010, P08=1.0000, P08_processing_duration=0.0007, P09=10.0353, P10=7.7020, P11=7.7357, P12=183.7217, P12_agent_process=100.8945, P12_ppocr_worker_process=183.7217 | 1 |
| cavebots | Delayed `5ec2b1934aee4191953f90d1e99932df`: 10.035s vs 10.000s | N/A | N/A | P01=0.0285, P02=0.0039, P03=0.0329, P04=0.0009, P05=0.0000, P06=0.1031, P07=0.0003, P08=2.0000, P08_processing_duration=0.0017, P09=10.0351, P10=8.0414, P11=8.0743, P12=181.1917, P12_agent_process=100.4704, P12_ppocr_worker_process=181.1917 | 1 |
| cavebots | Delayed `a8d0cc303f6945baa3ccd2a25874154b`: 10.033s vs 10.000s | N/A | N/A | P01=0.0259, P02=0.0038, P03=0.0300, P04=0.0010, P05=0.0000, P06=0.2876, P07=0.0019, P08=2.0000, P08_processing_duration=0.0008, P09=10.0330, P10=7.8066, P11=7.8367, P12=171.9123, P12_agent_process=102.2067, P12_ppocr_worker_process=171.9123 | 1 |
| cavebots | Delayed `399d9cb5eb8040c69f2d6a7427571122`: 10.027s vs 10.000s | N/A | N/A | P01=0.0235, P02=0.0002, P03=0.0240, P04=0.0000, P05=0.0000, P06=0.3402, P07=0.0009, P08=2.0000, P08_processing_duration=0.0002, P09=10.0266, P10=0.4873, P11=0.5112, P12=181.5090, P12_agent_process=100.2875, P12_ppocr_worker_process=181.5090 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 4246 | 0 | 4246 | 0 |
