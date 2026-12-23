# Gameplay post-mortem analysis

LLM assessment requests: 5/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### asteroid_capitalist

**Status:** complete

#### Gameplay

Score reached $1,060 (normalized 0.184), but remained flat from 84.2s through the 100s stop. Firing/movement was productive overall, though the opening had no score until 25.2s and the run ended after a long late plateau. Visual context shows enemies and asteroids, but deterministic outcome attribution is unavailable; do not assign individual score gains to actions.
Evidence: health-step-1, health-step-76, health-step-271, stop-final, gga-1:asteroid_capitalist:576, gga-1:asteroid_capitalist:1684

#### Recovery

One start was confirmed, averaging 7.26s; no restart occurred. The initial Play screen is visible at 0.2s and active gameplay by 8.0s. A Play click at 7.07s is logged, but available metrics do not establish a separate restart opportunity or its outcome. The game-over screen appeared by 99.6s; no restart followed.
Evidence: 39337409ed2f4cdda3412685385ec76d, 8b1ed9573a9149e9819a731e1ec2fc43, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:160, gga-1:asteroid_capitalist:1992

#### Execution

No action-level effectiveness labels are available (0 assessed outcomes); score/health/resource changes are not linked to executions. Confirmed patterns include repeated short firing with S or A, later alternating WASD movement while firing, and a 10s W+fire script that ran only 5.2s and remained unverified. Score rose during the broader period containing the long dodge-and-fire pattern, but causality is not established. Three generated scripts were rejected at validation; execution failures were zero.
Evidence: gameplay_outcome_metrics, script_execution, cpu-firekey-d6d5f209e38c, cpu-firekey-74615bc8619a, 515f19ea5aef42b6b045736d7040b136, 60627965137e47bb9599c7b0a1e45ac7, aim-right-fire, aim-up-fire, aim_and_fire

#### Strategic LLM

11/11 responses completed without errors; mean latency was 6.17s (p95 7.80s). Useful strategic advice identified enemy clusters, recommended aiming/firing and maneuvering, and later recognized the $1,060 game-over state. Contribution is uncertain: recommendations were often based on stale screenshots (e.g., source at 11.2s used around 17–27s; source at 20.2s used across 27.6–64.6s), and action-to-score correlation was not measured.
Evidence: strategic_llm, 1e91e04c2386408283ca7b8e26ffaae3, 2f2f0fd9c1534836afac87d827ea44cb, 35383ed39e0f4e9296167662f64bd855, 5abb19f79a7e48ce8254da935b071be4

#### OCR

No OCR-recognized or detected failure messages were recorded. Screenshots show score counters and the final congratulations/$1,060 screen; there is no failure message to report.
Evidence: gameplay_failure_metrics, gga-1:asteroid_capitalist:1684, gga-1:asteroid_capitalist:1992

#### Memory

Strategic memory retained core controls, objective, enemy/asteroid context, score observations, and an aggressive aim-and-fire/maneuvering strategy. It also retained useful score/life snapshots, but repeatedly propagated uncertain or inaccurate spatial/player descriptions and recommendations from old frames. There is no evidence of persistent transferable memory beyond this run.
Evidence: strategic_memory, 1e91e04c2386408283ca7b8e26ffaae3, 2f2f0fd9c1534836afac87d827ea44cb, 35383ed39e0f4e9296167662f64bd855, 5abb19f79a7e48ce8254da935b071be4

#### Prioritized recommendations

