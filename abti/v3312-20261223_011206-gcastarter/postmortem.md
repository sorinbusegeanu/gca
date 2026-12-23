# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $300 (normalized 0.0521), with gains beginning around 26s, rising intermittently through 77s, then flat to the 100s stop. The run ended on the post-game screen; screenshots show the ship amid many rival ships and asteroids before the final $300 screen. Outcome attribution is weak: no executions were assessed, and there were no per-execution score/health/resource deltas. The intended objective is kills while surviving; exact kill count and cause of ending are not established.
Evidence: health-step-81, health-step-251, stop-final, gga-1:asteroid_capitalist:1388, gga-1:asteroid_capitalist:1652

#### Recovery

One start was confirmed, averaging 7.24s; no restart was recorded. The start click occurred around 7.1s and play was active by 8s. Final evidence shows the game returned to a menu-like end screen, but no restart opportunity was acted on. Thus restart effectiveness is untested, not a demonstrated failure.
Evidence: eac187884ad846968479dd2c2872c12f, gga-1:asteroid_capitalist:148, gga-1:asteroid_capitalist:160, gga-1:asteroid_capitalist:1652

#### Execution

34 script steps completed and confirmed; 2 proposed scripts were rejected for validation (`aim_and_fire`, `fly_up_fire`). Repeated firing and movement/fire patterns were physically executed, including long rightward movement while firing (`aim-right-fire-hold-v2`), but effectiveness cannot be assigned per action because gameplay-outcome assessment is 0/31 and score deltas are unavailable. Aggregate score rose during portions of this activity, but causality is not established. One final `evade_and_shoot` execution was unverified/incomplete at trace end. Repeated fixed-direction inputs and a 49s repeated right+fire pattern merit more frequent visual reassessment.
Evidence: script_execution, input_activity, a2da383b48824ffca74d47a6b768c0f5, 90a09b609ece4d7e9bf1d67d1bfe1d19, gameplay_outcome_metrics

#### Strategic LLM

12 requests yielded 10 responses and 2 unanswered; mean latency was 6.21s (p95 8.55s). Advice correctly recalled controls and the score-for-kills goal, and eventually recommended aiming toward enemy clusters while firing/maneuvering. Quality was mixed: several findings repeated stale coordinates/state and continued the same long rightward-fire pattern; one recommendation proposed moving upward despite the screenshot-derived context indicating the ship was near bottom-right and targets were above. Strategy was not correlated to assessed action outcomes, so its contribution is uncertain.
Evidence: strategic_llm, 26325ed5edee4561987d96364292ba8a, 7ad7ee21977c47a2840c61ea4207b328, 6546018367dd4fcfb190c614faaca550, ff7c4a0f400c430d88e8c6996f336420, gga-1:asteroid_capitalist:864, gga-1:asteroid_capitalist:1128

#### OCR

No OCR-recognized or strategically classified failure messages were recorded; current-state failure-message count is also zero. The supplied final screenshot visibly shows “CONGRATULATIONS, YOU EARNED $300” and a Play button, but this is not an OCR trace finding. No failure text is evidenced.
Evidence: gameplay_failure_metrics, current_state_metrics, gga-1:asteroid_capitalist:1652

#### Memory

Strategic memory retained useful mechanics, starting score/lives, enemy locations, and the instruction to aim and fire. However, later entries repeated stale spatial claims (including bottom-left while screenshots/findings place the ship elsewhere) and repeated score/life snapshots without reliable outcome-linked updates. Retention is evidenced, but its accuracy and usefulness degraded; memory usefulness as a driver of score is uncertain.
Evidence: strategic_memory, 26325ed5edee4561987d96364292ba8a, 6546018367dd4fcfb190c614faaca550, 5cf1c91d26ba43b8b5a17df4c4a34e3b, c1b9600444554a25bb07e9ee53218b06

#### Prioritized recommendations

