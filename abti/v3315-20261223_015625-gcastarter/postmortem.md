# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score ended at $500 (normalized 0.0868). It remained $0 through 43s, then rose intermittently; lives fell from 8+ early to 1 by the end. Strong enemy clusters were visible, but play was slow to begin scoring and survival weakened late. Outcome attribution is unavailable: 0/55 eligible executions assessed and no objective-indicator changes recorded, so individual action effectiveness is uncertain.
Evidence: health-step-1, health-step-161, health-step-166, health-step-351, stop-final, gga-1:asteroid_capitalist:1476, gga-1:asteroid_capitalist:1748, gga-1:asteroid_capitalist:1992

#### Recovery

One start was confirmed, taking 44.6s from opportunity to completion; no restart occurred. Screenshots at 0.2s, 5.4s, 20.8s, and 35.6s still show the Play menu, consistent with delayed start, though the exact cause is unknown. No post-death restart opportunity is evidenced.
Evidence: 78f06821fcdb4e9ca560fcfa007310ae, start-click-play-2f9898b9f0e7, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:108, gga-1:asteroid_capitalist:416, gga-1:asteroid_capitalist:712

#### Execution

Most physical inputs were confirmed (54/55); one dodge action remained unverified. Early repeated movement/fire patterns occurred while score stayed at zero, but causal ineffectiveness cannot be established without per-action outcome evidence. Later score rose during sustained fire/movement, especially from ~74–95s, but attribution to any one script is uncertain. A generated script was rejected once (aim_and_fire); long multi-step execution had timing/confirmation complications, while CPU actions were generally confirmed.
Evidence: 31ff5f86a3d549538b02416e8175ac69, 7cd853551cc74bcd8a28c36ddce738ca, gameplay_outcome_metrics, objective_indicator_metrics, script_execution, health-step-166, health-step-336

#### Strategic LLM

Strategic advice generally identified the objective, enemy clusters, aiming, continuous fire, and later dodging; it contributed useful direction but was slow (about 5.4–6s request-response) and sometimes acted on stale or unavailable screenshots. Advice to keep aiming/firing coincided with score gains, but contribution is not proven. Four of 12 requests failed with HTTP 502; response findings also made unsupported asteroid-targeting suggestions before correcting toward rival ships.
Evidence: strategic_performance_metrics, strategic_memory, 07f5beaef9854933ae615d16a0514b17, 25ac79c693e041bab4be987f29f07623, 4cd1c85b8c5e41c1bee29ab0107ec952, a6bb8292913a4ac1abdce64dc937f6d0

#### OCR

No OCR regions or recognized failure messages were recorded; failure state/message conclusions are unknown. Screenshots show remaining-life icons, reaching one at the final frame; no death/menu transition is evidenced.
Evidence: gameplay_failure_metrics, current_state_metrics, gga-1:asteroid_capitalist:1992

#### Memory

Retained memory usefully captured controls, score/lives, enemy locations, and a shift from low-yield firing to aiming at enemy clusters. However, early memory incorrectly framed asteroids as score targets, and later spatial notes risked staleness; repeated recommendations leaned on old screenshots. Execution-history submission was available, but outcome measurement remained absent.
Evidence: strategic_memory, recommendation_freshness_metrics

#### Prioritized recommendations

1. Start immediately: click Play as soon as the menu is identified, then verify active gameplay and retry promptly if still on the menu. This targets the 44.6s start delay and lost scoring time. (evidence: 78f06821fcdb4e9ca560fcfa007310ae, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:712)
2. Aim directly at visible rival ships and hold fire while maneuvering; do not target asteroids for score. Reassess target position frequently rather than repeating fixed aim/movement patterns. (evidence: gga-1:asteroid_capitalist:1476, gga-1:asteroid_capitalist:1748, strategic_memory)
3. Instrument per-action score/lives changes and before/after screenshots, then stop or revise patterns with no measured gain. Current 0/55 assessed actions prevents reliable identification of effective scripts. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, evidence_omissions)
4. Reduce strategic latency and recover from HTTP 502s; provide a fast local fallback based on current visuals, especially when lives are low. Ensure long scripts execute for their requested duration or explicitly split and verify them. (evidence: strategic_performance_metrics, 07f5beaef9854933ae615d16a0514b17, 25ac79c693e041bab4be987f29f07623, 31ff5f86a3d549538b02416e8175ac69)

