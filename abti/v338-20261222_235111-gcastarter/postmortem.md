# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score rose from $0 to $360 by about 60s (normalized 0.0625), then stopped increasing; later score readings reset to $0. Screenshots show many rival ships and some shots, but the supplied evidence does not attribute kills or establish which actions caused score changes. At the 92.6s and 97.8s screenshots, the HUD shows $0 and the player is still visible among enemies; whether this is a new run or a reset state is uncertain.
Evidence: health-step-1, health-step-301, health-step-336, health-step-341, health-step-431, gga-1:asteroid_capitalist:1852, gga-1:asteroid_capitalist:1956

#### Recovery

One start opportunity is marked started but unconfirmed; no restart opportunity is recorded in the start/restart metrics. A restart-click execution occurred at 80.4s and completed physically, but the available metrics do not confirm that it restarted gameplay. The HUD score later being $0 does not by itself establish a restart or its cause.
Evidence: 573bab1b755848349cbb11bc9abe9e8a, db2f4fe00c3d4e1d9d08ecf2a4215000, gga-1:asteroid_capitalist:1852, gga-1:asteroid_capitalist:1956

#### Execution

154/154 verified steps completed with no validation or execution failures. The run used varied short movement and fire inputs; repeated fire-only and directional-fire patterns occurred. Fire was absent from many movement actions, and much of the late run had no input (including 26.6s from 73.4–100s). Action effectiveness cannot be reliably assigned: outcome assessment has zero assessed executions, and execution-level score/health changes are unpopulated.
Evidence: step_status_counts, eligible_execution_count, repeated_action_candidates_requiring_visual_result_check, no_input_intervals_requiring_visual_state_check, measurement_coverage

#### Strategic LLM

12 strategic requests produced 11 responses and one unanswered request; responses averaged 3.93s latency. No strategic findings or recommendation-to-execution correlations are supplied, so recommendation quality and contribution are unknown.
Evidence: strategic_llm, recommendation_freshness_metrics

#### OCR

No OCR-recognized or detected failure messages, failure-message state records, or target coordinates are available. Thus no significant in-game failure instruction/message can be identified; the game context does state to click Play to start and restart after the last life is lost.
Evidence: gameplay_failure_metrics, current_state_metrics, game_context

#### Memory

No strategic memory entries or retained-memory records are supplied. Useful memory and whether any was retained cannot be determined.
Evidence: strategic_memory

#### Prioritized recommendations

1. Improve the sustained scoring loop: keep firing while moving, aim at visible rival ships, and reassess when score stops advancing. The run plateaued at $360 around 52s through 71.6s, so avoid repeating long low-yield patterns without checking results. This is a score-focused hypothesis, not a proven action-level diagnosis. (evidence: health-step-256, health-step-336, repeated_action_candidates_requiring_visual_result_check, gga-1:asteroid_capitalist:1152)
2. Add observation and outcome attribution around actions: capture score/health before and after representative firing and movement sequences, then change tactics based on measured results. Current execution outcomes are unassessed despite strong physical-execution coverage. (evidence: gameplay_outcome_metrics, measurement_coverage)
3. Reduce idle time and verify the end-of-life/restart transition; when the menu returns, click Play and confirm active gameplay before continuing. The trace includes a long no-input interval and a physically completed restart click without restart confirmation. (evidence: no_input_intervals_requiring_visual_state_check, db2f4fe00c3d4e1d9d08ecf2a4215000, 573bab1b755848349cbb11bc9abe9e8a)
4. Make strategic recommendations actionable and faster to apply, while requiring evidence-backed target/action details; then record whether recommendations were executed and improved score. The current trace has one unanswered request, multi-second latency, and no recommendation correlation. (evidence: strategic_llm, recommendation_freshness_metrics)

### blarglike

**Status:** complete

#### Gameplay

