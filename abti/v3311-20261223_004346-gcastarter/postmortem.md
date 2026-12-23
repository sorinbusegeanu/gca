# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $120 (normalized 0.0208), but remained flat at zero through 40 s and stopped increasing after 71.6 s. The run ended at the game-over/earnings screen with one life icon visible in the supplied later screenshot; the cause/timing of the transition is not instrumented. Controls were physically executed reliably (71 completed, 0 failed; one pending/unverified), but outcomes were not attributed to individual actions. Repeated firing and movement patterns continued despite long score plateaus; screenshots show many rival ships and incoming projectiles, but pixel context alone cannot establish which actions hit or missed.
Evidence: health-step-146, health-step-151, health-step-251, stop-final, gga-1:asteroid_capitalist:860, gga-1:asteroid_capitalist:1100, gga-1:asteroid_capitalist:1532, gga-1:asteroid_capitalist:1760, gga-1:asteroid_capitalist:1976, gga-1:asteroid_capitalist:1988

#### Recovery

One start opportunity is marked started at 1.2 s, but confirmation is absent; start_count and confirmed_count are both zero. The initial screenshot shows the Play menu and a click execution is recorded, yet its success is not formally confirmed by recovery metrics. No restart was recorded; the run later returned to the Play/earnings menu, but no second Play attempt appears in the trace. Thus start worked in practice, while measured start/restart effectiveness remains uncertain.
Evidence: aa1516cfb2d44243951bfa401b511289, gga-1:asteroid_capitalist:4, 1a4635fbba734a2b877ea8c80eccaf12, gga-1:asteroid_capitalist:1976, start-click-play-23519530f4bd

#### Execution

The input pipeline was mostly reliable: 71 verified completed steps, no validation or execution failures, and one pending/unverified action. Both continuous fire and movement were used, including stationary firing and directional movement while firing. Score rose in bursts during the active run, but per-execution score/health/resource deltas are null and outcome assessment coverage is zero; no specific pattern can be labeled effective or ineffective with confidence. Repeated same-input bursts (five instances per candidate interval) occurred across the run while score was often flat, warranting outcome-aware interruption rather than assuming they failed.
Evidence: step_status_counts, health-step-151, health-step-156, health-step-186, health-step-231, repeated_action_candidates_requiring_visual_result_check, gameplay_outcome_metrics, 2d1c2dc696c7428094eca27c1452f622

#### Strategic LLM

Strategic service handled 11 requests: 10 responses and one HTTP 502 failure; response latency averaged 4.65 s (p95 4.76 s). No strategic findings or strategic requests are represented in the supplied recommendation evidence, and no execution is correlated to a recommendation. Recommendation quality or contribution to score is therefore unknown; the trace cannot support claiming strategic advice helped or harmed.
Evidence: strategic_llm, strategic_requests, recommendation_freshness_metrics

#### OCR

No OCR regions, recognized messages, or detected failure messages were recorded. The supplied context provides the controls and objective; screenshots visibly show the Play control and, at the end, an earnings screen stating $120. No OCR-derived failure/instruction text is available beyond that visual context.
Evidence: game_context, gameplay_failure_metrics, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1976

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be assessed. There is no evidence of learned or reused tactical knowledge in this episode.
Evidence: strategic_memory

#### Prioritized recommendations

1. Add per-action (or short-window) score and survival outcome attribution, then change aim/movement when score is flat; this run had long zero-score and late plateaus, but current data cannot identify which fire positions or movement directions produced kills. (evidence: score_progression, gameplay_outcome_metrics, measurement_coverage, repeated_action_candidates_requiring_visual_result_check)
2. Use screenshots/state to target visible rival ships with the mouse and maintain continuous fire while moving evasively; supplied controls explicitly support mouse aim, held fire, and WASD/arrows, and screenshots show rival ships/projectiles. Treat this as a testable strategy, not a proven improvement from this trace. (evidence: game_context, gga-1:asteroid_capitalist:860, gga-1:asteroid_capitalist:1532, gga-1:asteroid_capitalist:1760)
3. Implement a game-over recovery check and restart when the objective is still score-maximizing and time remains; no restart is recorded after the run returns to the Play menu. Whether restarting would improve the benchmark score is uncertain because run duration and retry policy may constrain it. (evidence: gga-1:asteroid_capitalist:1976, start_restart_metrics, score_progression)
4. Reduce strategic-service failure impact with retry/fallback handling for transient HTTP 502s, while avoiding slow calls that do not yield actionable recommendations. (evidence: strategic_llm)