### blarglike

**Status:** complete

#### Gameplay

Very low outcome: raw score 2 (normalized 0.0011), with score rising only to 2 on floor 1. The run gathered two nutrients but never descended; repeated exploration and directional sequences spent battery without progressing the floor objective. Deterministic outcome assessment is unavailable (0/85 assessed); pixel changes alone cannot establish which moves collected resources or hit walls. Screenshots show the player and nearby items/stairs, but do not prove action causality.
Evidence: score_progression, benchmark_score, gameplay_outcome_metrics, objective_indicator_metrics, gga-1:blarglike:552, gga-1:blarglike:844, gga-1:blarglike:1108

#### Recovery

Start succeeded once in 1.39 s. One restart was confirmed but took 8.96 s; the pre-restart terminal state and 'Press R to restart' instruction were recognized, but the trace does not establish that restart latency itself caused the post-restart play pattern. R was physically executed (the supplied execution list also contains a separate, unverified ArrowLeft event labelled as restart).
Evidence: start_restart_metrics, gga-1:blarglike:1412, 234183fdfc224adea08a61dbb50fbae7, e869a8d28dc241cfab5b53dfbae2d36d, 5fbec05dd74b4ace9b47ffc1889d524f

#### Execution

Physical input delivery was mostly reliable: 94 completed steps, 1 unverified, no execution failures; 4 proposed exploration scripts were rejected during validation. Ineffective-looking patterns include five repeated Right inputs and repeated idle inputs; the metrics flag these for visual review, so they cannot be confidently called ineffective. Gameplay outcomes were not labeled. Five-direction exploratory loops and diagonal-key combinations are risky in this turn-based game, where each move costs battery and steps during animation can be ignored. The initial start key is unclear from supplied metrics; observed start confirmation is faster than restart confirmation.
Evidence: script_execution, input_activity, gameplay_outcome_metrics, script_changes, start_restart_metrics

#### Strategic LLM

The strategic model produced 15 responses from 16 requests (mean latency 6.21 s; p95 8.62 s). Its central advice—collect nutrients/batteries and descend stairs—matches the stated objective, and it correctly noted battery scarcity. However, recommendations remained broad and exploration-oriented rather than turning visible targets into an economical, verified route; several responses repeatedly recommended exploration or reused stale source observations, including a 8.8 s source for actions around 10.6–15.4 s. Contribution to score is uncertain: no executions are outcome-assessed, and strategic request/execution correlation is incomplete.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics, strategic_memory, gga-1:blarglike:844

#### OCR

No OCR-recognized failure messages or classified failure events are recorded. Screenshots do show the terminal instruction 'MISSION SUCCESS — Press R to restart'; this is lifecycle guidance rather than evidence of gameplay success. One later strategic note reports 'Ooo! I love new, shiny rocks!', but its gameplay significance is uncertain.
Evidence: gameplay_failure_metrics, gga-1:blarglike:1412, strategic_memory

#### Memory

Useful retained knowledge included the score formula (floor × nutrients), movement battery cost, pickups, stairs, and the need to conserve battery. But these facts were not consistently operationalized: advice repeatedly favored generic exploration, one account placed a nearby battery several moves away, and later findings describe battery/score inconsistently. The run does not establish what persistent memory was retained across episodes; only one episode is supplied.
Evidence: strategic_memory, game_context, objective_indicator_metrics, benchmark_score

#### Prioritized recommendations

