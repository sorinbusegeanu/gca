# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score: 59 s (normalized 0.0983); the observed peak is also 59, while no separate benchmark best is supplied. The run failed to develop the Core: Energy remained about 20–23, Iron stayed 0, and Stone reached only 1 in the sampled late state. The agent spent substantial time repeating actions without establishing a productive dig/build/defense loop. Formal outcome assessments are absent, so individual actions cannot be confidently labeled effective or ineffective; indicators show four positive and one negative Energy change, but action attribution is uncertain.
Evidence: score_semantics, score_progression, objective_indicator_metrics, gameplay_outcome_metrics, gga-1:cavebots:4, gga-1:cavebots:824, gga-1:cavebots:1196

#### Recovery

No start or restart opportunities were recorded (zero counts), so effectiveness cannot be assessed. The evaluator clock advanced for the full 60-second run; observed score rose to 59, but the evidence does not establish whether a restart was needed or available.
Evidence: start_restart_metrics, score_progression, score_semantics

#### Execution

Physical delivery was generally reliable: 41 verified completed steps and no execution failures, but three movement scripts were rejected during validation. Action patterns were largely repetitive: 11 left-clicks early, repeated ArrowRight+w and right-clicks, then repeated left-clicks later. Energy gains sometimes coincided with actions, but these correlations do not prove causality. Notably, the agent repeatedly clicked a block while the UI reported “Unreachable block” / “Error: can't dig here”; a later tooltip identified a “Diggable block,” but the visible sequence still did not establish resource production beyond one Stone. No building action is evidenced.
Evidence: script_execution, input_activity, objective_indicator_metrics, gga-1:cavebots:196, gga-1:cavebots:764, gga-1:cavebots:824, gameplay_outcome_metrics

#### Strategic LLM

Three requests yielded two responses and one unanswered; responses were slow (mean ~34.9 s, p95 ~39.7 s). The first findings correctly noted failed digging and the forest tooltip, and proposed moving toward forest/mining. But the later response arrived ~41.5 s after its source and produced no recommended script IDs; the eventual “move_player_up” execution was 48.5 s after source and remained unconfirmed/pending. Thus the strategic contribution appears late and weakly actionable; whether the pending movement had any effect is uncertain.
Evidence: strategic_llm, strategic_memory, recommendation_freshness_metrics, strategic_requests, current_state_metrics

#### OCR

OCR captured useful instructions and state, including “Hover over things to get contextual hints,” “>> RMB to move here,” “>> LMB to dig here,” “Diggable block,” and the failed-dig messages. However, 659 recognized OCR regions had zero strategic classifications; that means no postmortem classifications were recorded, not that the runtime controller ignored OCR. Repeated OCR of static resource labels and low-confidence symbol noise also cluttered evidence.
Evidence: gameplay_failure_metrics, gga-1:cavebots:100, gga-1:cavebots:240, gga-1:cavebots:764, gga-1:cavebots:1196

#### Memory

The first valid strategic memory retained useful context: initial resources, unreachable/indestructible dig failures, and the forest right-click hint. A later memory updated resource estimates and recognized that the agent needed to explore and mine, but did not report a successful strategic script execution. Memory utility was therefore informative but did not demonstrably translate into a score-improving plan within this run.
Evidence: strategic_memory, gga-1:cavebots:4, gga-1:cavebots:196, gga-1:cavebots:564

#### Prioritized recommendations