### blarglike

**Status:** complete

#### Gameplay

The run scored 1 (normalized 0.0): it remained on floor 1 with nutrients at 1, and no descent or additional nutrient pickup is evidenced. Battery fell from 50 to 12 across the supplied later screenshots. The trace confirms 46 completed physical steps plus one unverified step; gameplay outcomes were not formally assessed, so visual changes do not establish whether individual moves collected items or advanced position. Evidence supports substantial wandering/repeated directions and score stagnation, but not a specific cause for the lack of progress.
Evidence: benchmark_score.scoring_records, score_progression, objective_indicator_metrics, gameplay_outcome_metrics, verified_steps, gga-1:blarglike:712, gga-1:blarglike:1980

#### Recovery

Start succeeded once, but took 48.55 s from the start opportunity to confirmation; no restart occurred. Long initial inactivity (1.8–38.2 s) and slow start left little of the 100 s episode for useful play. There is no evidence of a failure/restart cycle or failure-message detection; the documented R restart instruction was not observed in a detected failure message.
Evidence: start_restart_metrics, input_activity.no_input_intervals_requiring_visual_state_check, gameplay_failure_metrics, game_context.controls

#### Execution

Most traced inputs were physically confirmed: 46 completed steps, zero execution failures, one unverified step. However, the 200–250 ms holds sometimes resolved to only 200 ms/4 frames, and exploration scripts could repeat direction presses without checking the result. Repeated right, left, up, and down bursts consumed actions; whether any were blocked or ineffective is uncertain because outcome coverage is zero. Four exploratory scripts (explore_{up,left,right,down}) were rejected; 18 proposed scripts were rejected overall.
Evidence: script_execution.step_status_counts, verified_steps, script_execution.validation_failure_count, script_execution.rejected_script_ids, input_activity.repeated_action_candidates_requiring_visual_result_check, gameplay_outcome_metrics

#### Strategic LLM

The LLM supplied broadly relevant mechanics and a resource-then-stairs goal, but recommendations were weakly actionable: it repeatedly advised generic directional exploration, did not establish a verified route to a pickup/stairs, and later suggested moving down despite describing the stairs south-southwest. It also reused stale spatial state: the 38 s snapshot showed battery 39, yet the later 52 s response cited 34 and a player location/resources from an earlier view; subsequent responses similarly carried prior findings. Across 15 requests, 14 responses arrived (mean latency 4.81 s, p95 9.06 s), and one was unanswered. Strategic contribution is unproven; score remained 1 after the responses/executions shown.
Evidence: strategic_llm, strategic_performance_metrics, strategic_memory, strategic_requests, score_progression

#### OCR

No OCR text regions or recognized failure messages were recorded. Screenshots show readable HUD values and instructions at the initial title screen, but the supplied trace does not evidence automated OCR extraction or detection of terminal text.
Evidence: gameplay_failure_metrics, current_state_metrics, representative_screenshots, game_context.controls

#### Memory

Retained memory was useful for preserving core rules (score = floor × nutrients; movement costs battery; gather flowers/batteries and descend) and tracked approximate item locations. Its usefulness was undermined by stale positions/resource counts and unsupported/uncertain visual interpretations; it did not produce an executed targeted route or a demonstrated score increase. Memory retention beyond the episode is unknown.
Evidence: strategic_memory, strategic_requests, current_state_metrics, score_progression

#### Prioritized recommendations