1. When score stops increasing, re-observe and change aim/movement based on the current enemy layout instead of sustaining a fixed W+fire action; the final score plateau lasted about 15.8s. (evidence: health-step-271, stop-final, 60627965137e47bb9599c7b0a1e45ac7)
2. Shorten strategic action batches and refresh their source screenshots before execution, especially for spatial aiming; the long dodge-and-fire plan reused a 20.2s observation through 64.6s. (evidence: 2f2f0fd9c1534836afac87d827ea44cb, strategic_memory, recommendation_freshness_metrics)
3. Improve outcome instrumentation to capture before/after score and health for executed actions, so effective and ineffective patterns can be distinguished instead of inferred from pixel motion. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, measurement_coverage)
4. Treat script validation as an early gate and avoid generating rejected aim scripts; use supported, tested aim/fire input forms. (evidence: script_changes, script_execution)
5. Reduce start latency by clicking Play promptly once the menu is identified, and explicitly verify the transition to active play. (evidence: 39337409ed2f4cdda3412685385ec76d, gga-1:asteroid_capitalist:4, gga-1:asteroid_capitalist:160)

### blarglike

**Status:** complete

#### Gameplay

Final raw score was 2 (normalized 0.00111): the run stayed on Floor 1 and nutrient count rose from 1 to 2, with no recorded floor transition. Battery was spent while moving around the same explored area; the trace cannot establish whether each move hit a wall or reached a useful tile. State screenshots show the player and stairs/resource items, but visual changes alone do not prove an action collected a resource or moved toward a goal. Outcome classification is absent (0/74 assessed), so effective versus ineffective actions cannot be confirmed. Repeated directional exploration—especially down and left—was common; idle periods also occurred early.
Evidence: health-step-241, health-step-356, stop-final, gga-1:blarglike:508, gga-1:blarglike:776, gga-1:blarglike:1992

#### Recovery

Start and restart were both confirmed; start averaged 1.42 s and restart 6.40 s. Restart was materially slower but succeeded. The trace also shows an attempted ArrowRight near the restart interval, so do not attribute the score drop/recovery to that key alone. No failure message was detected by OCR; a mission-success prompt or other specific failure text cannot be confirmed from the supplied OCR metrics.
Evidence: 23d5db1b764544b091d71f0601d3ef8f, 6b9f350239ba41f991205230472ed22e, restart-arrowright-ef319b2d7c36

#### Execution

Physical input delivery was generally reliable: 92 steps completed, with no mismatches or failed steps; 73/74 eligible executions were physically confirmed. However, four proposed exploration scripts were validation-rejected, and long directional batches (typically 150–250 ms per step) were repeated without outcome attribution. One final left action remained pending/unverified. This supports improving control/validation and post-action verification, not claiming that specific moves were ineffective.
Evidence: step_status_counts, explore_down, explore_left, explore_right, explore_up, e32c0ac63ad840eba94cca5a5cb0c8c8

#### Strategic LLM

The strategic guidance correctly stated the score formula, battery cost, and need to collect nutrients and reach stairs. Contribution was mixed: advice often used uncertain object identifications/coordinates, became stale (e.g. a request at 70 s referenced a 1400 observation but had no screenshot), and repeatedly recommended generic exploration even when battery management and reaching stairs were central. Requests averaged 6.75 s latency (p95 8.55 s); 16 requests yielded 14 responses, with one unanswered. No execution-to-recommendation outcome correlation was available, so the advice's causal score contribution is unknown.
Evidence: strategic_llm, strategic_memory, 6a902e52a52d4bb3ba29753a17d914c9, 5ebbce832dbd4295ab49fb4262aced45, recommendation_freshness_metrics

#### OCR

No OCR-recognized or strategically classified failure messages were supplied (0 detected). Screenshots provide visual context, but there is no trace-backed text evidence for a failure prompt or other significant on-screen instruction beyond the supplied game controls/objective.
Evidence: gameplay_failure_metrics, current_state_metrics, gga-1:blarglike:4

#### Memory

Retained strategic memory captured useful mechanics and the score objective, and later responses reused earlier findings. It also retained uncertain visual guesses (stairs/item locations) and contradictory or stale battery/status estimates; memory usefulness is therefore partial. No persistent transferable memory evidence is provided, so cross-run retention is unknown.
Evidence: strategic_memory, current_findings, gga-1:blarglike:508, gga-1:blarglike:1672

