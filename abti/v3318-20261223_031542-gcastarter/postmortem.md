# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score was $0 through 9.8s, reached $530 by 57.8s, then a life-loss/reset is strongly indicated by score dropping to 0 at 66.8s; the run ended at $480 (normalized 0.092). Long idle at 66.2–67.8s and many repeated fixed aim/movement actions left gaps in productive play. Action outcomes are not comprehensively classified: 0/32 eligible executions assessed, so ineffective individual actions cannot generally be confirmed. Effective-pattern evidence is mixed: targeted firing at upper-right [0.8,0.2] correlated with +$315 across its execution window; upward firing correlated with +$495, but individual causality is unproven. Static/poorly updated targeting and long movement-fire sequences had little or no correlated gain in some windows.
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:560, gga-1:asteroid_capitalist:1156, gga-1:asteroid_capitalist:1280, gga-1:asteroid_capitalist:1996, 0d07edd9ea1e4afc87f4a8fb1e755d94, dc54c15c2ea544209416f0d9af169d15, 533d63d60f6747df89303eb981ffd279

#### Recovery

One start and one restart were confirmed. Start averaged 5.87s and restart 3.81s. Restart was successful in returning to play, but it followed a score collapse/reset after the first phase; the second phase recovered score to $480 by run end. Health/life loss is not directly measured, so the exact failure cause and remaining lives are uncertain.
Evidence: 9dc89f6f19fd43c5b187d7cc10699c90, e56240be934a4cde8f668c11ac54c29e, gga-1:asteroid_capitalist:1208, gga-1:asteroid_capitalist:1476, gga-1:asteroid_capitalist:1996

#### Execution

Physical inputs were mostly verified (45 completed steps; 2 rejected scripts, aim_and_fire and fly_down_fire; no execution failures). However, long strategic holds frequently remained pending/unconfirmed and were truncated relative to requested durations, including the final 10s aim/fire hold (only 600ms actual recorded in the step summary). This weakens feedback and leaves final outcome attribution uncertain. One failed strategic request reported HTTP 502 Bad Gateway; no game failure messages were detected.
Evidence: aim_and_fire, fly_down_fire, bc08f0162f484f6394ea0406b8e7ede6, 8fb89fcb3995409bb9aed562d4dbf7b5, 2a71304206d94308acd6597ca3744748

#### Strategic LLM

Recommendations correctly recognized the goal, mouse aim/fire, and enemy clusters, and the first targeted-fire plan preceded a large score increase. But recommendation value was reduced by 6.45s mean latency, stale spatial advice (3/4 correlated executions), repeated generic directions, and weak use of outcome history: one memory said earlier firing had zero score despite score gains in the trace. It recommended long fixed holds and movement toward guessed enemy positions; contributions are correlated, not proven causal. One response failed with 502.
Evidence: c8a4dc1250324d5aa64ca37a747d197e, e572ec7666c641528638cba0a24c7d2b, 700d361e365c4af3970f059f4f0b2c01, 83d4240d40884d8fa4f0d28747fc0cf9, 2a71304206d94308acd6597ca3744748

#### OCR

OCR reliably surfaced the menu instructions to aim/shoot with mouse, move with WASD/arrows, and click Play; game HUD score was often readable but OCR was noisy for enemy/life indicators. No failure messages were detected; 2,144 OCR text regions remained unclassified, so failure-text conclusions beyond the detector are uncertain.
Evidence: gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:1292, gga-1:asteroid_capitalist:1996

#### Memory

Strategic memory retained useful scene summaries and execution history, including score, enemy positions, and controls. However, some findings were stale or contradictory (e.g., claiming score 0 or six lives despite nearby score/life evidence), and spatial screenshots were unavailable for several later requests. Retained memory is therefore useful as context, but should not be trusted without refreshing against the latest frame and score.
Evidence: c8a4dc1250324d5aa64ca37a747d197e, e572ec7666c641528638cba0a24c7d2b, 700d361e365c4af3970f059f4f0b2c01, 83d4240d40884d8fa4f0d28747fc0cf9

#### Prioritized recommendations

1. Refresh scene/score immediately before each spatial recommendation and keep aim-fire bursts short; the 3/4 recommendations were spatially stale and the observed score collapsed to 0 after the first high-score phase. (evidence: gga-1:asteroid_capitalist:560, gga-1:asteroid_capitalist:1208, gga-1:asteroid_capitalist:1476, recommendation_freshness_metrics)
2. Replace long fixed-direction holds with frequent feedback-driven aim updates and verified short fire actions. Preserve the promising enemy-targeted firing pattern, but do not assume its score jump proves causality. (evidence: 0d07edd9ea1e4afc87f4a8fb1e755d94, dc54c15c2ea544209416f0d9af169d15, 533d63d60f6747df89303eb981ffd279, bc08f0162f484f6394ea0406b8e7ede6)
3. Use OCR/HUD state to detect lives and reset/menu transitions, then restart promptly and resume a high-yield firing policy; current state telemetry has no health/resource values and detected no failure messages. (evidence: gga-1:asteroid_capitalist:1208, gga-1:asteroid_capitalist:1476, 9dc89f6f19fd43c5b187d7cc10699c90)
4. Reduce strategic response delay and handle transient 502 failures with a fallback policy so the agent does not wait several seconds or lose a decision cycle. (evidence: strategic_llm, 2a71304206d94308acd6597ca3744748)

### blarglike

**Status:** complete

#### Gameplay

Score stayed at 1 (normalized 0) for nearly the entire run. On Floor 1, nutrients remained 1 and no descent was recorded. Battery fell to 0 around 26s, then later replenished to 41, but the run still ended at score 1 with battery 9. Deterministic outcome assessment is absent (0/88 assessed), so action effectiveness is mostly uncertain. Evidence shows some resource-efficient inputs and a battery pickup, but also costly wandering/repetition without score gain.
Evidence: gga-1:blarglike:1988, gga-1:blarglike:520, gga-1:blarglike:964, gga-1:blarglike:1976, gga-1:blarglike:1260, gga-1:blarglike:1380

#### Recovery

Start and restart both confirmed. Start averaged 1.46s; restart averaged 10.37s. Restart was effective in reaching a second active run, but delayed. After battery hit 0, the agent continued issuing moves; one later action coincided with battery rising from 0 to 41, consistent with recovery/restart activity, but causality is not certain from the trace alone. No explicit failure message was detected in the failure-message metrics.
Evidence: e763b7191d2d4091b43005916a87942d, 5244d4a0c9634c8b9a8101984acdb665, 6a624cb56f8c4ad0b037d812f654044e, gga-1:blarglike:520, gga-1:blarglike:628