1. Reduce start latency and initial idle time: confirm the start prompt immediately, then begin observing/actioning rather than spending about 48.6 s before confirmed gameplay. (evidence: start_restart_metrics, input_activity.no_input_intervals_requiring_visual_state_check, representative_screenshots)
2. Replace blind repeated directional exploration with closed-loop grid navigation: refresh the screenshot/state after each short move, verify player position and battery, and route first to reachable batteries/flowers, then stairs. Avoid repeating a direction when no verified progress is seen. (evidence: input_activity.repeated_action_candidates_requiring_visual_result_check, objective_indicator_metrics, strategic_memory, gameplay_outcome_metrics, benchmark_score.scoring_records)
3. Make strategic advice state-fresh and spatially specific: include current player/resources/stairs, reconcile observations with the latest screenshot, and select a short path rather than generic cardinal scripts. Reassess after each execution. (evidence: strategic_requests, strategic_memory, strategic_performance_metrics, recommendation_freshness_metrics)
4. Use validated one-step actions and explicit post-action verification; avoid relying on longer 250 ms holds or rejected exploratory scripts until validation confirms they map reliably to grid steps. (evidence: script_execution.validation_failure_count, script_execution.rejected_script_ids, verified_steps, gameplay_outcome_metrics)
5. Improve evidence capture for outcomes and terminal state (HUD/resource deltas, before/after screenshots, OCR of game-over text) so effective versus ineffective moves and restart handling can be distinguished in the next run. (evidence: gameplay_outcome_metrics, gameplay_failure_metrics, objective_indicator_metrics, current_state_metrics)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 seconds (0.165 normalized), far short of the 600-second win condition. The run remained resource-starved: Iron stayed at 0, Stone at 1, with only passive Energy rising from 20 to 27. Much of the play repeatedly attempted digging around the Core and toward the east, without establishing a visible defense or production chain. Pixel changes alone do not prove individual action success; the available outcome assessment is empty.
Evidence: score_progression, stop-final, gga-1:cavebots:4, gga-1:cavebots:532, gga-1:cavebots:1000, gga-1:cavebots:1476, gga-1:cavebots:1972, objective_indicator_metrics, gameplay_outcome_metrics

#### Recovery

No start or restart events were counted, so start/restart effectiveness is unknown. The trace shows a click_ok at 34.6s, but cannot establish that it restarted a defeated battle; no start/restart opportunities or confirmations are recorded.
Evidence: start_restart_metrics, bb2af16f1e7e4476af2ed3aa50ad571a

#### Execution

Physical input execution was generally reliable (92 completed steps, 1 unverified; no execution failures), but 12 proposed scripts failed validation. Repeated digging/movement inputs were physically delivered, yet effectiveness is largely unassessed. Stronger evidence of useful action is limited to the dig-complete status and Stone increasing to 1; repeated fixed-position clicks and movement did not produce a verified resource/score/health benefit. Failed digging messages and the later view of unreachable terrain indicate targeting/adjacency errors, not input-delivery failure.
Evidence: script_execution, step_status_counts, objective_indicator_metrics, gga-1:cavebots:532, gga-1:cavebots:1000, gga-1:cavebots:1972, gameplay_outcome_metrics

#### Strategic LLM

The strategic model produced 11 responses from 12 requests (one unanswered), with mean latency about 7.46s and p95 about 9.04s. Advice correctly identified adjacent-ground digging and the indestructible outer boundary, but repeatedly generated speculative, fixed-coordinate plans from stale or unavailable screenshots; the logs show repeated east/left/up digging and Core movement despite persistent obstacles. Advice to build generators, turrets, and factories was not validated as successful: the observed evidence does not confirm construction, and Iron remained 0. Contribution to score is therefore unproven and appears limited.
Evidence: strategic_llm, strategic_requests, strategic_memory, 24bb7afb64dd4a32afd12c1a20af0ba6, c7eab0ce7bff4b039d36ebdbb46f032a, e90342dc767f427fa76312e1ffd80fb8, objective_indicator_metrics

#### OCR

No OCR-recognized failure messages were recorded, but supplied screenshots visibly show “Unreachable block,” “Error: can’t dig here,” and “Outer block (indestructible).” Treat these as significant visual instructions/failure feedback, not evidence that any specific click caused a later pixel change.
Evidence: gameplay_failure_metrics, gga-1:cavebots:328, gga-1:cavebots:1000, gga-1:cavebots:1972

#### Memory

Retained strategic notes contain useful mechanics: dig adjacent to open tunnel, avoid indestructible border, and use Q/W/E/R for buildings. However, notes became inconsistent about Core location and direction, and later recommendations continued repeating fixed targets. Memory usefulness was partial; whether it improved outcomes is unknown.
Evidence: strategic_memory, 35fe3fe1c0f6476cbfd98a1c3544d8a9, b8d2780f5c084736b80d6d80061c9ec2, c7eab0ce7bff4b039d36ebdbb46f032a, ca110213e6fd4fbd81750c52c0b4d06e

#### Prioritized recommendations