1. Make aim/fire adaptive and verify score after short bursts: use current enemy positions and ship location, change aim/movement when score remains flat, and avoid multi-second fixed-direction repetition without fresh observation. This targets the clearest score-growth bottleneck while avoiding unsupported assumptions about which past inputs caused gains. (evidence: score_progression, input_activity, gameplay_outcome_metrics, gga-1:asteroid_capitalist:1128, gga-1:asteroid_capitalist:1388)
2. Reduce strategic latency and stale context: provide recent screenshots/state plus execution results, and explicitly distinguish recommended from confirmed actions. Ten responses averaged 6.21s, with two unanswered requests and long intervals between source observation and execution. (evidence: strategic_llm, recommendation_freshness_metrics, 6546018367dd4fcfb190c614faaca550, ff7c4a0f400c430d88e8c6996f336420)
3. Improve action-outcome instrumentation and assess repeated candidates using before/after score and health evidence; current 0/31 assessed outcomes prevents identifying effective versus ineffective patterns. Also handle the terminal screen explicitly: click Play and verify a new active run if score optimization is intended to continue. (evidence: gameplay_outcome_metrics, measurement_coverage, start_restart_metrics, gga-1:asteroid_capitalist:1652)

### blarglike

**Status:** complete

#### Gameplay

Score finished at 2 (normalized 0.00111): the run remained on floor 1 with 2 nutrients, so no descent multiplier was realized. Trace indicators show 7 positive versus 45 negative changes; the battery was spent without converting exploration into score. Evidence cannot reliably classify individual moves as effective or ineffective: outcome assessment is 0/87, with no linked pixel/resource/score outcome records. The many single-direction and diagonal scripts show repeated exploration, but their exact game effects are uncertain.
Evidence: benchmark_score, score_progression, objective_indicator_metrics, gameplay_outcome_metrics, script_changes, representative_screenshots

#### Recovery

Start and restart both completed and were confirmed; start averaged 2.66 s, while restart took 8.51 s. The restart reset the visible score from 2 to 0 around 49.8 s, after which it recovered only to 2. The R restart key was confirmed, but the reset is evidenced by score progression rather than a correlated restart outcome record. The final state still appears active at floor 1 with battery 11, not a detected failure screen; OCR/failure-message metrics are empty.
Evidence: start_restart_metrics, score_progression, representative_screenshots, gameplay_failure_metrics, current_state_metrics

#### Execution

Physical delivery was generally reliable: 102 steps completed, with no failed, interrupted, or mismatched steps; one step remained unverified. However, 17 scripts were rejected by validation, and several proposed IDs were rejected. Moves cost battery even on wall bumps, so exploratory repeats and idle actions carry risk; repeated rightward chunks and repeated diagonals are reported but visual-result checks are explicitly required. The execution evidence does not prove these repeats hit walls or caused the score stagnation.
Evidence: script_execution, input_activity, game_context, script_changes

#### Strategic LLM

The strategic model answered 15/16 requests with no recorded failures, but was slow (mean 7.65 s, p95 10.73 s; P09 median 10.15 s, max 70.31 s). Advice was often generic and inconsistent: it alternated between collecting resources and rushing stairs, while repeatedly recommending exploration despite low battery. A key example identifies nearby stairs but then recommends broad exploration; later advice says stairs are not visible despite earlier state descriptions. The response history also retained stale or contradictory battery/state estimates. Recommendation-to-execution correlation is 0, so strategic contribution to score cannot be established.
Evidence: strategic_llm_metrics, strategic_performance_metrics, strategic_requests, strategic_memory, recommendation_freshness_metrics

#### OCR

No OCR-recognized failure messages or failure-message records are supplied, so no significant in-run instruction or failure text can be confirmed. The game context does provide a critical instruction: every move, including wall bumps, costs battery; battery zero ends the run; press R to restart. Screens show HUD state and nearby items, but pixels alone do not establish which actions collected them.
Evidence: game_context, gameplay_failure_metrics, current_state_metrics, representative_screenshots

#### Memory