#### Execution

Physical execution was reliable overall (97 completed verified steps; no execution failures), but four direct directional scripts were rejected at validation. Effective pattern: a diagonal CPU input coincided with battery rising 26→50, and another action with 0→41; these suggest pickups/recovery but exact causal attribution is uncertain. Ineffective pattern: repeated single-direction presses and long directional streaks while score/nutrients stayed flat; many moves likely spent battery without demonstrable progress. Several action batches exceeded requested duration or remained pending/unconfirmed, making some outcomes uncertain.
Evidence: 00e66b9e1ab94de2860a8646dcf487db, 544e61dd9dd94742be1881a80e281e8c, 6a624cb56f8c4ad0b037d812f654044e, eed8a0e84e7547da87c7fcab0036d3b0, script_execution, gga-1:blarglike:1380

#### Strategic LLM

Strategic guidance correctly identified the score formula, resource types, and need to prioritize flowers/batteries then stairs. Contribution was poor: recommendations repeatedly prescribed generic exploration/collection despite critical battery, stale or unavailable screenshots, and no verified descent. Strategic requests had 15 responses across 16 requests; mean latency was 6.45s. Recommendation-to-execution delay was substantial (median 31.1s source-to-execution), undermining time-sensitive spatial advice. The recommendation’s benefit cannot be assigned to specific actions with confidence.
Evidence: 3db392e5f4994d2d9c8e2659a9c64bd4, cb1dcb2a126e4c869148776035f41923, 44602a31bde946be9ac42e449703a3a2, d3be2c96891543b1a118775356a9f1e0

#### OCR

OCR captured battery/nutrient/score indicators, including Battery:0/50, but text recognition was noisy for map contents and failed-message classification: 2,348 recognized text regions, zero strategically classified messages, and all awaiting assessment. Do not treat noisy fragments as confirmed instructions or failure messages. Targeted indicator reads support a persistent score of 1 and nutrient count of 1.
Evidence: gga-1:blarglike:628, gga-1:blarglike:796, gga-1:blarglike:1988

#### Memory

Retained memory usefully recorded mechanics, score formula, resource priorities, and map landmarks. However, later findings carried forward stale/conflicting player locations and resource positions, and repeated the same generic strategy without adapting to the observed low battery or flat score. Useful mechanics knowledge was retained; spatial memory usefulness is uncertain and likely degraded by stale coordinates.
Evidence: 3db392e5f4994d2d9c8e2659a9c64bd4, cb1dcb2a126e4c869148776035f41923, 83db8be5abdd491f83214b2cdcfc0ea8, d3be2c96891543b1a118775356a9f1e0

#### Prioritized recommendations

1. Replace directional wandering with a receding-horizon route planner: use current position and visible map to target the nearest confirmed flower/battery, avoid revisiting tiles or bumping walls, and explicitly route to stairs before the battery budget is exhausted. Verify pickup/score/resource changes after each short route segment. (evidence: gga-1:blarglike:520, gga-1:blarglike:1380, gga-1:blarglike:1988, gga-1:blarglike:1260)
2. Make strategic guidance fresh and executable: shorten the recommendation-to-action delay, request updated state before acting on spatial advice, and stop/replan when battery is critical or a pickup fails to register. (evidence: 3db392e5f4994d2d9c8e2659a9c64bd4, 44602a31bde946be9ac42e449703a3a2, d3be2c96891543b1a118775356a9f1e0)
3. Improve OCR/state parsing for player position, item symbols, battery, floor, and terminal text; use parsed indicator deltas to confirm pickups and classify failure/success messages instead of leaving all regions unassessed. (evidence: gga-1:blarglike:628, gga-1:blarglike:1988, gga-1:blarglike:4)
4. Tighten script validation and input cadence: replace rejected direction scripts with valid one-step actions and wait for animation completion before issuing the next move; avoid long repeated-key chunks unless movement is verified. (evidence: move_up, move_down, move_left, move_right, eed8a0e84e7547da87c7fcab0036d3b0, explore_down)

### cavebots

**Status:** complete

#### Gameplay

Score was 99 s (0.165 normalized) of the 600 s maximum; no mutant-base victory is evidenced. Play remained mostly setup/exploration: the tunnel was not advanced into a reliable economy or defense, and Iron stayed at 0 while Stone reached 1. Many repeated clicks targeted invalid/unreachable terrain; later actions moved the Core into the forest, but no defenses or factories are evidenced. Pixel changes alone do not establish success.
Evidence: gga-1:cavebots:4, gga-1:cavebots:620, gga-1:cavebots:776, gga-1:cavebots:1160, gga-1:cavebots:1340, gga-1:cavebots:1612, gga-1:cavebots:1988

#### Recovery

Start/restart metrics report zero starts and zero restarts; the trace therefore does not show a verified PLAY battle start or any defeat-and-restart cycle. Although the score clock reached 99 s, how that reconciles with the reported start metrics is uncertain. No recovery after defeat is evidenced.
Evidence: start_restart_metrics, benchmark_score, score_progression

#### Execution

Inputs were largely physically completed, but completion is not proof of in-game success. Ten scripts were rejected in validation; no execution failures were recorded. Repeated blind clicks were wasteful: 20 clicks in one burst and further 12- and 9-click bursts. The trace includes repeated “can't dig here” feedback and an “Outer block (indestructible)” tooltip. More productive patterns were navigating to the forest and right-clicking to move the Core; screenshots show the Core in the forest later. Digging for resources produced only Stone 1 and no Iron. A Q generator command executed, but its successful placement is unverified. A final dig command remained pending.
Evidence: metrics.trace_metrics.script_execution, metrics.trace_metrics.input_activity, gameplay_failure_metrics, gga-1:cavebots:776, gga-1:cavebots:1340, gga-1:cavebots:1612, gga-1:cavebots:1884, gga-1:cavebots:1988

#### Strategic LLM

The strategic calls had useful mechanics observations—especially identifying the indestructible boundary and the forest right-click move hint—but recommendations repeatedly relied on stale spatial context (16 stale, 1 uncertain, 6 non-spatial). Source-to-execution delay averaged 21.2 s, with a 33.9 s p95; several dig/move actions therefore targeted old positions. Plans often repeated failed digging or scrolling and did not turn resource gathering into verified building or defense. One of 12 requests was unanswered; response latency averaged 7.24 s. Overall contribution to score appears limited, though action causality is not established.
Evidence: strategic_performance_metrics, recommendation_freshness_metrics, strategic_requests, strategic_memory, script_changes

#### OCR

