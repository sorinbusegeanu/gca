# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score was 59 s (normalized 0.0983); best single battle is the scoring rule, but no separate benchmark-best score was supplied. The run remained active through the final observation, with Energy 23 and Stone 1. It did not build generators, turrets, or factories, and its visible play was dominated by repeated movement/dig commands rather than a defensive economy or attack. Score progression rises to 59 s, but this is not evidence that those commands caused survival or progress.
Evidence: score_semantics, score_progression, gga-1:cavebots:1188, gga-1:cavebots:4, gga-1:cavebots:644, gga-1:cavebots:1160, gga-1:cavebots:1176

#### Recovery

No start/restart opportunity or confirmed start/restart was recorded (counts 0); effectiveness cannot be assessed. The trace instead shows an already-active battle. Repeated early digging generated visible “Error: can't dig here” and “Unreachable block”; later movement onto the outer boundary encountered “Outer block (indestructible),” so these were poor routes/targets. No defeat or recovery cycle is evidenced.
Evidence: start_restart_metrics, gga-1:cavebots:96, gga-1:cavebots:100, gga-1:cavebots:644, gga-1:cavebots:1160

#### Execution

Execution reliability was high: 53 completed, 1 unverified, with no validation or execution failures. Useful action-associated evidence includes Stone increasing 0→1 after digging and the later cave dig completion; Energy also rose from 20 to 24 over the run, though passive regeneration may explain some changes. Ineffective patterns include repeated E and R key holds with little or no resource change, repeated left-clicks at unchanged forest coordinates, and repeated right-clicks against/near the indestructible boundary. Outcomes were not formally classified (0/50), so these are trace-supported patterns, not formal A03 labels or causal claims.
Evidence: script_execution, objective_indicator_metrics, executions, gga-1:cavebots:828, gga-1:cavebots:644, gga-1:cavebots:1160

#### Strategic LLM

Two valid responses arrived after about 23 s and 21 s respectively, versus a 10 s expected interval; one of three requests was unanswered. The first recommendation correctly noted failed/unreachable digging and proposed moving toward the forest, but the registered script was never selected/executed. The second suggested moving to a visible stone and interacting, but the associated actual run instead repeatedly moved toward the indestructible outer block; no strategic scripts were executed. The recommendations were directionally plausible but stale, weakly grounded in target reachability, and did not translate into action. Zero formal outcome assessments do not establish absence of runtime reward attribution or CPU learning.
Evidence: strategic_llm, delayed_requests, strategic_memory, script_changes, recommendation_freshness_metrics, gameplay_outcome_metrics

#### OCR

OCR repeatedly exposed useful game instructions and feedback: hover for contextual hints, left-click to dig, right-click to move, and errors for invalid/unreachable digging. It also identified the indestructible outer block and a dig-complete status. However, 685 OCR regions had zero strategic classifications; this means no postmortem classifications were recorded, not that runtime ignored OCR. OCR duplicates/noisy resource text are also present.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:284, gga-1:cavebots:644, gga-1:cavebots:828, gga-1:cavebots:1160

#### Memory

Strategic memory retained prior findings and execution history: it carried forward the failed-dig/unreachable-block issue and the forest movement hint into the second response. This was useful context, but the second response continued to assume a stone target and did not adapt to evidence that the clicked target was an indestructible boundary; no retained memory of a verified successful build or robust route is shown.
Evidence: strategic_memory, gga-1:cavebots:96, gga-1:cavebots:644, gga-1:cavebots:1160, gga-1:cavebots:1176

#### Prioritized recommendations