#### Prioritized recommendations

1. Replace broad repeated directional exploration with a short-horizon, state-verified route: identify reachable nutrient/battery pickups and stairs, take one move at a time, then check battery/nutrients/player position before continuing. Avoid wall bumps because every move costs battery. This most directly addresses the low score and lack of descent, while treating item identity/route as uncertain until verified. (evidence: benchmark_score, objective_indicator_metrics, game_context, gga-1:blarglike:508, gga-1:blarglike:1992)
2. Improve action-result feedback and telemetry: pair each confirmed input with before/after HUD and position checks, and classify outcomes only when evidence supports it. Current 0/74 assessed outcomes prevents identifying which action patterns actually score or waste battery. (evidence: gameplay_outcome_metrics, objective_indicator_metrics, script_execution)
3. Make script proposals pass validation and reduce batch length; rejected exploration scripts and multi-step repeats can consume scarce battery before the controller reassesses state. (evidence: script_execution, explore_down, explore_left, explore_right, explore_up)
4. Refresh spatial strategic context before acting, especially when screenshots are unavailable or source observations are old; prioritize concrete, verified targets over generic explore directions. Keep useful mechanics in memory but mark visual coordinates and item interpretations as uncertain. (evidence: 6a902e52a52d4bb3ba29753a17d914c9, 5ebbce832dbd4295ab49fb4262aced45, strategic_memory, strategic_performance_metrics)
5. Keep the confirmed start path and investigate the slower restart path separately; ensure restart completion is detected before issuing gameplay actions. (evidence: start_restart_metrics, 6b9f350239ba41f991205230472ed22e, 43f9c133f37e4c3baf87dd47408a3134)

### cavebots

**Status:** complete

#### Gameplay

Very low outcome: raw score 99/600 (normalized 0.165). The run spent most of its effort trying to dig through the east outer boundary; the supplied screenshots show the indestructible wall, repeated “can't dig here” feedback, and mutants beyond it. By the end the Core is outside the wall, but there is still no defense or demonstrated victory. The useful progress was limited to a small tunnel and Stone reaching 2; Iron remained 0. Individual action effectiveness cannot be reliably scored because outcome assessment has no coverage, and image changes alone do not establish causation.
Evidence: gga-1:cavebots:4, gga-1:cavebots:588, gga-1:cavebots:1180, gga-1:cavebots:1732, gga-1:cavebots:1996, health-step-341

#### Recovery

No start/restart attempts or opportunities were recorded (start_count=0, restart_count=0); effectiveness is therefore unknown. A single 99-second scored battle is recorded, but the trace does not establish a defeat/restart cycle. Repeated dig failures were not followed by a successful recovery strategy: attempts continued at the outer wall, and the late right-click movement is visible with the Core outside the wall, but its strategic benefit is unverified.
Evidence: health-step-341, gga-1:cavebots:588, gga-1:cavebots:1732, gga-1:cavebots:1996

#### Execution

Physical input delivery was mostly reliable: 84 steps completed, with no mismatches or failures, though one step remained pending/unconfirmed and the broader eligible-action measurement reports 61/62 physical executions. Five proposed scripts were rejected at validation (dig_above_core, dig_below_core, dig_left_of_core, dig_right_of_core, dig_towards_east). Effective-looking patterns are unproven: some digging coincided with Stone increasing to 2, and a right-click was followed by a visible Core relocation, but the trace does not prove those inputs caused the changes. Ineffective pattern: repeated eastward clicks despite the visible indestructible boundary and “can't dig here” feedback. Repeated fixed-coordinate generator attempts also show no confirmed resource or score benefit. Camera scrolling consumed a long interval without a demonstrated gameplay gain.
Evidence: gga-1:cavebots:588, gga-1:cavebots:1180, gga-1:cavebots:1468, gga-1:cavebots:1732, gga-1:cavebots:1996

#### Strategic LLM

