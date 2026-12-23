# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score was 59/600 (0.0983); the run lasted 60 s, and the score progression reached 59 at 59.8 s. No separate benchmark-best score was supplied. The main observed problem is failure to turn the starting position into a base: Stone stayed at 0, Iron at 0, and the trace shows no verified generator, turret, or factory construction. Early left-click digging produced “Error: can’t dig here” and “Unreachable block”; later, right-click movement reached open grass, but repeated commands did not advance resource gathering. This supports a poor resource/build loop, though it does not establish why the clicks did not mine or build. The successful spatial move is the clearest effective pattern; repeated same-target clicks, repeated E presses with little measured effect, and later movement orders into an unreachable area were ineffective or unverified. The run appears to be one active battle, not a sequence of defeats: start/restart metrics recorded no opportunities or confirmed starts/restarts, so effectiveness is unknown. Outcome assessment coverage is zero; do not treat this as evidence that runtime reward attribution or CPU learning was absent.
Evidence: score_semantics, score_progression, current_state_metrics, objective_indicator_metrics, gameplay_outcome_metrics, executions, representative_screenshots, gga-1:cavebots:136, gga-1:cavebots:248, gga-1:cavebots:400, gga-1:cavebots:1196, start_restart_metrics

#### Recovery

There is no measured restart recovery: start_count and restart_count are both 0, with no recorded opportunities. The strategic trace records pending, unconfirmed executions at the end, including move_left_into_stone; the final screenshot shows an unreachable block tooltip. No defeat/OK/PLAY recovery cycle is evidenced, so restart effectiveness is unknown.
Evidence: start_restart_metrics, script_execution, current_state_metrics, gga-1:cavebots:1196

#### Execution

Physical inputs were mostly completed (49 completed steps, 0 failed; 1 validation failure rejected dig_attempt), but completion did not mean game progress. Repeated early left clicks coincided with explicit can't-dig/unreachable messages; five E-key presses left Energy unchanged in sampled execution comparisons, with only a later +1 Energy change. Repeated right-click movement successfully moved the Core into forest, confirmed visually, but subsequent repeats offered no detected resource gain; Stone remained 0. Near the end, ArrowLeft movement was pending/unconfirmed and ended on a screenshot displaying “Unreachable block.” Pixel changes alone are not proof of benefit; no formal outcomes were classified.
Evidence: script_execution, executions, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:cavebots:96, gga-1:cavebots:136, gga-1:cavebots:248, gga-1:cavebots:400, gga-1:cavebots:1196

#### Strategic LLM

The first strategic recommendation correctly used the visible Forest area tooltip (“RMB to move here”); the corresponding right-click moved the unit onto grass, a useful and visually corroborated contribution, although resource or score benefit is not established. The later advice to move left into stone was poorly supported: the prior run had already shown an indestructible outer block, zero Stone, and no demonstrated mining; the attempted ArrowLeft action was unconfirmed and the endpoint showed an unreachable block. Strategic response latency was high (about 19.6 s mean across 3 responses); one of 4 requests remained unanswered. Zero A03 outcome assessments means no formal classifications were recorded, not that runtime reward attribution or CPU learning was absent.
Evidence: strategic_memory, strategic_requests, recommendation_freshness_metrics, strategic_performance_metrics, gameplay_outcome_metrics, gameplay_failure_metrics, gga-1:cavebots:248, gga-1:cavebots:696, gga-1:cavebots:1196

#### OCR

OCR exposed actionable feedback: “Error: can’t dig here,” “Unreachable block,” “Outer block (indestructible),” and the useful Forest area / RMB tooltip. These messages were not strategically classified in postmortem data (0 classified; 857 awaiting assessment), which does not show that runtime control ignored OCR. The repeated digging and late movement suggest the failure/terrain cues were not consistently converted into changed action choices. OCR also repeatedly misread resource labels, so numerical resource tracking should prefer reliable HUD parsing or corroborate readings across observations.
Evidence: gameplay_failure_metrics, representative_ocr_messages, strategic_memory, gga-1:cavebots:96, gga-1:cavebots:248, gga-1:cavebots:696, gga-1:cavebots:712, gga-1:cavebots:1196

#### Memory

