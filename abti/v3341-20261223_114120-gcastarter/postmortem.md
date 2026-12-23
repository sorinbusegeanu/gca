# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score was 59/600 (normalized 0.0983), matching the highest observed score; benchmark best is not separately supplied. The run stayed active through the 60-second trace but made little strategic progress: no buildings, turrets, factories, or mutant-base attack are evidenced. Initial repeated digging targeted unreachable blocks, then repeated actions largely stalled; later movement did reach the outer boundary/forest edge and yielded Stone 1, but exploration and resource collection remained limited. Formal A03 outcome assessment is absent, so effective/ineffective labels cannot be asserted from that system; trace and OCR do show successful movement/resource change and repeated no-change actions.
Evidence: score_semantics, benchmark_score, game_context, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:cavebots:96, gga-1:cavebots:624, gga-1:cavebots:840, gga-1:cavebots:1044, gga-1:cavebots:1188

#### Recovery

Start/restart effectiveness is unknown: start_count and restart_count are both zero, with no recorded opportunities. The episode nevertheless ran 60 seconds and ended in active state; do not interpret missing start/restart events as confirmed successful starts or restarts. No defeat or restart sequence is shown.
Evidence: start_restart_metrics, current_state_metrics, score_progression

#### Execution

Execution plumbing was mostly reliable: 53 steps completed and one late right-click remained pending/unconfirmed; 3 proposed scripts were rejected and there were no execution failures. Poor action selection dominated: early repeated left-click digging produced the explicit “Unreachable block” / “Error: can't dig here” message; repeated E and R key holds and multiple identical clicks had no recorded resource change. Right-click movement eventually coincided with Stone increasing 0→2 in one interval, while later clicks/actions mostly showed no resource change. Visual changes alone do not establish action causality; the Stone increase is trace-correlated, not proven caused by a particular click.
Evidence: script_execution, input_activity, gameplay_failure_metrics, objective_indicator_metrics, execution:79a45661806143278cd07110e5f073c1, execution:7188939dc2a84a0e8ca2c0253464b885, execution:063907491ca7420094e9483663c6bff3, gga-1:cavebots:96, gga-1:cavebots:808

#### Strategic LLM

Two valid responses arrived after substantial delays (about 36–39 seconds against a 10-second expected interval); one of three requests was unanswered. The first recommendation correctly recognized repeated unreachable digging and proposed right-click movement toward the visible forest, but the delayed recommendation was not correlated to execution and no recommended strategic scripts were executed. The later response identified Stone collection as an objective but remained speculative about deposits and proposed unregistered/unselected exploration scripts; contribution to score is unverified. Two findings were recorded, averaging 80.5 words; no formal OCR strategic classifications were recorded (this does not show that runtime OCR was ignored).
Evidence: strategic_llm, delayed_requests, strategic_memory, script_changes, recommendation_freshness_metrics, gameplay_failure_metrics

#### OCR

OCR repeatedly surfaced useful contextual instructions: “Hover over things to get contextual hints,” “LMB to dig here,” “RMB to move here,” plus the warnings “Unreachable block,” “Error: can't dig here,” and “Outer block (indestructible).” These should have triggered immediate action changes. OCR had 677 recognized messages, but zero strategically classified regions and 677 awaiting assessment; that is missing postmortem classification, not proof the runtime controller ignored OCR. Repetition and noisy resource readings also make a specific OCR-to-action causal claim uncertain.
Evidence: gameplay_failure_metrics, representative_ocr_messages, gga-1:cavebots:96, gga-1:cavebots:260, gga-1:cavebots:624, gga-1:cavebots:776, gga-1:cavebots:808

#### Memory

The retained strategic memory captured the key lesson that digging hit unreachable blocks and that the forest tooltip invited RMB movement. This was useful, but the second response repeated the same starting resources and movement plan despite later state evidence showing Stone acquisition; memory/state refresh and follow-through were weak. No strategic scripts were recorded as executed, so retention did not translate into demonstrated score gain.
Evidence: strategic_memory, gga-1:cavebots:96, gga-1:cavebots:624, gga-1:cavebots:840, gga-1:cavebots:1188

#### Prioritized recommendations