Score remained 1 (normalized 0): the run stayed on floor 1 with nutrients 1, despite extensive movement. Battery repeatedly fell and was replenished, but there is no structured action-outcome coverage; screenshots show the player changing position and resources/stairs nearby, not whether each move collected an item. Avoid treating pixel differences as proof of success. [uncertainty: why the floor was not advanced is not established.]
Evidence: score_progression, benchmark_score, objective_indicator_metrics, gameplay_outcome_metrics, gga-1:blarglike:140, gga-1:blarglike:260, gga-1:blarglike:388, gga-1:blarglike:1544, gga-1:blarglike:1980

#### Recovery

Start and restart were both confirmed, but slow: start took 63.6 s and restart 14.8 s. One early R start and a later R restart are consistent with game instructions, though the long delays indicate lifecycle handling was inefficient. A later restart-like arrow action is not evidence of a successful restart.
Evidence: start_restart_metrics, 4eb6feb1a2574d37adb3145627427cb5, 0d1fd3cd31c74c07b50136e1ea5306ea, 2f75009f125c4b86825d1e690d1fdab5

#### Execution

Inputs were generally physically confirmed (116 completed steps, 1 unverified; 0 execution failures), so the main issue is not dispatch reliability. Several registered directional scripts and long repeated directional chunks were used; repeated right/up/down/left patterns and idle intervals consumed time without tracked score/resource outcomes. Four directional script proposals were rejected by validation, but their rejection details are absent. Concurrent directional keys are also present in CPU actions despite the stated one-step-per-press controls, so their game effect is uncertain.
Evidence: script_execution, input_activity, script_changes, game_context

#### Strategic LLM

The strategic advice correctly identified the score formula, battery cost, resource types, and need to collect flowers and reach stairs. Its contribution was weakly demonstrated: it reused stale source observations, repeatedly selected simple directions, and proposed a collect-and-descend script from a source screenshot marked unavailable; no score or floor advance is attributable to it. Responses were relatively slow (mean 2.18 s, p95 5.81 s), and one request went unanswered.
Evidence: strategic_memory, strategic_requests, strategic_performance_metrics, benchmark_score

#### OCR

No OCR text regions or recognized failure messages were recorded. The supplied controls describe a mission-success/restart line when battery reaches zero, but the evidence does not establish that this message appeared during this run. No specific failure message can be assessed.
Evidence: gameplay_failure_metrics, current_state_metrics, game_context

#### Memory

Useful retained strategic memory captured the mechanics, score equation, battery constraints, and approximate player/resource/stair locations. However, the later memory continued to describe a tight battery budget and nearby pickups while relying on unavailable screenshot evidence; it did not provide a verified route or execution-result learning. Retention is observed, usefulness is only partial.
Evidence: strategic_memory, strategic_requests

#### Prioritized recommendations

1. Replace repeated directional probing with screenshot-grounded path planning: identify a reachable flower/battery route and stairs, execute one move at a time, and verify location/resource changes before continuing. Score rewards floor × nutrients, so secure nutrients and descend rather than oscillating. (evidence: game_context, benchmark_score, input_activity, strategic_memory, gameplay_outcome_metrics)
2. Add explicit post-action verification and halt/replan on no progress; capture state after repeated moves and distinguish actual pickup/position changes from mere pixel changes. This run has 110 physically covered executions but no assessed outcomes or resource/score attribution. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, input_activity)
3. Reduce start/restart latency with lifecycle-state checks and immediate use of the documented start/restart key; avoid spending much of the episode before gameplay begins. (evidence: start_restart_metrics, game_context)
4. Make strategic recommendations fresh and actionable: use the current screenshot, account for battery and obstacles, and avoid repeatedly replaying stale directional suggestions or running scripts sourced from unavailable screenshots. (evidence: strategic_requests, strategic_memory, strategic_performance_metrics)

### cavebots

**Status:** complete

#### Gameplay