1. After each dig attempt, inspect the result and update the target from the current view; stop retrying fixed coordinates when the game reports unreachable or indestructible terrain. Confirm a connected, reachable route before extending it. (evidence: gga-1:cavebots:1000, gga-1:cavebots:1972, gameplay_outcome_metrics)
2. Use short verified action cycles to secure resources and build the survival economy/defense (generator, turret, factory), confirming resource and structure changes before proceeding. Avoid spending the run on unverified digging or Core moves. (evidence: objective_indicator_metrics, strategic_requests, gga-1:cavebots:1476, gga-1:cavebots:1972)
3. Reduce strategic latency and stale-plan reuse: ground each response in a current screenshot, prioritize one actionable target, and replan on explicit failure messages rather than issuing a large batch of speculative coordinates. (evidence: strategic_llm, recommendation_freshness_metrics, strategic_memory, c7eab0ce7bff4b039d36ebdbb46f032a)
4. Fix script validation failures and require outcome evidence for action evaluation; current metrics cannot distinguish effective from ineffective actions despite high physical execution coverage. (evidence: script_execution, gameplay_outcome_metrics)

### off_line

**Status:** complete

#### Gameplay

Score remained low (final 13; normalized 0.0589) after repeatedly reaching 46 then resetting. Gameplay appears to keep the player near/on the green line, but hazards and health depletion likely ended runs; exact causes are uncertain because execution outcome attribution and health/score change coverage are absent. Long no-input stretches and repeated 200 ms idle actions dominate much of the trace. [gga-1:off_line:268, gga-1:off_line:588, gga-1:off_line:1028, gga-1:off_line:1316, gga-1:off_line:1560, gga-1:off_line:1988]
Evidence: gga-1:off_line:268, gga-1:off_line:588, gga-1:off_line:1028, gga-1:off_line:1316, gga-1:off_line:1560, gga-1:off_line:1988

#### Recovery

One start and seven restarts were confirmed (8/8); restart averaged 3.62 s, while initial start took 17.08 s. Starts/restarts were eventually effective at entering gameplay, but repeated deaths/resets prevented carrying progress forward. The trace does not identify why the initial start was slow or confirm which restart input was best. [8040ae4794554a8d8f6914a488248c92, 153dfc6fde64431ab53e7ddbca96d372, 3644e6cc2ae34c698d3a2f1d3127cfa0, 8b222a74493a4bbfa0a0152d9a805cea]
Evidence: 8040ae4794554a8d8f6914a488248c92, 153dfc6fde64431ab53e7ddbca96d372, 3644e6cc2ae34c698d3a2f1d3127cfa0, 8b222a74493a4bbfa0a0152d9a805cea

#### Execution

Physical execution was reliable (168 completed; zero validation or execution failures, one unverified). Effective pattern is not deterministically attributable: scores climb from 1 to 46 within several restarted runs, but per-action score/health changes are null and outcome assessment is 0/169. A five-action ArrowUp burst and repeated diagonal/idle actions have no verified beneficial outcome; prolonged idle spans occurred, including 82.2 s of repeated idle candidates. [gameplay_outcome_metrics, script_execution, input_activity, gga-1:off_line:268, gga-1:off_line:1028]
Evidence: gameplay_outcome_metrics, script_execution, input_activity, gga-1:off_line:268, gga-1:off_line:1028

#### Strategic LLM

14 requests, 10 responses, no recorded errors; mean response latency 1.05 s. Advice correctly restated line-following, hazard avoidance, and healing, but contribution appears weak: a recommendation based on an unavailable screenshot was reused across many executions, mostly idle, with stale source time (17.8 s) versus later selection/execution times. Subsequent advice also recommended vertical movement and steering but no strategic scripts were executed. Causal score impact is unknown. [strategic_memory, strategic_requests, strategic_performance_metrics]
Evidence: strategic_memory, strategic_requests, strategic_performance_metrics

#### OCR

No OCR-recognized or detected failure messages; no target coordinates or failure attribution are available. Therefore the cause of the repeated resets is uncertain. [gameplay_failure_metrics, current_state_metrics]
Evidence: gameplay_failure_metrics, current_state_metrics

#### Memory

Retained memory captured useful rules: stay on the green line, avoid orange hazards, and collect blue healing squares. It also noted the score location. However, its screenshot was unavailable to the recommendation pipeline, its initial score finding was stale, and it did not produce a timely state-conditioned action plan; retention usefulness is therefore limited. [strategic_memory, strategic_requests]
Evidence: strategic_memory, strategic_requests

#### Prioritized recommendations