1. On “Unreachable block” or “can't dig here,” stop repeating the same dig coordinate immediately. Re-hover/select a tile explicitly labeled diggable, or move via a valid RMB “move here” target; verify the resulting state before repeating. (evidence: gga-1:cavebots:96, gga-1:cavebots:776, input_activity)
2. Use a short feedback-driven opening: confirm PLAY/start, dig only confirmed reachable tunnel blocks, move toward accessible resources, then build generators/defenses/factories with Q/W/E/R as resources and build sites allow. The trace shows no evidenced defensive or production build, so exact viable build order remains uncertain. (evidence: game_context, start_restart_metrics, script_execution, gga-1:cavebots:808)
3. Replace repeated fixed-coordinate/key spam with state-conditioned actions. After each attempt, check resource deltas, tooltip, and player position; abandon actions whose result remains unchanged. Specifically avoid holding E/R absent a targeted valid building spot/factory. (evidence: input_activity, execution:04673b0c78e340a1b6493f55b3ffc4d6, execution:0ffbdfed6d944fb5be2d46a67765243c, execution:79a45661806143278cd07110e5f073c1)
4. Make strategic calls timely and actionable: return within the 10-second cadence, harvest completed responses, ground scripts in current screenshot/tooltips/resources, and register/execute only verified plans. Refresh memory before each recommendation to reflect Stone 1 rather than stale Stone 0. (evidence: delayed_requests, strategic_llm, strategic_memory, script_changes, recommendation_freshness_metrics)
5. Classify OCR instructions and explicit failure text into structured actionable events, while deduplicating static HUD text; record outcome evidence for representative actions to distinguish effective from ineffective behavior. (evidence: gameplay_failure_metrics, gameplay_outcome_metrics, representative_ocr_messages)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Strategic feedback arrived too slowly to influence the run: responses took about 36–39 s against a 10 s cadence, and one of three requests was unanswered. Completed advice was not execution-correlated or shown to be harvested into action. [delayed_requests, strategic_llm, recommendation_freshness_metrics]
- The postmortem left OCR/outcome evidence unclassified: 677 OCR messages awaited assessment and no formal A03 outcome assessments were recorded. These are coverage gaps, not evidence that runtime OCR or reward attribution was absent. [gameplay_failure_metrics, gameplay_outcome_metrics]
- Execution accounting needs explicit pending-state handling: one late click remained pending/unconfirmed, while the rest of the 53 verified steps completed. [script_execution, execution:063907491ca7420094e9483663c6bff3]

### Game-specific problems

- CaveBots scored 59/600 (normalized 0.0983), both final evaluator score and highest observed score; no separate benchmark-best measurement was supplied. The episode remained active, but evidence shows little strategic progress and no build/defense/factory or mutant-base attack. [score_semantics, benchmark_score, gameplay_outcome_metrics, current_state_metrics]
- Repeated digging at an explicitly unreachable target continued despite “Unreachable block” / “Error: can't dig here”; later the tooltip identified outer blocks as indestructible. This wasted attempts and should have redirected target selection. [gga-1:cavebots:96, gga-1:cavebots:624]
- Actions were poorly conditioned on state: repeated E/R holds and fixed-coordinate clicks showed no recorded resource change; resource gains and movement were limited. Do not attribute the Stone increase to a specific click from pixel changes alone. [input_activity, script_execution, gga-1:cavebots:808, gga-1:cavebots:1188]

### Transferable gameplay knowledge

- Treat explicit contextual tooltips and failure text as immediate action constraints: stop digging unreachable/indestructible tiles; use a tile labeled diggable or a valid “RMB to move here” target, then verify state before repeating. [gga-1:cavebots:96, gga-1:cavebots:260, gga-1:cavebots:624, gga-1:cavebots:776]
- Use short feedback loops: measure resource/position changes after each action and abandon unchanged actions. Refresh strategic context from current state rather than reusing stale resource assumptions. [input_activity, gga-1:cavebots:840, gga-1:cavebots:1188, strategic_memory]

### Script consolidation decisions

- Reject or retire unselected, unregistered exploration proposals until their targets and expected outcomes are validated; the three rejected scripts and three proposed scripts had no demonstrated selection or score contribution. [script_changes, script_execution, strategic_llm]
- Consolidate around a small set of state-conditioned primitives—move to a currently valid target, dig only a confirmed diggable tile, and interact/build only when the relevant site/resource condition is met—instead of maintaining duplicate fixed-coordinate clicks or blind E/R holds. [script_execution, gga-1:cavebots:776, strategic_memory]

