# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $210 by about 53 s, then remained flat through 91.8 s before ending at $90; normalized score was 0.03646. The run shows long low-yield periods and an apparent loss/reset around 73 s, but exact cause is uncertain because health tracking is absent and a score reset alone does not establish death. Outcome attribution is incomplete: 0/81 eligible actions were assessed. Repeated short movement/fire actions continued despite long flat-score stretches.
Evidence: health-step-151, health-step-206, health-step-216, health-step-276, stop-final, gga-1:asteroid_capitalist:1444

#### Recovery

Initial start and one restart both succeeded (6.23 s and 2.50 s; 2/2 confirmed). The restart followed a return to the menu around 72.6 s, and play resumed; however, the run's score reset to zero and late-session gains were modest. Recovery worked operationally, but its score value was limited.
Evidence: e6374496ee244fe48c3149d7bd02bebf, 7afde0c651414916aab165861c13f06c, health-step-206, health-step-216, health-step-286

#### Execution

Physical input execution was usually confirmed (94 completed steps, 1 unverified), but five proposed scripts were rejected at validation and three strategic long-duration actions were truncated/pending. Confirmed bursts of W+fire and targeted aim/fire coincided with score increases, including $100→$180 and $200→$210; repeated W+fire later produced many zero-score intervals. Association is not proof of causality; execution-outcome assessment was 0%.
Evidence: step_status_counts, script_changes, cpu-firekey-b09824ed2dec, aim_center_fire, health-step-141, health-step-156, health-step-206, gameplay_outcome_metrics

#### Strategic LLM

The broad advice to aim at enemies and hold fire matched the stated controls and visible enemy clusters. However, actionable spatial advice was often stale or uncertain, responses arrived roughly 6.2 s after source and execution about 10 s after source, and the model sometimes misread score/lives or contradicted the trace (for example, describing $0 while the trace had $210). One request failed with HTTP 502 and one was unanswered. No reliable per-recommendation score contribution can be assigned; targeted aim/fire coincided with some gains, but outcomes remain unassessed.
Evidence: recommendation_freshness_metrics, 4a858b09afba4a898579fadfae12573c, f374b547be62409ab846026a2b888cc2, 89bb29c9b5b64398a9671e11d9bc922f, strategic_llm, gameplay_outcome_metrics

#### OCR

OCR reliably recovered menu instructions and some score text (e.g. $100, $210), but many in-game glyphs/scores were noisy or misread. There were 2,798 recognized OCR regions and 2,798 awaiting strategic assessment; no detected failure messages. Thus failure-message absence is not evidence that no failures occurred, and life/score interpretation was sometimes uncertain.
Evidence: gga-1:asteroid_capitalist:108, gga-1:asteroid_capitalist:636, gga-1:asteroid_capitalist:1080, gga-1:asteroid_capitalist:1992, gameplay_failure_metrics, current_state_metrics

#### Memory

Retained memory captured core mechanics (WASD movement, mouse aim, left-click fire), score objective, enemy/asteroid locations and a useful general firing strategy. But stored position/score/lives claims became stale or inaccurate, and submitted execution history sometimes treated pending/unverified actions inconsistently. Memory was useful for orientation, not dependable as current state.
Evidence: 7b95545ba1ac402d815bbc2ffb27ab6a, 3f73c34bb7a84819978d39144acbdc00, f374b547be62409ab846026a2b888cc2, 7579f3494381472d80e97d56dd8976b6, 89bb29c9b5b64398a9671e11d9bc922f

#### Prioritized recommendations

1. Replace fixed repeated aim/flight macros with short, feedback-driven bursts: re-observe enemies and score after each burst, then change aim/movement when score stays flat. Prefer fresh enemy coordinates over static screen positions. (evidence: health-step-151, health-step-206, health-step-276, recommendation_freshness_metrics, gameplay_outcome_metrics)
2. Reduce strategic latency and prevent stale recommendations from executing: cancel or replan when the source observation is old, and use shorter bounded action durations rather than 3–10 s requests that were truncated/pending. (evidence: recommendation_freshness_metrics, script_changes, 9e2a13ff3000446cb28958e500d651fe, 7027b561ac0443ad818e66326667e837)
3. Improve score/lives state extraction and explicitly distinguish OCR uncertainty from confirmed state; track lives/health changes so deaths and the apparent reset can be diagnosed and survival strategy evaluated. (evidence: objective_indicator_metrics, current_state_metrics, gameplay_failure_metrics, gga-1:asteroid_capitalist:1992)
4. Repair script validation for the rejected aim/fire and directional-fire proposals, and track action outcomes with before/after score and health evidence so effective versus ineffective patterns can be measured rather than inferred. (evidence: script_changes, gameplay_outcome_metrics, trace_metrics.script_execution)

### blarglike

**Status:** complete

#### Gameplay

Score stalled at raw 1 (normalized 0): the run stayed on floor 1 with nutrients 1, so it neither accumulated meaningful score nor descended. Repeated directional movement and exploratory loops consumed battery; trace data does not establish which individual moves were blocked or whether collectibles were reached, so action-level effectiveness remains partly uncertain.
Evidence: score_progression, benchmark_score, objective_indicator_metrics, gameplay_outcome_metrics, executions, gga-1:blarglike:124, gga-1:blarglike:784, gga-1:blarglike:1992

#### Recovery

Initial start was confirmed in about 1.4 s. One restart was confirmed but took about 14.1 s; another restart opportunity began near run end without confirmation. Restart effectiveness is therefore mixed, and no second playable run is evidenced. The final state was restart, not a verified resumed game.
Evidence: start_restart_metrics, d14cfc384b0a4b51b78287c97e25f213, 8bd0d057a4ec4e458a94801e0d220919, gga-1:blarglike:1992

#### Execution

Execution plumbing was mostly reliable: 98 steps completed, with no validation or execution failures in the reported script metrics. Gameplay was inefficient: long repeated right/up/down sequences and compound two-direction inputs were common; some battery drops were large (e.g. 50→43 and 50→46), consistent with costly repeated moves, but exact per-key movement outcome cannot be attributed. Idle intervals also occupied early time. The last down input is unverified. No patterns can be labeled definitively effective/ineffective because 0/87 eligible actions were assessed.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, 793fa5af976c49eea1e9d45e3890dfa1, aec5a9b1054947f8a079ca4c3b372b9a, d4202937ff564c968771179cd50fcac3