Useful retained mechanics included the score formula, battery cost, and flower/battery/stairs roles. But retained strategic memory was not dependable: battery estimates and spatial descriptions drifted, and later findings repeated generic advice instead of consistently acting on earlier stairs/resource locations. One finding also flags an implausible nutrient OCR value, indicating uncertainty was noticed, though the data does not show whether it was corrected in action selection.
Evidence: strategic_memory, game_context, representative_screenshots

#### Prioritized recommendations

1. Replace open-ended directional exploration with a short, state-grounded route to the nearest confirmed battery/flower and then stairs; avoid wall bumps and replan after each confirmed move because every move costs battery. (evidence: game_context, objective_indicator_metrics, strategic_memory, representative_screenshots)
2. Make strategic state estimates fresh and internally consistent: reconcile HUD battery/nutrients/floor and player/item coordinates before recommending; suppress stale advice when execution history or screenshots are unavailable. (evidence: strategic_memory, strategic_requests, recommendation_freshness_metrics)
3. Reduce action batching and verify the result after each short move or chunk; stop repeating a direction when no verified progress is available. This is especially important for the long repeated right/diagonal patterns, whose outcomes are currently unassessed. (evidence: input_activity, gameplay_outcome_metrics, script_execution)
4. Fix script validation/selection so usable single-step controls are accepted and stale rejected script IDs are not selected; retain the confirmed physical-input checks. (evidence: script_execution, script_changes)
5. Shorten strategic latency or use a fast local fallback for immediate battery-critical decisions; do not wait several seconds for generic advice when moves consume the remaining resource. (evidence: strategic_llm_metrics, strategic_performance_metrics, game_context)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 s (0.165 normalized) in a 100 s run; no 600 s survival or base destruction is evidenced. Play remained focused on digging and camera movement, with no confirmed defensive build or battle-start/restart sequence. Cavebots gameplay problems included repeated digging at invalid, unreachable, or indestructible boundary blocks and failure to convert resources into defenses. Outcome attribution is limited: no actions were formally assessed effective/ineffective, and pixel changes alone do not establish gameplay benefit.
Evidence: benchmark_score, game_context, gameplay_outcome_metrics, script_execution, strategic_memory, gga-1:cavebots:452, gga-1:cavebots:1188, gga-1:cavebots:1996

#### Recovery

No start or restart opportunities were recorded (start_count/restart_count 0), so effectiveness is unknown—not demonstrated as a failure. The trace does show repeated CPU clicks and scrolling, but no evidence these were battle restarts. Nine scripts failed validation; among the 84 verified steps, none failed physically, though one later execution was pending/unverified. Stop and reassess after an unreachable/indestructible-block message rather than repeating the same target.
Evidence: start_restart_metrics, script_execution, step_status_counts, gga-1:cavebots:452

#### Execution

Confirmed input delivery was generally reliable (84 completed steps; 0 mismatches), but script validation rejected 9 scripts, including several dig, move-core and scroll scripts. Repeated clicking at fixed positions—especially dig_adjacent and dig_right_4—continued without reliable outcome assessment; evidence cannot establish which clicks actually dug successfully. Scrolling left then right consumed actions without a clear objective-linked result. Generator scripts issued click-plus-Q sequences, but resource/build success is unverified.
Evidence: script_execution, step_status_counts, input_activity, script_changes, build_generator, dig_adjacent, dig_right_4, scroll_left, scroll_right

#### Strategic LLM

11 responses completed from 12 requests, with mean latency 7.62 s (p95 9.16 s). Advice sometimes captured useful constraints (adjacency, indestructible boundary, Q build control), but findings became contradictory or speculative, including treating forest as a viable destination and recommending repeated digs after boundary errors. Stale source frames, unavailable screenshots, and generated rather than explicitly recommended scripts weakened actionability; no strategic execution is linked to scored improvement.
Evidence: strategic_llm, strategic_requests, strategic_memory, recommendation_freshness_metrics

#### OCR