11 responses completed from 12 requests, with one unanswered; mean latency was 7.34s and p95 8.92s. Advice recognized the wall/failed digging and suggested changing direction, finding resources, and building infrastructure, but was inconsistent: it repeatedly recommended eastward digging after wall evidence, and later suggested moving the Core east into the area whose boundary had been identified as indestructible. Recommendations were generated rather than explicitly recommended-script IDs, and correlated execution/outcome metrics are absent; contribution to score is unknown. Several requests were based on stale observations, and the final response came too late to yield a confirmed action before the run ended.
Evidence: 9f7b43636c8b4a26b48ab72b1f969bb9, 520b0fe5eb6f4773966b2c51c1eb9d9f, ccc328f6ebd2494f8f754b84d6de9d11, c1ad6454bfd64964b1bfd528f01f6ef7, 0ebf9482243244cf9dd0a4447afb9628

#### OCR

No OCR-recognized messages or structured failure-message records were captured. Screenshots visibly show “can't dig here,” “Outer block (indestructible),” “Unreachable block,” and the contextual Forest area hint (“RMB to move here”). These provide actionable feedback, but the trace does not establish that each message was caused by a particular click.
Evidence: gga-1:cavebots:340, gga-1:cavebots:588, gga-1:cavebots:1180, gga-1:cavebots:1732, gga-1:cavebots:1996

#### Memory

Strategic memory retained useful facts: the east wall is indestructible, some blocks are unreachable, and Iron/Stone were scarce. However, it also retained speculative or conflicting Core locations and continued to propose blocked eastward digging. Memory was supplied to later requests, but there is no evidence that it improved score or action selection; usefulness is mixed and retention is observed, contribution uncertain.
Evidence: 9f7b43636c8b4a26b48ab72b1f969bb9, 6820e5ab38ea414ba5f69210f5bdbd45, ccc328f6ebd2494f8f754b84d6de9d11, c1ad6454bfd64964b1bfd528f01f6ef7

#### Prioritized recommendations

1. Add a failure-feedback gate: after “Outer block (indestructible)” or repeated “can't dig here,” stop replaying that coordinate/direction; inspect a fresh frame and test an adjacent reachable diggable tile or another route. (evidence: gga-1:cavebots:588, gga-1:cavebots:1732, gga-1:cavebots:1996)
2. Replace fixed-coordinate macro repetition with closed-loop tile selection: verify a candidate is reachable and adjacent to open ground, issue one dig, then re-observe before continuing. Prevent stale coordinates from being reused after camera movement or Core relocation. (evidence: gga-1:cavebots:1180, gga-1:cavebots:1468, gga-1:cavebots:1996)
3. Prioritize a resource-to-defense build sequence once a reachable resource/building spot is confirmed; verify generator placement and resource changes before repeating Q, then build defenses against the visible eastern mutants. The run ended with Iron 0 and no confirmed defense. (evidence: gga-1:cavebots:4, gga-1:cavebots:1180, gga-1:cavebots:1732, gga-1:cavebots:1996)
4. Make strategic advice faster and more state-grounded: reconcile current Core position, wall/tooltips, resource counts, and recent execution results; reject stale or contradictory eastward plans. Reduce long camera-scroll sequences unless a specific target is being inspected. (evidence: 520b0fe5eb6f4773966b2c51c1eb9d9f, b91cf64859e04973b7fdbdc5479d9917, c1ad6454bfd64964b1bfd528f01f6ef7)
5. Repair the five rejected dig scripts and record OCR/structured failure messages plus verified before/after outcomes, so action effectiveness and recovery can be measured rather than inferred from pixel change. (evidence: dig_above_core, dig_below_core, dig_left_of_core, dig_right_of_core, dig_towards_east)

### off_line

**Status:** complete

#### Gameplay