1. Use a short-horizon, screenshot-grounded route planner: identify the nearest reachable flower/battery/stairs, take one grid step at a time, and re-observe after each step. Stop exploratory loops and avoid wall bumps; prioritize stairs once additional nutrients are no longer reachable within battery budget. (evidence: game_context, objective_indicator_metrics, score_progression, gga-1:blarglike:844, gga-1:blarglike:1108)
2. Make turn execution feedback-driven: verify each move's position/resource change before repeating a direction; do not issue simultaneous directional keys or long repeated sequences without confirming the game's one-step-per-press behavior. (evidence: game_context, input_activity, script_changes, gameplay_outcome_metrics)
3. Improve strategic response freshness and specificity: provide an ordered target route with estimated moves and battery budget, then refresh the plan whenever the map/state changes; suppress repeated generic exploration recommendations. (evidence: strategic_memory, recommendation_freshness_metrics, strategic_llm)
4. Reduce restart delay by promptly sending the documented R key after terminal detection, and confirm the new run before proceeding. Starting worked promptly; restart was confirmed but comparatively slow. (evidence: start_restart_metrics, gga-1:blarglike:1412, e869a8d28dc241cfab5b53dfbae2d36d)
5. Add outcome instrumentation for position, battery, nutrients, and floor before/after each confirmed action. Current trace confirms inputs but assesses none of 85 eligible executions, preventing reliable identification of effective versus ineffective action patterns. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, script_execution)

### cavebots

**Status:** complete

#### Gameplay

Score was 99/600 seconds (normalized 0.165); no victory or restart was recorded. Play stayed focused on digging, but repeatedly targeted unreachable/indestructible blocks and produced no evidenced resource accumulation or sustained defenses. Outcome attribution is sparse, so individual action effectiveness is often uncertain.
Evidence: gga-1:cavebots:4, gga-1:cavebots:340, gga-1:cavebots:456, gga-1:cavebots:1364, gga-1:cavebots:1684, gga-1:cavebots:1984

#### Recovery

No starts or restarts were detected (start/restart counts both 0). The run therefore gives no evidence of restart effectiveness; PLAY/open-battle actions and their success are not confirmed by the metrics.
Evidence: gga-1:cavebots:4, gga-1:cavebots:1984

#### Execution

89 steps completed with no execution failures, but 7 script validations failed and 5 proposed scripts were rejected. Confirmed inputs show repeated fixed-coordinate digging and camera movement; physical completion does not establish in-game success. Digging the boundary repeatedly was ineffective-looking: screenshots show 'Unreachable block' and 'Outer block (indestructible)', while Iron and Stone remain 0. Repeated clicks elsewhere may have changed the scene, but action outcomes are not attributable with confidence.
Evidence: gga-1:cavebots:340, gga-1:cavebots:456, gga-1:cavebots:1076, gga-1:cavebots:1364, gga-1:cavebots:1684

#### Strategic LLM

12 requests yielded 11 responses, including 2 invalid-format responses and 1 unanswered; response latency averaged 7.29 s (p95 9.98 s). Recommendations correctly surfaced the need for resources/buildings, but execution was poorly grounded: repeated eastward dig coordinates were stale or targeted the indestructible boundary, and build actions came late with no verified results. Contribution to score cannot be isolated; no recommendation-to-score correlations were recorded.
Evidence: gga-1:cavebots:340, gga-1:cavebots:1076, gga-1:cavebots:1364, gga-1:cavebots:1684

#### OCR

Visible failure/instruction text includes “Error: can’t dig here,” “Unreachable block,” and “Outer block (indestructible).” These are meaningful constraints the agent should have used to stop repeating those targets. No failure-message OCR records were captured in the deterministic OCR metrics, so frequency and timing are uncertain.
Evidence: gga-1:cavebots:340, gga-1:cavebots:456, gga-1:cavebots:1364, gga-1:cavebots:1684

#### Memory

Strategic memory retained useful mechanics: adjacent digging, resource requirements, and the 600-second win condition. However, it repeatedly retained contradictory or incorrect spatial hypotheses about which side/terrain to dig, despite evidence of an indestructible boundary and unreachable targets. Memory usefulness was therefore mixed; no persistent transfer/retention beyond this episode is shown.
Evidence: gga-1:cavebots:340, gga-1:cavebots:1076, gga-1:cavebots:1364, gga-1:cavebots:1684

#### Prioritized recommendations