No OCR regions or recognized failure messages were recorded in metrics. However, supplied screenshots visibly show “Unreachable block” at observation 452, and strategic findings report “can't dig here” and “Outer block (indestructible)”; these are contextual findings, not counted OCR detections. The trace does not provide a structured failure-message count.
Evidence: gameplay_failure_metrics, gga-1:cavebots:452, strategic_memory

#### Memory

Useful retained facts include left-click adjacency requirements, the unreachable-block warning, energy regeneration, zero/low iron and stone, and Q/W/E/R building controls. Retention was mixed: later findings recognized the indestructible boundary, but subsequent recommendations still repeated fixed-coordinate digging or proposed moving into forest. Memory/resource claims are not fully corroborated by deterministic state records, which are absent.
Evidence: strategic_memory, current_state_metrics, script_changes, gga-1:cavebots:452, gga-1:cavebots:1188

#### Prioritized recommendations

1. Use a closed-loop dig policy: target a visibly adjacent diggable block, verify a state change, and on “Unreachable block” or “can't dig here” stop repeating that coordinate and update the map/adjacency model. This addresses the dominant repeated-action failure pattern. (evidence: gga-1:cavebots:452, gameplay_failure_metrics, input_activity, strategic_memory)
2. Prioritize resource acquisition and defense: verify a valid generator placement and Q activation, then build turrets/bot factories according to available resources instead of spending most of the run on exploratory digging. Exact optimal build order is uncertain from this trace. (evidence: game_context, script_changes, strategic_memory, current_state_metrics)
3. Reduce validation failures by grounding scripts in current screenshots and checking target coordinates/action schema before registration; do not launch large batches of stale-coordinate clicks. (evidence: script_execution, script_changes, strategic_requests, recommendation_freshness_metrics)
4. Have strategy responses explicitly separate observed facts from hypotheses, preserve the boundary/adjacency constraints, and return short executable steps tied to fresh source frames; avoid unverified claims that energy change proves a generator was built. (evidence: strategic_memory, strategic_llm, objective_indicator_metrics, current_state_metrics)

### off_line

**Status:** complete

#### Gameplay

Score was very low (final 7; normalized 0.0333). The run repeatedly reached small scores then reset to low values; best observed high score was 26. This is consistent with short survival on the line, but the exact cause of each reset is not established by the traces. The final screenshot shows the player on the green line amid orange hazards and blue healing squares, so hazard avoidance and maintaining line contact remain key objectives.
Evidence: gga-1:off_line:4, gga-1:off_line:552, gga-1:off_line:1080, gga-1:off_line:1696, gga-1:off_line:1992, health-step-151, health-step-171, stop-final

#### Recovery

Initial start was confirmed and relatively quick (0.81 s). Fourteen restarts were confirmed, averaging 3.73 s; several took about 5–6 s. Recovery repeatedly resumed play, but the score history shows no sustained improvement and returns to low values after restart. Restart effectiveness is therefore mixed; delays also consume the fixed run window.
Evidence: df7fb96214a447368f8d617910947150, b8bdd5bb8395452ab1f7bf7adf3833c7, cf0bd804ee1f427aa919ddc44062f47f, 104552970e734526b4a68ce4ea6675b5, 6a90ec4ad006464a8396c78212dd9717, health-step-171, health-step-266

#### Execution

Execution was generally reliable: 186 completed and confirmed steps, no validation or execution failures, and one pending/unverified input at the end. Actions included repeated 200 ms single-direction and diagonal steering, sometimes in long repeated runs. Trace counts alone cannot show which patterns kept the player on the line or caused failure: per-action outcome assessment and score/health correlations are absent. The long repeated Right sequences are candidates for review, not proven ineffective.
Evidence: 03e4d8d745b0459db6f03b836429f393, 6f9978f3f6b34db1979826e71485b992, ff396e9c02994858b58243460483b467, 72ea682b14ae4e1fb992062b5797f3df, gameplay_outcome_metrics, gga-1:off_line:1992

#### Strategic LLM