#### Strategic LLM

Strategic recommendations correctly stated the score formula, battery constraint, and need to gather nutrients and descend, but contribution appears poor: repeated generic cardinal-direction scripts did not produce score growth or a floor change. Findings were often internally inconsistent about player/item locations and priorities. Recommendations arrived slowly (median source-to-response 8.6 s; source-to-execution median 14.0 s), often used stale source observations, and were sometimes missing screenshots. Causal impact is uncertain because action outcomes were not assessed.
Evidence: strategic_memory, strategic_requests, recommendation_freshness_metrics, strategic_performance_metrics, score_progression

#### OCR

OCR exposed useful Battery readings and occasional score/floor context, but recognition was noisy and many detections were irrelevant glyphs. It recognized 2,049 regions while none were classified as failure messages; the 0 detected failure count does not prove no failure text appeared, especially given the noisy OCR. ‘Ooof’ and end-screen fragments were seen, but no actionable failure message was reliably extracted.
Evidence: gameplay_failure_metrics, current_state_metrics, gga-1:blarglike:680, gga-1:blarglike:796, gga-1:blarglike:1992

#### Memory

Retained strategic memory contained useful game rules and some item/location descriptions, but subsequent findings repeatedly changed player position, battery state, and item interpretation; one early advice state conflicts with later trace state. Execution histories were available but include pending/accepted records that were not physically verified, limiting their usefulness for learning. Memory retention did not demonstrably improve score.
Evidence: strategic_memory, strategic_requests, executions, gga-1:blarglike:124, gga-1:blarglike:1992

#### Prioritized recommendations

1. Replace blind repeated directional exploration with a current-frame, grid-aware route: identify the player, nutrient, battery, and stairs; take short single-direction steps and re-observe after each, prioritizing a reachable nutrient path and then descending before battery depletion. (evidence: benchmark_score, objective_indicator_metrics, input_activity, strategic_memory, representative_screenshots)
2. Make strategic decisions responsive to fresh state: shorten request latency and invalidate plans after movement or material battery changes; avoid executing multiple cardinal alternatives from one old screenshot. (evidence: recommendation_freshness_metrics, strategic_requests, strategic_performance_metrics)
3. Improve OCR/state extraction for the HUD and terminal/restart text, and distinguish UI text from map glyphs; use it to track battery, nutrients, floor, score, and completion reliably. (evidence: gameplay_failure_metrics, current_state_metrics, gga-1:blarglike:1992)
4. Audit repeated action outcomes using before/after state and screenshots, and only retain memory updates after confirmed execution and measurable objective/resource change. (evidence: gameplay_outcome_metrics, strategic_memory, script_execution)
5. Reduce restart delay and verify the post-R screen/start state before resuming; avoid leaving a restart merely started at episode end. (evidence: start_restart_metrics, d14cfc384b0a4b51b78287c97e25f213, gga-1:blarglike:1992)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 seconds (0.165 normalized), far below the 600-second survival/win target. Gameplay failed to establish an economy or defenses: Iron and Stone stayed at 0, and the run ended without a confirmed battle start or win. Many actions repeatedly targeted invalid or unreachable tiles; the visual trace later shows the cursor at an “Unreachable block” and “Error: can’t dig here.”
Evidence: score_progression, gga-1:cavebots:4, gga-1:cavebots:1992, gga-1:cavebots:1884, gga-1:cavebots:1928

#### Recovery

No start or restart was recorded (start_count=0, restart_count=0); there is no evidence of recovery after defeat or of a battle launch. The score remains 99 seconds, but whether this represents an actual battle survival duration or a lifecycle/scoring mismatch is uncertain.
Evidence: start_restart_metrics, score_progression, gga-1:cavebots:1992

#### Execution

Inputs were mostly physically confirmed, and script execution failures were zero, but gameplay effectiveness was not assessed (0/84 executions). Repeated clicks at fixed screen points and repeated arrow/Q inputs consumed substantial time without verified objective progress. Energy rose from 20 to 29, but this is consistent with the displayed +1.0/s passive generation and cannot be attributed to those actions. Early repeated clicks coincided with “can’t dig here”; later digging encountered unreachable blocks. There is not enough evidence to label individual actions effective or ineffective beyond these correlated errors.
Evidence: script_execution, gameplay_outcome_metrics, input_activity, objective_indicator_metrics, gga-1:cavebots:96, gga-1:cavebots:1928

#### Strategic LLM

12 requests yielded 11 responses, with one unanswered; response latency averaged 7.43 s. Recommendations generally focused on digging, moving the Core, and mining, but were weakly grounded or stale: 11 script-validation failures, no registered recommended scripts, and several spatial recommendations were marked stale or uncertain. Actions derived from the same request were sometimes repeated despite no verified gain; the stone-deposit dig did not produce resource change. The strategic contribution to score is unproven and appears low.
Evidence: strategic_llm, script_execution, recommendation_freshness_metrics, strategic_memory, objective_indicator_metrics

#### OCR

OCR repeatedly captured useful contextual instructions: hover for contextual hints, right-click to move to forest, and errors “Unreachable block” / “Error: can’t dig here”; it also recognized a hostile monster. However, all 1,634 recognized messages remained awaiting strategic assessment, with zero strategically classified and zero detected failure messages. OCR text is noisy/repetitive, so the error strings are the clearest actionable signals.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:556, gga-1:cavebots:1308, gga-1:cavebots:1884, gga-1:cavebots:1928

#### Memory

Strategic memory retained useful warnings about invalid digging and the need to gather resources/build defenses, but it also repeated uncertain or incorrect spatial interpretations and stale coordinates. Later findings correctly noted the indestructible boundary and invalid digging, yet actions continued against unreachable/invalid targets; memory was therefore not reliably converted into changed behavior. No evidence that persistent transferable memory was retained beyond this episode.
Evidence: strategic_memory, strategic_requests, gga-1:cavebots:1800, gga-1:cavebots:1884, gga-1:cavebots:1992

#### Prioritized recommendations