Retained strategic memory captured the initial failed digging, the unreachable terrain, and the forest movement hint; it also recorded the later indestructible border and zero Stone. That memory was useful for finding a valid move target, but did not lead to a verified resource/build plan. The subsequent inference that dark tiles to the left were mineable was uncertain and conflicted with the observed indestructible border and unreachable feedback. No evidence establishes that the relevant memory was absent; rather, its recommendations were insufficiently validated against execution outcomes.
Evidence: strategic_memory, strategic_requests, representative_ocr_messages, gga-1:cavebots:248, gga-1:cavebots:696, gga-1:cavebots:712

#### Prioritized recommendations

1. Replace blind/repeated dig clicks with a closed-loop gather routine: target only a block confirmed reachable and mineable, stop immediately on “can't dig” or “unreachable,” and verify Stone/Iron change before repeating. Avoid indestructible outer blocks. (evidence: gameplay_failure_metrics, current_state_metrics, objective_indicator_metrics, gga-1:cavebots:96, gga-1:cavebots:696, gga-1:cavebots:712)
2. After finding a reachable resource, prioritize the shortest validated build sequence toward generator, turret, and bot factory; confirm each placement and resource cost from tooltip/HUD before advancing. The trace shows no verified structures and Stone remains 0. (evidence: game_context, current_state_metrics, objective_indicator_metrics, executions)
3. Use strategic advice to propose short, testable actions based on the latest observation, then harvest execution confirmation and resource changes before retrying; reject stale or speculative pathing such as moving left through an indestructible boundary. (evidence: strategic_performance_metrics, recommendation_freshness_metrics, strategic_requests, gameplay_outcome_metrics, gga-1:cavebots:1196)
4. Add targeted postmortem classification for OCR failure/tooltips and action outcomes, while keeping OCR count separate from strategic interpretation. This would make action effectiveness and any A03 outcome claims auditable rather than inferred from pixels. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, objective_indicator_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Assessment instrumentation is weak for decision-making: 0% score-change coverage and 0 formal outcome classifications despite score progression, alongside large OCR backlogs (857 unclassified). Keep these gaps distinct from what the runtime controller may have observed or learned. [measurement_coverage, gameplay_outcome_metrics, gameplay_failure_metrics]
- Strategic loop has material latency/availability risk: mean response latency ~19.6 s and 1 of 4 requests unanswered; repeated recommendations were executed without verified outcomes. [strategic_request_counts, strategic_performance_metrics, recommendation_freshness_metrics]
- Execution status is not a proxy for gameplay success: 49 steps completed, yet resource/build progress was not verified; some actions remained pending or unconfirmed. [script_execution, current_state_metrics]

### Game-specific problems

- CaveBots scored 59/600 (normalized 0.0983) at run end; no separate benchmark-best measurement was supplied. Score progression peaked at 59, not a distinct benchmark record. [score_semantics, score_progression]
- The run never established a verified resource-to-build loop: Stone remained 0, no generator/turret/factory construction was verified, and early digging elicited unreachable/can’t-dig feedback. [current_state_metrics, objective_indicator_metrics, gameplay_failure_metrics, executions]
- Movement to forest was the best-supported action, but repeated movement did not establish resource gain; the later leftward move was unconfirmed and ended with unreachable feedback. [gga-1:cavebots:248, gga-1:cavebots:1196, script_execution]

### Transferable gameplay knowledge

- Use explicit affordances/tooltips as action targets and confirm the resulting state; the Forest area RMB hint led to a visually corroborated move, but not proven score/resource benefit. [gga-1:cavebots:248]
- Treat unreachable/can’t-dig and indestructible-border feedback as stop-and-replan signals, not reasons to repeat the same action. [gga-1:cavebots:96, gga-1:cavebots:696, gga-1:cavebots:712]
- Require resource/HUD or objective-state deltas before labeling an action productive; pixel changes and completed inputs alone do not establish benefit. [objective_indicator_metrics, script_execution]

### Script consolidation decisions

- Keep the validated forest-move primitive as a reusable candidate, but make it observation-targeted rather than a fixed coordinate and add post-action confirmation. [script_changes, verified_steps, gga-1:cavebots:248]
- Do not promote mine_stone or click_stone_area: both had zero selections and no verified gathering result. Replace them with a short, feedback-gated mining routine. [script_changes, objective_indicator_metrics]
- Retire or gate move_left_into_stone: selected repeatedly despite prior unreachable/indestructible cues and ended pending/unconfirmed. [script_changes, gga-1:cavebots:696, gga-1:cavebots:1196]

### Prioritized recommendations