The run scored 49 (normalized 0.0627) over 100 s. Score repeatedly rose briefly, then reset or stalled: for example, 21 at 10.2 s fell to 2 by 13.4 s; later plateaus and drops recur. This is consistent with short survival bursts rather than sustained time on the green line, but the supplied outcome metrics cannot attribute specific inputs to those changes. The final screenshot shows score 47, the green vertical line, a blue player square left of it, and orange hazards; avoid treating that frame alone as proof of what caused the score. [uncertainty: exact action effectiveness is not measured.]
Evidence: gga-1:off_line:4, gga-1:off_line:532, gga-1:off_line:804, gga-1:off_line:1996

#### Recovery

Start was confirmed once (0.80 s). Thirteen restarts were all confirmed, averaging 3.43 s, with one long 9.64 s recovery; recovery was reliable but often slow relative to the 100 s run. Score restarts/declines are visible in the score series, but exact death-to-restart causality is not established by this data.
Evidence: 19f8543a136c4bdc8c3680f1136b3114, 5c73501363c94ef2822fc8b67553f6da, 78ed7252c28c40108f4536529cc80619

#### Execution

Execution plumbing was strong: 178 steps completed, zero failed or mismatched, and 178 physical inputs were confirmed; one final action remained unverified. Inputs were mostly short 200 ms directional holds, with repeated same-key chunks and occasional idle intervals. Effective versus ineffective patterns cannot be established: outcome assessment was 0/179 and score/health/resource changes were not correlated to executions. [uncertainty: repeated holds may be useful or harmful depending on position and timing.]
Evidence: cpu-keys-5bd2143e7c80, cpu-keys-967211a9c368, a0a68be9f25b4a1faa4592a30ce9d15d

#### Strategic LLM

Strategic calls were mostly operational (16 requests, 11 responses, 15 terminal, 1 unanswered; mean latency 1.52 s). The sole preserved recommendation correctly identified the green-line objective and advised maintaining horizontal alignment while moving vertically as needed and avoiding orange hazards. Its contribution is unverified: it referenced a stale-looking source frame at 75.8 s, responded at 79.6 s, and only three correlated executions are listed; score was 29 at 80.0 s and then 7 at 82.8 s, but that does not prove the recommendation caused either outcome.
Evidence: 88060dc6e55a41a5bd12439e07c77055, health-step-346, health-step-356

#### OCR

No OCR-recognized or strategically classified failure messages were recorded; no failure-message content can be assessed. The supplied game instructions state Space starts/restarts, arrows steer, score is time on the line, blue squares heal, and orange squares rapidly drain health.
Evidence: gga-1:off_line:4

#### Memory

One valid strategic memory entry retained useful mechanics and a concise positioning strategy, with execution history available. There is no evidence of learned/revised memory across multiple runs; this is a single episode, and the note says there were no previous findings.
Evidence: 88060dc6e55a41a5bd12439e07c77055

#### Prioritized recommendations

1. Improve closed-loop line tracking: estimate player horizontal offset from the green line and apply small corrective left/right inputs, then verify position frequently instead of repeating long same-direction chunks. This is the highest-likelihood score gain because staying on-line directly determines score; action-level benefit remains unproven. (evidence: gga-1:off_line:532, gga-1:off_line:1996, cpu-keys-967211a9c368)
2. On each observation, prioritize staying on the green line and use vertical movement only to avoid hazards or collect reachable blue healing squares; explicitly avoid orange squares. Keep the strategic advice grounded in the current frame rather than reusing a delayed source view. (evidence: gga-1:off_line:4, 88060dc6e55a41a5bd12439e07c77055)
3. Shorten restart latency: detect death promptly and issue Space immediately, then confirm active play; investigate the 9.64 s restart outlier. All restarts succeeded, so this targets lost recovery time rather than a control failure. (evidence: 5c73501363c94ef2822fc8b67553f6da, start_restart_metrics)
4. Capture and correlate per-action before/after player position, line alignment, health, and score; current metrics assess no executions, so do not label particular key patterns effective or ineffective yet. (evidence: gameplay_outcome_metrics, recommendation_freshness_metrics)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Outcome instrumentation is the cross-game blocker: every game reports zero scored action outcomes, and state/resource snapshots are empty. Physical delivery is mostly confirmed, but action efficacy, recovery triggers, and score causality cannot be separated. (Evidence: measurement_coverage; gameplay_outcome_metrics; objective_indicator_metrics.)
- OCR/failure-feedback capture is absent in all games, despite Cavebots screenshots showing actionable dig-failure text. Strategic requests also go unanswered in Blarglike, Cavebots, and Off Line; long/stale observations risk making advice obsolete before execution. (Evidence: gameplay_failure_metrics; gga-1:cavebots:588; strategic_request_counts; recommendation_freshness_metrics.)
- Validation and completion gaps recur: generated scripts are rejected in Asteroid Capitalist, Blarglike, and Cavebots, while pending/unconfirmed steps appear in all four. Add validation before registration and harvest/confirm final executions. (Evidence: script_execution; step_status_counts.)