1. Replace long idle/repeated-action periods with frequent state checks and short, feedback-driven steering corrections; explicitly detect falling health or death and restart promptly. Idle occupied 82.2 s in a repeated-action candidate, while score repeatedly reset from 46 to near zero. Validate the hazard-avoidance policy before attributing improvement. (evidence: input_activity, score_progression, gga-1:off_line:1028, gga-1:off_line:1316, gga-1:off_line:1560)
2. Make strategic recommendations use the current available screenshot/state, reject stale source frames, and select an actionable steering script rather than repeatedly choosing idle. This is the clearest strategic-process weakness, though score benefit is unverified. (evidence: strategic_memory, strategic_requests, recommendation_freshness_metrics)
3. Instrument per-action score and health changes and classify outcomes before treating any steering pattern as effective; current coverage is zero despite 168 confirmed physical executions. (evidence: gameplay_outcome_metrics, script_execution)
4. Reduce initial start latency and keep restart monitoring efficient; all starts/restarts eventually confirmed, but the initial start took 17.08 s versus 3.62 s average for restarts. (evidence: 8040ae4794554a8d8f6914a488248c92, start_restart_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is the major cross-game blind spot: every game reports zero pixel/score/health/resource-change coverage despite many physically confirmed inputs, so execution reliability is measurable but action effectiveness is not. (Evidence: measurement_coverage; gameplay_outcome_metrics.)
- State/feedback capture is incomplete: no OCR/failure-message events were recorded in any game, although screenshots visibly contain Cavebots error text; recovery confirmation is also absent for Asteroid Capitalist and Cavebots. (Evidence: gameplay_failure_metrics; gga-1:cavebots:328; gga-1:cavebots:1000; start_restart_metrics.)
- Recommendation freshness and execution linkage are not instrumented: all games show zero correlated recommendation executions, while the per-game assessments describe stale or generic advice. Strategic service also had isolated unavailable/unanswered requests. (Evidence: recommendation_freshness_metrics; strategic_requests.)
- Run-level time is wasted through slow starts, idle periods, or repeated unverified actions; the dominant form varies by game. (Evidence: start_restart_metrics; input_activity; score_progression.)

### Game-specific problems

- Asteroid Capitalist: final score 120 (normalized 0.0208), with zero score through 40 s and no gain after 71.6 s; no restart was recorded after return to the Play/earnings screen. Action outcome attribution is absent, so firing/aim efficacy cannot be diagnosed. (Evidence: health-step-146; health-step-151; health-step-251; stop-final; gga-1:asteroid_capitalist:1976.)
- Blarglike: final score 1 (normalized 0.0), no evidenced floor descent or nutrient gain, and battery fell from 50 to 12. Start confirmation took 48.55 s, leaving little useful play time; repeated directional exploration and stale/generic spatial advice did not yield a verified route. (Evidence: benchmark_score.scoring_records; start_restart_metrics; gga-1:blarglike:712; gga-1:blarglike:1980.)
- Cavebots: score 99 s (normalized 0.165), far below the 600 s win condition; Iron stayed at 0, Stone at 1, and no production/defense chain was confirmed. Repeated fixed-target digging conflicted with visible unreachable/indestructible feedback; 12 script validations failed. (Evidence: score_progression; objective_indicator_metrics; gga-1:cavebots:1000; gga-1:cavebots:1972; script_execution.)
- Off Line: final score 13 (normalized 0.0589), repeatedly reaching 46 then resetting; seven restarts were confirmed. Long idle/repeated-idle spans and stale advice without an actionable steering execution dominated, but the exact death causes remain unverified. (Evidence: score_progression; lifecycle_and_recovery; input_activity; strategic_requests.)

### Transferable gameplay knowledge

- For grid/exploration play, use short moves with immediate position/resource verification, then route deliberately to objectives; a direction press being physically delivered does not establish movement or collection. (Evidence: blarglike:verified_steps; blarglike:objective_indicator_metrics.)
- For Cavebots, dig only reachable adjacent blocks, treat unreachable/indestructible feedback as a replanning trigger, and verify resources/structures before committing to an economy plan. (Evidence: gga-1:cavebots:1000; gga-1:cavebots:1972; objective_indicator_metrics.)
- For Off Line, the supplied assessment identifies green-line following, orange-hazard avoidance, and blue healing pickups as useful rules, but they remain candidate policy knowledge until tested with state-conditioned steering and outcome evidence. (Evidence: strategic_memory; gga-1:off_line:1028; gameplay_outcome_metrics.)
- For Asteroid Capitalist, mouse aim, continuous fire, and evasive movement are available controls; treat target-following fire as a hypothesis to test rather than proven effective behavior. (Evidence: game_context; gga-1:asteroid_capitalist:860; gga-1:asteroid_capitalist:1532.)

### Script consolidation decisions

- Consolidate Blarglike’s cardinal exploration/movement variants into four parameterized one-step direction actions with duration chosen from observed game response; retire rejected explore variants until validation is corrected. Do not preserve three-step direction bursts as defaults without post-move verification. (Evidence: script_changes; script_execution.validation_failure_count; verified_steps.)
- Consolidate Cavebots’ coordinate-specific dig variants into a small set of state-conditioned adjacent-target dig/build actions. Keep only validated primitives and generate coordinates from the latest view; the many east/west/up/down named variants encode brittle positions, while 12 proposed scripts were rejected. (Evidence: script_changes; script_execution.validation_failure_count; gga-1:cavebots:1000.)
- Reuse the harness’s reliable low-level key, click, and idle primitives across games, but do not consolidate game-specific policies into a shared macro: Cavebots uses mouse-targeted digging/building, while Blarglike and Off Line require spatial navigation/steering, and Asteroid Capitalist requires aiming plus fire/movement. (Evidence: verified_steps; game_context; game assessments.)
- Keep Off Line start/restart inputs separate from gameplay steering, but replace repeated idle actions with a state-aware controller; its input scripts executed reliably, yet they did not establish useful score progression. (Evidence: script_execution; score_progression; input_activity.)

### Prioritized recommendations

- 1. Add per-action or short-window outcome attribution across all games—score, health, resources, position, and screenshot/OCR feedback—then use it to stop/replan ineffective actions. This is the enabling fix because current coverage is zero despite high physical execution. (Evidence: measurement_coverage; gameplay_outcome_metrics.)
- 2. Fix objective-specific closed-loop play: Blarglike verify grid steps and route to resources/stairs; Cavebots replan on unreachable terrain and establish a verified resource/build chain; Off Line steer away from hazards and collect healing; Asteroid Capitalist change aim/movement when score stalls. These target the largest observed score shortfalls without claiming unproven tactics. (Evidence: benchmark_score.scoring_records; objective_indicator_metrics; gga-1:cavebots:1000; score_progression.)
- 3. Eliminate avoidable non-play time: confirm starts promptly (especially Blarglike’s 48.55 s start), avoid prolonged idle, and implement terminal/game-over detection with a deliberate retry policy. (Evidence: start_restart_metrics; input_activity; gga-1:asteroid_capitalist:1976.)
- 4. Enforce fresh-state planning and actionable recommendation selection: reject stale screenshots/resources, request one short objective-grounded action, and replan after feedback. This is especially important for Blarglike and Cavebots; avoid spending latency on generic plans. (Evidence: strategic_memory; strategic_requests; recommendation_freshness_metrics.)
- 5. Repair validation for rejected game scripts and preserve only verified primitives; then compare short controlled variants before registering longer macros. (Evidence: blarglike:script_execution.validation_failure_count; cavebots:script_execution.validation_failure_count; script_changes.)

## Deterministic evidence and metrics

## asteroid_capitalist — v3311-20261223_004346-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 0; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 0.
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

- Average findings length: unavailable across 0 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3311-20261223_004346-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 33 change(s) across Battery: 1 increased and 32 decreased; maximum values changed in 0 reading(s); 27 change(s) overlap verified script executions. Progress attribution: 6 passive, 26 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 0; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 0.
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

- Average findings length: 86.3 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3311-20261223_004346-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy: 9 increased and 1 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 1 passive, 8 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 0; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 0.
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

- Average findings length: 96.9 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3311-20261223_004346-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 0; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 0.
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

- Average findings length: 61.5 words across 2 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 48.55s | N/A | 48.55s | 1 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 17.08s | 3.62s | 5.30s | 8 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/0 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/0 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/0 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/0 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| blarglike | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| cavebots | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |
| off_line | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) | 0/0 (0.0%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 0 | N/A | N/A | N/A | N/A |
| blarglike | 0 | N/A | N/A | N/A | N/A |
| cavebots | 0 | N/A | N/A | N/A | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 |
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
| asteroid_capitalist | Strategic request interval (P09) | 10.1580 | 10.2710 | 10.2710 | 10 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0490 | 10.4633 | 10.4633 | 13 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0373 | 10.3215 | 10.3215 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 12.7949 | 19.2723 | 19.2723 | 12 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