1. Close the action-observation loop: after each dig or move, inspect the next frame and stop/replan immediately on “can’t dig here” or “Unreachable block”; do not repeat the same target without new evidence. (evidence: gameplay_failure_metrics, input_activity, gga-1:cavebots:96, gga-1:cavebots:1928)
2. Make start/restart lifecycle handling explicit: verify PLAY opens a battle, detect defeat/OK, restart with PLAY, and confirm the battle timer/state before spending the remaining budget. (evidence: start_restart_metrics, score_progression, gga-1:cavebots:1992)
3. Prioritize an actionable economy-to-defense sequence (valid resource mining, generator, then turret/bot factory), and verify resource/building changes before continuing; current Iron/Stone remained zero and no defense was evidenced. (evidence: gga-1:cavebots:4, gga-1:cavebots:1992, strategic_memory, objective_indicator_metrics)
4. Reduce strategic latency and stale spatial plans: base coordinates on the latest frame, reject/revalidate plans older than roughly one observation interval, and validate scripts before selection to avoid repeated validation failures. (evidence: strategic_llm, script_execution, recommendation_freshness_metrics)
5. Classify OCR instructions and error messages into state updates, rather than treating repeated OCR detections as unassessed text; distinguish passive Energy regeneration from action-caused progress. (evidence: gameplay_failure_metrics, objective_indicator_metrics, gga-1:cavebots:556)

### off_line

**Status:** complete

#### Gameplay

Final normalized score was 0.105 (raw 3); the run reached a high of 82, but spent substantial time in low-score states and repeatedly died/restarted. The core objective was understood: remain on the green line, avoid orange hazards, and collect blue healing squares. Ten restarts indicate survival was poor; precise action-to-outcome attribution is mostly unavailable, so individual causes remain uncertain.
Evidence: gga-1:off_line:4, gga-1:off_line:212, gga-1:off_line:896, gga-1:off_line:1908, gga-1:off_line:1992, health-step-396, stop-final

#### Recovery

Initial start was confirmed in about 0.82 s. Ten restart opportunities averaged 3.35 s; nine were confirmed and the final one was still started at 95.6 s. Recovery was therefore usually effective but sometimes slow (up to 7.19 s), and the late restart left little time to build score. The score peaked at 82 before the game returned to a start screen and ended at raw score 3.
Evidence: f581134ef499438fa9ba19cbdf247d2d, 0172a457362349ecb98ce46cdfd2d87f, dca918a0b75545ff86a83616297e36dc, gga-1:off_line:1908, gga-1:off_line:1992, stop-final

#### Execution

Input delivery was generally reliable: 162 steps completed, none failed or mismatched, and one was unverified. The trace includes repeated 200 ms directional inputs and long up/down holds; some long holds remained pending or were only partly completed. Score rises correlate with play periods, but outcome assessment is absent (0/109 eligible executions assessed), so no specific directional pattern can be labeled reliably effective or ineffective. A confirmed 1 s Up hold coincided with score +7; another Up hold was pending and coincided with a large score decrease, which does not establish action causality.
Evidence: 0049ac2dd4c340d6839ae84611ae71df, 2077f95878bc4ef68f25900bd7d075d5, 74a02d4f41d247dabac60eec6f6c031e, stop-final

#### Strategic LLM

Strategic service had 15 requests, 10 responses, no reported errors, and mean response latency about 2.24 s. Both recorded findings captured the basic mechanics, but recommendations were weakly actionable: first response generated generic one-direction 1 s movement scripts with no selected recommendation; the later response repeated generic movement scripts and added 2–3 s variants despite recommending short movements and re-observation. No recommendation was reliably tied to executed, verified score improvement; the one executed strategic script was unconfirmed.
Evidence: b3d57c78f21a4a4db4f34b069f7e756c, 3823ac4756d04a0fa009bccaa8f87284, 73d25aa2a9784fd98585e09cf7b66d0e

#### OCR

OCR repeatedly recovered the important instructions: stay on the green line to avoid health drain, avoid orange squares, collect blue squares to heal, and score is time on the line. It also read the start prompt and score/high-score values. No failure messages were detected; the many OCR records are mostly repeated game instructions and noisy incidental text, not failures. There were no objective-indicator changes recorded, so hazard or health effects cannot be independently quantified from those metrics.
Evidence: gga-1:off_line:4, gga-1:off_line:108, gga-1:off_line:1908

#### Memory

Useful retained memory is visible in the later strategic finding, which restates the mechanics and adds a concise current-state hypothesis. However, its spatial assessment and movement advice are uncertain and not validated by outcomes. No prior findings were available on the first response, and the trace does not establish that retained memory improved score.
Evidence: b3d57c78f21a4a4db4f34b069f7e756c, 3823ac4756d04a0fa009bccaa8f87284

#### Prioritized recommendations

1. Replace blind long directional holds with short, verified movements and re-observe after each; use OCR/vision to track player position relative to the line and hazards. This is the highest-value gameplay change, though the best steering direction is not established by this trace. (evidence: gga-1:off_line:1536, gga-1:off_line:1908, 74a02d4f41d247dabac60eec6f6c031e, 3823ac4756d04a0fa009bccaa8f87284)
2. Use score and lifecycle state to trigger immediate restart after death, then verify active play before issuing more steering. Reduce restart latency and avoid unnecessary key presses while the game is on its start screen. (evidence: 0172a457362349ecb98ce46cdfd2d87f, dca918a0b75545ff86a83616297e36dc, gga-1:off_line:1908, gga-1:off_line:1992)
3. Improve evidence attribution: capture score/health and before-after observations per confirmed action, and distinguish passive score movement from action-associated change. Current outcome assessment is zero despite substantial execution and screenshot coverage, preventing evidence-based action selection. (evidence: gga-1:off_line:1908, gga-1:off_line:1992)
4. Make strategic recommendations concrete and consistent with their own findings: prioritize short, hazard-aware actions rather than registering generic 1–3 s cardinal scripts; only retain a pattern after verified positive outcomes. (evidence: b3d57c78f21a4a4db4f34b069f7e756c, 3823ac4756d04a0fa009bccaa8f87284)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Action-outcome attribution is effectively absent across all four games (0% assessed in asteroid_capitalist, blarglike, cavebots, and off_line). This blocks evidence-based learning and makes score/action associations non-causal; fix outcome capture before treating macros as effective. [gameplay_outcome_metrics]
- OCR text is not being triaged into useful state/failure events: thousands of regions remain awaiting assessment, while failure counts stay zero even where CaveBots errors and Off Line instructions are legible. Add game-aware HUD/error classification and de-duplicate repeated text. [gameplay_failure_metrics; gga-1:cavebots:1928; gga-1:off_line:4]
- Strategic recommendations commonly outlive their source frame: response-to-execution medians are ~3–5 s and source-to-execution ~10–14 s in the spatial games; CaveBots marks 5 stale and 8 uncertain spatial recommendations. Enforce freshness checks and cancel/replan after state changes. [recommendation_freshness_metrics]
- Fixed ~10 s strategic request cadence plus multi-second response latency leaves little room for reactive play. Reduce blocking/serial decision dependence; preserve fast local feedback policies. [strategic_latency_and_scheduling; strategic_request_counts]
- Lifecycle recovery is not consistently closed-loop: Off Line restarted 10 times and ended during an unconfirmed restart; Blarglike likewise ended with a restart merely started. Require confirmation of active gameplay before continuing or ending. [start_restart_metrics; gga-1:off_line:1992; gga-1:blarglike:1992]