### Prioritized recommendations

- 1. Add an immediate failure/tooltip interrupt: on unreachable or indestructible target, cancel repeats and select a valid move/dig target. Highest likely score impact because it removes directly evidenced wasted actions. [gga-1:cavebots:96, gga-1:cavebots:624, gga-1:cavebots:776]
- 2. Replace fixed spam with verify-after-action control; require position/resource/site evidence before retrying or proceeding to builds. [input_activity, script_execution, gga-1:cavebots:808]
- 3. After establishing valid movement/resource collection, run a short, state-verified progression toward production/defense objectives; exact build order is unproven and should be tested rather than assumed. [game_context, gameplay_outcome_metrics, script_execution]
- 4. Fix strategic scheduling and response harvesting so advice arrives within cadence, uses fresh state, and maps to registered executable actions. [delayed_requests, strategic_llm, strategic_memory, recommendation_freshness_metrics]
- 5. Deduplicate static HUD OCR and classify actionable tooltips/failures and representative action outcomes to improve future diagnosis without treating missing classifications as missing runtime capability. [gameplay_failure_metrics, gameplay_outcome_metrics, representative_ocr_messages]

## Deterministic evidence and metrics

## cavebots — v3341-20261223_114120-gcastarter_r01_01_cavebots

Duration: 60.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 59.0; highest observed evaluator sample: 59.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 6 change(s) across Energy, Stone: 5 increased and 1 decreased; maximum values changed in 0 reading(s); 6 change(s) overlap verified script executions. Progress attribution: 0 passive, 5 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 677; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 677.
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

- Average findings length: 80.5 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | N/A | N/A | 0 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 108 | 2 | 151 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/51 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 2 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 53/54 (98.1%) | 51/54 (94.4%) | 1/54 (1.9%) | 42/54 (77.8%) | 33/54 (61.1%) | 19/54 (35.2%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 51 | 0 | 0 | 0 | 0 | 0 | 0/51 |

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
| cavebots | Strategic screenshot preparation (P01) | 0.2572 | 0.2971 | 0.2971 | 3 |
| cavebots | Strategic prompt construction (P02) | 0.0022 | 0.0023 | 0.0023 | 3 |
| cavebots | Scheduled to inference submission (P03) | 0.2598 | 0.2995 | 0.2995 | 3 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0027 | 0.0081 | 108 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 2 |
| cavebots | Gameplay callback duration (P06) | 0.1894 | 0.9078 | 0.9456 | 108 |
| cavebots | Event loop scheduling delay (P07) | 25.6729 | 28.5435 | 28.5435 | 3 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 108 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0019 | 0.0067 | 108 |
| cavebots | Strategic request interval (P09) | 37.3405 | 38.7469 | 38.7469 | 2 |
| cavebots | Strategic inference duration (P10) | 37.1092 | 38.5439 | 38.5439 | 2 |
| cavebots | Total strategic request duration (P11) | 37.3888 | 38.8037 | 38.8037 | 2 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 140.1950 | 198.3457 | 233.0537 | 194 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 102.8833 | 199.4525 | 233.0537 | 108 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 153.9713 | 179.7461 | 213.3704 | 86 |
| cavebots | Delayed strategic requests | N/A | N/A | 2 | 2 |
| cavebots | Delayed `0263a377af3f469282f0eb83957e4088`: 38.747s vs 10.000s | N/A | N/A | P01=0.2003, P02=0.0023, P03=0.2030, P04=0.0002, P06=0.5781, P07=28.5435, P08=1.0000, P08_processing_duration=0.0008, P09=38.7469, P12=164.2355, P12_agent_process=115.5742, P12_ppocr_worker_process=164.2355 | 1 |
| cavebots | Delayed `ddb819f5966a489f9e65c24d4069e40c`: 35.934s vs 10.000s | N/A | N/A | P01=0.2572, P02=0.0022, P03=0.2598, P04=0.0003, P05=0.0001, P06=0.4884, P07=25.6729, P08=1.0000, P08_processing_duration=0.0008, P09=35.9341, P10=38.5439, P11=38.8037, P12=170.5347, P12_agent_process=103.7808, P12_ppocr_worker_process=170.5347 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 677 | 0 | 677 | 0 |
