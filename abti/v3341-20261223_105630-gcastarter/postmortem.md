# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score: 59/600 seconds (normalized 0.0983), the same as the highest observed run score; benchmark best was not supplied. The run remained active through the final observation, but achieved no recorded game score and did not approach the 600-second win condition. Early repeated digging at a fixed location produced “Unreachable block” / “Error: can't dig here”; later repeated clicks on unchanged targets and repeated movement orders wasted time. A successful stone gain (+1) and successful movement into/near the forest are evidenced, but the agent did not turn this into a demonstrated build/defense progression. Formal execution outcome assessments were zero, so individual actions should not be assigned effective/ineffective labels as formal classifications.
Evidence: score_semantics, score_progression, gga-1:cavebots:96, gga-1:cavebots:136, gga-1:cavebots:836, gga-1:cavebots:1140, gga-1:cavebots:1184, gameplay_outcome_metrics, objective_indicator_metrics

#### Recovery

No start or restart opportunities were recorded (0 starts, 0 restarts), so effectiveness cannot be judged; this appears to be one active battle rather than a documented defeat/retry cycle. No failure-message events were counted in current-state metrics, but OCR repeatedly recognized the actionable dig errors and unreachable warning. There was no evidenced recovery response to those messages until much later movement; even then, several repeated clicks/orders did not change stone or energy. One action was still pending at the final observation.
Evidence: start_restart_metrics, current_state_metrics, gga-1:cavebots:96, gga-1:cavebots:136, gga-1:cavebots:836, gga-1:cavebots:1184, input_activity

#### Execution

Physical input delivery was mostly reliable: 54/55 measured executions confirmed, and 54 step statuses completed; one final action remained pending. However, script quality was weak: two proposals (mine_stone, move_to_stone) failed validation, and many repeated action bursts used fixed coordinates/signatures without result checks. Early left-click digging was ineffective against unreachable blocks; repeated E/R key holds yielded little measurable change, while later right-click movement orders advanced the Core and a later left-click sequence coincided with stone increasing 0→1. These are correlated outcomes, not proof that each action caused the changes. No formal A03 outcome classifications were recorded; that does not establish that runtime reward attribution or CPU learning was absent.
Evidence: script_execution, input_activity, script_changes, gga-1:cavebots:96, gga-1:cavebots:836, gga-1:cavebots:1140, gameplay_outcome_metrics, objective_indicator_metrics

#### Strategic LLM

Three requests produced two valid responses and one unanswered request; responses were slow (mean 23.65 s, p95 28.11 s) against a 10 s expected interval, limiting timely usefulness. First guidance correctly identified unreachable digging and the forest move hint, but the follow-up proposed moving with D and mining with space/click despite supplied controls specifying right-click movement and left-click digging; it also did not give a validated executable plan. No strategic scripts were executed and no recommendations were correlated to gameplay executions, so contribution to score is unproven. Two findings were recorded; zero A03 assessments is not evidence that runtime reward attribution or learning was absent.
Evidence: strategic_llm, delayed_requests, strategic_memory, recommendation_freshness_metrics, script_changes

#### OCR

OCR surfaced useful instructions and state: “Unreachable block,” “Error: can't dig here,” “Forest area >> RMB to move here,” “Diggable block,” “Cave area,” and “Order: move here.” Resource text shows Energy regenerating and Stone rising to 1. However, 738 recognized OCR regions were awaiting strategic assessment, with zero strategically classified; this is a postmortem classification gap, not evidence that the runtime controller ignored all OCR. OCR also includes noisy readings (for example malformed Iron text and stray characters), so UI hints/resource values should be parsed with confidence and temporal consistency checks.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:252, gga-1:cavebots:748, gga-1:cavebots:780, gga-1:cavebots:836, gga-1:cavebots:1140

#### Memory

The retained strategic memory correctly preserved the early unreachable-block diagnosis and forest right-click hint. The later response did not update that plan consistently: it asserted a D-key/space approach, while controls and visible hints support right-click movement and left-click digging. The retained context also continued to report Stone 0 despite later evidence of Stone 1, indicating stale state tracking. Useful instructions existed, but were not converted into validated scripts; two proposed scripts were rejected and no strategic scripts ran.
Evidence: strategic_memory, game_context, script_changes, gga-1:cavebots:836