Strategic service handled 15 requests with 12 responses, no recorded failures/timeouts/invalid responses, and mean response latency about 1.77 s (p95 2.15 s). However, no strategic requests or recommendation-to-execution correlations are supplied, and findings count is zero. It is uncertain whether strategic advice contributed to play or score.
Evidence: strategic_llm, recommendation_freshness_metrics, executions

#### OCR

No OCR-recognized or strategically classified failure messages were recorded. The supplied title-screen instructions are clear: steer with arrows, stay on the green line, collect blue squares for health, and avoid orange squares. No specific failure message or target coordinates are available.
Evidence: gga-1:off_line:4, gga-1:off_line:1080, gameplay_failure_metrics

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be assessed. The instructions visible on the title screen provide useful task guidance, but evidence does not show that this was retained or applied consistently.
Evidence: strategic_memory, gga-1:off_line:4

#### Prioritized recommendations

1. Prioritize line-following control: use short, observation-guided steering corrections and verify position against the green line before repeating a direction. The run’s low score and repeated resets make sustained line time the clearest score target; test this rather than assuming a particular direction is harmful. (evidence: gga-1:off_line:552, gga-1:off_line:868, health-step-151, health-step-171, gameplay_outcome_metrics)
2. Use the visible hazard/health cues to avoid orange squares and collect blue squares when reachable without abandoning the line; evaluate this policy with score and health deltas. (evidence: gga-1:off_line:1992, gga-1:off_line:4, objective_indicator_metrics)
3. Reduce restart latency and restart only after confirming death/game-over; 14 restarts averaging 3.73 s leave less time for scoring, and start/restart events should be checked against state before triggering. (evidence: start_restart_metrics, b8bdd5bb8395452ab1f7bf7adf3833c7, cf0bd804ee1f427aa919ddc44062f47f)
4. Instrument action outcomes by correlating each short steering action with before/after screenshots, score, and health. This is needed to distinguish effective from ineffective steering patterns and determine whether strategic responses helped. (evidence: gameplay_outcome_metrics, recommendation_freshness_metrics, executions)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is the key cross-game gap: assessment was 0/31 in Asteroid Capitalist, 0/87 in Blarglike, and action-to-outcome correlation is absent in Cavebots and Off Line. Reliable input delivery therefore cannot distinguish productive actions from wasted or harmful ones. [gameplay_outcome_metrics]
- Strategy state and execution evidence are not joined: all four have zero recommendation-to-execution correlations; evidence bundles also omit most candidate screenshots, limiting review of action context. [recommendation_freshness_metrics, request_evidence]
- Strategic requests often remain unanswered and are slow: 2/12 unanswered in Asteroid Capitalist, 1/12 in Cavebots; average response latency is 6–8 seconds in those games and Blarglike. [strategic_request_counts]

### Game-specific problems

- Asteroid Capitalist: normalized score 0.0521, with gains stopping after 77s; two proposed firing scripts failed validation. The run ended at a menu-like screen, but restart effectiveness was not tested. [benchmark_score, script_execution, gga-1:asteroid_capitalist:1652]
- Blarglike: normalized score 0.00111 and remained on floor 1 with 2 nutrients; exploration did not realize descent scoring, while the run spent battery and restarted once. Seventeen script-validation failures further constrained usable actions. [benchmark_score, objective_indicator_metrics, start_restart_metrics, script_execution]
- Cavebots: normalized score 0.165 reflects only 99 seconds of a 600-second survival objective; no defense or battle sequence is confirmed. Screens/context include unreachable or indestructible dig targets, yet repeated digging continued. [benchmark_score, game_context, gga-1:cavebots:452]
- Off Line: normalized score 0.0333; 14 confirmed restarts and repeated drops from higher scores indicate poor sustained runs, although the cause of each reset is unknown. [benchmark_score, lifecycle_and_recovery, score_progression]

### Transferable gameplay knowledge

