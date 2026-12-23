# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Final evaluator score: 59 s (normalized 0.0983); observed peak was also 59, and no separate benchmark-best score was supplied. The run remained active through the 60 s trace, but made little strategic progress: Stone stayed at 0, Iron at 0, and no generator, turret, or factory construction is evidenced. Early repeated clicks produced “Unreachable block” / “Error: can't dig here”; later the unit was moved away from the tunnel and returned. Resource gathering and defense therefore remain unconfirmed. Deterministic outcomes contain no formal per-action assessments, so label specific actions effective/ineffective only where the correlated evidence supports it: confirmed Energy gains of +1 follow two E presses, while repeated clicks at one location and repeated move orders did not change Stone. Pixel changes alone do not establish benefit.
Evidence: score_semantics, score_progression, gga-1:cavebots:96, gga-1:cavebots:824, gga-1:cavebots:1092, gga-1:cavebots:1176, 11ef412b85564ac1ae12e7dc2a343a0b, 72dc948a59034d1d860ecb157937d0f0, gameplay_outcome_metrics, current_state_metrics

#### Recovery

No start/restart opportunities or confirmed starts/restarts were recorded (all counts 0); effectiveness is unknown, not evidence that recovery was attempted and failed. The trace begins in an active game, and no defeat/restart cycle is shown.
Evidence: start_restart_metrics, current_state_metrics

#### Execution

Script validation and execution failure counts are zero; 51 steps completed and one was unverified. However, repeated clicks (including a 14-click cluster) and repeated identical movement orders consumed substantial time without verified resource gains. Several long strategic waits were cut short/pending, so completion of the intended waits is not established. Confirmed E presses were followed by Energy increases (+1 each on the evidenced presses); other E presses showed no immediate change, so any additional effect is uncertain.
Evidence: script_execution, input_activity, 11ef412b85564ac1ae12e7dc2a343a0b, 72dc948a59034d1d860ecb157937d0f0, move_to_stone_rock, move_to_stone2, move_to_stone_area

#### Strategic LLM

Five responses completed from six requests; one request was unanswered. Advice correctly noticed failed digging and recommended moving toward resources, but did not converge: it repeatedly targeted rocks/areas with uncertain or stale spatial context, then repeated moves without verified Stone gain. Recommendations arrived late (median source-to-execution 9.0 s) relative to 10 s observation cadence, limiting freshness. Their score contribution is unknown: there are no formal action outcome assessments or runtime score reward calculations. Zero outcome assessments does not establish that runtime reward attribution or CPU learning was absent.
Evidence: strategic_llm, recommendation_freshness_metrics, strategic_memory, gameplay_outcome_metrics

#### OCR

OCR captured important contextual hints and errors: “Unreachable block,” “Error: can't dig here,” “Forest area >> RMB to move here,” and later “Diggable block >> LMB to dig here.” These provide actionable feedback: stop repeating unreachable digs, use RMB for movement, and only LMB-dig a block identified as diggable. Although 899 OCR regions were recognized, zero were strategically classified in postmortem; that does not show the runtime controller ignored OCR messages or capability.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:248, gga-1:cavebots:824, gga-1:cavebots:1092, gga-1:cavebots:1144

#### Memory

Strategic memory retained useful facts—starting resources/energy, repeated dig failures, the forest move hint, and Stone remaining 0—and submitted execution history. It did not turn those observations into a successful updated plan: the later finding still inferred resource-bearing rocks and continued repeated movement despite Stone staying 0. Whether memory was otherwise retained beyond the supplied record is unknown.
Evidence: strategic_memory, current_state_metrics, gga-1:cavebots:96, gga-1:cavebots:248, gga-1:cavebots:1092

#### Prioritized recommendations