### Game-specific problems

- Asteroid Capitalist: 0.184 normalized is the strongest result, but score does not start until 25.2s and plateaus at 1,060 from 84.2s to stop. Recovery has no restart; the opening start takes 7.26s. (Evidence: health-step-76; health-step-271; stop-final; 39337409ed2f4cdda3412685385ec76d.)
- Blarglike: 0.00111 normalized, only 2 raw points, and no floor transition. Repeated exploration is not converting into progress; battery cost makes unverified movement particularly risky. (Evidence: benchmark_score; health-step-241; health-step-356; gga-1:blarglike:1992.)
- Cavebots: 0.165 normalized, with repeated digging toward a visibly indestructible east boundary, no confirmed defense, and Iron remaining at zero. The central issue is failure to adapt to direct blocked-route feedback, not input delivery. (Evidence: gga-1:cavebots:588; gga-1:cavebots:1732; gga-1:cavebots:1996.)
- Off Line: 0.0627 normalized despite reliable inputs and repeated restarts; score bursts repeatedly fall or stall, consistent with failure to sustain line alignment, though action causality is unmeasured. Thirteen restarts also consume meaningful run time. (Evidence: benchmark_score; health-step-356; 5c73501363c94ef2822fc8b67553f6da.)

### Transferable gameplay knowledge

- Prefer short closed-loop actions over long fixed scripts: observe, act briefly, and verify state before repeating. This is especially score-critical for battery-costing Blarglike moves and Cavebots digging; it also enables alignment correction in Off Line. (Evidence: objective_indicator_metrics; gga-1:cavebots:588; gga-1:off_line:1996.)
- Treat explicit game feedback as a policy constraint: stop retrying a direction/coordinate after an indestructible or unreachable result, and mark spatial assumptions stale after camera/player movement. (Evidence: gga-1:cavebots:588; gga-1:cavebots:1180; strategic_memory.)
- Keep confirmed mechanics, controls, and objective priorities; store coordinates and visual interpretations as uncertain and refresh them before spatial actions. Preserve the Off Line line-tracking objective and Cavebots’ blocked-boundary warning, but do not assume these memories improved score. (Evidence: gga-1:off_line:4; 88060dc6e55a41a5bd12439e07c77055; strategic_memory.)

### Script consolidation decisions

- Retain a shared, parameterized directional-input primitive and lifecycle start/restart handling; avoid separate near-duplicate one-key scripts. Physical execution was broadly reliable, so consolidation should simplify controls rather than replace them. (Evidence: step_status_counts; start_restart_metrics.)
- Keep game-specific policies separate: Cavebots needs reachable-tile digging and resource/build verification; Blarglike needs battery-aware routing to nutrients/stairs; Off Line needs line-relative corrections; Asteroid Capitalist needs current-target aiming and adaptive movement. These objectives are not safely interchangeable. (Evidence: game_context; gga-1:cavebots:588; gga-1:off_line:4; health-step-271.)
- Retire or gate unverified long macros: Asteroid’s long W+fire pattern was cut short/unconfirmed and its late score plateau persisted; Cavebots fixed-coordinate digging and long camera scrolling lack demonstrated benefit. Keep only macros validated against current state and confirmed outcomes. (Evidence: 60627965137e47bb9599c7b0a1e45ac7; gga-1:cavebots:1468; gga-1:cavebots:1996.)