Score reached 99 s (0.165 normalized) in the 100 s trace; no evidence of surviving the full 600 s or destroying the mutant base. The visible tunnel remains short while Iron and Stone stay at 0, so the required economy/defense progression is not demonstrated. Repeated clicks and movement orders target unreachable terrain; screenshots show “Unreachable block” and “Error: can't dig here.” Deterministic metrics report 8 positive Energy changes, but they do not establish that digging or building caused them.
Evidence: score_progression:stop-final, gga-1:cavebots:320, gga-1:cavebots:740, gga-1:cavebots:1236, gga-1:cavebots:1472, gga-1:cavebots:1740, gga-1:cavebots:1996, objective_indicator_metrics

#### Recovery

No confirmed PLAY start or restart was recorded: start/restart counts and confirmed counts are zero. This may reflect missing lifecycle measurement rather than proof that the game never started; the score trace indicates active elapsed time, but no battle-start event is supplied. No defeat, OK, restart opportunity, or recovery cycle is established.
Evidence: start_restart_metrics, score_progression:health-step-1, score_progression:stop-final

#### Execution

Execution plumbing was mostly reliable: 92 steps completed, with no validation or execution failures; however, one native input remained pending/unconfirmed and several strategic dig executions were unverified. Effective action patterns cannot be established from score/resource outcomes because outcome assessments and score/resource changes per execution are absent. Ineffective-looking pattern: repeated clicks at fixed coordinates and right-click move orders into unreachable blocks, correlated with visible unreachable/error messages. Digging near the tunnel is plausible, but screenshot changes alone do not prove causality or action success.
Evidence: script_execution.step_status_counts, script_execution.verified_steps, executions:57c946669f0643429fa98edfe813312b, gameplay_outcome_metrics, gga-1:cavebots:844, gga-1:cavebots:1236, gga-1:cavebots:1996

#### Strategic LLM

One strategic request completed without transport/response errors (7.505 s mean latency), generating five scripts. Its plan was directionally relevant—extend the tunnel toward enemies—but all supplied executions are marked physically unconfirmed, the request reused an earlier screenshot (observation 184) while actions ran later, and the chosen dig-down action was repeated despite no demonstrated progress. Recommendation contribution to score is unknown; request/execution correlation metrics are empty.
Evidence: trace_metrics.strategic_llm, strategic_requests, strategic_memory, script_changes, strategic_performance_metrics

#### OCR

No OCR-recognized or classified failure messages were captured by metrics. Screenshots nonetheless visibly show “Unreachable block,” “Error: can't dig here,” and “Order: move here”; these are useful contextual messages, not evidence of any additional hidden failure text.
Evidence: gameplay_failure_metrics, gga-1:cavebots:844, gga-1:cavebots:1236, gga-1:cavebots:1472, gga-1:cavebots:1740, gga-1:cavebots:1996

#### Memory

The strategic memory retained useful controls and constraints: dig only adjacent to open ground, right-click moves the Core, hover+Q/W/E/R builds, and enemies are east. It also noted the current tunnel direction. But the supplied evidence shows repeated targeting of unreachable blocks and no demonstrated resource/build progression, so retention did not reliably translate into effective action. Whether memory itself caused this mismatch is uncertain.
Evidence: strategic_memory, gga-1:cavebots:844, gga-1:cavebots:1236, gga-1:cavebots:1996

#### Prioritized recommendations