1. Replace blind repeated digging with a feedback-gated loop: hover for the contextual hint, use RMB only on reachable open ground to move, then re-observe; LMB-dig only a block explicitly identified as diggable. On “Unreachable block” or “can't dig here,” change target immediately rather than retrying the same coordinate. (evidence: gga-1:cavebots:96, gga-1:cavebots:824, gga-1:cavebots:1092, gga-1:cavebots:1144)
2. Use short, observation-checked movement and resource loops; after each order verify unit position and Stone/Iron change. Stop repeating identical right-clicks when resources remain unchanged, and require verified resource collection before proceeding to building. (evidence: gga-1:cavebots:248, gga-1:cavebots:1092, gga-1:cavebots:1176, input_activity, recommendation_freshness_metrics)
3. Make strategic recommendations more current and executable: use the newest screenshot/state, avoid stale coordinates, and select a single next action instead of issuing repeated variants. Reduce response/action latency so execution follows the source observation before the scene changes. (evidence: recommendation_freshness_metrics, strategic_requests, strategic_llm)
4. Add explicit score/outcome measurement for actions and compare run-to-run survival time. Current score is 59 s, while outcome assessment and runtime score-reward calculations are absent, so improvement attribution cannot be established from this run. (evidence: score_semantics, gameplay_outcome_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome attribution is too sparse to validate strategy: 0 formal A03 classifications and no runtime score-reward calculations are supplied. This is an assessment/observability gap, not proof that runtime reward attribution or CPU learning was absent. [gameplay_outcome_metrics]
- OCR postmortem classification is missing despite 899 recognized regions; this blocks measuring whether actionable hints were acted on, but does not establish that the runtime controller ignored OCR. [gameplay_failure_metrics]
- Strategic turnaround risks stale actions: median source-to-execution delay is 9.0 s against a 10 s observation cadence, and one of six requests was unanswered. [recommendation_freshness_metrics]
- Script reporting needs clearer completion semantics: 51 steps completed, one unverified, while multiple long waits were pending/shortened; distinguish script completion from intended wait completion. [script_execution]

### Game-specific problems

- CaveBots finished at evaluator raw score 59 / normalized 0.0983; the observed peak was also 59. No separate benchmark-best score was supplied. [score_semantics]
- Progress was dominated by score/time accumulation rather than demonstrated resource play: Stone and Iron remained 0, and construction is not evidenced. [current_state_metrics]
- Repeated digs hit explicit unreachable/can't-dig feedback; later movement orders were repeated without verified Stone gain. [gga-1:cavebots:96] [gga-1:cavebots:824] [gga-1:cavebots:1176]
- The controller used movement clicks with uncertain or stale spatial context instead of confirming position/resource changes before retrying. [recommendation_freshness_metrics]

### Transferable gameplay knowledge

- Treat explicit in-game contextual instructions as control contracts: RMB moves, and LMB digs only a block labeled diggable. [gga-1:cavebots:248] [gga-1:cavebots:1092]
- Use resource deltas and state changes—not successful input delivery or pixel changes—as evidence that a gameplay action worked. [current_state_metrics] [script_execution]
- The confirmed E presses were followed by Energy +1 in the cited instances; other E presses had no immediate evidenced effect, so reuse only with state verification. [11ef412b85564ac1ae12e7dc2a343a0b] [72dc948a59034d1d860ecb157937d0f0]

### Script consolidation decisions

- Replace the many near-duplicate stone movement scripts/coordinates with one parameterized, observation-checked move-to-target routine; only retain target-specific variants if repeated tests show distinct verified resource outcomes. [script_changes] [recommendation_freshness_metrics]
- Retire blind repeated dig and movement sequences. Keep short input primitives, but add contextual-hint checks, resource-delta checks, and abort-on-error behavior. [script_execution] [gga-1:cavebots:96] [gga-1:cavebots:1092]
- Do not treat registered scripts or completed inputs as validated gameplay macros: zero script execution failures coexists with unverified resource progress. [script_execution] [current_state_metrics]

### Prioritized recommendations

- 1. Highest score leverage: use a feedback-gated gather loop—inspect hint, move by RMB to reachable open ground, re-observe, and LMB only explicitly diggable blocks; change target immediately after unreachable/can't-dig feedback. [gga-1:cavebots:96] [gga-1:cavebots:824] [gga-1:cavebots:1092]
- 2. After every movement or dig, verify unit position and Stone/Iron delta; stop identical retries when state is unchanged, and only advance to building after verified collection. [current_state_metrics] [gga-1:cavebots:1176]
- 3. Reduce strategic action latency and use the newest screenshot/state; issue one executable next action rather than repeated stale-coordinate variants. [recommendation_freshness_metrics] [strategic_llm]
- 4. Instrument per-action score/resource outcomes and preserve final evaluator score separately from observed peak and any benchmark best; no benchmark best is available here. [score_semantics] [gameplay_outcome_metrics]

## Deterministic evidence and metrics

## cavebots — v3342-20261223_120737-gcastarter_r01_01_cavebots

Duration: 60.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 59.0; highest observed evaluator sample: 59.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 5 change(s) across Energy: 5 increased and 0 decreased; maximum values changed in 0 reading(s); 5 change(s) overlap verified script executions. Progress attribution: 0 passive, 2 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 899; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 899.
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

- Average findings length: 66.8 words across 5 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | N/A | N/A | 0 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 115 | 0 | 165 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/46 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 46/49 (93.9%) | 46/49 (93.9%) | 0/49 (0.0%) | 37/49 (75.5%) | 28/49 (57.1%) | 29/49 (59.2%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 46 | 0 | 0 | 0 | 0 | 0 | 0/46 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 13 | 5.30s / 7.11s | 3.26s / 6.86s | 9.04s / 13.97s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 1 | 10 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2261 | 0.2598 | 0.2598 | 6 |
| cavebots | Strategic prompt construction (P02) | 0.0025 | 0.0045 | 0.0045 | 6 |
| cavebots | Scheduled to inference submission (P03) | 0.2323 | 0.5966 | 0.5966 | 6 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0018 | 0.0022 | 115 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0001 | 0.0001 | 0.0001 | 5 |
| cavebots | Gameplay callback duration (P06) | 0.1606 | 0.6122 | 0.7354 | 115 |
| cavebots | Event loop scheduling delay (P07) | 0.0579 | 0.4831 | 0.4831 | 6 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 115 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0013 | 0.0033 | 115 |
| cavebots | Strategic request interval (P09) | 10.4856 | 10.7132 | 10.7132 | 5 |
| cavebots | Strategic inference duration (P10) | 4.1640 | 6.3761 | 6.3761 | 5 |
| cavebots | Total strategic request duration (P11) | 4.3989 | 6.6410 | 6.6410 | 5 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 145.8264 | 189.2500 | 201.0474 | 208 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.1426 | 197.1972 | 201.0474 | 115 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 159.9428 | 178.8871 | 192.9796 | 93 |
| cavebots | Delayed strategic requests | N/A | N/A | 5 | 5 |
| cavebots | Delayed `c307ec9550304535873bd331e9c2170b`: 10.713s vs 10.000s | N/A | N/A | P01=0.2272, P02=0.0021, P03=0.2296, P04=0.0013, P05=0.0000, P06=0.5234, P07=0.4831, P08=1.0000, P08_processing_duration=0.0004, P09=10.7132, P10=4.3245, P11=4.5541, P12=153.3071, P12_agent_process=122.6752, P12_ppocr_worker_process=153.3071 | 1 |
| cavebots | Delayed `2ab1c4d6e8834db0b2f6e425a97bd8b3`: 10.598s vs 10.000s | N/A | N/A | P01=0.1932, P02=0.0024, P03=0.5966, P04=0.0012, P05=0.0001, P06=0.5917, P07=0.0008, P08=3.0000, P08_processing_duration=0.0007, P09=10.5982, P10=3.5475, P11=4.1441, P12=166.9150, P12_agent_process=114.1168, P12_ppocr_worker_process=166.9150 | 1 |
| cavebots | Delayed `1b2262476ec3445ebdf43a993035da0c`: 10.486s vs 10.000s | N/A | N/A | P01=0.2321, P02=0.0025, P03=0.2349, P04=0.0002, P05=0.0001, P06=0.4834, P07=0.2500, P08=1.0000, P08_processing_duration=0.0006, P09=10.4856, P10=4.1640, P11=4.3989, P12=178.8871, P12_agent_process=103.9413, P12_ppocr_worker_process=178.8871 | 1 |
| cavebots | Delayed `b8f4679396ce4b789b9edbdf91450ddb`: 10.314s vs 10.000s | N/A | N/A | P01=0.1969, P02=0.0020, P03=0.1993, P04=0.0022, P05=0.0001, P06=0.2533, P07=0.1139, P08=2.0000, P08_processing_duration=0.0005, P09=10.3139, P10=3.6769, P11=3.8762, P12=157.0795, P12_agent_process=123.4648, P12_ppocr_worker_process=157.0795 | 1 |
| cavebots | Delayed `1b1522013c934a01be2213030809db51`: 10.231s vs 10.000s | N/A | N/A | P01=0.2250, P02=0.0036, P03=0.2292, P04=0.0004, P06=0.1606, P07=0.0010, P08=0.0000, P08_processing_duration=0.0002, P09=10.2309, P12=169.1805, P12_agent_process=118.7309, P12_ppocr_worker_process=169.1805 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 899 | 0 | 899 | 0 |