OCR repeatedly captured actionable instructions and errors: “Hover over things to get contextual hints,” “Unreachable block,” “Error: can't dig here,” “Outer block (indestructible),” and “Forest area >> RMB to move here.” However, the summary says 1,380 OCR-recognized messages were awaiting strategic assessment and none were strategically classified. This indicates the useful text was not reliably converted into timely control decisions; repeated OCR text is not itself evidence of repeated distinct failures.
Evidence: gameplay_failure_metrics, gga-1:cavebots:96, gga-1:cavebots:508, gga-1:cavebots:776, gga-1:cavebots:1340

#### Memory

Useful retained findings included the dig adjacency constraint, indestructible outer blocks, and the forest right-click move instruction. But memory quality degraded: later findings contradicted earlier spatial interpretations, sometimes treated forest as a resource route without evidence of Iron, and continued stale coordinates. Persistent memory should retain verified mechanics and outcomes, not unverified spatial claims or causal conclusions from visual changes.
Evidence: strategic_memory, gga-1:cavebots:776, gga-1:cavebots:1340, gga-1:cavebots:1612, gga-1:cavebots:1988

#### Prioritized recommendations

1. At episode start, verify the PLAY transition and battle state, then automate OK→PLAY after defeat; do not spend the run in pre-battle setup. Confirm the battle clock is active before planning. (evidence: start_restart_metrics, game_context, benchmark_score)
2. Replace repeated fixed-coordinate digging with a short observe–hover–act–verify loop: dig only adjacent diggable blocks, stop immediately on “can't dig here” or “indestructible,” and refresh the view after camera/Core movement. (evidence: gameplay_failure_metrics, gga-1:cavebots:776, recommendation_freshness_metrics)
3. Use the explicit forest move hint only after confirming the Core and target location, then verify movement and gather needed resources; prioritize a working generator and east-facing turret/bot-factory defense rather than prolonged scrolling or speculative digging. (evidence: gga-1:cavebots:1340, gga-1:cavebots:1612, gga-1:cavebots:1884, game_context)
4. Shorten strategic feedback loops and discard stale spatial scripts. Responses took about 7.2 s on average and execution lag averaged 21.2 s; recompute coordinates from the latest screenshot before each spatial action. (evidence: strategic_performance_metrics, recommendation_freshness_metrics)
5. Prioritize high-value OCR: classify and act on actionable mechanic/error text while filtering repeated HUD text and low-confidence glyph noise; retain only verified instructions and outcomes in memory. (evidence: gameplay_failure_metrics, strategic_memory)

### off_line

**Status:** complete

#### Gameplay

Very low final normalized score (0.0551); run shows repeated short-lived score gains followed by resets. The objective is to remain on the green line; the trace cannot reliably attribute individual score changes to actions, so action effectiveness remains uncertain. Screenshots show active play with blue/orange hazards and several title/restart screens.
Evidence: gga-1:off_line:212, gga-1:off_line:720, gga-1:off_line:1140, gga-1:off_line:1424, gga-1:off_line:1728, gga-1:off_line:1996

#### Recovery

One start and 13 restart opportunities; 14 confirmed and one late restart remained unconfirmed at trace end. Initial start averaged 0.81 s; restarts averaged 3.35 s, with one taking 6.15 s. Repeated recovery consumed substantial time, though whether each was necessary is not established.
Evidence: 571babeecb234fe5b3dea79744f7dee5, 304804658533415eb4bd6951e8224365, fca4b6931c1641239b28d6045a490786

#### Execution

No validation or execution failures; 188 steps completed and one was pending. Inputs were mostly short 200 ms directional holds, often repeated in identical batches (notably right and down-left); long repetitions merit visual-result checks, but the evidence does not prove those actions caused deaths or score drops. Three 1.4–2.2 s intervals had no input while state review was warranted.
Evidence: 007ce9cf6409430ea062e930b8aad37e, 9de61a0db0ab47f58bbc102a94790abd, f25688740a544973b6185ea2c7fbf094, input_activity

#### Strategic LLM

16 requests, 9 responses, 15 terminal, one unanswered; no failures/timeouts or findings. No strategic requests, recommendations, or correlated executions are supplied, so recommendation quality and contribution cannot be assessed. One request interval was slightly delayed (~10.002 s); latency mean was ~1.67 s.
Evidence: strategic_llm, delayed_requests

#### OCR

Game instructions clearly state: stay on the green line to avoid health drain, avoid orange squares, collect blue squares for health, and use arrow keys; score is time on the line. No failure messages were detected. OCR produced many repeated instruction/UI reads and some noisy glyphs; these are not distinct failure messages.
Evidence: gga-1:off_line:4, gga-1:off_line:1996, gameplay_failure_metrics

#### Memory

No strategic memory entries or retained-memory records were supplied; usefulness or retention is unknown.
Evidence: strategic_memory, evidence_omissions

#### Prioritized recommendations