1. Use screenshot-grounded, adjacent-to-open-ground dig targets and verify each result before repeating; stop issuing clicks at unreachable interior coordinates or move orders through solid terrain. (evidence: strategic_memory, gga-1:cavebots:844, gga-1:cavebots:1236, gga-1:cavebots:1740, gga-1:cavebots:1996)
2. Replace fixed-coordinate repetition with closed-loop progress checks, and require confirmed native execution plus visible/resource evidence before marking a dig or build successful. (evidence: script_execution.verified_steps, executions:57c946669f0643429fa98edfe813312b, gameplay_outcome_metrics, repeated_action_candidates_requiring_visual_result_check)
3. After establishing a valid tunnel, prioritize generator/resource production, then turrets and bot factories; none of these resource/build milestones is demonstrated in this trace. (evidence: game_context.objective, gga-1:cavebots:320, gga-1:cavebots:740, gga-1:cavebots:1996)
4. Improve lifecycle instrumentation and restart handling so PLAY, defeat, OK, and subsequent PLAY are explicitly confirmed; the current run provides no measured start/restart effectiveness. (evidence: start_restart_metrics, game_context.controls)
5. Ensure strategic requests use a current screenshot and assess the generated plan against observed execution outcomes before reusing it; the supplied plan used stale source evidence and repeated unverified digging. (evidence: strategic_requests, strategic_performance_metrics, strategic_memory)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0589; raw score 9). Score repeatedly rose while play was active, then reset from 19→5, 22→7, 46→2, and other high values back to low values, consistent with repeated deaths/restarts. The trace records 7 restarts after the initial start. On several sampled active frames the player is centered on the green line, but this alone does not show that idle inputs caused survival or failure. Outcomes are not directly assessed: 0/170 eligible executions have score/health/resource or pixel-change attribution.
Evidence: gga-1:off_line:4, gga-1:off_line:364, gga-1:off_line:724, gga-1:off_line:976, gga-1:off_line:1396, gga-1:off_line:1988

#### Recovery

Start and all 7 restarts were confirmed, but startup was slow: initial start averaged 17.68s; restarts averaged 4.35s (range 1.01–8.59s). Repeated 100ms directional start actions appear in the trace, while Space is the documented start/restart control; this suggests an opportunity to reduce recovery delay, though the trace does not establish which input caused each delay. Several long no-input intervals overlap score resets/rebuilds; whether they represent death-screen waiting, game animation, or missed observations is uncertain.
Evidence: f2b92d1106824311b77d00b665aeea698, f8c243721fc84d44ac18709b03660bdd, 69490912ead94365b76978d56dc70fe7, 11444597b4674944a8cd2e37d1aae229, c6408161b30047c494cd6e2ff3135147, 30587ddfbde148a4a45c57b796900d77, 65e7853e1338496fa42477b42bbdeb0e

#### Execution

Execution delivery was reliable (169 completed/confirmed steps; no validation or execution failures). Effective action pattern cannot be identified from outcome metrics. Repeated idle scripts (89 occurrences across about 17.7–99.3s) and repeated short directional taps are observed, but neither is proven effective or ineffective because outcome attribution is absent. The score’s periodic rebuilds after resets show repeated short-lived runs, not which action produced them.
Evidence: 8817e2018bbd49a6bbea8554166cd5be, 292ba19329bf43a6bfecde24dfb91e3e, 5a2f05f8f7504dcda97134931a0781b6, gameplay_outcome_metrics, health-step-46, health-step-116, health-step-141

#### Strategic LLM

13 requests, 9 responses, 3 findings; no recorded failures/timeouts. Returned advice correctly captured the core objective—remain on the line, avoid orange hazards, optionally collect blue healing squares—but was generic and sometimes recommended idle/steering without usable source screenshots. Its practical contribution is unverified: recommendations were not spatially correlated to outcomes, and no measurable improvement can be attributed to them.
Evidence: 22c66772954b43b68f6f034b5cb37809, 225388f7ea0c4fa584515e227dd09cc7, 6c2f60e6eed0496d8d65353d3db30cb2, gga-1:off_line:368, gga-1:off_line:844, gga-1:off_line:1504

#### OCR

No OCR-recognized failure messages or classified failure events were recorded. Screenshots show the game’s instructions and score, but failure-message detection was not available; therefore exact causes of deaths are unknown.
Evidence: gameplay_failure_metrics, gga-1:off_line:4, gga-1:off_line:1396

#### Memory

Strategic memory retained the relevant mechanics and a rough player/line position, but also carried stale score/position claims across later contexts (e.g., score 37 in one finding versus later score 9). It did not retain a validated action-to-outcome lesson, and source screenshots were unavailable for one request. Retained memory was therefore useful as a basic rule reminder, but weak for control decisions.
Evidence: 22c66772954b43b68f6f034b5cb37809, 225388f7ea0c4fa584515e227dd09cc7, 6c2f60e6eed0496d8d65353d3db30cb2, gga-1:off_line:1500, gga-1:off_line:1988