1. Make digging feedback-driven: after each click, inspect the next state and stop/re-target immediately on “Unreachable block,” “can’t dig here,” or indestructible-block feedback; target verified adjacent diggable cells, not a fixed coordinate sequence. (evidence: gga-1:cavebots:340, gga-1:cavebots:456, gga-1:cavebots:1364, gga-1:cavebots:1684)
2. Prioritize acquiring Iron/Stone and building a generator, then establish turret/factory defenses before spending more time on speculative digging. Verify resource/building changes after each attempt; none are recorded here and Iron/Stone remained 0 in sampled states. (evidence: gga-1:cavebots:4, gga-1:cavebots:1076, gga-1:cavebots:1364)
3. Require strategic responses to satisfy the script schema and attach current-state coordinates; refresh screenshots/state before reusing a spatial recommendation. This addresses invalid responses and repeated stale scripts. (evidence: gga-1:cavebots:340, gga-1:cavebots:1076)
4. Measure action outcomes with state/resource/health deltas and confirm PLAY/restart transitions. Current attribution coverage is zero despite many inputs, preventing reliable identification of what improved survival. (evidence: gga-1:cavebots:4, gga-1:cavebots:1984)

### off_line

**Status:** complete

#### Gameplay

Very low result: the benchmark normalized score peaks at 0.0551 (raw 43) near 31 s, then long periods of low scores recur; the reported final raw score is 3. The objective is to stay on the green line, but later sampled frames show the blue player square centered on that line while the displayed score is 1, so the screenshots alone do not explain the prolonged low score. No deterministic outcomes attribute any specific steering action to a gain or loss.
Evidence: gga-1:off_line:4, gga-1:off_line:388, gga-1:off_line:920, gga-1:off_line:1084, gga-1:off_line:1992

#### Recovery

Initial start was confirmed and fast (0.81 s). Twelve restarts were recorded, 13 of 14 start/restart opportunities confirmed; confirmed restart latency averaged 3.67 s, with several taking about 3.8–7.2 s. Restarting was frequent and did not produce sustained score retention; exact recovery-to-score causality is not established. One restart near the end remained unconfirmed.
Evidence: 56ddade1ab5040619e7828ce65186236, 2e9731bc01fe4f85952ffdbcdd1cccfe, e066a509d91341d2ba7dd75d0a58775e

#### Execution

Execution reliability was high: 181 completed and confirmed steps, no validation or execution failures, and one unverified step. Actions used repeated 200 ms directional holds, often the same direction or direction pairs for 5–8 repetitions. These patterns are candidates for review, not proven effective or ineffective: outcome assessment and score/health/resource correlations are absent, despite screenshot coverage for most executions.
Evidence: 71f863d2908140c498dafb5e55462391, 5ac6eda3cc204a469138cbe6503371f8, gameplay_outcome_metrics, input_activity

#### Strategic LLM

15 strategic requests yielded 10 responses, with mean latency about 1.71 s; there were no reported failures, timeouts, or invalid responses. No strategic findings, requests, or execution correlations were supplied, so recommendation quality and contribution to score are unknown.
Evidence: strategic_llm, strategic_performance_metrics, recommendation_freshness_metrics

#### OCR

No OCR text regions, recognized failure messages, or detected failure messages were recorded. The start-screen instructions are visible: move with arrow keys; score is time on the line; green-line departure drains health; blue squares restore health; orange squares drain it quickly. No failure message can be cited as a cause of the repeated restarts.
Evidence: gga-1:off_line:4, gameplay_failure_metrics

#### Memory

No strategic memory entries were supplied, so useful or retained memory cannot be assessed; none should be presumed.
Evidence: strategic_memory

#### Prioritized recommendations