1. Replace repeated fixed-coordinate clicks/holds with a short feedback loop: inspect current contextual tooltip, choose an adjacent diggable block or reachable route toward open ground, act once, then confirm changed tile/resource/status before repeating. Stop immediately on “can't dig,” “unreachable,” or “indestructible.” (evidence: gga-1:cavebots:96, gga-1:cavebots:100, gga-1:cavebots:796, gga-1:cavebots:828, gga-1:cavebots:644, gga-1:cavebots:1160)
2. Prioritize the game’s score-driving economy/defense: after opening a verified path and collecting required resources, build generators, turrets, and bot factories; current trace shows only Energy 23 and Stone 1 at the end, with no evidenced construction or defense. (evidence: game_context, gga-1:cavebots:1176, executions)
3. Make strategic recommendations timely and executable: reduce the 33–36 s response delay, ground coordinates in the latest observation, test reachability, and ensure selected scripts correspond to the recommendation. Reassess after each action instead of issuing an unverified multi-step move/harvest plan. (evidence: delayed_requests, strategic_memory, script_changes, recommendation_freshness_metrics)
4. Improve postmortem coverage by classifying execution outcomes and OCR instructions/messages; preserve the distinction between confirmed physical input and whether it advanced the objective. (evidence: gameplay_outcome_metrics, gameplay_failure_metrics, script_execution)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Deterministic action execution is largely reliable (53 completed, 1 unverified; no validation or execution failures), but strategic cadence is not: responses took ~21–23 s against a 10 s target, and one of three requests was unanswered. [script_execution, strategic_llm, delayed_requests]
- Postmortem observability is incomplete: no formal outcome assessments and no strategic OCR-region classifications were recorded. Treat these as missing classifications—not evidence that runtime reward attribution, CPU learning, or OCR use was absent. [gameplay_outcome_metrics, gameplay_failure_metrics]
- Sparse screenshot retention (8 of 121 candidates) limits visual review; prioritize capturing action-adjacent evidence rather than more redundant frames. [request_evidence]

### Game-specific problems

- CaveBots ended active at evaluator score 59 s (normalized 0.0983); this is neither a separate benchmark best nor proof that the repeated commands caused the score. [score_semantics, score_progression]
- The run never established a productive economy or defense: final resources were Energy 23 and Stone 1, with no evidenced generators, turrets, or factories. Repeated digging/movement included invalid or unreachable targets and movement toward an indestructible boundary. [gga-1:cavebots:1176, gga-1:cavebots:96, gga-1:cavebots:100, gga-1:cavebots:644, gga-1:cavebots:1160]
- Strategic suggestions were not operationalized: registered scripts were unselected, and the observed movement pattern did not follow the suggested reachable stone target. [strategic_llm, script_changes, gga-1:cavebots:1160]

### Transferable gameplay knowledge

- Use contextual hover hints to distinguish moveable, diggable, and indestructible targets; right-click moves and left-click digs. Halt/replan on “can't dig,” “unreachable,” or “indestructible.” [gga-1:cavebots:284, gga-1:cavebots:796, gga-1:cavebots:96, gga-1:cavebots:644]
- Require post-action confirmation before repeating: a dig-complete status and Stone 0→1 provide useful feedback, while repeated fixed-coordinate actions without a confirmed objective change should be abandoned. Do not attribute passive Energy gains to actions. [gga-1:cavebots:828, gga-1:cavebots:1176]
- Carry forward verified routes and resource/build outcomes—not merely prior recommendations—so later plans adapt to current reachability evidence. [strategic_memory, gga-1:cavebots:644, gga-1:cavebots:1160]

### Script consolidation decisions

- Consolidate duplicate fixed-coordinate click/key scripts into parameterized primitives for move, dig, interact, and short keypress; require fresh target validation and outcome checks before reuse. [script_execution, script_changes]
- Retire or quarantine boundary-targeting and repeated unchanged-coordinate scripts; preserve only actions that demonstrate a confirmed useful state change. [gga-1:cavebots:644, gga-1:cavebots:828, gga-1:cavebots:1160]
- Keep deterministic input plumbing: requested inputs matched confirmed physical inputs for completed steps, so the main fix is action selection/feedback, not wholesale harness replacement. [script_execution]

### Prioritized recommendations