1. Make a short-horizon, observation-verified progression policy: use the tooltip to right-click a reachable forest tile, then locate and left-click a genuinely diggable adjacent block; inspect resource counters after each action and change target immediately on “Unreachable block” or “can't dig here.” (evidence: gga-1:cavebots:240, gga-1:cavebots:764, gga-1:cavebots:824, input_activity)
2. After obtaining resources, prioritize the objective’s survival economy—build generators, turrets, and bot factories using the contextual Q/W/E/R controls—and verify each build/resource change before proceeding. No build actions or meaningful Iron stock are shown, so exact order/cost is uncertain. (evidence: game_context, gga-1:cavebots:824, objective_indicator_metrics)
3. Reduce strategic latency and stale-plan execution: respond before the game state has shifted, issue executable script IDs, and avoid repeating a pending movement command without confirmation. Tune the loop to the 10-second expected request interval rather than ~30–40 seconds. (evidence: delayed_requests, recommendation_freshness_metrics, strategic_requests, current_state_metrics)
4. Correct script validation and bind repeated clicks to fresh target coordinates/state; three movement scripts were rejected, and repeated clicks at fixed coordinates persisted despite failure messages. Add explicit post-action checks for resource deltas, newly opened path, or successful construction. (evidence: script_execution, script_changes, gameplay_failure_metrics, gameplay_outcome_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Score telemetry is incomplete for this run: 90 score/resource records contain zero score values, despite an evaluator progression being available. Preserve the evaluator series as authoritative; do not use the missing telemetry to infer no runtime reward attribution.
- Evidence capture is sparse relative to the trace: only 7/43 eligible executions have before/after screenshots, and 94 of 102 screenshot candidates were omitted. Improve targeted capture around failures and state-changing actions.
- Strategic response timing is misaligned with the expected cadence: 2 requests were delayed to 30.5s and 39.9s versus 10s expected; mean response latency was ~34.9s, with one unanswered request. This limits timely feedback, though the trace does not establish it alone caused the low score.
- OCR postmortem classification is unpopulated (659 recognized regions, zero strategically classified). This is an assessment-pipeline gap, not evidence that runtime ignored OCR. Add selective classification for actionable prompts, errors, and resource counters.

### Game-specific problems

- CaveBots ended at evaluator score 59 (normalized 0.0983); observed peak was also 59. No separate benchmark-best score was supplied. The apparent progression was not converted into a functioning survival economy: late counters showed Energy 23, and the assessment reports Iron 0 and Stone 1.
- Repeated fixed-coordinate clicks continued despite “Unreachable block” / “Error: can't dig here”; later OCR identified a diggable block, but resource extraction remained unverified beyond minimal Stone. No building action is evidenced.
- Three movement scripts were rejected at validation. Several later movements were pending or unconfirmed, so apparent command issuance should not be counted as successful traversal.
- The run spent much of its time in repeated click/movement patterns without verified progress toward mining, building, or defense. Physical delivery itself was mostly reliable (41 completed steps, no execution failures), so gameplay targeting and feedback—not basic input delivery—are the clearer bottlenecks.

### Transferable gameplay knowledge

- Use contextual hover text as an action contract: “RMB to move here” identifies movement targets; “LMB to dig here” / “Diggable block” distinguishes valid mining targets from unreachable or indestructible blocks.
- Treat failure text as a hard replanning signal: stop retrying the same target after “Unreachable block” or “can't dig here”; re-observe, choose a reachable tile, and verify resource-counter deltas before repeating.
- Track resource counters and action confirmation together. Energy changes coincided with actions but do not establish causality; counters plus fresh observations are needed to validate whether mining/building worked.
- Preserve the observed forest movement hint and initial resource context in memory, but ensure memory recommendations become short, executable, state-checked actions rather than delayed generic guidance.

### Script consolidation decisions

- Keep a small reusable primitive set for CaveBots: validated right-click movement to a freshly observed target, validated left-click mining of a freshly confirmed diggable block, and a post-action verification step. Avoid hard-coded coordinates and long repeated macros.
- Retire or repair rejected directional movement scripts before reuse; consolidate valid movement behavior behind one tested interface rather than maintaining several rejected variants.
- Do not promote the registered `move_to_forest` or `mine_blocks` proposals as proven strategies: their selected counts were zero and the trace does not establish successful execution. Treat them as candidates pending validation.

### Prioritized recommendations

- P1 — Implement a short observe–act–verify loop: select a reachable forest tile from current tooltip evidence, move there, find an adjacent diggable block, mine once, and confirm a resource increase. On any failure hint or absent counter change, immediately retarget. This directly addresses repeated futile actions.
- P2 — Once resource acquisition is verified, pursue the survival objective’s generators, turrets, and bot factories using contextual controls; verify each build and resource change. The run shows no evidenced construction, so exact build order/cost remains unknown.
- P3 — Fix validation for movement scripts and make scripts accept current target coordinates/state; add regression checks for rejected actions and failure-message-triggered replanning.
- P4 — Reduce strategic delay and stale-plan execution: return concrete executable actions within the expected 10s cadence, tie recommendations to fresh observations, and do not replay pending commands without confirmation.
- P5 — Improve evidence quality selectively: capture before/after screenshots and resource/action outcomes for failed digs, successful digs, and builds; classify actionable OCR without treating zero classifications as proof of runtime neglect.

## Deterministic evidence and metrics

## cavebots — v3341-20261223_113102-gcastarter_r01_01_cavebots

Duration: 60.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 59.0; highest observed evaluator sample: 59.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 5 change(s) across Energy: 4 increased and 1 decreased; maximum values changed in 0 reading(s); 5 change(s) overlap verified script executions. Progress attribution: 0 passive, 4 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 659; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 659.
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

- Average findings length: 68.5 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | N/A | N/A | 0 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 90 | 0 | 76 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/40 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 41/43 (95.3%) | 40/43 (93.0%) | 0/43 (0.0%) | 36/43 (83.7%) | 0/43 (0.0%) | 7/43 (16.3%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 40 | 0 | 0 | 0 | 0 | 0 | 0/40 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 1 | 41.54s / 41.54s | 6.96s / 6.96s | 48.51s / 48.51s | N/A |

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
| cavebots | Strategic screenshot preparation (P01) | 0.2201 | 0.2540 | 0.2540 | 3 |
| cavebots | Strategic prompt construction (P02) | 0.0020 | 0.0025 | 0.0025 | 3 |
| cavebots | Scheduled to inference submission (P03) | 0.2222 | 0.2572 | 0.2572 | 3 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0006 | 0.0033 | 0.0096 | 90 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 2 |
| cavebots | Gameplay callback duration (P06) | 0.2348 | 1.3021 | 4.3321 | 90 |
| cavebots | Event loop scheduling delay (P07) | 20.2563 | 29.7522 | 29.7522 | 3 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 90 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0008 | 0.0031 | 0.0091 | 90 |
| cavebots | Strategic request interval (P09) | 35.1930 | 39.9070 | 39.9070 | 2 |
| cavebots | Strategic inference duration (P10) | 35.0049 | 39.7530 | 39.7530 | 2 |
| cavebots | Total strategic request duration (P11) | 35.2446 | 39.9752 | 39.9752 | 2 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 141.4897 | 183.7690 | 199.3906 | 168 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.7011 | 194.6601 | 199.3906 | 90 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 153.4740 | 180.0256 | 187.2134 | 78 |
| cavebots | Delayed strategic requests | N/A | N/A | 2 | 2 |
| cavebots | Delayed `ec87496e4e774a7099382fe059c64875`: 39.907s vs 10.000s | N/A | N/A | P01=0.1517, P02=0.0020, P03=0.1540, P04=0.0003, P06=0.6922, P07=29.7522, P08=1.0000, P08_processing_duration=0.0006, P09=39.9070, P12=169.9340, P12_agent_process=155.7199, P12_ppocr_worker_process=169.9340 | 1 |
| cavebots | Delayed `8d4d540fe2c244659e6a536c098032a0`: 30.479s vs 10.000s | N/A | N/A | P01=0.2201, P02=0.0018, P03=0.2222, P04=0.0015, P05=0.0001, P06=0.3332, P07=20.2563, P08=2.0000, P08_processing_duration=0.0008, P09=30.4789, P10=39.7530, P11=39.9752, P12=162.6286, P12_agent_process=100.2922, P12_ppocr_worker_process=162.6286 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 659 | 0 | 659 | 0 |