1. Improve closed-loop line tracking: use short directional corrections based on the player's position relative to the green line, then verify the score/health response before repeating. Avoid long runs of unchanged steering until their effect is measured. (evidence: gga-1:off_line:388, gga-1:off_line:1084, input_activity, gameplay_outcome_metrics)
2. Instrument and assess action outcomes by correlating before/after screenshots with score and health changes. This is needed to distinguish helpful steering from ineffective repetition and to test whether the player is actually on the scoring line. (evidence: gameplay_outcome_metrics, current_state_metrics, objective_indicator_metrics)
3. Make restart handling faster and state-aware: confirm game-over/restart state before pressing Space, and avoid repeated restart attempts when already active. The recorded restart latencies and frequency suggest recovery overhead, but the trace does not prove it caused the low score. (evidence: start_restart_metrics, e066a509d91341d2ba7dd75d0a58775e)
4. Use the explicit hazard guidance when planning movement: prioritize staying on the green line, and only pursue blue healing squares or avoid orange squares when their positions are reliably localized. Available evidence does not establish object locations or successful pickups in this run. (evidence: gga-1:off_line:4, objective_indicator_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome attribution is effectively absent in all four games: pixel, score, health, and resource change coverage is 0%, despite physical execution being mostly confirmed. This blocks reliable script-level learning and makes screenshot-based causality claims unsafe.
- Strategic/action evidence is weakly joined: recommendation-to-execution freshness/correlation is zero across games, while screenshots are heavily omitted from request context. Improve evidence linkage and current-state visibility before drawing policy conclusions.
- Slow or unreliable strategic requests and lifecycle handling waste play time: asteroid start took 44.6 s and had four HTTP 502s; Blarglike restart took 9.0 s; Off Line restarted 12 times. These are distinct symptoms, not proof of a common causal defect.
- Script validation/schema friction is material in Blarglike and Cavebots (4 and 7 validation failures respectively); long or unconfirmed actions also appear in asteroid and Cavebots. Enforce schema and completion confirmation consistently.

### Game-specific problems

- Asteroid Capitalist: 44.6 s before confirmed start; score stayed zero through ~43 s, final normalized score 0.0868, and lives ended at one. Repeated fixed aim/movement preceded gains, but their effectiveness is unproven. [78f06821fcdb4e9ca560fcfa007310ae, health-step-161, stop-final]
- Blarglike: raw score 2, normalized 0.0011, with no evidenced descent from floor 1. Exploration consumed turns without demonstrated objective progress; one restart followed terminal state. [benchmark_score, gga-1:blarglike:844, gga-1:blarglike:1412]
- Cavebots: raw score 99/600 s (0.165 normalized); repeated digging encountered unreachable/indestructible terrain, while sampled Iron/Stone remained zero. No start/restart or victory was recorded. [gga-1:cavebots:456, gga-1:cavebots:1364, gga-1:cavebots:1984]
- Off Line: score peaked at raw 43 near 31 s then ended at 3, alongside 12 restarts. Screenshots showing the player on the line while score stayed low mean the scoring mismatch is unresolved, not attributable to a particular steering input. [gga-1:off_line:388, gga-1:off_line:1084, e066a509d91341d2ba7dd75d0a58775e]

### Transferable gameplay knowledge

- Use short-horizon closed-loop control: act briefly, inspect current state and objective/resource deltas, then continue or re-target. This is especially important for turn-costly Blarglike, spatial digging in Cavebots, and line tracking in Off Line. [gga-1:blarglike:844, gga-1:cavebots:456, gga-1:off_line:1084]
- Respect explicit game feedback as a hard constraint: stop repeating unreachable or indestructible Cavebots targets; in Blarglike, prioritize reachable nutrients/batteries and descend when battery budget allows. [gga-1:cavebots:1364, gga-1:cavebots:1684, gga-1:blarglike:844]
- Asteroid Capitalist evidence supports aiming at rival ships rather than treating asteroids as score targets; maintain fire while maneuvering, but refresh target localization and verify gains rather than reusing stale coordinates. [gga-1:asteroid_capitalist:1476, gga-1:asteroid_capitalist:1748]
- Off Line’s stated objective is time on the green line; blue squares restore health and orange squares drain it quickly. Use these as planning rules only when their locations are reliably identified. [gga-1:off_line:4]

### Script consolidation decisions

- Consolidate repeated one-direction and diagonal movement variants into parameterized directional primitives with bounded duration; keep game-specific objective actions separate. This is a cleanup opportunity, not evidence that the merged actions improve score. [script_changes, input_activity]
- For Cavebots, replace fixed-coordinate dig variants with a single feedback-gated dig action that requires a fresh target and halts on failure text; do not preserve repeated coordinate scripts that hit invalid terrain. [gga-1:cavebots:456, gga-1:cavebots:1364, script_changes]
- For Asteroid Capitalist, retain only short aim/fire and maneuver primitives; split long multi-step sequences and confirm each segment, since one dodge was unverified and long-script timing was problematic. [7cd853551cc74bcd8a28c36ddce738ca, 31ff5f86a3d549538b02416e8175ac69]
- Keep start/restart actions distinct from gameplay movement and require state confirmation; avoid interpreting direction-key restart-labelled events as confirmed restart behavior. [start_restart_metrics, e869a8d28dc241cfab5b53dfbae2d36d]

### Prioritized recommendations

- P1 — Fix per-action outcome instrumentation and joins: record before/after score, health, resources, position where available, screenshot IDs, and the recommendation/execution link. This unlocks trustworthy score optimization across every game; current attribution coverage is 0%. [gameplay_outcome_metrics, objective_indicator_metrics, recommendation_freshness_metrics]
- P2 — Remove high-cost non-gameplay time and restart churn: immediately verify start, retry only from confirmed menu/game-over states, and avoid repeated restart inputs while active. Prioritize asteroid’s 44.6 s start delay and Off Line’s 12 restarts; distinguish symptoms from causes in follow-up tests. [78f06821fcdb4e9ca560fcfa007310ae, start_restart_metrics, e066a509d91341d2ba7dd75d0a58775e]
- P3 — Replace open-loop repetition with short verified policies: nearest reachable pickup/stairs and battery budgeting in Blarglike; valid resource acquisition then generator/defenses in Cavebots; line-relative steering in Off Line; current rival-ship aiming in Asteroid Capitalist. [gga-1:blarglike:844, gga-1:cavebots:1076, gga-1:off_line:388, gga-1:asteroid_capitalist:1748]
- P4 — Improve strategic reliability: validate response schema before dispatch, refresh spatial recommendations from current screenshots, and add fallback behavior for latency/502 failures. Keep strategic advice subordinate to fast local feedback loops. [strategic_performance_metrics, gga-1:cavebots:340, 07f5beaef9854933ae615d16a0514b17]
- P5 — Consolidate redundant scripts only after measured equivalence: parameterize repeated directional primitives, preserve distinct objective-specific actions, and remove/retire variants that repeatedly target known-invalid locations. [script_changes, gga-1:cavebots:1684]

## Deterministic evidence and metrics

## asteroid_capitalist — v3315-20261223_015625-gcastarter_r01_01_asteroid_capitalist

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

- Average findings length: 73.1 words across 7 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3315-20261223_015625-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 67 change(s) across Battery: 7 increased and 60 decreased; maximum values changed in 0 reading(s); 60 change(s) overlap verified script executions. Progress attribution: 7 passive, 55 action-associated, and 5 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 82.5 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3315-20261223_015625-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 9 change(s) across Energy: 9 increased and 0 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 0 passive, 7 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 86.6 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3315-20261223_015625-gcastarter_r01_04_off_line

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
| asteroid_capitalist | 44.64s | N/A | 44.64s | 1 | 0 |
| blarglike | 1.39s | 8.96s | 5.18s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.81s | 3.67s | 3.45s | 13 | 1 |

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
| asteroid_capitalist | 54/55 (98.2%) | 0/55 (0.0%) | 0/55 (0.0%) | 0/55 (0.0%) | 0/55 (0.0%) | 18/55 (32.7%) |
| blarglike | 85/85 (100.0%) | 0/85 (0.0%) | 0/85 (0.0%) | 0/85 (0.0%) | 0/85 (0.0%) | 39/85 (45.9%) |
| cavebots | 60/68 (88.2%) | 0/68 (0.0%) | 0/68 (0.0%) | 0/68 (0.0%) | 0/68 (0.0%) | 34/68 (50.0%) |
| off_line | 181/181 (100.0%) | 0/181 (0.0%) | 0/181 (0.0%) | 0/181 (0.0%) | 0/181 (0.0%) | 172/181 (95.0%) |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.0642 | 10.3452 | 10.3452 | 11 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.2190 | 10.5117 | 10.5117 | 15 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0404 | 10.4298 | 10.4298 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 6.9151 | 10.0087 | 10.0087 | 14 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