### Game-specific problems

- Asteroid Capitalist: normalized score 0.0365; score plateaued at 210 for ~20 s, then reset to zero around 73 s and finished at 90. Health/resource telemetry is absent, so the reset cause is unknown. Strategic macros were sometimes truncated/pending and five proposals rejected. Prioritize fresh aiming and rapid score feedback, not prolonged fixed firing. [health-step-151; health-step-206; health-step-216; stop-final; script_changes]
- Blarglike: raw score stayed 1 (normalized 0), floor remained 1, and nutrients stayed 1. Repeated cardinal exploration did not produce evidenced descent or score gain while battery was consumed; restart was slow and final restart unconfirmed. [benchmark_score; objective_indicator_metrics; start_restart_metrics]
- CaveBots: score 99 (0.165 normalized), with Iron and Stone at zero and no evidenced battle launch/win. Repeated invalid or unreachable dig attempts continued despite OCR error text; 11 strategic scripts failed validation. Energy increased, but the trace indicates passive +1/s generation, not proven action progress. [score_progression; objective_indicator_metrics; script_execution; gga-1:cavebots:1928]
- Off Line: normalized score 0.105 despite a high of 82; repeated deaths/restarts and terminal raw score 3. Instructions establish the objective—stay on green, avoid orange, collect blue—but the run does not show a reliable hazard-aware steering policy. [health-step-396; stop-final; gga-1:off_line:4; gga-1:off_line:1908]

### Transferable gameplay knowledge

- Use confirmed controls and game rules as durable knowledge, but keep positions, resource counts, and enemy/item locations explicitly time-stamped and refresh them before acting. Static coordinates were particularly risky in Asteroid Capitalist and CaveBots. [strategic_memory; recommendation_freshness_metrics]
- Prefer short action-observe-update loops over blind sequences. Flat score in Asteroid Capitalist, unchanged floor/resources in Blarglike, and repeated CaveBots error messages each warrant switching tactics rather than replaying the same macro. [score_progression; objective_indicator_metrics; gga-1:cavebots:1928]
- Track the actual objective state, not just action completion: score, floor/nutrients/battery, resources/buildings, or line survival. Physical execution was often confirmed, but that did not imply progress. [script_execution; benchmark_score; objective_indicator_metrics]
- Treat recovery as a distinct phase: start/restart input must be followed by visual or HUD confirmation of active play, then a fresh plan. Operational restart success alone does not show score benefit. [lifecycle_and_recovery; start_restart_metrics]
- Do not infer action causality from coincident pixel or score changes. Passive energy regeneration in CaveBots and score resets/deaths elsewhere require telemetry or paired before/after state to attribute outcomes. [objective_indicator_metrics; gameplay_outcome_metrics]

### Script consolidation decisions

- Consolidate Blarglike's eight directional/exploration variants into a small parameterized movement primitive with direction and bounded duration; preserve the distinction between short movement and exploration only if measured outcomes justify it. None of the current variants demonstrated reliable objective progress. [script_changes; score_progression]
- Consolidate CaveBots' many coordinate-specific dig/move variants into validated, state-conditioned primitives (move-to-target, dig-valid-adjacent-tile, mine-resource). Remove unvalidated coordinate variants and require a fresh target plus post-action check. [script_changes; recommendation_freshness_metrics]
- Replace Asteroid Capitalist's overlapping aim/fire and fly/fire macros with one bounded aim-and-fire primitive parameterized by target and duration; reject long holds absent verified benefit, and preserve only validated inputs. [script_changes; step_status_counts]
- For Off Line, retain a generic short directional primitive and a separate lifecycle start/restart action; do not register fixed 1–3 s cardinal variants as a policy until hazard-relative outcomes confirm their value. [script_changes; strategic_llm]
- Across games, distinguish reusable mechanics/control primitives from game-specific policies. Do not merge unrelated actions merely because they share keys; keep a common executor/verification contract, with per-game state and objective logic. [script_execution; benchmark_results]

### Prioritized recommendations

- P1 — Add per-action outcome attribution: pair each confirmed execution with fresh before/after score, relevant HUD/resource state, and screenshot IDs; distinguish passive changes and mark uncertain outcomes. This is the cross-game prerequisite for selecting higher-scoring policies. [gameplay_outcome_metrics; measurement_coverage]
- P2 — Build closed-loop, game-specific policies: CaveBots stop on invalid/unreachable dig and verify economy-to-defense progress; Blarglike route to nutrient then stairs while monitoring battery; Off Line steer relative to line/hazards; Asteroid Capitalist retarget after score stalls. These directly address the largest observed score gaps. [gga-1:cavebots:1928; objective_indicator_metrics; gga-1:off_line:4; health-step-206]
- P3 — Enforce recommendation freshness and bounded execution: expire spatial plans after a state-changing action or one observation interval; avoid multi-second holds and repeated alternatives from one stale frame. [recommendation_freshness_metrics; script_execution]
- P4 — Repair state extraction and OCR triage for score, health/lives, battery, nutrients/floor, resources, lifecycle and explicit errors. This is especially urgent where current telemetry cannot distinguish death/reset or passive resource growth. [current_state_metrics; gameplay_failure_metrics; objective_indicator_metrics]
- P5 — Validate and prune scripts before registration; standardize execution confirmation and detect truncation/pending status. Prioritize CaveBots' 11 validation failures and Asteroid Capitalist's five rejected proposals; retire unproven directional variants elsewhere. [script_execution; script_changes]
- P6 — Make restart handling completion-aware and reserve time after recovery for a verified new run; avoid ending on an unconfirmed restart. [lifecycle_and_recovery; gga-1:off_line:1992; gga-1:blarglike:1992]