### Prioritized recommendations

- 1. Implement action-result instrumentation first: correlate confirmed executions with before/after score, HUD/resources, position, and health; capture OCR feedback. This removes the shared blind spot and prevents unsupported strategy conclusions. (Evidence: measurement_coverage; gameplay_outcome_metrics; gameplay_failure_metrics.)
- 2. Prioritize high-return game-specific control loops: Off Line, make small line-relative corrections and verify alignment; Cavebots, reject blocked tiles and pursue reachable resources/building sites; Blarglike, verify each battery-costing move and route toward nutrients/stairs; Asteroid Capitalist, refresh targets and change aim/movement when score stalls. (Evidence: gga-1:off_line:532; gga-1:cavebots:588; gga-1:blarglike:1992; health-step-271.)
- 3. Enforce freshness and feedback gates: require a recent frame for spatial advice, invalidate targets after movement/scrolling, and stop repeating an action after explicit failure feedback or no verified progress. (Evidence: recommendation_freshness_metrics; gga-1:cavebots:588; strategic_memory.)
- 4. Reduce avoidable overhead: validate scripts before selection, confirm pending final steps, and accelerate restart detection—especially Off Line’s 13 restarts and Cavebots/Blarglike rejected proposals. (Evidence: script_execution; step_status_counts; 5c73501363c94ef2822fc8b67553f6da.)

## Deterministic evidence and metrics

## asteroid_capitalist — v3314-20261223_014212-gcastarter_r01_01_asteroid_capitalist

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

- Average findings length: 70.5 words across 10 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## blarglike — v3314-20261223_014212-gcastarter_r01_02_blarglike

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 55 change(s) across Battery, Nutrients: 8 increased and 47 decreased; maximum values changed in 0 reading(s); 39 change(s) overlap verified script executions. Progress attribution: 16 passive, 32 action-associated, and 7 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 92.9 words across 12 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3314-20261223_014212-gcastarter_r01_03_cavebots

Duration: 100.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Resource indicator changes

OCR logged 11 change(s) across Energy: 9 increased and 2 decreased; maximum values changed in 0 reading(s); 10 change(s) overlap verified script executions. Progress attribution: 1 passive, 8 action-associated, and 2 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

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

- Average findings length: 92.6 words across 11 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## off_line — v3314-20261223_014212-gcastarter_r01_04_off_line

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

- Average findings length: 60.0 words across 1 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| asteroid_capitalist | 7.26s | N/A | 7.26s | 1 | 0 |
| blarglike | 1.42s | 6.40s | 3.91s | 2 | 0 |
| cavebots | N/A | N/A | N/A | 0 | 0 |
| off_line | 0.80s | 3.43s | 3.24s | 14 | 0 |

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
| asteroid_capitalist | Strategic request interval (P09) | 10.1564 | 10.3091 | 10.3091 | 10 |
| asteroid_capitalist | Delayed strategic requests | N/A | N/A | 0 | 0 |
| blarglike | Strategic request interval (P09) | 10.0401 | 10.2370 | 10.2370 | 15 |
| blarglike | Delayed strategic requests | N/A | N/A | 0 | 0 |
| cavebots | Strategic request interval (P09) | 10.0412 | 10.4814 | 10.4814 | 11 |
| cavebots | Delayed strategic requests | N/A | N/A | 0 | 0 |
| off_line | Strategic request interval (P09) | 6.0218 | 10.0008 | 10.0008 | 15 |
| off_line | Delayed strategic requests | N/A | N/A | 0 | 0 |

## Gameplay failure feedback by game

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 |