- P1: Add closed-loop gathering: select only visibly reachable, mineable targets; halt on failure/terrain cues; verify Stone/Iron change before retrying. [gameplay_failure_metrics, current_state_metrics, objective_indicator_metrics]
- P2: After a confirmed resource gain, execute and verify the shortest build path toward scoring structures; check costs/placement feedback at each step. [game_context, objective_indicator_metrics, executions]
- P3: Make strategic suggestions short, current-observation-grounded, and outcome-harvested; reject stale/speculative pathing. [strategic_performance_metrics, recommendation_freshness_metrics, gga-1:cavebots:1196]
- P4: Improve evidence instrumentation: classify OCR feedback and action outcomes, and separate score deltas from other state changes to make future score optimization auditable. [gameplay_failure_metrics, gameplay_outcome_metrics, measurement_coverage]

## Deterministic evidence and metrics

## cavebots — v3341-20261223_111335-gcastarter_r01_01_cavebots

Duration: 60.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 59.0; highest observed evaluator sample: 59.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 5 change(s) across Energy: 5 increased and 0 decreased; maximum values changed in 0 reading(s); 5 change(s) overlap verified script executions. Progress attribution: 0 passive, 3 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 857; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 857.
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

- Average findings length: 77.0 words across 3 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | N/A | N/A | 0 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 110 | 0 | 155 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/48 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 48/51 (94.1%) | 48/51 (94.1%) | 0/51 (0.0%) | 39/51 (76.5%) | 30/51 (58.8%) | 20/51 (39.2%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 48 | 0 | 0 | 0 | 0 | 0 | 0/48 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 2 | 3.33s / 3.33s | 3.13s / 6.16s | 6.46s / 9.49s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 0 | 2 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2407 | 0.2751 | 0.2751 | 4 |
| cavebots | Strategic prompt construction (P02) | 0.0022 | 0.0025 | 0.0025 | 4 |
| cavebots | Scheduled to inference submission (P03) | 0.2576 | 0.6259 | 0.6259 | 4 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0035 | 0.0084 | 110 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 3 |
| cavebots | Gameplay callback duration (P06) | 0.2245 | 0.7924 | 0.8552 | 110 |
| cavebots | Event loop scheduling delay (P07) | 6.9738 | 23.1807 | 23.1807 | 4 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 110 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0020 | 0.0044 | 110 |
| cavebots | Strategic request interval (P09) | 24.0763 | 33.8071 | 33.8071 | 3 |
| cavebots | Strategic inference duration (P10) | 23.8703 | 33.1812 | 33.1812 | 3 |
| cavebots | Total strategic request duration (P11) | 24.1076 | 33.3872 | 33.3872 | 3 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 137.0929 | 196.5386 | 237.5977 | 198 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.6954 | 199.4612 | 237.5977 | 110 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 149.6814 | 172.8079 | 183.3371 | 88 |
| cavebots | Delayed strategic requests | N/A | N/A | 3 | 3 |
| cavebots | Delayed `4f1062de86ab4093a3f1b39ae976565f`: 33.807s vs 10.000s | N/A | N/A | P01=0.2466, P02=0.0025, P03=0.6259, P04=0.0016, P06=0.1401, P07=23.1807, P08=2.0000, P08_processing_duration=0.0006, P09=33.8071, P12=146.9945, P12_agent_process=97.5028, P12_ppocr_worker_process=146.9945 | 1 |
| cavebots | Delayed `1d022088c24e4f8f8cd160a434681b93`: 24.076s vs 10.000s | N/A | N/A | P01=0.2037, P02=0.0019, P03=0.2059, P04=0.0004, P05=0.0001, P06=0.5138, P07=13.8697, P08=3.0000, P08_processing_duration=0.0004, P09=24.0763, P10=33.1812, P11=33.3872, P12=155.9053, P12_agent_process=103.0984, P12_ppocr_worker_process=155.9053 | 1 |
| cavebots | Delayed `8c4f8aed11be4e938d7255a091cee8b8`: 10.241s vs 10.000s | N/A | N/A | P01=0.2348, P02=0.0022, P03=0.2373, P04=0.0012, P05=0.0001, P06=0.4804, P07=0.0013, P08=1.0000, P08_processing_duration=0.0007, P09=10.2409, P10=23.8703, P11=24.1076, P12=151.7575, P12_agent_process=103.3744, P12_ppocr_worker_process=151.7575 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 857 | 0 | 857 | 0 |