## Deterministic evidence and metrics

## asteroid_capitalist — v3323-20261223_044704-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2798; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2798.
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

- Average findings length: 79.8 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3323-20261223_044704-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 16 change(s) across Battery: 4 increased and 12 decreased; maximum values changed in 0 reading(s); 16 change(s) overlap verified script executions. Progress attribution: 0 passive, 12 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2049; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2049.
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

- Average findings length: 89.8 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3323-20261223_044704-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 4 action-associated, and 5 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1634; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1634.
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

- Average findings length: 97.8 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3323-20261223_044704-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1824; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1824.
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

- Average findings length: 77.0 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 6.23s | 2.50s | 4.36s | 2 | 0 |
| blarglike | 1.41s | 14.13s | 7.77s | 2 | 1 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.82s | 3.35s | 3.12s | 11 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 220 | 165 | 0 | 0 | 0 |
| blarglike | 203 | 129 | 72 | 0 | 0 |
| cavebots | 183 | 0 | 159 | 0 | 0 |
| off_line | 361 | 28 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/81 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/87 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/84 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/109 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 88/94 (93.6%) | 81/94 (86.2%) | 67/94 (71.3%) | 0/94 (0.0%) | 0/94 (0.0%) | 57/94 (60.6%) |
| blarglike | 98/99 (99.0%) | 87/99 (87.9%) | 63/99 (63.6%) | 0/99 (0.0%) | 35/99 (35.4%) | 32/99 (32.3%) |
| cavebots | 87/87 (100.0%) | 84/87 (96.6%) | 0/87 (0.0%) | 75/87 (86.2%) | 0/87 (0.0%) | 38/87 (43.7%) |
| off_line | 161/166 (97.0%) | 109/166 (65.7%) | 3/166 (1.8%) | 0/166 (0.0%) | 0/166 (0.0%) | 158/166 (95.2%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 81 | 0 | 0 | 0 | 0 | 0 | 0/81 |
| blarglike | 87 | 0 | 0 | 0 | 0 | 0 | 0/87 |
| cavebots | 84 | 0 | 0 | 0 | 0 | 0 | 0/84 |
| off_line | 109 | 0 | 0 | 0 | 0 | 0 | 0/109 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 3 | 6.19s / 6.87s | 3.19s / 3.78s | 9.97s / 10.06s | N/A |
| blarglike | 25 | 8.62s / 9.43s | 4.92s / 8.96s | 13.96s / 17.92s | N/A |
| cavebots | 13 | 8.44s / 9.29s | 1.30s / 2.13s | 9.73s / 10.57s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 1 | 2 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 5 | 8 |
| off_line | 0 | 0 | 0 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0284 | 0.0339 | 0.0339 | 12 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0038 | 0.0066 | 0.0066 | 12 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0332 | 0.0370 | 0.0370 | 12 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0033 | 220 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.1278 | 0.2906 | 0.3858 | 220 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0028 | 0.1858 | 0.1858 | 12 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 4.0000 | 220 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0018 | 0.0033 | 220 |
| asteroid_capitalist | Strategic request interval (P09) | 10.0355 | 10.2208 | 10.2208 | 11 |
| asteroid_capitalist | Strategic inference duration (P10) | 6.3237 | 7.6386 | 7.6386 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 6.3524 | 7.6707 | 7.6707 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 132.7247 | 173.4940 | 318.4409 | 421 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.7427 | 166.3546 | 318.4409 | 220 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 145.8087 | 176.5084 | 205.1141 | 201 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 10 | 10 |
| asteroid_capitalist | Delayed `89bb29c9b5b64398a9671e11d9bc922f`: 10.221s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0043, P03=0.0347, P04=0.0003, P05=0.0000, P06=0.1905, P07=0.1858, P08=2.0000, P08_processing_duration=0.0006, P09=10.2208, P10=7.3930, P11=7.4276, P12=135.7835, P12_agent_process=107.6966, P12_ppocr_worker_process=135.7835 | 1 |
| asteroid_capitalist | Delayed `ac5f338c86524c5fad6dba3102c76cf1`: 10.216s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0066, P03=0.0331, P04=0.0002, P06=0.2078, P07=0.1828, P08=2.0000, P08_processing_duration=0.0019, P09=10.2165, P12=142.2496, P12_agent_process=119.9104, P12_ppocr_worker_process=142.2496 | 1 |
| asteroid_capitalist | Delayed `7579f3494381472d80e97d56dd8976b6`: 10.080s vs 10.000s | N/A | N/A | P01=0.0288, P02=0.0021, P03=0.0312, P04=0.0002, P05=0.0000, P06=0.1570, P07=0.0890, P08=2.0000, P08_processing_duration=0.0003, P09=10.0805, P10=6.9657, P11=6.9969, P12=135.1553, P12_agent_process=114.7407, P12_ppocr_worker_process=135.1553 | 1 |
| asteroid_capitalist | Delayed `3f73c34bb7a84819978d39144acbdc00`: 10.066s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0035, P03=0.0350, P04=0.0003, P05=0.0000, P06=0.1021, P07=0.0304, P08=3.0000, P08_processing_duration=0.0004, P09=10.0660, P10=5.9207, P11=5.9557, P12=154.8648, P12_agent_process=101.1943, P12_ppocr_worker_process=154.8648 | 1 |
| asteroid_capitalist | Delayed `9a9d0fb6046047248c6c835678b5b264`: 10.036s vs 10.000s | N/A | N/A | P01=0.0273, P02=0.0039, P03=0.0316, P04=0.0002, P05=0.0000, P06=0.1053, P07=0.0035, P08=4.0000, P08_processing_duration=0.0007, P09=10.0357, P10=7.5840, P11=7.6156, P12=141.8726, P12_agent_process=102.6336, P12_ppocr_worker_process=141.8726 | 1 |
| asteroid_capitalist | Delayed `b7929977084946f2942404388bebb59e`: 10.036s vs 10.000s | N/A | N/A | P01=0.0265, P02=0.0045, P03=0.0333, P04=0.0003, P05=0.0000, P06=0.1180, P07=0.0011, P08=2.0000, P08_processing_duration=0.0009, P09=10.0355, P10=7.5412, P11=7.5745, P12=159.8187, P12_agent_process=102.6202, P12_ppocr_worker_process=159.8187 | 1 |
| asteroid_capitalist | Delayed `eaddad745c3146af9532c2651e64ad54`: 10.034s vs 10.000s | N/A | N/A | P01=0.0255, P02=0.0055, P03=0.0314, P04=0.0003, P05=0.0000, P06=0.1057, P07=0.0022, P08=2.0000, P08_processing_duration=0.0006, P09=10.0342, P10=5.7729, P11=5.8043, P12=159.7345, P12_agent_process=101.5870, P12_ppocr_worker_process=159.7345 | 1 |
| asteroid_capitalist | Delayed `4a858b09afba4a898579fadfae12573c`: 10.034s vs 10.000s | N/A | N/A | P01=0.0280, P02=0.0037, P03=0.0321, P04=0.0002, P05=0.0000, P06=0.1056, P07=0.0011, P08=4.0000, P08_processing_duration=0.0008, P09=10.0339, P10=7.6386, P11=7.6707, P12=178.9397, P12_agent_process=102.2029, P12_ppocr_worker_process=178.9397 | 1 |
| asteroid_capitalist | Delayed `f374b547be62409ab846026a2b888cc2`: 10.031s vs 10.000s | N/A | N/A | P01=0.0235, P02=0.0048, P03=0.0287, P04=0.0004, P05=0.0000, P06=0.1246, P07=0.0017, P08=4.0000, P08_processing_duration=0.0006, P09=10.0309, P10=6.3237, P11=6.3524, P12=204.5269, P12_agent_process=158.9839, P12_ppocr_worker_process=204.5269 | 1 |
| asteroid_capitalist | Delayed `7b95545ba1ac402d815bbc2ffb27ab6a`: 10.027s vs 10.000s | N/A | N/A | P01=0.0316, P02=0.0034, P03=0.0352, P04=0.0003, P05=0.0000, P06=0.1059, P07=0.0293, P08=2.0000, P08_processing_duration=0.0008, P09=10.0271, P10=6.1380, P11=6.1732, P12=148.2380, P12_agent_process=99.2546, P12_ppocr_worker_process=148.2380 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0329 | 0.0363 | 0.0363 | 17 |
| blarglike | Strategic prompt construction (P02) | 0.0031 | 0.0049 | 0.0049 | 17 |
| blarglike | Scheduled to inference submission (P03) | 0.0361 | 0.5023 | 0.5023 | 17 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0007 | 0.0021 | 203 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 15 |
| blarglike | Gameplay callback duration (P06) | 0.4736 | 0.8476 | 0.9446 | 203 |
| blarglike | Event loop scheduling delay (P07) | 0.0012 | 4.1379 | 4.1379 | 17 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 4.0000 | 4.0000 | 203 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0008 | 0.0026 | 0.0066 | 203 |
| blarglike | Strategic request interval (P09) | 10.0376 | 10.5170 | 10.5170 | 16 |
| blarglike | Strategic inference duration (P10) | 7.0198 | 7.8771 | 7.8771 | 16 |
| blarglike | Total strategic request duration (P11) | 7.0548 | 7.9113 | 7.9113 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 137.7407 | 192.5743 | 215.3660 | 391 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.3256 | 159.0887 | 202.4491 | 203 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 165.8741 | 196.5738 | 215.3660 | 188 |
| blarglike | Delayed strategic requests | N/A | N/A | 13 | 13 |
| blarglike | Delayed `7ec2754066cc4d79acf9af67f514f6c7`: 10.517s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0031, P03=0.0364, P04=0.0002, P05=0.0001, P06=0.5077, P07=0.4800, P08=2.0000, P08_processing_duration=0.0003, P09=10.5170, P10=7.6361, P11=7.6725, P12=154.6348, P12_agent_process=100.1234, P12_ppocr_worker_process=154.6348 | 1 |
| blarglike | Delayed `aa45cbeec6094bab9e7786eef7a7f8cb`: 10.504s vs 10.000s | N/A | N/A | P01=0.0347, P02=0.0031, P03=0.5023, P04=0.0002, P05=0.0000, P06=0.5055, P07=0.0012, P08=3.0000, P08_processing_duration=0.0012, P09=10.5039, P10=7.3169, P11=7.8192, P12=180.9008, P12_agent_process=128.6191, P12_ppocr_worker_process=180.9008 | 1 |
| blarglike | Delayed `ed828ac23dbb4bed987ed0e9d14db0d5`: 10.412s vs 10.000s | N/A | N/A | P01=0.0351, P02=0.0045, P03=0.0400, P04=0.0002, P06=0.5036, P07=0.3712, P08=3.0000, P08_processing_duration=0.0013, P09=10.4117, P10=5.3836, P11=5.4236, P12=194.1998, P12_agent_process=100.1409, P12_ppocr_worker_process=194.1998 | 1 |
| blarglike | Delayed `9f76df60cb684855b66971347c24172e`: 10.364s vs 10.000s | N/A | N/A | P01=0.0341, P02=0.0036, P03=0.0383, P04=0.0002, P05=0.0000, P06=0.5209, P07=0.3252, P08=3.0000, P08_processing_duration=0.0005, P09=10.3641, P10=7.2895, P11=7.3279, P12=182.9013, P12_agent_process=100.2240, P12_ppocr_worker_process=182.9013 | 1 |
| blarglike | Delayed `14474f356d7f4c2c819f6d1a52b74968`: 10.109s vs 10.000s | N/A | N/A | P01=0.0363, P02=0.0031, P03=0.0398, P04=0.0002, P05=0.0000, P06=0.3641, P07=0.0685, P08=2.0000, P08_processing_duration=0.0004, P09=10.1094, P10=7.4247, P11=7.4644, P12=187.7160, P12_agent_process=113.2353, P12_ppocr_worker_process=187.7160 | 1 |
| blarglike | Delayed `1582e6a27e21496cb607dfa7de3362aa`: 10.077s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0038, P03=0.0361, P04=0.0002, P06=0.5019, P07=0.0398, P08=3.0000, P08_processing_duration=0.0004, P09=10.0766, P12=198.9111, P12_agent_process=100.4169, P12_ppocr_worker_process=198.9111 | 1 |
| blarglike | Delayed `66f63021082140368f73a1516d80b04b`: 10.040s vs 10.000s | N/A | N/A | P01=0.0351, P02=0.0031, P03=0.0384, P04=0.0002, P05=0.0000, P06=0.5070, P07=0.0013, P08=3.0000, P08_processing_duration=0.0005, P09=10.0402, P10=7.4007, P11=7.4392, P12=159.0782, P12_agent_process=100.0353, P12_ppocr_worker_process=159.0782 | 1 |
| blarglike | Delayed `acbb8229b0a44a0c872039cdfa990c76`: 10.039s vs 10.000s | N/A | N/A | P01=0.0320, P02=0.0049, P03=0.0373, P04=0.0002, P05=0.0000, P06=0.5012, P07=0.0006, P08=3.0000, P08_processing_duration=0.0012, P09=10.0386, P10=6.1983, P11=6.2356, P12=184.5864, P12_agent_process=100.2188, P12_ppocr_worker_process=184.5864 | 1 |
| blarglike | Delayed `94e49a8910bc43ab8988a8dc23f0c4b0`: 10.037s vs 10.000s | N/A | N/A | P01=0.0330, P02=0.0021, P03=0.0353, P04=0.0002, P05=0.0000, P06=0.4777, P07=0.0010, P08=3.0000, P08_processing_duration=0.0004, P09=10.0366, P10=7.2697, P11=7.3050, P12=184.8153, P12_agent_process=100.3250, P12_ppocr_worker_process=184.8153 | 1 |
| blarglike | Delayed `a6113060dedb406f9f22ffbc725f2f03`: 10.036s vs 10.000s | N/A | N/A | P01=0.0304, P02=0.0033, P03=0.0340, P04=0.0002, P05=0.0000, P06=0.5063, P07=0.0019, P08=3.0000, P08_processing_duration=0.0014, P09=10.0363, P10=6.5152, P11=6.5491, P12=196.8011, P12_agent_process=100.2615, P12_ppocr_worker_process=196.8011 | 1 |
| blarglike | Delayed `fed7caa4ac98493a85d3baab0077dd76`: 10.036s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0028, P03=0.0342, P04=0.0004, P05=0.0000, P06=0.4774, P07=0.0006, P08=2.0000, P08_processing_duration=0.0013, P09=10.0362, P10=7.8771, P11=7.9113, P12=180.2447, P12_agent_process=163.2003, P12_ppocr_worker_process=180.2447 | 1 |
| blarglike | Delayed `746b2b2e3a1b4a748ed7d970d03707c0`: 10.036s vs 10.000s | N/A | N/A | P01=0.0318, P02=0.0025, P03=0.0346, P04=0.0002, P05=0.0000, P06=0.4887, P07=0.0008, P08=3.0000, P08_processing_duration=0.0013, P09=10.0360, P10=6.7699, P11=6.8045, P12=190.7498, P12_agent_process=100.2871, P12_ppocr_worker_process=190.7498 | 1 |
| blarglike | Delayed `3c786e1f351245a286c11226f825c5e5`: 10.035s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0003, P03=0.0334, P04=0.0000, P05=0.0000, P06=0.1679, P07=0.0010, P08=1.0000, P08_processing_duration=0.0006, P09=10.0346, P10=0.4712, P11=0.5047, P12=181.4440, P12_agent_process=100.8164, P12_ppocr_worker_process=181.4440 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0306 | 0.0329 | 0.0329 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0045 | 0.0062 | 0.0062 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0354 | 0.1649 | 0.1649 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0006 | 0.0021 | 0.0042 | 183 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0001 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1789 | 0.8165 | 0.9599 | 183 |
| cavebots | Event loop scheduling delay (P07) | 0.0434 | 0.5165 | 0.5165 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 183 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0019 | 0.0081 | 183 |
| cavebots | Strategic request interval (P09) | 10.1198 | 10.5524 | 10.5524 | 11 |
| cavebots | Strategic inference duration (P10) | 7.7343 | 7.9991 | 7.9991 | 11 |
| cavebots | Total strategic request duration (P11) | 7.7685 | 8.1640 | 8.1640 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 139.1216 | 182.7754 | 273.7611 | 344 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.1322 | 197.2934 | 216.9480 | 183 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 152.7785 | 177.3261 | 273.7611 | 161 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `28e7287bf3fc4cc996084b7c7a381613`: 10.552s vs 10.000s | N/A | N/A | P01=0.0319, P02=0.0031, P03=0.0353, P04=0.0002, P05=0.0000, P06=0.5300, P07=0.5165, P08=1.0000, P08_processing_duration=0.0006, P09=10.5524, P10=7.7736, P11=7.8089, P12=157.6087, P12_agent_process=103.8972, P12_ppocr_worker_process=157.6087 | 1 |
| cavebots | Delayed `9fe58991dcbf491c977cd96ca8cc201e`: 10.188s vs 10.000s | N/A | N/A | P01=0.0329, P02=0.0036, P03=0.0367, P04=0.0009, P05=0.0000, P06=0.3858, P07=0.1512, P08=2.0000, P08_processing_duration=0.0009, P09=10.1883, P10=6.7622, P11=6.7989, P12=137.6643, P12_agent_process=117.8085, P12_ppocr_worker_process=137.6643 | 1 |
| cavebots | Delayed `b44150c14d494be2becb9856c4d5ad61`: 10.179s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0052, P03=0.0384, P04=0.0003, P06=0.5761, P07=0.1388, P08=3.0000, P08_processing_duration=0.0003, P09=10.1788, P12=166.3281, P12_agent_process=161.2720, P12_ppocr_worker_process=166.3281 | 1 |
| cavebots | Delayed `ffd507474dd9475695f9b79e916fe199`: 10.166s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0048, P03=0.1649, P04=0.0026, P05=0.0000, P06=0.5622, P07=0.0003, P08=2.0000, P08_processing_duration=0.0007, P09=10.1660, P10=7.9991, P11=8.1640, P12=167.4896, P12_agent_process=102.2730, P12_ppocr_worker_process=167.4896 | 1 |
| cavebots | Delayed `6555486acedc4612bf51ad7a905a8606`: 10.160s vs 10.000s | N/A | N/A | P01=0.0321, P02=0.0030, P03=0.0355, P04=0.0003, P05=0.0000, P06=0.5289, P07=0.1242, P08=1.0000, P08_processing_duration=0.0003, P09=10.1604, P10=7.7754, P11=7.8109, P12=139.0019, P12_agent_process=103.9534, P12_ppocr_worker_process=139.0019 | 1 |
| cavebots | Delayed `63a1090a1e7a4d02b74cfa613f3f5862`: 10.120s vs 10.000s | N/A | N/A | P01=0.0275, P02=0.0047, P03=0.0334, P04=0.0003, P05=0.0001, P06=0.5018, P07=0.0853, P08=2.0000, P08_processing_duration=0.0038, P09=10.1198, P10=7.8369, P11=7.8703, P12=171.8055, P12_agent_process=103.7237, P12_ppocr_worker_process=171.8055 | 1 |
| cavebots | Delayed `180d2812548b4b9ab360ffb206813d54`: 10.038s vs 10.000s | N/A | N/A | P01=0.0309, P02=0.0055, P03=0.0367, P04=0.0012, P05=0.0000, P06=0.5957, P07=0.0010, P08=2.0000, P08_processing_duration=0.0007, P09=10.0382, P10=6.6815, P11=6.7182, P12=167.6554, P12_agent_process=113.5183, P12_ppocr_worker_process=167.6554 | 1 |
| cavebots | Delayed `b4098cb852c64e04afb43346318041c8`: 10.036s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0044, P03=0.0341, P04=0.0006, P05=0.0000, P06=0.1489, P07=0.0012, P08=1.0000, P08_processing_duration=0.0009, P09=10.0359, P10=7.7343, P11=7.7685, P12=167.2503, P12_agent_process=101.1020, P12_ppocr_worker_process=167.2503 | 1 |
| cavebots | Delayed `52f66770a2324629b2473710fdfb7971`: 10.035s vs 10.000s | N/A | N/A | P01=0.0267, P02=0.0062, P03=0.0334, P04=0.0010, P05=0.0000, P06=0.1343, P07=0.0014, P08=1.0000, P08_processing_duration=0.0005, P09=10.0354, P10=7.7432, P11=7.7765, P12=158.3416, P12_agent_process=153.2493, P12_ppocr_worker_process=158.3416 | 1 |
| cavebots | Delayed `a8358a33bb88421cae7e6a63037789c0`: 10.035s vs 10.000s | N/A | N/A | P01=0.0294, P02=0.0035, P03=0.0334, P04=0.0016, P05=0.0000, P06=0.5043, P07=0.0009, P08=1.0000, P08_processing_duration=0.0012, P09=10.0348, P10=7.3128, P11=7.3461, P12=273.7611, P12_agent_process=185.7237, P12_ppocr_worker_process=273.7611 | 1 |
| cavebots | Delayed `376e12f1ed1141cfba1fc480ff6b6c52`: 10.035s vs 10.000s | N/A | N/A | P01=0.0299, P02=0.0031, P03=0.0333, P04=0.0009, P05=0.0000, P06=0.5233, P07=0.0009, P08=3.0000, P08_processing_duration=0.0005, P09=10.0347, P10=7.5100, P11=7.5433, P12=156.3123, P12_agent_process=120.6388, P12_ppocr_worker_process=156.3123 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0010 | 0.0010 | 15 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0023 | 0.0023 | 15 |
| off_line | Scheduled to inference submission (P03) | 0.0009 | 0.0030 | 0.0030 | 15 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0007 | 361 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 10 |
| off_line | Gameplay callback duration (P06) | 0.0948 | 0.2096 | 0.3651 | 361 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0771 | 0.0771 | 15 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 361 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0008 | 0.0044 | 361 |
| off_line | Strategic request interval (P09) | 7.0084 | 10.0770 | 10.0770 | 14 |
| off_line | Strategic inference duration (P10) | 2.1919 | 5.7851 | 5.7851 | 15 |
| off_line | Total strategic request duration (P11) | 2.1929 | 5.7880 | 5.7880 | 15 |
| off_line | Agent/OCR worker CPU utilization (P12) | 127.7928 | 215.7341 | 264.3607 | 704 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.3516 | 136.3171 | 188.1932 | 361 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 164.7619 | 227.7655 | 264.3607 | 343 |
| off_line | Delayed strategic requests | N/A | N/A | 2 | 2 |
| off_line | Delayed `3823ac4756d04a0fa009bccaa8f87284`: 10.077s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0019, P03=0.0024, P04=0.0001, P05=0.0000, P06=0.2096, P07=0.0771, P08=3.0000, P08_processing_duration=0.0003, P09=10.0770, P10=5.6502, P11=5.6526, P12=147.6595, P12_agent_process=100.4616, P12_ppocr_worker_process=147.6595 | 1 |
| off_line | Delayed `394a3116241c436bb9438b2595acfa5e`: 10.002s vs 10.000s | N/A | N/A | P01=0.0002, P02=0.0023, P03=0.0030, P04=0.0002, P06=0.1000, P07=0.0018, P08=2.0000, P08_processing_duration=0.0003, P09=10.0020, P10=5.7851, P11=5.7880, P12=139.2851, P12_agent_process=129.9059, P12_ppocr_worker_process=139.2851 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2798 | 0 | 2798 | 0 |
| blarglike | 2049 | 0 | 2049 | 0 |
| cavebots | 1634 | 0 | 1634 | 0 |
| off_line | 1824 | 0 | 1824 | 0 |