#### Prioritized recommendations

1. Build an event-driven loop from the actual controls and tooltips: right-click a reachable destination, verify movement, left-click only a currently marked diggable adjacent block, then confirm the resource delta before continuing. On “Unreachable block” or “can't dig here,” immediately retarget rather than repeating the same coordinate. (evidence: game_context, gga-1:cavebots:96, gga-1:cavebots:748, input_activity, objective_indicator_metrics)
2. Add state/result checks and stop repeated fixed-coordinate bursts when the tooltip, resource count, or visible position is unchanged. This directly addresses the many repeat candidates and long stretches of unchanged Stone 0. (evidence: input_activity, gga-1:cavebots:252, gga-1:cavebots:528, script_execution)
3. Repair strategic script validation and ensure recommendations use supported controls; reject unsupported D/space instructions, require current visual grounding, and harvest responses within the expected cadence or fall back to CPU policy. (evidence: strategic_memory, strategic_llm, delayed_requests, script_changes)
4. Prioritize the actual score objective after obtaining resources: establish a build/defense sequence (generators, turrets, bot factories) and monitor survival/attack state; current evidence shows no such build progression. Validate its score impact over longer runs before claiming improvement. (evidence: game_context, score_semantics, objective_indicator_metrics, gameplay_outcome_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Score telemetry is unusable for learning: deterministic metrics report 0 score-value observations while the evaluator trace rises to 59; score-change coverage is 0/55. Repair score extraction and join evaluator progression to per-action outcomes before optimizing policy. [score_semantics, measurement_coverage, score_and_resources]
- Strategic scheduling misses cadence: one request went unanswered and two measured intervals (19.5 s, 28.9 s) exceeded the 10 s target. Use immediate CPU fallback and harvest/cancel stale requests. [strategic_request_counts, delayed_requests]
- Postmortem classification is incomplete: 738 OCR regions await strategic assessment and there are zero formal A03 outcome assessments. Treat these as gaps in recorded assessment—not proof that runtime OCR use, reward attribution, or learning was absent. [failure_messages_and_repeated_actions, gameplay]
- Input delivery is mostly sound (54/55 confirmed); prioritize decision and feedback quality over broad input-path changes. Preserve pending-action detection for the final unconfirmed execution. [script_execution_counts, current_state_metrics]

### Game-specific problems

- CaveBots ends active at evaluator score 59/600 seconds (normalized 0.0983), equal to the observed peak; no separate benchmark best is supplied. The run shows no demonstrated progression toward the win condition. [score_semantics, score_progression, gameplay]
- Repeated digging at unreachable targets and later repeated movement/click orders were not followed by consistent result checks; resource tracking also remained stale after Stone reached 1. [gga-1:cavebots:96, gga-1:cavebots:836, gga-1:cavebots:1140, strategic_memory]
- Strategic advice drifted from observed controls: later guidance suggested D/space rather than tooltip-supported right-click movement and left-click digging. [game_context, strategic_memory, strategic_llm]

### Transferable gameplay knowledge

- Use visible, current contextual hints as the action contract: right-click for movement, left-click only for a marked diggable block; treat “unreachable” / “can't dig here” as a retarget signal. Confirm position or resource change before repeating. [gga-1:cavebots:96, gga-1:cavebots:252, gga-1:cavebots:748, input_activity]
- Maintain temporally updated resource state with confidence checks: OCR is noisy, but the observed Stone 0→1 change is material and should update the plan. [gga-1:cavebots:252, gga-1:cavebots:836, strategic_memory]

### Script consolidation decisions

- Keep a single event-driven CaveBots policy rather than accumulating coordinate-specific scripts: select reachable move targets, dig only currently validated targets, and gate repetition on observed state change. [input_activity, script_changes, gga-1:cavebots:748]
- Reject/repair the two invalid proposals and enforce supported-control plus current-visual-grounding validation before registering strategic scripts. Retain the one registered proposal only if it passes those checks and demonstrates score benefit. [script_changes, strategic_memory]

### Prioritized recommendations

- P1 — Fix score/outcome instrumentation and connect evaluator score progression to executions; without this, score optimization and action learning lack reliable supervision. [measurement_coverage, score_semantics, script_execution_counts]
- P2 — Replace fixed-coordinate bursts with a feedback loop: act on reachable/diggable hints, verify movement/resource delta, and retarget immediately on failure or no change. [gga-1:cavebots:96, gga-1:cavebots:748, input_activity]
- P3 — Make strategic requests nonblocking with CPU fallback at the 10 s cadence; validate advice against game controls and current OCR before execution. [strategic_request_counts, delayed_requests, strategic_memory]
- P4 — Once gathering is reliable, test a resource-to-build/defense progression against evaluator score over longer runs; current evidence does not establish that such progression occurred or improves score. [game_context, score_semantics, objective_indicator_metrics]

## Deterministic evidence and metrics

## cavebots — v3341-20261223_105630-gcastarter_r01_01_cavebots

Duration: 60.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 59.0; highest observed evaluator sample: 59.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 7 change(s) across Energy, stone: 6 increased and 1 decreased; maximum values changed in 0 reading(s); 7 change(s) overlap verified script executions. Progress attribution: 0 passive, 4 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 738; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 738.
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
| cavebots | 110 | 0 | 155 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/52 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 54/55 (98.2%) | 52/55 (94.5%) | 0/55 (0.0%) | 43/55 (78.2%) | 34/55 (61.8%) | 21/55 (38.2%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 52 | 0 | 0 | 0 | 0 | 0 | 0/52 |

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
| cavebots | Strategic screenshot preparation (P01) | 0.2317 | 0.2745 | 0.2745 | 3 |
| cavebots | Strategic prompt construction (P02) | 0.0022 | 0.0031 | 0.0031 | 3 |
| cavebots | Scheduled to inference submission (P03) | 0.2379 | 0.2776 | 0.2776 | 3 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0028 | 0.0086 | 110 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 2 |
| cavebots | Gameplay callback duration (P06) | 0.1851 | 0.8984 | 0.9588 | 110 |
| cavebots | Event loop scheduling delay (P07) | 9.2564 | 18.6980 | 18.6980 | 3 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 110 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0027 | 0.0056 | 110 |
| cavebots | Strategic request interval (P09) | 24.1982 | 28.9013 | 28.9013 | 2 |
| cavebots | Strategic inference duration (P10) | 23.9778 | 28.6983 | 28.6983 | 2 |
| cavebots | Total strategic request duration (P11) | 24.2355 | 28.9362 | 28.9362 | 2 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 139.2954 | 190.6384 | 210.0592 | 198 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.0954 | 197.8689 | 201.3539 | 110 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 152.9855 | 181.8041 | 210.0592 | 88 |
| cavebots | Delayed strategic requests | N/A | N/A | 2 | 2 |
| cavebots | Delayed `f4bded1e7a0e4861b1db8906940a689a`: 28.901s vs 10.000s | N/A | N/A | P01=0.1997, P02=0.0031, P03=0.2030, P04=0.0047, P06=0.5604, P07=18.6980, P08=2.0000, P08_processing_duration=0.0009, P09=28.9013, P12=160.1423, P12_agent_process=165.9482, P12_ppocr_worker_process=160.1423 | 1 |
| cavebots | Delayed `0e58b262e1c24c379f0fe47996cb701c`: 19.495s vs 10.000s | N/A | N/A | P01=0.2317, P02=0.0021, P03=0.2379, P04=0.0003, P05=0.0000, P06=0.1149, P07=9.2564, P08=2.0000, P08_processing_duration=0.0008, P09=19.4950, P10=28.6983, P11=28.9362, P12=150.6683, P12_agent_process=101.4439, P12_ppocr_worker_process=150.6683 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 738 | 0 | 738 | 0 |