#### Prioritized recommendations

1. Improve closed-loop survival control: track player position relative to the green line and nearby hazards, steer back to the line with short corrective taps, and avoid speculative lateral movement near orange squares. Validate each policy against score/health deltas before reuse. (evidence: gga-1:off_line:364, gga-1:off_line:1988, objective_indicator_metrics, gameplay_outcome_metrics)
2. Reduce recovery latency: use the documented Space control promptly after confirmed death, then verify the game has resumed before issuing steering. Avoid cycling through directional start attempts unless visually confirmed necessary. (evidence: f2b92d1106824311b77d00b665aeea698, f8c243721fc84d44ac18709b03660bdd, 69490912ead94365b76978d56dc70fe7, game_context)
3. Make strategic advice screenshot-grounded and time-fresh; distinguish observed state from hypotheses, avoid recommending idle by default, and include a measurable test/stop condition for each steering suggestion. (evidence: 22c66772954b43b68f6f034b5cb37809, 225388f7ea0c4fa584515e227dd09cc7, 6c2f60e6eed0496d8d65353d3db30cb2, recommendation_freshness_metrics)
4. Add outcome instrumentation linking each executed action to before/after score, health, and reviewed screenshots; current coverage leaves effective versus ineffective patterns unknown. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, input_activity)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Across all four games, deterministic outcome coverage is effectively absent: 0 pixel/score/health/resource changes are attributed to executions, and score/resource state records are empty. Physical execution confirmation therefore cannot distinguish productive from ineffective play. [health-step-1; step_status_counts; gameplay_outcome_metrics; measurement_coverage]
- Observation evidence is heavily compacted (8 screenshots retained per game, with 199–309 omitted candidates), limiting state-grounded review and freshness checks. [request_evidence]
- Lifecycle handling is inconsistently measured or slow: Asteroid Capitalist has an unconfirmed start; Blarglike start/restart take 63.6s/14.8s; Off Line takes 17.7s/4.35s; Cavebots has no lifecycle confirmations. [573bab1b755848349cbb11bc9abe9e8a; start_restart_metrics]
- Strategic advice is weakly connected to action results: recommendation/execution correlations are empty in every game; stale/unavailable source frames and unanswered requests occur in Asteroid Capitalist, Blarglike, and Cavebots. [recommendation_freshness_metrics; strategic_requests; strategic_performance_metrics]

### Game-specific problems

- Asteroid Capitalist: score reached $360 (normalized 0.0625) by ~52s, plateaued through ~71.6s, then subsequent raw readings reset to zero; whether that reset is a new run is unconfirmed. Long late no-input period and unverified restart wasted opportunity. [health-step-256; health-step-336; health-step-341; db2f4fe00c3d4e1d9d08ecf2a4215000]
- Blarglike: normalized score stayed 0 and floor remained 1 despite many directional inputs; battery management and resource collection were not verified. Four directional script proposals were rejected, and concurrent direction keys were used despite single-step controls. [benchmark_score; score_progression; script_changes; game_context]
- Cavebots: score 99/600-second objective scale equivalent trace, but no demonstrated resource/build progression; Iron and Stone stayed at zero in sampled frames. Screenshots show repeated unreachable-dig errors and blocked move orders. [score_progression:stop-final; gga-1:cavebots:844; gga-1:cavebots:1236; gga-1:cavebots:1996]
- Off Line: final normalized score 0.0589; repeated score collapses and seven confirmed restarts indicate short-lived attempts. Repeated idle intervals and directional taps have no demonstrated survival value; death causes remain unobserved. [gga-1:off_line:1988; lifecycle_and_recovery; gameplay_outcome_metrics]

### Transferable gameplay knowledge