1. Replace repeated blind directional batches with frequent visual checks and closed-loop steering to keep the player on the green line; bias toward survival rather than speculative pickup collection. (evidence: gga-1:off_line:212, gga-1:off_line:720, repeated_action_candidates_requiring_visual_result_check)
2. After each confirmed death, restart promptly and verify the game is active; reduce the 3.35 s average recovery delay and avoid unconfirmed end-of-run starts. (evidence: start_restart_metrics, fca4b6931c1641239b28d6045a490786)
3. Add outcome instrumentation for score/health changes and before/after action evidence, then tune steering from measured results; current action effectiveness is unassessed (0/124). (evidence: gameplay_outcome_metrics, objective_indicator_metrics)
4. Ensure strategic responses are harvested and correlated to execution; one request went unanswered and no recommendation-to-action linkage is available. (evidence: strategic_llm, recommendation_freshness_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Close the action-to-observation loop: many runs have high physical execution coverage but weak outcome evidence (asteroid pixel/score changes only 74%/53%; blarglike and CaveBots report zero executions assessed; Off Line reports zero assessed). Treat completed input as delivery, not gameplay success. [gga-1:asteroid_capitalist:1996; gga-1:blarglike:1988; gga-1:cavebots:1988; gga-1:off_line:1996]
- Spatial recommendations are routinely stale before execution: asteroid 3/4 and CaveBots 16 recommendations were stale; Blarglike’s median source-to-execution delay was 31.1 s. Refresh state and cancel/replan queued spatial actions rather than executing them in batches. [recommendation_freshness_metrics; 44602a31bde946be9ac42e449703a3a2; strategic_performance_metrics]
- Input/script lifecycle needs stricter accounting: validation rejections occurred in asteroid (2), Blarglike (4), and CaveBots (10); several final or long actions remained pending/unconfirmed. Preserve confirmed execution status separately from requested intent and avoid treating pending work as completed. [aim_and_fire; fly_down_fire; move_up; move_down; move_left; move_right; 4d6d1026efb74b8295fc257f2360f77b]
- OCR is collected but poorly triaged: thousands of regions in asteroid, Blarglike, and CaveBots remained strategically unclassified, including actionable errors/instructions. Deduplicate HUD text and elevate state-changing instructions/errors; do not classify noisy fragments as facts. [gga-1:asteroid_capitalist:1280; gga-1:blarglike:628; gga-1:cavebots:460; gameplay_failure_metrics]

### Game-specific problems

- Asteroid Capitalist: low normalized score (0.092); a large first-phase rise to 530 is followed by score reset to 0 and only 480 at finish. No health telemetry establishes why. Static aim/movement sequences and delayed, stale advice make the productive pattern hard to sustain; cited score-action associations are correlational, not causal. [benchmark_score; gga-1:asteroid_capitalist:560; gga-1:asteroid_capitalist:1996; recommendation_freshness_metrics]
- Blarglike: score remained 1 (normalized 0), with nutrients at 1 and no evidenced descent. Battery depletion/recovery and repeated wandering did not translate into progress; the run needs route planning around confirmed resources and stairs, not generic directional exploration. [benchmark_score; gga-1:blarglike:520; gga-1:blarglike:1988; recommendation_freshness_metrics]
- CaveBots: score 99/600 seconds (0.165 normalized), no evidenced victory, and resources remained inadequate for an established economy/defense. Repeated invalid digging and speculative construction consumed actions; start/battle-state metrics also conflict with the score clock, so battle initiation needs verification. [benchmark_score; gga-1:cavebots:460; gga-1:cavebots:1124; gga-1:cavebots:1612; start_restart_metrics]
- Off Line: final normalized score 0.055 with repeated short-lived gains/resets and 13 restart opportunities. Survival requires keeping the player on the green line and avoiding orange hazards; repeated directional batches lack outcome attribution, and no strategic recommendation-to-action linkage was supplied. [benchmark_score; gga-1:off_line:4; gga-1:off_line:1996; start_restart_metrics]

### Transferable gameplay knowledge

- Use the most reliable explicit instruction first, then verify it against current state: mouse aim/fire and movement controls in Asteroid Capitalist; resource/stair objectives in Blarglike; hover hints, adjacency constraints, indestructible blocks, and forest right-click movement in CaveBots; green-line survival, orange-hazard avoidance, and blue health pickups in Off Line. [gga-1:asteroid_capitalist:1280; gga-1:blarglike:796; gga-1:cavebots:776; gga-1:cavebots:1340; gga-1:off_line:4]
- Short, confirmed actions plus fresh state are more reusable than long scripts or stale coordinates. Reuse mechanics and controls across runs, but treat locations, targets, and action outcomes as ephemeral until re-observed. [recommendation_freshness_metrics; script_execution; strategic_memory]
- Resource/survival indicators should govern policy: battery is a hard constraint in Blarglike, energy/resources constrain CaveBots, and health/life state matters in Off Line and Asteroid Capitalist. When telemetry is missing, mark the cause uncertain rather than inferring it from score or pixels alone. [gga-1:blarglike:628; gga-1:cavebots:1852; gga-1:off_line:4; score_and_resources]

### Script consolidation decisions

- Replace direction-name variants and repeated fixed-coordinate scripts with a small parameterized action library: one-step directional movement, short fire/aim, click/hover, and verified recovery/start actions. Keep per-game controls and semantics separate; do not merge unlike actions. [script_changes; move_up; move_up_1; aim-fire-hold; aim_fire_hold]
- Retire rejected scripts and gate registration on schema validation. In CaveBots, consolidate near-duplicate dig coordinates only as a generic ‘dig current adjacent target’ primitive with fresh hover/context; never preserve stale coordinates as reusable strategy. [move_up; move_down; dig_right_1; dig_right_2; dig_right_3; gga-1:cavebots:460]
- Do not promote fixed-duration holds solely because they were selected often. Cap action chunks, confirm actual hold duration, then choose continuation from measured score/resource/state delta. [bc08f0162f484f6394ea0406b8e7ede6; 8fb89fcb3995409bb9aed562d4dbf7b5; fca4b6931c1641239b28d6045a490786]

### Prioritized recommendations

- P1 — Implement a universal short observe→act→verify→replan loop with outcome telemetry and explicit pending/completed handling. This directly addresses the cross-game gap between physical input completion and demonstrated progress. [measurement_coverage; gameplay_outcome_metrics; script_execution_counts]
- P2 — Add game-specific high-yield policies: Asteroid Capitalist, refresh target and sustain short verified firing while detecting/resetting after life loss; Blarglike, route to confirmed battery/score resources then stairs within battery budget; CaveBots, verify PLAY/battle state, dig only adjacent diggable tiles, then establish resource production/defense; Off Line, prioritize line-following and hazard avoidance over pickups. [benchmark_score; gga-1:asteroid_capitalist:560; gga-1:blarglike:1988; gga-1:cavebots:776; gga-1:off_line:4]
- P3 — Reduce recommendation age: avoid queued batches from one screenshot, refresh before spatial actions, and use a fast fallback policy during slow or failed LLM calls. This is especially score-relevant in Blarglike and CaveBots, where execution lags are tens of seconds. [recommendation_freshness_metrics; 2a71304206d94308acd6597ca3744748; strategic_request_counts]
- P4 — Make OCR/action validation selective and actionable: parse score, health/resources, position/floor, and terminal state; immediately stop/replan on explicit errors such as ‘can't dig here’; filter repeated instructions and low-confidence glyphs. [gga-1:cavebots:460; gga-1:blarglike:628; gga-1:off_line:4; gameplay_failure_metrics]
- P5 — Consolidate script variants only after matched short-run comparisons with deterministic score/resource deltas. Preserve verified controls and mechanics as transferable knowledge; do not promote pixel changes or coincident score gains as causal proof. [script_changes; benchmark_score; game_assessments]

## Deterministic evidence and metrics

## asteroid_capitalist — v3318-20261223_031542-gcastarter_r01_01_asteroid_capitalist

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 2144; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2144.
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

- Average findings length: 76.7 words across 9 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3318-20261223_031542-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 68 change(s) across Battery: 6 increased and 62 decreased; maximum values changed in 2 reading(s); 60 change(s) overlap verified script executions. Progress attribution: 8 passive, 51 action-associated, and 9 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 2348; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 2348.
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

- Average findings length: 84.2 words across 13 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3318-20261223_031542-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 10 change(s) across Energy: 9 increased and 1 decreased; maximum values changed in 0 reading(s); 9 change(s) overlap verified script executions. Progress attribution: 1 passive, 6 action-associated, and 3 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

OCR text regions: 1380; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1380.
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

- Average findings length: 94.1 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3318-20261223_031542-gcastarter_r01_04_off_line

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

No valid resource indicator changes were logged.

### Gameplay failure messages

OCR text regions: 1767; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 1767.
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
| asteroid_capitalist | 5.87s | 3.81s | 4.84s | 2 | 0 |
| blarglike | 1.46s | 10.37s | 5.92s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.81s | 3.35s | 3.17s | 14 | 1 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 183 | 142 | 0 | 0 | 0 |
| blarglike | 219 | 137 | 418 | 0 | 0 |
| cavebots | 180 | 0 | 156 | 0 | 0 |
| off_line | 380 | 0 | 0 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| asteroid_capitalist | 0/32 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| blarglike | 0/88 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| cavebots | 0/72 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |
| off_line | 0/124 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 41/43 (95.3%) | 32/43 (74.4%) | 23/43 (53.5%) | 0/43 (0.0%) | 0/43 (0.0%) | 22/43 (51.2%) |
| blarglike | 97/98 (99.0%) | 88/98 (89.8%) | 58/98 (59.2%) | 0/98 (0.0%) | 83/98 (84.7%) | 46/98 (46.9%) |
| cavebots | 74/75 (98.7%) | 72/75 (96.0%) | 0/75 (0.0%) | 63/75 (84.0%) | 0/75 (0.0%) | 31/75 (41.3%) |
| off_line | 184/189 (97.4%) | 124/189 (65.6%) | 0/189 (0.0%) | 0/189 (0.0%) | 0/189 (0.0%) | 182/189 (96.3%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 32 | 0 | 0 | 0 | 0 | 0 | 0/32 |
| blarglike | 88 | 0 | 0 | 0 | 0 | 0 | 0/88 |
| cavebots | 72 | 0 | 0 | 0 | 0 | 0 | 0/72 |
| off_line | 124 | 0 | 0 | 0 | 0 | 0 | 0/124 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| asteroid_capitalist | 4 | 6.20s / 7.00s | 15.47s / 22.26s | 21.57s / 29.26s | N/A |
| blarglike | 24 | 4.20s / 5.00s | 26.89s / 49.20s | 31.09s / 54.20s | N/A |
| cavebots | 23 | 5.80s / 6.80s | 16.07s / 28.13s | 21.22s / 33.93s | N/A |
| off_line | 0 | N/A | N/A | N/A | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| asteroid_capitalist | 0 | 3 | 1 |
| blarglike | 0 | 0 | 0 |
| cavebots | 0 | 16 | 1 |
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
| asteroid_capitalist | Strategic screenshot preparation (P01) | 0.0278 | 0.0320 | 0.0320 | 11 |
| asteroid_capitalist | Strategic prompt construction (P02) | 0.0031 | 0.0052 | 0.0052 | 11 |
| asteroid_capitalist | Scheduled to inference submission (P03) | 0.0315 | 0.0354 | 0.0354 | 11 |
| asteroid_capitalist | OCR result processing in gameplay callback (P04) | 0.0002 | 0.0007 | 0.0038 | 183 |
| asteroid_capitalist | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| asteroid_capitalist | Gameplay callback duration (P06) | 0.2330 | 0.5794 | 0.9218 | 183 |
| asteroid_capitalist | Event loop scheduling delay (P07) | 0.0952 | 0.4026 | 0.4026 | 11 |
| asteroid_capitalist | Debug writer queue backlog (P08) | 2.0000 | 4.0000 | 5.0000 | 183 |
| asteroid_capitalist | Debug writer processing duration (P08_processing_duration) | 0.0005 | 0.0022 | 0.0061 | 183 |
| asteroid_capitalist | Strategic request interval (P09) | 10.1251 | 10.4336 | 10.4336 | 10 |
| asteroid_capitalist | Strategic inference duration (P10) | 7.0557 | 8.3310 | 8.3310 | 11 |
| asteroid_capitalist | Total strategic request duration (P11) | 7.0901 | 8.3621 | 8.3621 | 11 |
| asteroid_capitalist | Agent/OCR worker CPU utilization (P12) | 130.0124 | 174.8270 | 222.0249 | 351 |
| asteroid_capitalist | Agent process CPU utilization (P12_agent_process) | 101.7034 | 139.4599 | 222.0249 | 183 |
| asteroid_capitalist | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 149.1196 | 185.3984 | 218.3047 | 168 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 9 | 9 |
| asteroid_capitalist | Delayed `9bf26a46ef4742f38094916cb74ea864`: 10.434s vs 10.000s | N/A | N/A | P01=0.0236, P02=0.0052, P03=0.0303, P04=0.0002, P05=0.0000, P06=0.4749, P07=0.4026, P08=3.0000, P08_processing_duration=0.0009, P09=10.4336, P10=7.5248, P11=7.5551, P12=139.6963, P12_agent_process=102.1393, P12_ppocr_worker_process=139.6963 | 1 |
| asteroid_capitalist | Delayed `1fa3634fb8224ddfb01d37f2311417d2`: 10.272s vs 10.000s | N/A | N/A | P01=0.0256, P02=0.0052, P03=0.0313, P04=0.0002, P05=0.0000, P06=0.3184, P07=0.2396, P08=3.0000, P08_processing_duration=0.0003, P09=10.2716, P10=5.8300, P11=5.8613, P12=187.4338, P12_agent_process=100.6445, P12_ppocr_worker_process=187.4338 | 1 |
| asteroid_capitalist | Delayed `d86db6abbe1248ba9e7f73d22b1d7026`: 10.271s vs 10.000s | N/A | N/A | P01=0.0278, P02=0.0027, P03=0.0311, P04=0.0002, P05=0.0000, P06=0.2397, P07=0.2394, P08=3.0000, P08_processing_duration=0.0005, P09=10.2709, P10=8.3310, P11=8.3621, P12=185.3984, P12_agent_process=100.3790, P12_ppocr_worker_process=185.3984 | 1 |
| asteroid_capitalist | Delayed `47076b428d2249b6a0208e07a901b70a`: 10.178s vs 10.000s | N/A | N/A | P01=0.0257, P02=0.0051, P03=0.0319, P04=0.0002, P05=0.0000, P06=0.2135, P07=0.1452, P08=2.0000, P08_processing_duration=0.0005, P09=10.1777, P10=7.4790, P11=7.5110, P12=143.2789, P12_agent_process=117.8727, P12_ppocr_worker_process=143.2789 | 1 |
| asteroid_capitalist | Delayed `e572ec7666c641528638cba0a24c7d2b`: 10.133s vs 10.000s | N/A | N/A | P01=0.0252, P02=0.0031, P03=0.0288, P04=0.0003, P05=0.0000, P06=0.1136, P07=0.1035, P08=1.0000, P08_processing_duration=0.0004, P09=10.1331, P10=7.8843, P11=7.9131, P12=136.2571, P12_agent_process=100.8136, P12_ppocr_worker_process=136.2571 | 1 |
| asteroid_capitalist | Delayed `700d361e365c4af3970f059f4f0b2c01`: 10.117s vs 10.000s | N/A | N/A | P01=0.0305, P02=0.0042, P03=0.0354, P04=0.0002, P05=0.0000, P06=0.2330, P07=0.0810, P08=3.0000, P08_processing_duration=0.0003, P09=10.1171, P10=6.5933, P11=6.6287, P12=151.9324, P12_agent_process=100.6010, P12_ppocr_worker_process=151.9324 | 1 |
| asteroid_capitalist | Delayed `c8a4dc1250324d5aa64ca37a747d197e`: 10.094s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0025, P03=0.0344, P04=0.0003, P05=0.0000, P06=0.1221, P07=0.0952, P08=1.0000, P08_processing_duration=0.0005, P09=10.0942, P10=7.0557, P11=7.0901, P12=147.7392, P12_agent_process=215.9946, P12_ppocr_worker_process=147.7392 | 1 |
| asteroid_capitalist | Delayed `83d4240d40884d8fa4f0d28747fc0cf9`: 10.071s vs 10.000s | N/A | N/A | P01=0.0289, P02=0.0021, P03=0.0315, P04=0.0002, P05=0.0000, P06=0.2360, P07=0.0735, P08=3.0000, P08_processing_duration=0.0006, P09=10.0710, P10=6.0502, P11=6.0817, P12=148.4147, P12_agent_process=100.8052, P12_ppocr_worker_process=148.4147 | 1 |
| asteroid_capitalist | Delayed `e22add1aa82c425a99ba8bea5ef7b1c4`: 10.036s vs 10.000s | N/A | N/A | P01=0.0297, P02=0.0031, P03=0.0332, P04=0.0002, P05=0.0000, P06=0.1780, P07=0.0019, P08=3.0000, P08_processing_duration=0.0008, P09=10.0358, P10=7.7308, P11=7.7641, P12=170.4638, P12_agent_process=102.1320, P12_ppocr_worker_process=170.4638 | 1 |
| blarglike | Strategic screenshot preparation (P01) | 0.0332 | 0.0353 | 0.0353 | 16 |
| blarglike | Strategic prompt construction (P02) | 0.0032 | 0.0042 | 0.0042 | 16 |
| blarglike | Scheduled to inference submission (P03) | 0.0369 | 0.0381 | 0.0381 | 16 |
| blarglike | OCR result processing in gameplay callback (P04) | 0.0003 | 0.0009 | 0.0025 | 219 |
| blarglike | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 15 |
| blarglike | Gameplay callback duration (P06) | 0.2008 | 0.8232 | 0.8976 | 219 |
| blarglike | Event loop scheduling delay (P07) | 0.0012 | 0.4552 | 0.4552 | 16 |
| blarglike | Debug writer queue backlog (P08) | 3.0000 | 4.0000 | 4.0000 | 219 |
| blarglike | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0025 | 0.0049 | 219 |
| blarglike | Strategic request interval (P09) | 10.0386 | 10.4936 | 10.4936 | 15 |
| blarglike | Strategic inference duration (P10) | 7.0978 | 7.8432 | 7.8432 | 16 |
| blarglike | Total strategic request duration (P11) | 7.1338 | 7.8813 | 7.8813 | 16 |
| blarglike | Agent/OCR worker CPU utilization (P12) | 135.1051 | 193.0285 | 221.3296 | 423 |
| blarglike | Agent process CPU utilization (P12_agent_process) | 101.6792 | 158.3264 | 204.4772 | 219 |
| blarglike | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 162.6681 | 199.1797 | 221.3296 | 204 |
| blarglike | Delayed strategic requests | N/A | N/A | 13 | 13 |
| blarglike | Delayed `cb1dcb2a126e4c869148776035f41923`: 10.494s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0035, P03=0.0369, P04=0.0003, P05=0.0000, P06=0.4745, P07=0.4552, P08=4.0000, P08_processing_duration=0.0005, P09=10.4936, P10=6.4101, P11=6.4470, P12=170.5983, P12_agent_process=115.3213, P12_ppocr_worker_process=170.5983 | 1 |
| blarglike | Delayed `04581020b7014b38911cae8e2a662ab0`: 10.285s vs 10.000s | N/A | N/A | P01=0.0345, P02=0.0031, P03=0.0379, P04=0.0002, P05=0.0000, P06=0.4989, P07=0.2470, P08=3.0000, P08_processing_duration=0.0004, P09=10.2854, P10=7.6911, P11=7.7289, P12=221.3296, P12_agent_process=100.1629, P12_ppocr_worker_process=221.3296 | 1 |
| blarglike | Delayed `bfab6423d6fd49fa8718ee4b1a3d425e`: 10.250s vs 10.000s | N/A | N/A | P01=0.0323, P02=0.0042, P03=0.0368, P04=0.0002, P05=0.0000, P06=0.4965, P07=0.2128, P08=3.0000, P08_processing_duration=0.0012, P09=10.2503, P10=7.3068, P11=7.3436, P12=170.9148, P12_agent_process=100.2165, P12_ppocr_worker_process=170.9148 | 1 |
| blarglike | Delayed `300a3a68457c443086f1244c4a3be828`: 10.113s vs 10.000s | N/A | N/A | P01=0.0340, P02=0.0028, P03=0.0371, P04=0.0003, P05=0.0000, P06=0.4605, P07=0.0754, P08=3.0000, P08_processing_duration=0.0002, P09=10.1132, P10=7.6403, P11=7.6774, P12=183.5043, P12_agent_process=100.9001, P12_ppocr_worker_process=183.5043 | 1 |
| blarglike | Delayed `a4da7686a19b417fbd49cfde4dd1d4a8`: 10.045s vs 10.000s | N/A | N/A | P01=0.0341, P02=0.0036, P03=0.0381, P04=0.0003, P05=0.0000, P06=0.1695, P07=0.0056, P08=3.0000, P08_processing_duration=0.0013, P09=10.0446, P10=7.5132, P11=7.5513, P12=203.0566, P12_agent_process=100.7834, P12_ppocr_worker_process=203.0566 | 1 |
| blarglike | Delayed `f5800b2d91544d37ab821b5c9842fd09`: 10.040s vs 10.000s | N/A | N/A | P01=0.0338, P02=0.0038, P03=0.0381, P04=0.0003, P05=0.0000, P06=0.1536, P07=0.0016, P08=3.0000, P08_processing_duration=0.0011, P09=10.0403, P10=7.8432, P11=7.8813, P12=179.8311, P12_agent_process=127.7325, P12_ppocr_worker_process=179.8311 | 1 |
| blarglike | Delayed `83db8be5abdd491f83214b2cdcfc0ea8`: 10.039s vs 10.000s | N/A | N/A | P01=0.0353, P02=0.0018, P03=0.0376, P04=0.0003, P05=0.0000, P06=0.4748, P07=0.0013, P08=2.0000, P08_processing_duration=0.0004, P09=10.0393, P10=6.5778, P11=6.6154, P12=160.5136, P12_agent_process=100.1559, P12_ppocr_worker_process=160.5136 | 1 |
| blarglike | Delayed `6165bef451dc4cc4b2b4b15ea588c21f`: 10.039s vs 10.000s | N/A | N/A | P01=0.0337, P02=0.0029, P03=0.0369, P04=0.0003, P05=0.0000, P06=0.1520, P07=0.0008, P08=3.0000, P08_processing_duration=0.0002, P09=10.0386, P10=6.8387, P11=6.8756, P12=173.8329, P12_agent_process=100.5440, P12_ppocr_worker_process=173.8329 | 1 |
| blarglike | Delayed `62b8d70a01ec4613bf36e89f4b35274b`: 10.039s vs 10.000s | N/A | N/A | P01=0.0332, P02=0.0034, P03=0.0369, P04=0.0003, P05=0.0000, P06=0.5140, P07=0.0011, P08=3.0000, P08_processing_duration=0.0006, P09=10.0386, P10=7.1622, P11=7.1991, P12=164.2894, P12_agent_process=99.8964, P12_ppocr_worker_process=164.2894 | 1 |
| blarglike | Delayed `ef68b894734d4cdfbebf750f95830b55`: 10.037s vs 10.000s | N/A | N/A | P01=0.0313, P02=0.0037, P03=0.0353, P04=0.0003, P06=0.1157, P07=0.0006, P08=3.0000, P08_processing_duration=0.0004, P09=10.0366, P10=5.9787, P11=6.0140, P12=182.0850, P12_agent_process=100.3683, P12_ppocr_worker_process=182.0850 | 1 |
| blarglike | Delayed `04cf0e55199d469bbd8b98316ed052a9`: 10.036s vs 10.000s | N/A | N/A | P01=0.0310, P02=0.0036, P03=0.0351, P04=0.0003, P05=0.0000, P06=0.5030, P07=0.0004, P08=2.0000, P08_processing_duration=0.0002, P09=10.0360, P10=7.0334, P11=7.0685, P12=184.9878, P12_agent_process=99.8871, P12_ppocr_worker_process=184.9878 | 1 |
| blarglike | Delayed `d3be2c96891543b1a118775356a9f1e0`: 10.035s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0032, P03=0.0337, P04=0.0002, P05=0.0000, P06=0.4898, P07=0.0005, P08=3.0000, P08_processing_duration=0.0005, P09=10.0347, P10=7.6102, P11=7.6439, P12=165.4668, P12_agent_process=100.3544, P12_ppocr_worker_process=165.4668 | 1 |
| blarglike | Delayed `3db392e5f4994d2d9c8e2659a9c64bd4`: 10.001s vs 10.000s | N/A | N/A | P01=0.0311, P02=0.0023, P03=0.0336, P04=0.0007, P05=0.0000, P06=0.0393, P07=0.0008, P08=2.0000, P08_processing_duration=0.0016, P09=10.0012, P10=7.3696, P11=7.4033, P12=182.6169, P12_agent_process=115.9773, P12_ppocr_worker_process=182.6169 | 1 |
| cavebots | Strategic screenshot preparation (P01) | 0.0296 | 0.0365 | 0.0365 | 12 |
| cavebots | Strategic prompt construction (P02) | 0.0046 | 0.0070 | 0.0070 | 12 |
| cavebots | Scheduled to inference submission (P03) | 0.0353 | 0.0401 | 0.0401 | 12 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0005 | 0.0024 | 0.0052 | 180 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 11 |
| cavebots | Gameplay callback duration (P06) | 0.1908 | 0.7863 | 0.8882 | 180 |
| cavebots | Event loop scheduling delay (P07) | 0.1016 | 0.4690 | 0.4690 | 12 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 180 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0006 | 0.0015 | 0.0042 | 180 |
| cavebots | Strategic request interval (P09) | 10.1297 | 10.5020 | 10.5020 | 11 |
| cavebots | Strategic inference duration (P10) | 7.5901 | 7.9629 | 7.9629 | 11 |
| cavebots | Total strategic request duration (P11) | 7.6256 | 7.9980 | 7.9980 | 11 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 148.7136 | 198.0694 | 247.2260 | 338 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 103.5910 | 198.5047 | 221.0394 | 180 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 160.1276 | 195.5963 | 247.2260 | 158 |
| cavebots | Delayed strategic requests | N/A | N/A | 11 | 11 |
| cavebots | Delayed `23a0b5b46f834de688a1fdb6eced6def`: 10.502s vs 10.000s | N/A | N/A | P01=0.0276, P02=0.0043, P03=0.0322, P04=0.0003, P05=0.0000, P06=0.4974, P07=0.4690, P08=2.0000, P08_processing_duration=0.0004, P09=10.5020, P10=6.9715, P11=7.0036, P12=151.7966, P12_agent_process=174.4468, P12_ppocr_worker_process=151.7966 | 1 |
| cavebots | Delayed `b1fdcc45f1934a7385d4aa1728f09612`: 10.378s vs 10.000s | N/A | N/A | P01=0.0274, P02=0.0051, P03=0.0330, P04=0.0029, P06=0.4913, P07=0.3443, P08=2.0000, P08_processing_duration=0.0008, P09=10.3778, P12=162.4127, P12_agent_process=173.0886, P12_ppocr_worker_process=162.4127 | 1 |
| cavebots | Delayed `b607511b1925489ead583ec128b4839a`: 10.347s vs 10.000s | N/A | N/A | P01=0.0328, P02=0.0052, P03=0.0384, P04=0.0002, P05=0.0000, P06=0.4897, P07=0.3078, P08=2.0000, P08_processing_duration=0.0004, P09=10.3467, P10=7.8741, P11=7.9125, P12=178.0530, P12_agent_process=118.4411, P12_ppocr_worker_process=178.0530 | 1 |
| cavebots | Delayed `6b3c6c20b0a24109b8d0a6994f174bc4`: 10.296s vs 10.000s | N/A | N/A | P01=0.0291, P02=0.0029, P03=0.0329, P04=0.0012, P05=0.0000, P06=0.5088, P07=0.2624, P08=2.0000, P08_processing_duration=0.0012, P09=10.2959, P10=7.7879, P11=7.8209, P12=176.9926, P12_agent_process=125.0542, P12_ppocr_worker_process=176.9926 | 1 |
| cavebots | Delayed `30e20e8c0f814085a3434bb5660059a5`: 10.198s vs 10.000s | N/A | N/A | P01=0.0312, P02=0.0033, P03=0.0351, P04=0.0009, P05=0.0000, P06=0.4914, P07=0.1618, P08=3.0000, P08_processing_duration=0.0013, P09=10.1977, P10=7.9629, P11=7.9980, P12=247.2260, P12_agent_process=103.9232, P12_ppocr_worker_process=247.2260 | 1 |
| cavebots | Delayed `1a0a5813cb074cfab02210206c30bf9b`: 10.130s vs 10.000s | N/A | N/A | P01=0.0286, P02=0.0041, P03=0.0347, P04=0.0012, P05=0.0000, P06=0.1033, P07=0.0944, P08=2.0000, P08_processing_duration=0.0002, P09=10.1297, P10=6.2952, P11=6.3299, P12=181.8679, P12_agent_process=98.7928, P12_ppocr_worker_process=181.8679 | 1 |
| cavebots | Delayed `a0be077505c142a894cb17eed1b47e61`: 10.097s vs 10.000s | N/A | N/A | P01=0.0300, P02=0.0051, P03=0.0355, P04=0.0002, P05=0.0000, P06=0.4756, P07=0.0611, P08=2.0000, P08_processing_duration=0.0004, P09=10.0974, P10=6.9467, P11=6.9822, P12=167.8731, P12_agent_process=179.1453, P12_ppocr_worker_process=167.8731 | 1 |
| cavebots | Delayed `57a8edf1988b4bb39d296d92aa3b708f`: 10.040s vs 10.000s | N/A | N/A | P01=0.0303, P02=0.0048, P03=0.0354, P04=0.0009, P05=0.0000, P06=0.1275, P07=0.0009, P08=1.0000, P08_processing_duration=0.0007, P09=10.0404, P10=7.8449, P11=7.8803, P12=177.2495, P12_agent_process=115.4270, P12_ppocr_worker_process=177.2495 | 1 |
| cavebots | Delayed `fa068f9fc4194576a1df476b48103e48`: 10.040s vs 10.000s | N/A | N/A | P01=0.0324, P02=0.0034, P03=0.0378, P04=0.0003, P05=0.0000, P06=0.4862, P07=0.0013, P08=2.0000, P08_processing_duration=0.0012, P09=10.0404, P10=7.7407, P11=7.7785, P12=158.5020, P12_agent_process=103.5711, P12_ppocr_worker_process=158.5020 | 1 |
| cavebots | Delayed `1af20c89a8ea4c18a26f96008a236ceb`: 10.037s vs 10.000s | N/A | N/A | P01=0.0283, P02=0.0070, P03=0.0355, P04=0.0008, P05=0.0000, P06=0.1579, P07=0.0014, P08=1.0000, P08_processing_duration=0.0008, P09=10.0374, P10=7.5901, P11=7.6256, P12=182.1531, P12_agent_process=148.9140, P12_ppocr_worker_process=182.1531 | 1 |
| cavebots | Delayed `7f213e686a764c48891dbd2ee003c14d`: 10.036s vs 10.000s | N/A | N/A | P01=0.0261, P02=0.0062, P03=0.0326, P04=0.0009, P05=0.0000, P06=0.1867, P07=0.0014, P08=2.0000, P08_processing_duration=0.0004, P09=10.0361, P10=7.3057, P11=7.3384, P12=196.3684, P12_agent_process=99.9653, P12_ppocr_worker_process=196.3684 | 1 |
| off_line | Strategic screenshot preparation (P01) | 0.0003 | 0.0006 | 0.0006 | 16 |
| off_line | Strategic prompt construction (P02) | 0.0002 | 0.0020 | 0.0020 | 16 |
| off_line | Scheduled to inference submission (P03) | 0.0010 | 0.0026 | 0.0026 | 16 |
| off_line | OCR result processing in gameplay callback (P04) | 0.0001 | 0.0002 | 0.0007 | 380 |
| off_line | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0000 | 0.0000 | 9 |
| off_line | Gameplay callback duration (P06) | 0.0933 | 0.1959 | 0.3673 | 380 |
| off_line | Event loop scheduling delay (P07) | 0.0000 | 0.0790 | 0.0790 | 16 |
| off_line | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 3.0000 | 380 |
| off_line | Debug writer processing duration (P08_processing_duration) | 0.0003 | 0.0007 | 0.0045 | 380 |
| off_line | Strategic request interval (P09) | 6.6465 | 10.0018 | 10.0018 | 15 |
| off_line | Strategic inference duration (P10) | 2.0383 | 3.4632 | 3.4632 | 15 |
| off_line | Total strategic request duration (P11) | 2.0391 | 3.4652 | 3.4652 | 15 |
| off_line | Agent/OCR worker CPU utilization (P12) | 127.6220 | 214.5086 | 257.5163 | 742 |
| off_line | Agent process CPU utilization (P12_agent_process) | 101.3259 | 133.2876 | 160.9355 | 380 |
| off_line | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 173.4430 | 227.5185 | 257.5163 | 362 |
| off_line | Delayed strategic requests | N/A | N/A | 1 | 1 |
| off_line | Delayed `5dc9ff0214b6456a906e902650c515d6`: 10.002s vs 10.000s | N/A | N/A | P01=0.0001, P02=0.0020, P03=0.0026, P04=0.0002, P06=0.0974, P07=0.0019, P08=2.0000, P08_processing_duration=0.0003, P09=10.0018, P10=3.0471, P11=3.0497, P12=139.6458, P12_agent_process=133.3525, P12_ppocr_worker_process=139.6458 | 1 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 2144 | 0 | 2144 | 0 |
| blarglike | 2348 | 0 | 2348 | 0 |
| cavebots | 1380 | 0 | 1380 | 0 |
| off_line | 1767 | 0 | 1767 | 0 |