- Use short action–observe–replan loops: stop repeating an action when verified progress is absent; confirmed inputs alone do not demonstrate gameplay benefit. [gameplay_outcome_metrics, script_execution]
- Preserve task-specific constraints in state: Blarglike moves consume battery even on wall bumps; Cavebots digging requires reachable, adjacent diggable blocks; Off Line requires staying on the green line while avoiding orange hazards. [game_context, gga-1:cavebots:452, gga-1:off_line:4]
- Keep reusable controls/mechanics, but bind spatial targets and resource estimates to fresh observations rather than carrying coordinates or HUD values forward. [strategic_memory, recommendation_freshness_metrics]

### Script consolidation decisions

- Consolidate repeated directional inputs into parameterized short movement primitives; keep game-specific policies separate because the same movement has distinct costs and objectives across games. [script_changes, game_context]
- Retain only validated, repeatedly selected actions as canonical candidates: e.g., Cavebots dig-towards-east/dig-adjacent and Blarglike short directional movement; retire near-duplicate coordinate variants and rejected IDs. Selection counts indicate reuse, not proven effectiveness. [script_changes, script_execution]
- Do not promote long fixed sequences as defaults: Asteroid Capitalist long right+fire and Off Line repeated steering lack verified outcome attribution; keep them as controlled experiments. [input_activity, gameplay_outcome_metrics]

### Prioritized recommendations

- 1. Add per-action outcome capture and correlation (before/after score, health/resources, screenshots, execution IDs); this is prerequisite to reliably selecting score-improving scripts across all games. [gameplay_outcome_metrics, measurement_coverage]
- 2. Blarglike: replace open-ended exploration with a fresh-state route to confirmed battery/flower resources and stairs; avoid wall bumps and replan frequently. The near-zero score and floor-1 result make this the clearest immediate game-policy opportunity. [benchmark_score, game_context, objective_indicator_metrics]
- 3. Cavebots: stop on unreachable/indestructible-block evidence, map adjacency, and prioritize verified resource collection and defense-building over repeated digging. [gga-1:cavebots:452, game_context, script_changes]
- 4. Off Line: test short observation-guided line corrections, collecting blue health squares only when reachable without abandoning the line; restart only after confirmed death/game-over to preserve scoring time. [gga-1:off_line:4, lifecycle_and_recovery, score_progression]
- 5. Asteroid Capitalist: adapt aim/movement from current enemy and ship positions, verify score after short bursts, and explicitly handle the terminal menu. Avoid repeating fixed aim or movement without evidence of score growth. [score_progression, gga-1:asteroid_capitalist:1128, gga-1:asteroid_capitalist:1652]
- 6. Reduce stale/unanswered strategic calls and validation churn: pass fresh state and latest execution outcomes, enforce script schema/ID validation, and use fast local fallback for time-critical decisions. [strategic_request_counts, script_execution, recommendation_freshness_metrics]

## Deterministic evidence and metrics

## asteroid_capitalist — v3312-20261223_011206-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 2 change(s) across player_ship: 1 increased and 1 decreased; maximum values changed in 0 reading(s); 1 change(s) overlap verified script executions. Progress attribution: 1 passive, 1 action-associated, and 0 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 72.9 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3312-20261223_011206-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 52 change(s) across Battery, Nutrients: 7 increased and 45 decreased; maximum values changed in 1 reading(s); 52 change(s) overlap verified script executions. Progress attribution: 2 passive, 45 action-associated, and 5 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 92.3 words across 14 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3312-20261223_011206-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 8 change(s) across Energy: 7 increased and 1 decreased; maximum values changed in 0 reading(s); 8 change(s) overlap verified script executions. Progress attribution: 0 passive, 4 action-associated, and 4 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 95.5 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3312-20261223_011206-gcastarter_r01_04_off_line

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

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 7.24s | N/A | 7.24s | 1 | 0 |
| blarglike | 2.66s | 8.51s | 5.59s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.81s | 3.73s | 3.54s | 15 | 0 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.1015 | 10.2989 | 10.2989 | 10 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.1480 | 70.3111 | 70.3111 | 14 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0354 | 10.0572 | 10.0572 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 6.7003 | 8.9913 | 8.9913 | 14 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