- 1. Replace open-loop coordinate repetition with a fast observe→tooltip/reachability check→single action→state confirmation loop; immediately replan on invalid or indestructible targets. [gga-1:cavebots:96, gga-1:cavebots:100, gga-1:cavebots:644, gga-1:cavebots:828]
- 2. Pursue score-driving progression: establish a verified route, gather required resources, and build the economy/defense (generators, turrets, factories) instead of spending most of the run on unproductive movement/digging. [game_context, gga-1:cavebots:1176, executions]
- 3. Reduce strategic latency and close the recommendation-to-execution gap: respond near the expected 10 s interval, use the latest observation, and verify selected scripts implement the recommendation. [delayed_requests, strategic_memory, script_changes]
- 4. Improve targeted evidence capture and postmortem classification so input completion is not mistaken for objective progress; retain before/after frames around decisions and classify OCR/action outcomes. [request_evidence, gameplay_outcome_metrics, gameplay_failure_metrics]

## Deterministic evidence and metrics

## cavebots — v3341-20261223_112015-gcastarter_r01_01_cavebots

Duration: 60.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 59.0; highest observed evaluator sample: 59.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 7 change(s) across Energy, Stone: 6 increased and 1 decreased; maximum values changed in 0 reading(s); 7 change(s) overlap verified script executions. Progress attribution: 0 passive, 6 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 685; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 685.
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

- Average findings length: 85.0 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | N/A | N/A | 0 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 107 | 0 | 151 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/50 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 53/53 (100.0%) | 50/53 (94.3%) | 0/53 (0.0%) | 42/53 (79.2%) | 32/53 (60.4%) | 18/53 (34.0%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 50 | 0 | 0 | 0 | 0 | 0 | 0/50 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 0 | 0 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2315 | 0.2603 | 0.2603 | 3 |
| cavebots | Strategic prompt construction (P02) | 0.0021 | 0.0025 | 0.0025 | 3 |
| cavebots | Scheduled to inference submission (P03) | 0.2703 | 0.7168 | 0.7168 | 3 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0030 | 0.0062 | 107 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0002 | 0.0002 | 2 |
| cavebots | Gameplay callback duration (P06) | 0.2106 | 0.8642 | 0.8938 | 107 |
| cavebots | Event loop scheduling delay (P07) | 22.1435 | 25.4912 | 25.4912 | 3 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 107 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0023 | 0.0051 | 107 |
| cavebots | Strategic request interval (P09) | 34.2933 | 35.7257 | 35.7257 | 2 |
| cavebots | Strategic inference duration (P10) | 33.8180 | 35.4919 | 35.4919 | 2 |
| cavebots | Total strategic request duration (P11) | 34.0700 | 35.7622 | 35.7622 | 2 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 138.9828 | 191.7505 | 211.6719 | 193 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.2469 | 195.7007 | 199.3364 | 107 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 155.7343 | 181.2053 | 211.6719 | 86 |
| cavebots | Delayed strategic requests | N/A | N/A | 2 | 2 |
| cavebots | Delayed `8c1324f71e5641b389beaa7e60158643`: 35.726s vs 10.000s | N/A | N/A | P01=0.2315, P02=0.0021, P03=0.2339, P04=0.0009, P05=0.0001, P06=0.5157, P07=25.4912, P08=2.0000, P08_processing_duration=0.0007, P09=35.7257, P10=32.1440, P11=32.3779, P12=164.7328, P12_agent_process=187.3476, P12_ppocr_worker_process=164.7328 | 1 |
| cavebots | Delayed `409e898b3e054ede9120e1979b01191c`: 32.861s vs 10.000s | N/A | N/A | P01=0.2064, P02=0.0025, P03=0.7168, P04=0.0003, P06=0.5546, P07=22.1435, P08=2.0000, P08_processing_duration=0.0008, P09=32.8608, P12=160.6513, P12_agent_process=116.2995, P12_ppocr_worker_process=160.6513 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 685 | 0 | 685 | 0 |