- Treat confirmed input delivery as execution evidence only—not proof of progress. Require a reviewed state/objective delta before retaining an action as a successful tactic. [step_status_counts; gameplay_outcome_metrics]
- Use short, one-step actions followed by state verification when position, hazards, resources, or reachable targets matter; stop and replan on explicit error/no-progress evidence. [gga-1:cavebots:844; gga-1:cavebots:1236; game_context]
- Carry only stable mechanics as memory, and refresh dynamic position, score, resource, and target claims from current screenshots before acting. [strategic_memory; strategic_requests; recommendation_freshness_metrics]
- Benchmark score favors sustained valid progress: cavebots advanced nearly linearly, while the other games plateaued or repeatedly reset; prioritize maintaining the productive state rather than cycling speculative actions. [score_progression; benchmark_score]

### Script consolidation decisions

- Consolidate generic directional/key/click variants into parameterized primitives; the traces show many near-duplicate 50–200ms inputs with no demonstrated distinct value. Preserve game-specific semantics and validate direction/button mapping before reuse. [verified_steps; script_execution_counts]
- Keep Cavebots dig scripts only as coordinate-parameterized, adjacency-checked actions with post-action confirmation; retire fixed-coordinate repeats that trigger unreachable errors. [script_changes; gga-1:cavebots:844; gga-1:cavebots:1996]
- Do not promote Blarglike’s rejected directional proposals or the four-step collect-and-descend macro as proven tactics; rejection details and verified score/floor gains are missing. [script_changes; benchmark_score]
- Separate lifecycle scripts from gameplay movement scripts and require confirmed menu/gameplay state transitions; avoid encoding unverified restart clicks or directional start guesses as reusable recovery behavior. [lifecycle_and_recovery; db2f4fe00c3d4e1d9d08ecf2a4215000]

### Prioritized recommendations

- P1 — Fix outcome instrumentation first: record before/after score, health, resources, objective indicators, and reviewed screenshots per action/script. This unlocks safe pruning and high-confidence score optimization across all games. [gameplay_outcome_metrics; measurement_coverage]
- P2 — Replace blind repetition with closed-loop control: act briefly, verify progress, and stop/replan on plateau or error. Highest direct score potential is Cavebots (adjacent reachable digging then economy/defense), Blarglike (verified flower/battery route then stairs), and Off Line (line-relative hazard avoidance). [gga-1:cavebots:844; game_context; benchmark_score; gga-1:off_line:364]
- P3 — Improve score-specific loops: Asteroid Capitalist should test sustained fire while moving and retarget when score stalls; Off Line should minimize unvalidated lateral movement and confirm line recovery. Treat both as hypotheses pending action-level outcome data. [health-step-256; health-step-336; gga-1:off_line:364; gameplay_outcome_metrics]
- P4 — Make recovery immediate and state-confirmed: use documented start/restart controls, detect transition, and resume only after gameplay is visible; prioritize Blarglike’s especially long startup and reduce Off Line’s repeated restart delay. [start_restart_metrics; game_context]
- P5 — Gate strategic scripts on fresh evidence and measurable stop conditions; reject stale-frame plans and record whether executed suggestions improve score before retaining them. [strategic_requests; recommendation_freshness_metrics]

## Deterministic evidence and metrics

## asteroid_capitalist — v338-20261222_235111-gcastarter_r01_01_asteroid_capitalist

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

## blarglike — v338-20261222_235111-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 47 change(s) across Battery: 1 increased and 45 decreased; maximum values changed in 1 reading(s); 47 change(s) overlap verified script executions. Progress attribution: 0 passive, 46 action-associated, and 1 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 79.7 words across 3 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v338-20261222_235111-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 8 change(s) across Energy: 8 increased and 0 decreased; maximum values changed in 0 reading(s); 8 change(s) overlap verified script executions. Progress attribution: 0 passive, 4 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 59.0 words across 1 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v338-20261222_235111-gcastarter_r01_04_off_line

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

- Average findings length: 82.3 words across 3 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | N/A | N/A | N/A | 0 | 1 |
| blarglike | 63.64s | 14.77s | 39.20s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 17.68s | 4.35s | 6.02s | 8 | 0 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0386 | 10.2231 | 10.2231 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0689 | 45.8908 | 45.8908 | 11 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 12.1998 | 23.9244 | 23.9244 | 11 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
